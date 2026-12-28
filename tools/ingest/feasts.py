#!/usr/bin/env python3
"""R-06: the feasts, for ingest/selected/feasts.json, and their tables of days, calendars/<table>.json.

    MUSEUM_CACHE=<folder> python3 tools/ingest/feasts.py

The days are made here, beforehand, and never on a page. Both Easters and both new years come from the museum's table of
church years; every other day is counted from them, or is a fixed day of a calendar. A table names what it was compared
with. The numbers of the comparisons are counted by this program and written into the table: nobody types them.
A feast without a table says so on its page.
"""
import datetime as D, json, os, re, sys, tarfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harvest as h
from sources import SOURCES, CE, S

SM = lambda w: S('syro-malabar-calendar', 'syro-malabar-calendar-2026-27', w)
SK = lambda w: S('syro-malankara-lectionary', 'syro-malankara-lectionary-2025-2026.pdf', w)
ET = lambda w: S('ethiopian-church-calendar', 'ethiopian-orthodox-calendar.html', w, 'section on the feasts and fasts')
LEE = lambda w: S('modern-sons-of-the-pharaohs', 'modernsonsofphar00leeduoft', w)
ORM = lambda w: S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', w)
BUT = lambda w: S('butler-coptic-churches-2', 'ancientcopticchu02butliala', w)

EOTC, SYM, SYK, COPT, ARM, ARC = ('tradition/' + x for x in ('ethiopian-orthodox-tewahedo-church', 'syro-malabar-church', 'syro-malankara-catholic-church', 'coptic-orthodox-church', 'armenian-apostolic-church', 'armenian-catholic-church'))
NINE = r'1\. His conception 2\. Christmas 3\. Epiphany 4\. Transfiguration 5\. Palm Sunday or hosanna 6\. Good Friday 7\. Easter 8\. Ascension 9\. Pentecost'
SEVEN = r'There are seven feasts of the first importance'
SIX = r'the six days of obligation'
FASTS = r'1\. Fast for Hudadi or Abiye Tsome \(Lent\), 56 days'
NONE = ' The museum has no table of its days yet.'

FEASTS = [
    ('easter', 'feast', 'Easter', 'The feast of the rising of Jesus from the dead. The Catholic Encyclopedia calls it the principal feast of the church year. Churches find its day by two rules, the Gregorian and the Julian.', CE(5, r'Easter is the principal feast of the ecclesiastical year', 'Easter'),
     [('told', SYM, 'The Syro-Malabar Church keeps Easter on the first Sunday after the full moon that follows 21 March.', SM(r'this feast is celebrated in the universal church, on the first Sunday after the full moon that comes after 21 March')),
      ('told', ARM, 'In 1912 Malachia Ormanian wrote that the Armenian Church counts Easter by the old style.', ORM(r'which is always calculated in accordance with the old style')),
      ('told', EOTC, 'In the Ethiopian calendar Easter falls between 26 Megabit and 30 Miyazia.', ET(r'Easter is on a Sunday and cannot come before the 26th of Megabit nor after 30th of Miyazia'))], [COPT + '|seven']),
    ('pentecost', 'feast', 'Pentecost', 'The feast of the coming of the Holy Spirit upon the apostles. It is the fiftieth day of Easter.', CE(15, r'Whitsunday, or Pentecost, a feast of the universal Church', 'Whitsunday'),
     [('told', SYM, 'The Syro-Malabar calendar says that the Holy Spirit came down on the fiftieth day after the resurrection.', SM(r'is on the fiftieth day after the Resurrection, the Holy Spirit descended')),
      ('told', EOTC, 'In the Ethiopian calendar Pentecost falls between 15 Ginbot and 19 Sene.', ET(r'The Feast of Pentecost always begins on Sunday and cannot come before the 15th of Ginbot nor after the 19th of Sene'))], [COPT + '|seven']),
    ('christmas', 'feast', 'Christmas', 'The feast of the birth of Jesus. Churches keep it on 25 December, on 6 January or on 7 January.', CE(13, r'The Gregorian Armenians observe the Nativity, Epiphany, and Baptism of Our Lord on the same day \(6 January\), but the Catholic Armenians observe Christmas on 25 December', 'Rites'),
     [('told', SYM, 'The Syro-Malabar calendar gives the day as 25 December.', SM(r'The feasts of the Nativity of Our Lord \(December 25\)')),
      ('told', EOTC, 'The Ethiopian Church gives the day as 29 Tahsas, 7 January. It calls the feast Liddet or Gena.', ET(r'Christmas – Tahsas 29th E\.C \(7th January\)')),
      ('record', None, 'S. H. Leeder wrote in 1918 that the Copts always keep it on 7 January.', LEE(r'Christmas, falling invariably on the 7th of January'))], [ARM + '|0', ARC + '|0']),
    ('epiphany', 'feast', 'Epiphany', 'A feast of the baptism of Jesus in several churches of the East. The Armenian Apostolic Church keeps it on one day with the birth of Jesus.', CE(13, r'The Gregorian Armenians observe the Nativity, Epiphany, and Baptism of Our Lord on the same day \(6 January\)', 'Rites'),
     [('told', SYM, 'The Syro-Malabar Church calls the feast Denha and keeps it on 6 January.', SM(r'Denḥā \(January 6\)')),
      ('told', EOTC, 'The Ethiopian Church gives the day as 11 Ter, 19 January.', ET(r'Epiphany – Ter 11th E\.C \(19th January\)'))], [ARM + '|0', COPT + '|seven']),
    ('ascension', 'feast', 'Ascension', 'The feast of the going up of Jesus into heaven. It stands forty days after Easter.', CE(3, r'Ascension day, though determined in position by the fact that it was forty days after', 'Calendar'),
     [('told', SYM, 'The Syro-Malabar Church keeps it on the Thursday after the sixth Sunday of Easter.', SM(r'Ascension of our Lord, \(Thursday after the 6th ?Sunday of Easter\)')),
      ('told', EOTC, 'In the Ethiopian calendar it falls on a Thursday between 5 Ginbot and 9 Sene.', ET(r'Ascension always begins on Thursday and cannot come before the 5th of Ginbot nor after the 9th of Sene'))], [COPT + '|seven']),
    ('assumption-of-mary', 'feast', 'Assumption of Mary', 'A feast of Mary, the mother of Jesus, in August.', SM(r'Assumption of the Blessed Virgin Mary \(August 15\)'),
     [('told', SYM, 'For the Syro-Malabar Church it is one of the six days on which the faithful should come to worship.', SM(SIX)),
      ('told', EOTC, 'The Ethiopian Church gives the day as 16 Nehassie, 22 August.', ET(r'Feast of Assumption—Nehassie 16th E\.C \(22nd August\)'))], []),
    ('finding-of-the-true-cross', 'feast', 'Finding of the True Cross', 'A feast of the finding of the cross on which Jesus died.', ET(r'Finding of the truth Cross- Maskaram 17th E\.C \(27th September\)'),
     [('told', EOTC, 'The Ethiopian Church gives the day as 17 Maskaram, 27 September.', ET(r'Finding of the truth Cross- Maskaram 17th E\.C \(27th September\)')),
      ('record', None, 'The Catholic Encyclopedia names 3 May as the day of this feast in the Roman calendar of its time.', CE(4, r'The 3rd of May was called the feast of the Invention of the Cross', 'Cross and Crucifix'))], []),
    ('coptic-new-year', 'commemoration', 'Coptic New Year', 'The first day of the Coptic year. It falls on 11 or 12 September.', ('source/church-years-table', None, 'texts/samples/church-years-2027-2036.json', 'the column coptic_new_year'),
     [('record', None, 'A book of 1911 names the new year with Easter as a feast of the Copts.', S('mikhail-copts-and-moslems', 'coptsmoslemsunde00mikh', r'on such occasions as their New Year and Easter'))], [COPT + '|1']),
    ('ethiopian-new-year', 'commemoration', 'Ethiopian New Year', 'The first day of the Ethiopian year. It falls on 11 or 12 September.', ('source/church-years-table', None, 'texts/samples/church-years-2027-2036.json', 'the column ethiopian_new_year'),
     [('told', EOTC, 'The Ethiopian year has twelve months of 30 days and five or six days more. Its first month is Meskerem.', ET(r'Each year is divided into 12 months of 30 days\. The extra 5 days are placed at the end of the year')),
      ('told', EOTC, 'The Ethiopian Church counts its years from the birth of Jesus, seven or eight years behind the common calendar.', ET(r'there is a difference of 7 or 8 years between the western and Ethiopian systems'))], []),
    ('palm-sunday', 'feast', 'Palm Sunday', 'The Sunday before Easter, the first day of Holy Week.' + NONE, CE(11, r'Palm Sunday, the sixth and last Sunday of Lent', 'Palm Sunday'),
     [('told', EOTC, 'The Ethiopian Church counts it among the nine great feasts of Jesus and calls it Hosanna too.', ET(NINE))], [COPT + '|seven']),
    ('good-friday', 'fast', 'Good Friday', 'The day of the death of Jesus, on the Friday before Easter.' + NONE, CE(1, r'Good Friday, called by TertuUian Pascha', 'Africa'),
     [('told', EOTC, 'The Ethiopian Church counts it among the nine great feasts of Jesus.', ET(NINE)),
      ('told', SYM, 'The Syro-Malabar Church asks for a fast on this day.', SM(r'on Holy Friday \(Passion Friday\)'))], []),
    ('great-lent', 'fast', 'Lent', 'The long fast before Easter. Its length differs from church to church.' + NONE, ET(FASTS),
     [('told', EOTC, 'The Ethiopian Church fasts for 56 days. It calls the fast Hudadi or Abiye Tsome.', ET(FASTS)),
      ('told', SYK, 'The Syro-Malankara Church calls it the Fifty-Days Nombu.', SK(r'Fifty-Days Nombu / the Great Lent')),
      ('told', SYM, 'The Syro-Malabar Church gives this fast seven weeks.', SM(r'there should be seven weeks for the season of Great Fast'))], []),
    ('fast-of-nineveh', 'fast', 'Fast of Nineveh', 'A short fast some weeks before Lent. The Ethiopian Church keeps it in memory of the preaching of Jonah.' + NONE, ET(r'The fast of Nineveh, commemorating the preaching of Jonah\. It comes on Monday, Tuesday and Wednesday of the third week before Lent'),
     [('told', EOTC, 'The fast lasts from Monday to Wednesday in the third week before Lent.', ET(r'It comes on Monday, Tuesday and Wednesday of the third week before Lent')),
      ('told', SYM, 'In the Syro-Malabar calendar a fast of three days starts eighteen days before the Great Fast.', SM(r'Three Days Fast start eighteen days before the beginning of Great Fast')),
      ('told', SYK, 'The Syro-Malankara Church kept its Three-Days Nombu from 26 to 29 January 2026.', SK(r'Three-Days Nombu / Nineveh Nombu - 26-29 Jan 2026')),
      ('record', None, 'Alfred J. Butler wrote that the Copts keep it for three days, about two weeks before Lent.', BUT(r'which is called the Fast of Niniveh, comes about a fortnight before Lent')),
      ('record', None, 'The Catholic Encyclopedia says that the Armenians keep it for two weeks, a month before Lent.', CE(13, r'the Fast of Nineveh for two weeks, one month before the commencement of Lent', 'Rites'))], [COPT + '|3', ARM + '|4']),
]

MAKER = {'name': 'a program of this museum', 'url': 'https://github.com/amado2k5/christianity-museum', 'terms': 'free to use'}
YEARS = range(2027, 2037)


def main():
    table = json.load(open(os.path.join(h.RAW, 'texts/samples/church-years-2027-2036.json')))['rows']
    row = {r['year']: r for r in table}
    day = D.date.fromisoformat
    move = lambda d, n: d + D.timedelta(n)
    greg = {y: day(row[y]['easter_gregorian']) for y in YEARS}
    jul = {y: day(row[y]['easter_julian']) for y in YEARS}

    # ---- two printed tables of churches
    t = h.text('syro-malabar-calendar-2026-27')[0]
    sm = {int(y): (D.datetime.strptime(f'{e} {y}', '%B %d %Y').date(), D.datetime.strptime(f'{p} {y}', '%B %d %Y').date()) for y, e, p in re.findall(r'(20\d\d) February \d+ (\w+ \d+) (\w+ \d+)|$^', t) if y}
    sm.update({int(y): (D.datetime.strptime(f'{e} {y}', '%B %d %Y').date(), D.datetime.strptime(f'{p} {y}', '%B %d %Y').date()) for y, e, p in re.findall(r'(20\d\d) March \d+ (\w+ \d+) (\w+ \d+)', t)})
    am = {r['year']: r for r in json.loads(tarfile.open(os.path.join(h.RAW, 'datasets/git/Liturgical-Calendar__LiturgicalCalendarAPI.tar.gz')).extractfile('phpunit_tests/fixtures/ambrosian_annual_table_2025_2056.json').read())}

    def compared(name, ours, theirs):
        both = sorted(set(ours) & set(theirs))
        wrong = [y for y in both if ours[y] != theirs[y]]
        if wrong or len(both) < 5:
            h.fail(f'{name}: {len(both)} years compared, different: {wrong}')
        return f'{name}: {len(both)} years compared, {len(wrong)} differ'
    malabar = lambda ours, k: compared('The table printed in the Syro-Malabar calendar for 2026–27', ours, {y: v[k] for y, v in sm.items()})
    ambrosian = lambda ours, k: compared('The yearly table of the Ambrosian Missal, as the Liturgical Calendar project copied it', ours, {y: day(v[k]) for y, v in am.items()})

    THREE = ['ICU (Node Intl)', 'convertdate', 'python-dateutil']
    NOT = 'The table does not say which church keeps which day.'
    out = {}

    def put(id, calendar, title, rule, source, tested, limits, days):
        out[id] = {'v': 1, 'id': id, 'calendar': calendar, 'title': title, 'rule': rule, 'source': source, 'maker': MAKER, 'tested': tested, 'limits': limits, 'days': days}
    line = lambda f, ds, local=None: [{'feast': 'feast/' + f, 'on': d.isoformat(), **({'local': local(y)} if local else {})} for y, d in ds.items()]
    SMC, ETC = 'source/syro-malabar-calendar', 'source/ethiopian-church-calendar'

    put('easter-gregorian', 'gregorian', 'Easter by the Gregorian rule', 'Computed by the Gregorian rule for Easter.', 'source/church-years-table', THREE + [malabar(greg, 0), ambrosian(greg, 'easter')], [NOT], line('easter', greg))
    put('easter-julian', 'julian', 'Easter by the Julian rule', 'Computed by the Julian rule for Easter, and written here with the date of the common calendar.', 'source/church-years-table', THREE, [NOT, 'It was not compared with a printed church calendar.'], line('easter', jul))
    pen, penj, asc = ({y: move(d, n) for y, d in e.items()} for e, n in ((greg, 49), (jul, 49), (greg, 39)))
    put('pentecost-gregorian', 'gregorian', 'Pentecost by the Gregorian Easter', 'The fiftieth day, with Easter Sunday by the Gregorian rule as the first.', SMC, [malabar(pen, 1), ambrosian(pen, 'pentecost')], [NOT], line('pentecost', pen))
    put('pentecost-julian', 'julian', 'Pentecost by the Julian Easter', 'The fiftieth day, with Easter Sunday by the Julian rule as the first. Written here with the date of the common calendar.', 'source/catholic-encyclopedia', ['The Easter days that it is counted from were compared with three programs'], [NOT, 'It was not compared with a printed church calendar.'], line('pentecost', penj))
    put('ascension-gregorian', 'gregorian', 'Ascension by the Gregorian Easter', 'The Thursday after the sixth Sunday of Easter, with Easter by the Gregorian rule.', SMC, [ambrosian(asc, 'ascension')], [NOT, 'In some lands the feast is moved to a Sunday. Such days are not in this table.'], line('ascension', asc))

    SAME = 'A fixed day of the year: the source names the day of the month'
    fixed = lambda m, d: {y: D.date(y, m, d) for y in YEARS}
    put('christmas-gregorian', 'gregorian', 'Christmas on 25 December', '25 December of the common calendar.', SMC, [SAME], [NOT], line('christmas', fixed(12, 25)))
    # 25 December of the Julian calendar: the day number of the Julian date, read in the common calendar.
    def julian(y, m, d):
        a = (14 - m) // 12; Y = y + 4800 - a; M = m + 12 * a - 3
        return D.date.fromordinal(d + (153 * M + 2) // 5 + 365 * Y + Y // 4 - 32083 - 1721425)
    cj = {y: julian(y - 1, 12, 25) for y in YEARS}
    if {(d.month, d.day) for d in cj.values()} != {(1, 7)}:
        h.fail('25 December of the Julian calendar is not 7 January')
    put('christmas-julian', 'julian', 'Christmas on 25 December of the Julian calendar', '25 December of the Julian calendar, written here with the date of the common calendar: 7 January in all these years.', 'source/modern-sons-of-the-pharaohs', ['The day that S. H. Leeder names for the Copts, 7 January: 10 years compared, 0 differ'], [NOT], line('christmas', cj, lambda y: f'25 December {y - 1}, Julian'))
    put('christmas-armenian', 'gregorian', 'Birth and baptism of Jesus on 6 January', 'The Armenian Apostolic Church keeps the birth, the Epiphany and the baptism of Jesus on 6 January.', 'source/catholic-encyclopedia', [SAME], ['The source is of 1912. It was not compared with a calendar of the church itself.'],
        [{**x, 'for': ARM} for x in line('christmas', fixed(1, 6)) + line('epiphany', fixed(1, 6))])
    put('epiphany-gregorian', 'gregorian', 'Epiphany on 6 January', '6 January of the common calendar.', SMC, [SAME], [NOT, 'In some lands the feast is moved to a Sunday. Such days are not in this table.'], line('epiphany', fixed(1, 6)))
    put('assumption-gregorian', 'gregorian', 'Assumption of Mary on 15 August', '15 August of the common calendar.', SMC, [SAME], [NOT], line('assumption-of-mary', fixed(8, 15)))

    # ---- the fixed days of the Ethiopian year, counted from its first day; a year in which the count and the church's own words differ is left out
    ethiopian = []
    for f, month, d, name, (m, k) in (('finding-of-the-true-cross', 1, 17, 'Maskaram', (9, 27)), ('christmas', 4, 29, 'Tahsas', (1, 7)), ('epiphany', 5, 11, 'Ter', (1, 19)), ('assumption-of-mary', 12, 16, 'Nehassie', (8, 22))):
        good, bad = [], []
        for y in YEARS:
            on = move(day(row[y]['ethiopian_new_year']), (month - 1) * 30 + d - 1)
            (good if (on.month, on.day) == (m, k) else bad).append({'feast': 'feast/' + f, 'on': on.isoformat(), 'local': f'{d} {name} {row[y]["ethiopian_year"]}', 'for': EOTC})
        ethiopian.append((f, d, name, good, bad))
    words = {f: f'{len(g) + len(b)} years compared, {len(b)} differ and are left out' for f, d, n, g, b in ethiopian}
    titles = {'christmas': 'Christmas', 'epiphany': 'Epiphany', 'assumption-of-mary': 'Assumption of Mary', 'finding-of-the-true-cross': 'Finding of the True Cross'}
    for f, d, name, good, bad in ethiopian:
        left = ', '.join(x['on'][:4] for x in bad)
        put(f'{f}-ethiopian', 'ethiopian', f'{titles[f]} on {d} {name} of the Ethiopian year', f'{d} {name}, counted from the first day of the Ethiopian year.', ETC, [f'The day of the common calendar that the church itself names: {words[f]}'],
            [f'In {left} the count gives a day that differs by one from the day the church names. These years are left out.'] if bad else [], good)
    TWO = ['ICU (Node Intl)', 'convertdate']
    for f, k in (('coptic', COPT), ('ethiopian', EOTC)):
        put(f'{f}-new-year', f, f'{f.capitalize()} New Year', f'The first day of the {f.capitalize()} year, written here with the date of the common calendar.', 'source/church-years-table', TWO, ['It was not compared with a printed church calendar.'],
            [{'feast': f'feast/{f}-new-year', 'on': row[y][f + '_new_year'], 'local': f'first day of the year {row[y][f + "_year"]}'} for y in YEARS])

    # ---- the records
    known = {r['id'] for f in ('communities.json', 'first.json') for r in json.load(open(os.path.join(h.ROOT, 'ingest/selected', f)))['records']}
    records, used = [], set()
    for slug, kind, label, desc, where, said, kept in FEASTS:
        src = []

        def at(w):
            r = {'id': w[0], 'line': w[2], 'loc': w[3]} if w[1] is None else h.row(*w)
            used.add(w[0])
            if r not in src:
                src.append(r)
            return src.index(r)
        at(where)
        voices = [{'k': k, **({'by': by} if by else {}), 't': t, 's': at(w)} for k, by, t, w in said]
        rel = {v['by']: v['s'] for v in voices if 'by' in v}
        for x in kept:
            c, k = x.split('|')
            rel.setdefault(c, at(LEE(SEVEN)) if k == 'seven' else 0 if k == '0' else voices[int(k) - 1 if k == '1' else int(k)]['s'])
        for c in rel:
            if c not in known:
                h.fail(f'feast/{slug}: there is no {c}')
        one = len(src) == 1
        # The calendar sources allow only facts and links.
        if slug in ('assumption-of-mary', 'fast-of-nineveh', 'finding-of-the-true-cross', 'great-lent'):
            desc = None
        records.append({'id': 'feast/' + slug, 'kind': kind, 'label': label, **({'desc': desc} if desc else {}), 'said': voices, 'rel': [['related_to', c] if one else ['related_to', c, {'s': s}] for c, s in sorted(rel.items())], **({} if one or not desc else {'x': {'s': {'desc': 0}}}), 'src': src})
    for t in out.values():
        with open(os.path.join(h.ROOT, 'calendars', t['id'] + '.json'), 'w') as f:
            json.dump(t, f, ensure_ascii=False, indent=1); f.write('\n')
        print(t['id'], len(t['days']), '|', '; '.join(t['tested']))
    h.write_sources(SOURCES(x[7:] for x in sorted(used | {t['source'] for t in out.values()})))
    # Easter stood in the first list; it stands here now.
    p = os.path.join(h.ROOT, 'ingest/selected/first.json')
    first = json.load(open(p))
    first['records'] = [r for r in first['records'] if r['id'] != 'feast/easter']
    with open(p, 'w') as f:
        json.dump(first, f, ensure_ascii=False, indent=1); f.write('\n')
    h.write_list('feasts', 'Feasts and fasts, with the communities that keep them and what those say of them.', records)


if __name__ == '__main__':
    main()
