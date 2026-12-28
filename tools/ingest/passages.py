#!/usr/bin/env python3
"""R-05: cuts the passages out of the harvested editions, letter for letter.

    MUSEUM_CACHE=<folder> python3 tools/ingest/passages.py <folder for the museum's own files>

It writes one file for a passage, texts/<slug>.json, in the form of texts/samples/*.json, its line in
ingest/own-manifest.jsonl, ingest/texts.json, the records of the passages and the works, and their sources. No letter
of a passage is typed here: it is named by its file and its numbers, or by the words at its edge.

What is left out, and nothing else: marks of the file format, line breaks inside a verse, the notes of an editor and
the signs that point to them.
"""
import hashlib, html, json, os, re, sys, tarfile, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harvest as h
from sources import SOURCES

OUT = sys.argv[1]
GIT, BIBLE = os.path.join(h.RAW, 'datasets/git/'), os.path.join(h.RAW, 'datasets/ebible/usfm/')
CCBY = 'CC BY 4.0 (statement in the file)'


def tar(name, path):
    return tarfile.open(GIT + name + '.tar.gz').extractfile(path).read().decode('utf-8')


def squeeze(t):
    return re.sub(r'\s+', ' ', t).strip()


# ---- the editions of the Bible
BOOKS = {'Matthew': ('Matt', 'MAT', '100'), 'Mark': ('Mark', 'MRK', '119'), 'Luke': ('Luke', 'LUK', '120'), 'Acts': ('Acts', 'ACT', '122')}


def sblgnt(book, ch, a, b):
    short = BOOKS[book][0]
    out = []
    for l in tar('Faithlife__SBLGNT', f'data/sblgnt/text/{short}.txt').splitlines():
        m = re.match(rf'{short} {ch}:(\d+)\t(.*)$', l)
        if m and a <= int(m[1]) <= b:
            out.append([f'{ch}:{m[1]}', squeeze(re.sub('[⸀⸁⸂⸃⸄⸅]', '', m[2]))])
    return out


def peshitta(book, ch, a, b):
    t = tar('srophe__syriac-corpus', f'data/tei/{BOOKS[book][2]}.xml')
    c = t.split(f'<div type="chapter" n="{ch}"')[1].split('</div>')[0]
    return [[f'{ch}:{n}', squeeze(html.unescape(re.sub('<[^>]+>', '', v)))] for n, v in re.findall(r'<ab type="verse" n="(\d+)">(.*?)</ab>', c, re.S) if a <= int(n) <= b]


def usfm(pack):
    def cut(book, ch, a, b):
        z = zipfile.ZipFile(f'{BIBLE}{pack}_usfm.zip')
        t = z.read(next(n for n in z.namelist() if BOOKS[book][1] in n)).decode('utf-8')
        c = re.split(r'\\c (\d+)', t)
        c = c[c.index(str(ch), 1) + 1]
        c = re.sub(r'\\(f|x|fe) .*?\\\1\*', '', c, flags=re.S)
        c = re.sub(r'(?m)^\\(s\d?|r|d|mr|ms\d?|sr|sp|cl|cd|cp)\b.*$', '', c)
        c = re.sub(r'\\\+?w ([^|\\]*)(?:\|[^\\]*)?\\\+?w\*', r'\1', c)
        p = re.split(r'\\v (\d+)\s', c)
        out = []
        for n, v in zip(p[1::2], p[2::2]):
            if a <= int(n) <= b:
                w = squeeze(re.sub(r'\\\+?[a-z]+\d*\*?', ' ', v))
                if '\\' in w or '|' in w:
                    h.fail(f'{pack} {book} {ch}:{n}: a mark of the file is left in "{w}"')
                out.append([f'{ch}:{n}', re.sub(r' ([,.;:?!])', r'\1', w) if pack != 'kor' else w])
        return out
    return cut


# id: how it is cut, language, direction, edition, translator, licence, source of the museum, address, licence class
EDITIONS = {
    'greek-sbl': (sblgnt, 'grc', 'ltr', 'SBL Greek New Testament, ed. Michael W. Holmes, 2010', None, 'The SBLGNT is licensed under a Creative Commons Attribution 4.0 International License', 'source/sblgnt', 'https://github.com/Faithlife/SBLGNT', 'cc-by'),
    'latin-1598': (usfm('latVUC'), 'la', 'ltr', 'Clementine Vulgate, 1598', 'Jerome (as stated)', 'public domain (statement of eBible.org)', 'source/clementine-vulgate', 'https://ebible.org/details.php?id=latVUC', 'pd'),
    'syriac-1905': (peshitta, 'syc', 'rtl', 'Peshitta, British and Foreign Bible Society, 1905 (via Digital Syriac Corpus)', None, CCBY, 'source/peshitta-1905', 'https://github.com/srophe/syriac-corpus', 'cc-by'),
    'coptic-bohairic': (usfm('copcnt'), 'cop', 'ltr', 'The New Testament in Coptic (Bohairic letters of the edition of eBible.org)', None, 'public domain (statement of eBible.org)', 'source/coptic-new-testament', 'https://ebible.org/details.php?id=copcnt', 'pd'),
    'arabic-van-dyck': (usfm('arb-vd'), 'ar', 'rtl', 'Van Dyck translation', None, 'public domain (statement of eBible.org)', 'source/van-dyck', 'https://ebible.org/details.php?id=arb-vd', 'pd'),
    'russian-synodal': (usfm('russyn'), 'ru', 'ltr', 'Synodal Translation', None, 'public domain (statement of eBible.org)', 'source/russian-synodal-bible', 'https://ebible.org/details.php?id=russyn', 'pd'),
    'korean-1910': (usfm('kor'), 'ko', 'ltr', 'The Bible in Korean, 1910 translation', None, 'public domain (statement of eBible.org)', 'source/korean-bible-1910', 'https://ebible.org/details.php?id=kor', 'pd'),
    'hawaiian-1868': (usfm('haw1868'), 'haw', 'ltr', 'Baibala Hemolele, 1868 revision', None, 'public domain (statement of eBible.org)', 'source/hawaiian-bible-1868', 'https://ebible.org/details.php?id=haw1868', 'pd'),
    'tongan-west': (usfm('ton'), 'to', 'ltr', 'Ko e Tohi Tapu Kātoa, revised West version', None, 'public domain (statement of eBible.org)', 'source/tongan-bible', 'https://ebible.org/details.php?id=ton', 'pd'),
    'english-web': (usfm('eng-web'), 'en', 'ltr', 'World English Bible Classic', None, 'public domain (statement of eBible.org)', 'source/world-english-bible', 'https://ebible.org/details.php?id=eng-web', 'pd'),
}
BIBLE_PASSAGES = [
    ('matthew-6-9-13', 'Matthew', 6, 9, 13, 'Matthew 6:9–13, the Lord’s Prayer', 'prayer', list(EDITIONS), []),
    ('luke-2-1-14', 'Luke', 2, 1, 14, 'Luke 2:1–14', 'section', ['greek-sbl', 'latin-1598', 'syriac-1905', 'coptic-bohairic', 'english-web'], [('read_at', 'feast/christmas')]),
    ('mark-16-1-8', 'Mark', 16, 1, 8, 'Mark 16:1–8', 'section', ['greek-sbl', 'latin-1598', 'syriac-1905', 'arabic-van-dyck', 'english-web'], [('read_at', 'feast/easter')]),
    ('acts-2-1-11', 'Acts', 2, 1, 11, 'Acts 2:1–11', 'section', ['greek-sbl', 'latin-1598', 'russian-synodal', 'english-web'], [('read_at', 'feast/pentecost')]),
]


def version(id, lang, dir, edition, translator, licence, source, url, lic, lines):
    return {'id': id, 'lic': lic, 'source': source, 'v': {'lang': lang, 'dir': dir, 'edition': edition, 'translator': translator, 'licence': licence, 'source_url': url, 'lines': lines}}


# ---- the other texts
def words_of(sid, start, end):
    """The text of a book from the words `start` to the words `end`, both kept."""
    t = h.text(sid)[0]
    if t.count(start) != 1:
        h.fail(f'{sid}: "{start}" stands {t.count(start)} times')
    i = t.index(start)
    return t[i:t.index(end, i) + len(end)]


def number(parts):
    return [[str(i), p] for i, p in enumerate(parts, 1)]


def creed():
    a = words_of('selectlibraryofn14scha', 'We believe in one God, the Father Almighty, maker of heaven and earth and of all things visible and invisible. And in one Lord Jesus Christ, the only begotten Son of God, begotten of his Father before all worlds, Light of Light', 'the life of the world to come. Amen.')
    a = squeeze(re.sub(r' \([^a-z)]{1,2}\)', '', a))
    d = json.loads(tar('NonlinearFruit__Creeds.json', 'creeds/nicene_creed.json'))['Data']['Content']
    return [version('english-percival', 'en', 'ltr', 'The creed of 381, in The Seven Ecumenical Councils, ed. Henry R. Percival', 'Henry R. Percival (editor)', 'public domain (published before 1931)', 'source/seven-ecumenical-councils', h.url_of('selectlibraryofn14scha'), 'pd', number(re.split(r'(?<=[.]) (?=[A-Z])', a))),
            version('english-western', 'en', 'ltr', 'Nicene Creed, western text, in the pack Creeds.json', None, 'Public Domain (statement of the file)', 'source/creeds-json', 'https://github.com/NonlinearFruit/Creeds.json', 'pd', number(squeeze(p) for p in d.split('\n\n')))]


def didache():
    t = tar('OpenGreekAndLatin__First1KGreek', 'data/tlg1311/tlg001/tlg1311.tlg001.1st1K-grc1.xml')
    c = t.split('subtype="chapter" n="9">')[1].split('subtype="chapter" n="10">')[0]
    c = re.sub(r'<note\b.*?</note>', ' ', c, flags=re.S)
    lines = [[f'9:{n}', squeeze(html.unescape(re.sub('<[^>]+>', '', s)))] for n, s in re.findall(r'subtype="section" n="(\d+)">(.*?)</div>', c, re.S)]
    return [version('greek-lake', 'grc', 'ltr', 'Didache, ed. Kirsopp Lake, The Apostolic Fathers, 1912 (via First1KGreek)', None, 'CC BY-SA 4.0 (statement in the file)', 'source/first1kgreek-didache', 'https://github.com/OpenGreekAndLatin/First1KGreek', 'cc-by-sa', lines)]


def ephrem():
    t = tar('srophe__syriac-corpus', 'data/tei/549.xml')
    out = []
    for n, s in re.findall(r'<div xml:lang="syr" type="section" n="(\d+)">(.*?)</div>', t, re.S):
        if int(n) <= 8:
            s = re.sub(r'<head>.*?</head>', '', s, flags=re.S)
            for k, l in enumerate(x for x in re.findall(r'<l>(.*?)</l>', s, re.S) if '[' not in x):
                out.append([f'{n}{"ab"[k]}', squeeze(html.unescape(l))])
    return [version('syriac-beck', 'syc', 'rtl', 'Ephrem the Syrian, Hymns on the Nativity 1, ed. Edmund Beck (via Digital Syriac Corpus)', None, CCBY, 'source/ephrem-nativity', 'https://github.com/srophe/syriac-corpus', 'cc-by', out)]


def lenten_prayer():
    t = tar('slavonic__cu-md-sandbox', 'PostnayaTriod1915/chapters/07nedsyrn.md')
    i = t.index('~Гдⷭ҇и и҆ влⷣко живота̀')
    p = [x.strip() for x in t[i:t.index('=И҆ цѣлꙋ́емъ', i)].split('\n\n') if x.strip()]
    if len(p) != 3 or not all(x.startswith('~') for x in p):
        h.fail('the Lenten Triodion: the prayer does not stand in three parts')
    return [version('slavonic-1915', 'cu', 'ltr', 'Lenten Triodion, Synodal Press, 1915 (transcription of the Slavonic Computing Initiative)', None, 'public domain: the edition is of 1915; the pack of the transcription is under the MIT licence', 'source/lenten-triodion-1915', 'https://github.com/slavonic/cu-md-sandbox', 'pd', number(x[1:] for x in p))]


def french_confession():
    d = json.loads(tar('NonlinearFruit__Creeds.json', 'creeds/french_confession_of_faith.json'))['Data']
    return [version('english-butler', 'en', 'ltr', 'French Confession of Faith, 1559, in the pack Creeds.json', 'Emily O. Butler', 'Public Domain (statement of the file)', 'source/creeds-json', 'https://github.com/NonlinearFruit/Creeds.json', 'pd', [[a['Title'].replace('Art. ', ''), squeeze(a['Content'])] for a in d if a['Article'] in ('1', '2', '4')])]


def michael():
    ls = [squeeze(l) for l in h.raw_text('slavesongsofunit00alle').split('\n')]
    i = ls.index('I wonder where my mudder deh (there).')
    v = [l for l in ls[i:i + 60] if l][:14]                      # the book numbers these lines 3 to 16; the numbers stand apart in the file
    return [version('english-1867', 'en', 'ltr', 'Slave Songs of the United States, New York, 1867, no. 31', None, 'public domain (published before 1931)', 'source/slave-songs-1867', h.url_of('slavesongsofunit00alle'), 'pd', [[str(n), v[n - 3]] for n in range(9, 14)])]


def moravian():
    a = words_of('liturgyandhymns00unknuoft', 'I BELIEVE in the One only God', 'This I verily believe.')
    parts = re.split(r'(?<=[.;]) (?=I believe in God|Who |This I verily)', a)
    return [version('english-1908', 'en', 'ltr', 'Liturgy and Hymns of the Moravian Church, 1908, page xxxii', None, 'public domain (published before 1931)', 'source/moravian-liturgy-and-hymns', h.url_of('liturgyandhymns00unknuoft'), 'pd', number(squeeze(p) for p in parts))]


OTHERS = [
    ('nicene-creed', 'The Nicene Creed', 'section', creed, 'numbers of this museum', 'nicene-creed', [('related_to', 'place/nicaea'), ('related_to', 'place/constantinople')],
     ['The first text is the creed as the council of 381 gave it. The second is the western text: it says that the Spirit proceeds from the Father "and the Son".', 'The two texts are not matched line by line. The numbers are made by this museum.', 'The first text was read by a machine from a printed book; the signs of its notes are left out.']),
    ('didache-9', 'Didache 9, on the eucharist', 'section', didache, 'chapter and section', 'didache', [], ['The notes of the editor are left out. The file writes the raised point of Greek as a colon.', 'No translation with an open licence is on file yet.']),
    ('ephrem-nativity-1-1-8', 'Ephrem the Syrian, Hymns on the Nativity 1, stanzas 1 to 8', 'hymn', ephrem, 'stanza and line', 'hymns-on-the-nativity', [('read_at', 'feast/christmas')], ['The answer of the choir, which the edition prints in brackets after the first stanza, is left out.', 'No translation with an open licence is on file yet.']),
    ('lenten-prayer-of-ephrem', 'The Lenten prayer of Ephrem', 'prayer', lenten_prayer, 'numbers of this museum', 'lenten-triodion', [], ['The book gives the prayer the name of Ephrem the Syrian.', 'The numbers are made by this museum.']),
    ('french-confession-1-4', 'French Confession of Faith, articles 1, 2 and 4', 'section', french_confession, 'article', 'french-confession', [], ['Article 3, the list of the books of the Bible, is left out here.']),
    ('michael-row-9-13', 'Michael Row the Boat Ashore, verses 9 to 13', 'hymn', michael, 'verse', 'slave-songs-of-the-united-states', [], ['The words are written as the collectors of 1867 heard and spelled them. After each line people sang "Hallelujah".', 'The text was read by a machine and compared with the picture of page 23 by an AI model.']),
    ('moravian-easter-litany', 'Moravian litany for Easter, first part', 'prayer', moravian, 'numbers of this museum', 'moravian-liturgy', [('read_at', 'feast/easter')], ['The numbers are made by this museum.', 'The text was read by a machine and compared with the picture of page xxxii by an AI model.']),
]
# work: label, kind, source, place in the source, tie, community that keeps or made it
WORKS = {
    'gospel-of-matthew': ('The Gospel according to Matthew', 'source/world-english-bible', 'the book Matthew', 'The World English Bible prints it in the New Testament.', []),
    'gospel-of-luke': ('The Gospel according to Luke', 'source/world-english-bible', 'the book Luke', 'The World English Bible prints it in the New Testament.', []),
    'acts-of-the-apostles': ('The Acts of the Apostles', 'source/world-english-bible', 'the book Acts', 'The World English Bible prints it in the New Testament.', []),
    'nicene-creed': ('The Nicene Creed', 'source/seven-ecumenical-councils', 'p. 163', 'The council of Constantinople of 381 is named as the source of this creed.', []),
    'didache': ('Didache', 'source/first1kgreek-didache', 'title of the file', 'An early Christian book of rules on baptism, fasting and the eucharist.', []),
    'hymns-on-the-nativity': ('Hymns on the Nativity', 'source/ephrem-nativity', 'title of the file', 'Hymns of Ephrem the Syrian on the birth of Jesus.', ['tradition/syriac-orthodox-church']),
    'lenten-triodion': ('Lenten Triodion', 'source/lenten-triodion-1915', 'title of the book', 'The book of services for Lent in the Russian Orthodox Church. This edition is of 1915.', ['tradition/russian-orthodox-church']),
    'french-confession': ('French Confession of Faith', 'source/creeds-json', 'the file french_confession_of_faith.json', 'The confession of the Protestants of France of 1559.', ['tradition/huguenots']),
    'slave-songs-of-the-united-states': ('Slave Songs of the United States', 'source/slave-songs-1867', 'title of the book', 'A book of 1867 with the religious songs of Black people who had been enslaved.', []),
    'moravian-liturgy': ('Liturgy and Hymns of the Moravian Church', 'source/moravian-liturgy-and-hymns', 'title of the book', 'A book of worship of the Moravian Church, 1908.', ['tradition/moravian-church']),
}


def main():
    done = []
    for slug, book, ch, a, b, label, kind, ids, rel in BIBLE_PASSAGES:
        vs = []
        for i in ids:
            cut, *rest = EDITIONS[i]
            lines = cut(book, ch, a, b)
            if [l[0] for l in lines] != [f'{ch}:{n}' for n in range(a, b + 1)] or not all(l[1] for l in lines):
                h.fail(f'{slug}, {i}: the verses are {[l[0] for l in lines]}')
            vs.append(version(i, *rest, lines))
        why = f'Each of the {len(ids)} editions prints the numbers {a} to {b} of chapter {ch} beside these words. They are matched by verse, never word by word.'
        work = 'work/' + ('acts-of-the-apostles' if book == 'Acts' else 'gospel-of-' + book.lower())
        done.append((slug, label, kind, 'chapter and verse', vs, work, rel, [{'versions': ids, 'why': why, 'source': 'source/world-english-bible'}], ['Copied by a program. No reader of these languages has checked a text.', 'The Greek is shown without the signs that point to the notes of its edition.']))
    for slug, label, kind, cut, system, work, rel, notes in OTHERS:
        done.append((slug, label, kind, system, cut(), 'work/' + work, rel, [], ['Copied by a program.'] + notes))

    os.makedirs(os.path.join(OUT, 'texts'), exist_ok=True)
    manifest = os.path.join(h.ROOT, 'ingest/own-manifest.jsonl')
    rows = {json.loads(l)['source_id']: l.strip() for l in open(manifest) if l.strip()}
    config = os.path.join(h.ROOT, 'ingest/texts.json')
    texts = json.load(open(config))
    passages = {p['passage']: p for p in texts['passages']}
    known = {r['id'] for f in os.listdir(os.path.join(h.ROOT, 'ingest/selected')) if f.endswith('.json') for r in json.load(open(os.path.join(h.ROOT, 'ingest/selected', f)))['records']}
    records = []
    for slug, label, kind, system, vs, work, rel, aligned, notes in done:
        rel = [x for x in rel if x[1] in known]          # a feast that has no record yet is named when it has one
        path = f'texts/{slug}.json'
        data = json.dumps({'title': label, 'reference_system': system, 'versions': [x['v'] for x in vs]}, ensure_ascii=False, indent=1) + '\n'
        with open(os.path.join(OUT, path), 'w') as f:
            f.write(data)
        raw = data.encode()
        one = {x['lic'] for x in vs}
        rows[slug] = json.dumps({'source': 'museum-passages', 'source_id': slug, 'local_path': path, 'source_url': vs[0]['v']['source_url'], 'license': vs[0]['v']['licence'] if len(one) == 1 else 'More than one licence: see the note', 'license_class': one.pop() if len(one) == 1 else 'mixed',
                                 'license_note': '; '.join(f'{x["id"]}: {x["v"]["licence"]}' for x in vs), 'sha256': hashlib.sha256(raw).hexdigest(), 'file_size_bytes': len(raw), 'timestamp_utc': '2026-12-27T15:00:00Z', 'kind': 'text'}, ensure_ascii=False)
        passages['passage/' + slug] = {'passage': 'passage/' + slug, 'file': path, 'versions': [{'id': x['id'], 'version': i, 'lic': x['lic'], 'source': x['source'], **({'note': x['v']['licence']} if len({v['lic'] for v in vs}) > 1 else {})} for i, x in enumerate(vs)], 'aligned': aligned, 'notes': notes}
        src = list(dict.fromkeys(x['source'] for x in vs))
        many = len(src) > 1
        mixed = json.loads(rows[slug])['license_class'] == 'mixed'
        r = {'id': 'passage/' + slug, 'file': path, **({'lic': vs[-1]['lic'], 'note': f'{vs[-1]["id"]}: {vs[-1]["v"]["licence"]}'} if mixed else {}), 'kind': kind, 'label': label,
             'rel': [[p, t, {'s': 0}] if many else [p, t] for p, t in [('passage_of', work)] + rel], 'src': [{'id': s, 'loc': label.split(',')[0] if aligned else next(x['v']['edition'] for x in vs if x['source'] == s)} for s in src]}
        records.append(r)
    where = {}
    for slug, *_x, vs, work, rel, aligned, notes in done:
        where.setdefault(work, slug)
    for w, (label, source, loc, tie, keepers) in WORKS.items():
        slug = where['work/' + w]
        p = passages['passage/' + slug]
        mixed = json.loads(rows[slug])['license_class'] == 'mixed'
        records.append({'id': 'work/' + w, 'file': f'texts/{slug}.json', **({'lic': p['versions'][-1]['lic'], 'note': f'{p["versions"][-1]["id"]}: {p["versions"][-1]["note"]}'} if mixed else {}), 'kind': 'text', 'label': label, 'tie': tie, 'src': [{'id': source, 'loc': loc}],
                        **({'rel': [['related_to', k] for k in keepers]} if keepers else {})})
    with open(manifest, 'w') as f:
        f.write('\n'.join(rows.values()) + '\n')
    texts['passages'] = list(passages.values())
    with open(config, 'w') as f:
        json.dump(texts, f, ensure_ascii=False, indent=1); f.write('\n')
    h.write_sources([s for s in SOURCES(sorted({v['source'][7:] for p in passages.values() for v in p['versions']} - {'sblgnt', 'clementine-vulgate', 'peshitta-1905', 'van-dyck', 'world-english-bible'}))])
    h.write_list('passages', 'Passages of the sacred texts, creeds, prayers and hymns of several communities, and the works they stand in.', records)
    print(len(done), 'passages,', sum(len(x[4]) for x in done), 'versions')


if __name__ == '__main__':
    main()
