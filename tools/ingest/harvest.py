"""Reads files of the harvest for the lists of this museum.

A record of a list says something and names where it stands. The scripts beside this file hold the sentences; this file
opens the harvested file, looks for the words that carry the sentence, and gives back the row of the source with the
place in the file. When the words are not there, the script stops: nothing enters a list on trust.

The harvest is read only. MUSEUM_CACHE may name a folder with copies of the same files (<source_id>.txt); the drive is slow.
"""
import bisect, functools, glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONFIG = json.load(open(os.path.join(ROOT, 'museum.json')))
RAW, SHARED = CONFIG['raw'], CONFIG['raw_shared']
CACHE = os.environ.get('MUSEUM_CACHE')
CLASS = {'pd': 'pd', 'cc0': 'cc0', 'cc-by': 'cc-by', 'cc-by-sa': 'cc-by-sa'}


def fail(text):
    sys.exit('nothing was written: ' + text)


@functools.lru_cache(None)
def manifest():
    """The last line of every harvested file, by its path."""
    out = {}
    folders = [os.path.join(CACHE, 'man'), os.path.join(CACHE, 'man-shared')] if CACHE else [os.path.join(RAW, 'manifests'), os.path.join(SHARED, 'manifests')]
    for folder in folders:
        for f in sorted(glob.glob(os.path.join(folder, 'harvest_manifest*.jsonl'))):
            if os.path.basename(f).startswith('.'):
                continue
            for l in open(f, errors='replace'):
                if l.strip():
                    d = json.loads(l)
                    if d.get('local_path'):
                        out[d['local_path']] = d
    return out


@functools.lru_cache(None)
def by_id():
    out = {}
    for p, d in manifest().items():
        if p.endswith(('_djvu.txt', '.pdf', '.txt', '.html', '.json', '.jsonl', '.docx')) and not p.endswith('_meta.json'):
            old = out.get(d['source_id'])
            if not old or p.endswith('_djvu.txt'):
                out[d['source_id']] = p
    return out


def line_of(sid):
    p = by_id().get(sid)
    if not p:
        fail(f'no manifest has a line for {sid}')
    return manifest()[p]


def raw_text(sid):
    path = line_of(sid)['local_path']
    if CACHE:
        for d in ('books', 'arts', 'docs'):
            c = os.path.join(CACHE, d, sid + '.txt')
            if os.path.exists(c):
                return open(c, errors='replace').read()
    whole = os.path.join(RAW, path)
    if path.endswith('.pdf'):
        return subprocess.run(['pdftotext', '-layout', whole, '-'], capture_output=True, check=True).stdout.decode('utf8', 'replace')
    text = open(whole, errors='replace').read()
    if path.endswith('.html'):
        import html
        return html.unescape(re.sub(r'<[^>]+>', ' ', text))
    return text


HEAD = re.compile(r'^(?:(\d{1,4})\s+[^a-z\d]{4,}|[^a-z\d]{4,}\s+(\d{1,4})|[^a-z\d]{3,}\s(\d{1,4})\s[^a-z\d]{3,}|(\d{1,4}))$')


@functools.lru_cache(12)
def text(sid):
    """The words of a file with single spaces and without the hyphens of the line breaks, and for each line its place."""
    raw = raw_text(sid)
    pages, heads, parts, starts, at, page = [], [], [], [], 0, 1
    joined = False
    for n, l in enumerate(raw.split('\n')):
        page += l.count('\f')
        s = re.sub(r'\s+', ' ', l).strip()
        m = HEAD.match(s)
        if m and int(next(g for g in m.groups() if g)) > 0:
            heads.append((n, int(next(g for g in m.groups() if g))))
        starts.append(at)
        pages.append(page)
        if not s:
            continue
        hyphen = bool(re.search(r'\w-$', s))
        piece = s[:-1] if hyphen else s + ' '
        parts.append(piece)
        at += len(piece)
    # The page heads that rise with the text; the others are misread.
    tails, back, idx = [], [None] * len(heads), []
    for i, (_, v) in enumerate(heads):
        k = bisect.bisect_left(tails, v)
        back[i] = idx[k - 1] if k else None
        if k == len(tails):
            tails.append(v); idx.append(i)
        else:
            tails[k] = v; idx[k] = i
    chain, i = [], idx[-1] if idx else None
    while i is not None:
        chain.append(heads[i]); i = back[i]
    chain.reverse()
    return ''.join(parts), starts, pages, chain, raw.count('\f') > 1


def page_at(sid, pos):
    _, starts, pages, chain, sheets = text(sid)
    n = bisect.bisect_right(starts, pos) - 1
    if sheets:
        return f'page {pages[n]} of the file'
    k = bisect.bisect_right([c[0] for c in chain], n) - 1
    if 0 <= k < len(chain) - 1:
        a, b = chain[k][1], chain[k + 1][1]
        near = chain[max(0, k - 2):k + 4]
        if b - a <= 2 and near[-1][1] - near[0][1] <= 14:
            return f'p. {a}'
    return None


def find(sid, words):
    """The first place of the words (a regular expression) in the file."""
    t = text(sid)[0]
    m = re.search(words, t)
    if not m:
        fail(f'{sid}: the words /{words}/ do not stand in the file')
    return m, t


def url_of(sid):
    d = line_of(sid)
    return f'https://archive.org/details/{sid}' if d['source'] == 'archive-org' else d['source_url']


def row(source, sid, words, part=None):
    """One row of `src`: the words that carry the statement must stand in the file."""
    m, _ = find(sid, words)
    page = page_at(sid, m.start())
    loc = ', '.join(x for x in (part, page) if x) or f'at character {m.start()} of the machine-read text'
    citation = {'id': source, 'loc': loc, 'url': url_of(sid)}
    if sid != 'shembe-hymns-literator':
        citation['line'] = line_of(sid)['local_path']
    return citation


def write_sources(rows):
    """Adds sources to schema/sources.json, in the order of their ids; one that is there already is written anew."""
    p = os.path.join(ROOT, 'schema/sources.json')
    d = json.load(open(p))
    have = {s['id']: s for s in d['sources']}
    for s in rows:
        have[s['id']] = {**have.get(s['id'], {}), **s}
    d['sources'] = list(have.values())
    with open(p, 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')


def source(sid, slug, kind, label, publisher, **more):
    d = line_of(sid)
    lic = CLASS.get(d['license_class'])
    if not lic:
        lic = more.pop('lic', None) or fail(f'{sid}: the class {d["license_class"]} needs a "lic"')
    return {'id': f'source/{slug}', 'kind': kind, 'label': label, **more, 'lic': lic, 'url': more.pop('url', None) or url_of(sid), 'publisher': publisher}


def write_list(name, about, records):
    p = os.path.join(ROOT, f'ingest/selected/{name}.json')
    d = {'v': 1, 'about': about, 'by': f'tools/ingest/{name}.py: the sentences are written in the script, the numbers and places are read in the harvest', 'model': 'claude-opus-5-6', 'records': records}
    with open(p, 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    o = os.path.join(ROOT, 'ingest/order.json')
    order = json.load(open(o))
    if not any(s['name'] == name for s in order['steps']):
        order['steps'].append({'name': name, 'run': 'selected', 'stage': order['steps'][-1]['stage'], 'list': name})
        with open(o, 'w') as f:
            json.dump(order, f, indent=1); f.write('\n')
    print(f'{name}: {len(records)} records')
