#!/usr/bin/env python3
"""Order R-07: the chosen objects of the museum.

The choice stands in the table below: the number of the holder, the kind, one sentence that says why the object is here,
and what it is tied to. The sentence says no more than the record of the holder. Number, date, maker, material, size,
origin and the way into the collection are read from the holder's own data. A question mark of the holder stays.
Names of dealers and private owners in the history of an object are left out.

    python3 tools/ingest/objects.py          reads the harvest; OBJECTS_COPY=<file.json> names a copy of the same rows
"""
import csv, io, json, os, re, tarfile

from harvest import ROOT, SHARED, write_list, write_sources

T, P, F = 'tradition/', 'place/', 'feast/'
C = ('related_to', T + 'christianity')
CATH = ('related_to', T + 'catholic-church')

# number: kind, short name for the address, sentence, relations
MET = {
 475416: ('vessel', 'flask-of-saint-menas', 'A clay flask with Saint Menas, made in Egypt.', [C]),
 474958: ('document', 'letter-to-bishop-pesenthius', 'A letter on papyrus to a bishop in Egypt, in the seventh century.', [C]),
 474850: ('document', 'letter-from-ananias-to-priests', 'A letter to priests, written in ink on a piece of a broken pot.', [C]),
 479631: ('manuscript', 'leaf-of-john-from-egypt', 'A leaf with a part of the Gospel of John, dated by the holder to the fourth century.', [C]),
 468972: ('vessel', 'coptic-chalice', 'A bronze chalice. The holder gives its culture as Coptic.', [C]),
 831188: ('icon', 'icon-virgin-and-child-hodegetria', 'An icon of Mary with the child. The holder says Byzantine or Crusader, and names Egypt.', [C]),
 466129: ('vessel', 'attarouthi-chalice', 'A silver chalice, one piece of the Attarouthi Treasure. The holder names Syria.', [C]),
 468346: ('vessel', 'antioch-chalice', 'A silver cup that is called the Antioch Chalice. The holder puts the word chalice in quotation marks.', [('related_to', P + 'antioch')]),
 463984: ('relief', 'ivory-plaque', 'A piece of a plaque of ivory with Mary and the child.', [C]),
 466251: ('ritual-object', 'byzantine-processional-cross', 'A silver cross for processions.', [C]),
 463392: ('jewellery', 'gold-clasp-virgin-and-child', 'A gold clasp with Mary and the child, a piece of jewellery with a Christian picture.', [C]),
 478665: ('manuscript', 'four-gospels-in-armenian', 'The four Gospels in Armenian, written on paper.', [C]),
 468539: ('manuscript', 'gospel-leaf-lake-van', 'A leaf of a Gospel book from the region of Lake Van, with the four evangelists.', [C]),
 751462: ('manuscript', 'gospel-miniatures-of-1311', 'Four leaves of an Armenian Gospel book. The holder names the painter: T\'oros the Deacon.', [C]),
 219968: ('textile', 'georgian-chalice-cover', 'An embroidered cover for a chalice. The holder gives its culture as Georgian, Abkhasia.', [C]),
 317618: ('manuscript', 'ethiopian-book-of-the-gospels', 'A book of the Gospels from Ethiopia.', [C]),
 309529: ('icon', 'pendant-icon-saint-george', 'A small icon from Ethiopia, made as a pendant.', [C]),
 317829: ('icon', 'double-diptych-pendant', 'An icon from Ethiopia that opens and closes, made as a pendant.', [C]),
 844779: ('painting', 'virgin-and-child-with-donors', 'A wall painting from Ethiopia with Mary, the child and the people who gave the painting.', [C]),
 477148: ('manuscript', 'ethiopian-gospel-leaf', 'A leaf of a Gospel book from Ethiopia, painted on both sides.', [C]),
 318331: ('ritual-object', 'triple-crucifix-kongo', 'A crucifix of a Kongo artist. The holder dates its figures to different centuries.', [C]),
 318325: ('jewellery', 'pendant-of-the-virgin-kongo', 'A brass pendant of Mary by a Kongo artist.', [C]),
 318319: ('figurine', 'christ-figure-kongo', 'A brass figure of Christ by a Kongo artist.', [C]),
 319769: ('figurine', 'christ-figure-tanzania', 'A part of a wooden figure of Christ. The holder names Tanzania.', [C]),
 923382: ('statue', 'virgin-and-child-goa', 'A silver figure of Mary and the child from Goa in India.', [('related_to', P + 'goa')]),
 193238: ('statue', 'saint-francis-goa', 'An ivory figure of Francis of Assisi. The holder says that it is probably from Goa.', [('related_to', P + 'goa'), ('related_to', T + 'franciscans')]),
 229490: ('clothing', 'chasuble-coromandel', 'A chasuble, a garment of a priest, of cotton painted on the Coromandel Coast of India for Europe.', [C]),
 680974: ('ceramic', 'jar-of-the-augustinians', 'A jar from China with the emblem of the Order of Saint Augustine.', [C]),
 228864: ('clothing', 'chasuble-china', 'A chasuble, a garment of a priest, made in China for Europe.', [C]),
 196761: ('statue', 'madonna-hispano-philippine', 'An ivory figure of Mary and the child. The holder gives its culture as Hispano-Philippine.', [C]),
 40552: ('ritual-object', 'rosary-philippines', 'A rosary from the Philippines, a string of beads for prayer.', [C]),
 319: ('ceramic', 'baptismal-basin-mexico', 'A basin for baptism from Mexico.', [C]),
 209279: ('ritual-object', 'feather-altar-card', 'A card for an altar, made in Mexico of feathers and paper. It shows the Last Supper.', [C]),
 204267: ('figurine', 'mary-from-a-nativity', 'A figure of Mary from a nativity scene. The holder gives its culture as Guatemalan.', [('related_to', F + 'christmas')]),
 635401: ('painting', 'virgin-of-guadalupe', 'A painting of the Virgin of Guadalupe by a painter in Mexico.', [('related_to', P + 'guadalupe-tepeyac')]),
 814668: ('statue', 'calvary-guatemala', 'A group of carved figures from Guatemala that shows the crucifixion.', [C]),
 197090: ('ritual-object', 'monstrance-peru', 'A monstrance, a stand that shows the consecrated bread. The holder says: probably from Lima.', [C]),
 204325: ('statue', 'virgin-of-quito', 'A carved figure that is called the Virgin of Quito, from Ecuador.', [C]),
 204305: ('figurine', 'christ-child-from-a-nativity', 'A figure of the Christ child from a nativity scene. The holder names Caspicara (Manuel Chil) as its maker.', [('related_to', F + 'christmas')]),
 764092: ('painting', 'our-lady-of-mercy-cuzco', 'A painting from Cuzco in Peru. Its title names Mary "The Pilgrim of Quito".', [C]),
 769318: ('bookbinding', 'cover-of-a-roman-missal', 'The silver cover of a Roman Missal, the book for the Mass. The holder gives conflicting place information.', [CATH]),
 323: ('document', 'baptismal-certificate', 'A certificate of a baptism in the United States in 1807.', [C]),
 539: ('document', 'birth-baptism-and-marriage-certificate', 'One sheet for a birth, a baptism and a marriage, made in the United States in 1819.', [C]),
 1923: ('vessel', 'pewter-chalice', 'A chalice of pewter, made in the United States.', [C]),
 319019: ('artefact', 'bible-marker-maliseet', 'A marker for a Bible. The holder gives its culture as Maliseet, a people of Canada.', [C]),
 910054: ('box', 'bible-box', 'A box for a Bible, made in the form of a book.', [C]),
 10439: ('painting', 'baptism-in-a-river', 'An American painter showed a baptism in a river.', [C]),
 211510: ('textile', 'epitaphios-moscow', 'An embroidered cloth with the dead Christ, from Moscow or near it.', [('related_to', P + 'moscow')]),
 158393: ('textile', 'russian-chalice-veil', 'A cloth that covers a chalice, from Russia.', [C]),
 231813: ('icon', 'ukrainian-diptych', 'A pair of pictures in a silver frame, from Ukraine.', [C]),
 464571: ('jewellery', 'temple-pendant-rus', 'A gold pendant from Kyivan Rus\' with pictures of saints.', [('made_in', P + 'kyiv')]),
 460589: ('clothing', 'madonna-dress', 'A dress. The holder calls it a Madonna dress and gives its culture as Russian.', [C]),
 466583: ('relief', 'sarcophagus-lid', 'The lid of a Roman stone coffin with the Last Judgement as sheep and goats.', [C]),
 463547: ('glass', 'gold-glass-peter-and-paul', 'The base of a glass bowl with Peter and Paul in gold leaf.', [C]),
 192135: ('vessel', 'communion-cup-london', 'A cup for communion with a cover for the bread, made in London in 1591 or 1592.', [C]),
 228992: ('bookbinding', 'embroidered-bible-cover', 'The embroidered cover of a Bible with the Book of Common Prayer.', [C]),
 460296: ('clothing', 'christ-child-dress', 'A dress. The holder calls it the dress of the Christ child and gives its culture as Italian.', [C]),
 470520: ('medal', 'pilgrims-badge-saint-cornelius', 'A badge of a pilgrim with Saint Cornelius.', [C]),
 464440: ('ritual-object', 'half-of-a-prayer-bead', 'One half of a prayer bead of boxwood, with a prayer of the rosary.', [C]),
 464587: ('statue', 'enthroned-virgin-sweden', 'A wooden statue of Mary on a throne. The holder names Sweden.', [C]),
 464348: ('vessel', 'hungarian-chalice', 'A chalice of enamel and gilded silver from Hungary.', [C]),
 479584: ('ornament', 'amber-medallion', 'A medallion of amber with the face of Christ. The holder gives its culture as Polish.', [C]),
 215040: ('textile', 'chalice-veil-saint-blaise', 'A lace cloth for a chalice with Saint Blaise. Its title calls Blaise the patron saint of Dubrovnik.', [C]),
 226633: ('clothing', 'liturgical-cuff', 'A cuff that is worn in the service, from Greece. It shows the angel Gabriel and Mary.', [C]),
 467730: ('relief', 'magdeburg-ivory', 'An ivory plaque on which the emperor Otto I gives the cathedral of Magdeburg to Christ.', [C]),
 693765: ('manuscript', 'carolingian-gospel-book', 'A book of the Gospels from the ninth century.', [C]),
 458984: ('painting', 'birth-of-john-the-baptist', 'A painting of the birth and the naming of John the Baptist, with women, a child and a bed.', [C]),
}
# Here the two year columns of the holder do not fit its own words; the years are those of the words.
YEARS = {468972: (400, 599), 693765: (825, 850), 466251: (1000, 1050)}
HISTORY = 'The data of the holder does not say how it left its place.'
CLEVELAND = {
 143165: ('textile', 'woven-icon-of-the-virgin', 'A woven picture of Mary with the child, from Egypt.', [C], 'The holder names a dealer in New York, and a purchase in 1967.'),
 133249: ('relief', 'lunette-with-two-angels', 'A carved stone from Egypt: two angels hold a cross.', [C], 'The holder names a dealer in New York.'),
 151044: ('textile', 'hanging-with-christian-images', 'A cloth for a wall, from Egypt. The holder says that it likely hung in a church or a home.', [C], 'The holder names a dealer in Paris, and a purchase in 1982.'),
 127719: ('vessel', 'paten-of-beth-misona', 'A silver plate for the bread of the service. The holder says that it was made for a village in northern Syria.', [C], 'The holder says that nothing is known about the exact place and circumstances in which the treasure was found. It names an owner and a dealer in New York.'),
 161269: ('vessel', 'ampulla-from-palestine', 'A small flask of a pilgrim, from Palestine.', [C], ''),
 147023: ('medal', 'medallion-of-saint-symeon', 'A medallion of a pilgrim, with Saint Symeon the Younger on his column.', [C], 'The holder names a gallery in Frankfurt until 1972.'),
 121708: ('manuscript', 'greek-gospel-book', 'The four Gospels in Greek, with commentaries.', [('related_to', P + 'constantinople')], 'The holder names a dealer in New York, and a purchase in 1942.'),
 160940: ('manuscript', 'gospel-leaf-saint-luke-tigray', 'A leaf of a Gospel book from Tigray in Ethiopia, with the evangelist Luke.', [C], 'The holder names a dealer in Akron in the United States, and a purchase in 1999.'),
 168739: ('ritual-object', 'crucifix-kongo', 'A crucifix from the Kongo Kingdom. The holder says that Catholicism had been the faith of the kingdom for centuries.', [CATH], 'The holder names owners in Belgium until 2010.'),
 137274: ('ceramic', 'baptismal-bowl-hagi', 'A bowl for baptism from Japan, with the sign of the Society of Jesus.', [('related_to', T + 'jesuits')], 'The holder names a family in Yamaguchi, an owner in Kyoto and a dealer in New York, and a purchase in 1962.'),
 159968: ('painting', 'saint-roch-japan', 'A picture of Saint Roch, made in Japan in the early 1600s.', [C], ''),
 135548: ('statue', 'our-lady-of-the-rosary-new-mexico', 'A figure of Mary as Our Lady of the Rosary, made in New Mexico.', [C], ''),
 121633: ('print', 'chime-of-thirteen-bells', 'A print of the bells for a church in Cambridge, Massachusetts, in 1860.', [C], ''),
 150516: ('icon', 'icon-of-boris-and-gleb', 'An enamel icon of the saints Boris and Gleb, from Russia.', [C], 'The holder names owners in Cleveland.'),
 164668: ('manuscript', 'caporali-missal', 'A missal, the book of the priest for the Mass. The holder says that it was made for a Franciscan church in 1469.', [('related_to', T + 'franciscans')], 'The holder names a dealer in London, and a purchase in 2006.'),
 95771: ('textile', 'knitted-bible-mark', 'A knitted marker for a Bible, from Spain.', [C], ''),
 117499: ('tile', 'tomb-plaque', 'A clay plaque from a tomb in Spain, with the first letters of the name of Christ in Greek.', [C], 'The holder names an owner in New York.'),
 122543: ('tool', 'apostle-spoon', 'A silver spoon of the kind that is named after the apostles, made in London.', [C], ''),
 130645: ('box', 'wooden-casket', 'A box from England with carved scenes from the life of Christ.', [C], 'The holder says that the lid came to light in Staffordshire in the early 19th century and that the base was bought in Cheshire in 1921. It names a convent, a collector and a dealer.'),
 120114: ('print', 'madonna-by-zorn', 'A print by the Swedish artist Anders Zorn. Its title is Madonna.', [C], ''),
 108772: ('print', 'annunciation-by-thesleff', 'A print by the Finnish artist Ellen Thesleff. Its title, The Annunciation, means the message of the angel to Mary.', [C], ''),
 121801: ('manuscript', 'book-of-hours-paris', 'A book of hours, a book of prayers for the hours of the day, from Paris.', [C], ''),
 146084: ('statue', 'saint-elizabeth-of-hungary', 'A wooden figure of Elizabeth of Hungary. The holder tells of legends about Elizabeth\'s work for the poor.', [C], 'The holder names an owner in New York.'),
}
NGA = {
 5: ('painting', 'madonna-of-humility', 'A painting of Mary with the child. The words of a prayer stand in the halo: AVE MARIA GRATIA PLENA.', [C], 'The holder names owners in Italy, England and Scotland from the late 19th century on, and a gift in 1937. It does not say how the painting left its first place.'),
 10: ('painting', 'nativity-with-two-prophets', 'A painting of the birth of Christ, with the prophets Isaiah and Ezekiel at its sides.', [('related_to', F + 'christmas')], 'The holder says that it was a part of an altarpiece of the cathedral of Siena. The altarpiece was removed in 1506, and by 1798 this part must already have been in private hands.'),
}
WALTERS = {
 2494: ('manuscript', 'gospels-of-1193', 'The Gospels in an Armenian book. A bishop ordered it for a monastery in 1193.', [('related_to', T + 'armenian-apostolic-church')], 'The holder names the owners of the book from 1193 on, and Henry Walters by 1931. It says that where the book was between 1903 and 1931 is not known, and that it may have been removed from Armenian territory in that time.'),
 6994: ('manuscript', 'gospels-of-966', 'The Gospels in an Armenian book. A priest finished writing it in 966.', [('related_to', T + 'armenian-apostolic-church')], 'The holder names owners from 1575 on, and a monastery near Istanbul where it was seen in 1909. It says that where the book was between 1909 and 1931 is not known, and that it may have been removed from Armenian territory.'),
 14483: ('clothing', 'armenian-mitre', 'A mitre, the headdress of a bishop. Its words say that it was given to a monastery of the Mother of God in 1724.', [('related_to', T + 'armenian-apostolic-church')], 'The holder says that Henry Walters bought it, and that the date is not known.'),
 13267: ('box', 'ivory-pyx-sapi', 'A box for the consecrated bread, carved in West Africa. The holder gives its style as Sapi-Portuguese.', [CATH], 'The holder says that it was with Henry Walters, and that when and how it came there is not known.'),
 8691: ('manuscript', 'gospel-leaf-ascension', 'A leaf of a Gospel book from northern Ethiopia, with Christ who goes up to heaven.', [C], 'The holder names two churches where the book was, the second before 1973. It does not know how it came from there to a collection in Washington. The museum bought it in 1996.'),
 342: ('icon', 'double-sided-diptych', 'A small icon from Ethiopia that could be worn from the neck.', [C], 'The holder names a collection in Washington, and says that when and how it came there is not known. The museum bought it in 1996.'),
 6580: ('relief', 'ivory-virgin-and-child', 'A large ivory carving of Mary with the child. The holder gives its culture as Coptic.', [C], 'The holder names Cologne in the 1870s, and owners in Strasbourg, Paris and Baltimore after that.'),
 2481: ('relief', 'panel-with-a-cross', 'A wooden panel with a cross under an arch. The holder gives its culture as Coptic.', [C], 'The holder says only that it was bought in 1947.'),
}
HOLDERS = {
 'met': ('metropolitan-museum-of-art', 'The Metropolitan Museum of Art', 'met-open-access', 'datasets/museums/MetObjects.csv'),
 'walters': ('walters-art-museum', None, 'walters-open-access', 'datasets/museums/walters-art.csv'),
 'cleveland': ('cleveland-museum-of-art', 'The Cleveland Museum of Art', 'cleveland-open-access', 'datasets/museums/cleveland-data.json'),
 'nga': ('national-gallery-of-art', 'National Gallery of Art, Washington', 'nga-open-data', 'datasets/git/NationalGalleryOfArt__opendata.tar.gz'),
}
SOURCES = [
 {'id': 'source/met-open-access', 'kind': 'museum-collection', 'label': 'The Metropolitan Museum of Art, Open Access data', 'lic': 'cc0', 'url': 'https://github.com/metmuseum/openaccess', 'publisher': 'The Metropolitan Museum of Art'},
 {'id': 'source/cleveland-open-access', 'kind': 'museum-collection', 'label': 'The Cleveland Museum of Art, Open Access data', 'lic': 'cc0', 'url': 'https://github.com/ClevelandMuseumArt/openaccess', 'publisher': 'The Cleveland Museum of Art'},
 {'id': 'source/nga-open-data', 'kind': 'museum-collection', 'label': 'National Gallery of Art, open data of its collection', 'lic': 'cc0', 'url': 'https://github.com/NationalGalleryOfArt/opendata', 'publisher': 'National Gallery of Art'},
]


def one(v):
    return re.sub(r'\s+', ' ', str(v or '').replace('\r', ' ').replace('\n', ' ')).strip(' |')


def dates(shown, a, b):
    """The years as the holder gives them; "about" when the words of the holder say so, or name a span."""
    a, b = int(a), int(b)
    if a == b and re.fullmatch(r'\d{3}0s', shown):
        return {'start': {'y': a, 'p': 'decade'}}
    if a == b:
        return {'start': {'y': a, **({'p': 'circa'} if re.search(r'ca\.|c\.|\?|about|0s\b', shown) else {})}}
    return {'start': {'y': a, 'p': 'circa'}, 'end': {'y': b, 'p': 'circa'}}


def rows():
    """The rows of the holders, by "<holder>/<number>"."""
    if os.environ.get('OBJECTS_COPY'):
        return json.load(open(os.environ['OBJECTS_COPY']))
    out, at = {}, lambda h: os.path.join(SHARED, HOLDERS[h][3])
    csv.field_size_limit(10**9)
    for h, field, table in (('met', 'Object ID', MET), ('walters', 'ObjectID', WALTERS)):
        with open(at(h), encoding='utf-8-sig', newline='') as f:
            out |= {f'{h}/{d[field]}': d for d in csv.DictReader(f) if d[field].isdigit() and int(d[field]) in table}
    out |= {f'cleveland/{d["id"]}': d for d in json.load(open(at('cleveland'))) if d['id'] in CLEVELAND}
    with tarfile.open(at('nga'), 'r|gz') as t:
        table = next(t.extractfile(m).read().decode('utf-8-sig') for m in t if m.name.endswith('data/objects.csv'))
    out |= {f'nga/{d["objectid"]}': d for d in csv.DictReader(io.StringIO(table, newline='')) if d['objectid'].isdigit() and int(d['objectid']) in NGA}
    return out


def record(holder, number, row, label, url, shown, span, facts, history):
    kind, slug, tie, rel = row[:4]
    name, _, source, path = HOLDERS[holder]
    if holder == 'met' and number == 769318:
        # The catalogue gives Antwerp as the city and Peru as the country.
        # Keep the fields separate until the holder resolves the conflict.
        facts = [(k, 'The holder lists the culture as Peruvian, the city as Antwerp and the country as Peru. The place is unclear.' if k == 'origin' else v) for k, v in facts]
    if holder == 'met' and number in (317829, 318319, 923382):
        # The numerical fields do not match the precision or bounds of the display date.
        span = {}
    every = [*facts, ('date in the words of the holder', shown or 'The holder gives no date.'), ('history', history or HISTORY)]
    return {'id': f'object/{slug}-{holder}-{number}', **({'flags': ['prophet-depiction']} if holder == 'cleveland' and str(number) == '121633' else {}), 'file': path, 'kind': kind, 'label': label, 'tie': tie, **span,
            'rel': [['held_by', f'holder/{name}']] + [list(r) for r in rel],
            'facts': [{'k': k, 'v': one(v)} for k, v in every if one(v)],
            'src': [{'id': f'source/{source}', 'loc': f'object {number}', 'url': url}]}


def main():
    data, out = rows(), []
    for h, (slug, label, source, path) in HOLDERS.items():
        if label:
            out.append({'id': f'holder/{slug}', 'file': path, 'kind': 'museum', 'label': label,
                        'src': [{'id': f'source/{source}', 'loc': 'the name of the museum in its open data'}]})
    for n, row in MET.items():
        d = {'Artist Display Name': '', 'Culture': '', **data[f'met/{n}']}
        g = lambda k: one(d.get(k))
        cells = [[one(x) for x in str(d.get(k) or '').split('|')] for k in ('Geography Type', 'City', 'County', 'Region', 'Country')]
        places = []
        for i in range(max(map(len, cells))):
            kind, *where = [c[i] if i < len(c) else '' for c in cells]
            where = ', '.join(dict.fromkeys(x for x in where if x))
            if where:
                places.append(f"{'' if kind.startswith('(') else kind} {where}".strip())
        origin = '; '.join(dict.fromkeys(x for x in (g('Culture'), *places) if x))
        makers = '; '.join(dict.fromkeys(x.strip() for x in g('Artist Display Name').split('|') if x.strip()))
        out.append(record('met', n, row, g('Title') or g('Object Name'), f'https://www.metmuseum.org/art/collection/search/{n}', g('Object Date'),
            dates(g('Object Date'), *YEARS.get(n, (d['Object Begin Date'], d['Object End Date']))),
            [('accession number', g('Object Number')), ('maker', makers), ('material', g('Medium')), ('dimensions', g('Dimensions')),
             ('origin', origin), ('came to the museum', g('AccessionYear'))], HISTORY))
    for n, row in CLEVELAND.items():
        d = data[f'cleveland/{n}']
        out.append(record('cleveland', n, row, one(d['title']), d['url'], one(d['creation_date']), dates(d['creation_date'], d['creation_date_earliest'], d['creation_date_latest']),
            [('accession number', d['accession_number']), ('maker', '; '.join(' '.join(x for x in (c['qualifier'], c['description']) if x) for c in d['creators'])),
             ('material', d['technique']), ('dimensions', d['measurements']), ('origin', '; '.join(d['culture']))], row[4]))
    for n, row in NGA.items():
        d = data[f'nga/{n}']
        out.append(record('nga', n, row, one(d['title']), f'https://www.nga.gov/artworks/{n}', one(d['displaydate']), dates(d['displaydate'], d['beginyear'], d['endyear']),
            [('accession number', d['accessionnum']), ('maker', d.get('attribution')), ('material', d.get('medium')), ('dimensions', d.get('dimensions'))], row[4]))
    for n, row in WALTERS.items():
        d = data[f'walters/{n}']
        begin = d['DateEndYear'] if d['DateBeginYear'] == '0' else d['DateBeginYear']
        out.append(record('walters', n, row, one(d['Title']), d['ResourceURL'], one(d['DateText']), dates(d['DateText'], begin, d['DateEndYear']),
            [('accession number', d['AccessionNumber']), ('material', d['Medium']), ('dimensions', d['Dimensions']), ('origin', d['Culture'])], row[4]))
    # Keep previously recorded flags when the engine's automatic rules change.
    lock = os.path.join(ROOT, 'schema/flags.lock.json')
    if os.path.exists(lock):
        for flag, ids in json.load(open(lock))['flags'].items():
            for item in out:
                if item['id'] in ids and flag not in item.get('flags', []):
                    item.setdefault('flags', []).append(flag)
    write_list('objects', 'Order R-07: objects of four museums, chosen by the title, the department, the date and the place in the record of the holder.', out)
    write_sources(SOURCES)
    print(sum(r['id'].startswith('object/') for r in out), 'objects')


if __name__ == '__main__':
    main()
