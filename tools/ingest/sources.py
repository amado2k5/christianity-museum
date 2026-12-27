"""The sources that the scripts of this folder cite: id of the record, file of the harvest, kind, title, who published it.

The licence and the address come from the line of the manifest (harvest.py). `inside` is written by communities.py.
"""
import harvest as h

CE_FILES = {1: 'catholicencyclop01herbuoft', 3: 'catholicencyclop03herbuoft', 4: 'catholicencyclop04herbuoft', 5: 'catholicencyclop05herbuoft', 6: '07470918.6.emory.edu', 8: 'catholicencyclop08herbuoft', 10: 'catholicencyclop10herbuoft', 11: 'catholicencyclop11herbuoft', 13: 'catholicencyclop13herbuoft', 14: 'catholicencyclop14herbuoft', 15: 'catholicencyclop15herbuoft', 17: 'V17CatholicEncyclopedia'}


def CE(vol, words, article=None):
    """The Catholic Encyclopedia, 1907 to 1922."""
    return ('source/catholic-encyclopedia', CE_FILES[vol], words, f'vol. {vol}' + (f', article "{article}"' if article else ''))


def S(slug, sid, words, part=None):
    return (f'source/{slug}', sid, words, part)


# slug: (file, kind, title, publisher or author with the year)
TABLE = {
    'catholic-encyclopedia': ('catholicencyclop01herbuoft', 'encyclopedia', 'The Catholic Encyclopedia, 1907 to 1922', 'Robert Appleton Company, New York', {'url': 'https://archive.org/details/catholicencyclop01herbuoft', 'desc': 'A Catholic work: it tells other churches as Catholics saw them then'}),
    'pilgrims-text-society': ('libraryofpalesti03paleuoft', 'book', 'The Library of the Palestine Pilgrims’ Text Society, volume 3 of the work', 'Palestine Pilgrims’ Text Society, 1896'),
    'hkbp-architecture': ('hkbp-architecture-dunamis', 'article', 'Fitry Hanna Hutagalung, Arsitektur Gereja yang Kontekstual (on the churches of the HKBP, in Indonesian)', 'Dunamis 9, no. 1, 2024'),
    'book-of-governors': ('bookofgovernors01thom', 'book', 'The Book of Governors: the Historia Monastica of Thomas, Bishop of Marga, vol. 1, edited by E. A. Wallis Budge', 'Kegan Paul, London, 1893'),
    'fortescue-orthodox-eastern-church': ('orthodoxeasternc00fortuoft', 'book', 'Adrian Fortescue, The Orthodox Eastern Church, second edition', 'Catholic Truth Society, London, 1908', {'desc': 'By a Catholic priest'}),
    'butler-coptic-churches': ('ancientcopticchu01butliala', 'book', 'Alfred J. Butler, The Ancient Coptic Churches of Egypt, volume 1 of the work', 'Clarendon Press, Oxford, 1884'),
    'mekane-yesus-pastor-or-prophet': ('mekane-yesus-pastor-prophet-book', 'book', 'Teshome Amenu and Tomas Sundnes Drønen, Pastor or Prophet? Leadership and Pentecostalisation in Ethiopia', 'UJ Press, Johannesburg'),
    'church-of-makuria': ('pam-makuria-church', 'article', 'Short history of the Church of Makuria (mid-6th–early 12th century)', 'Polish Archaeology in the Mediterranean 27/1'),
    'eritrean-orthodox-berlin': ('eritrean-berlin', 'article', 'Susanna Trotta, Service Provision as Part of Religious Life in an Eritrean Orthodox Community in Berlin, Germany', 'Religions (MDPI)'),
    'ormanian-church-of-armenia': ('thechurchofarmen00ormauoft', 'book', 'Malachia Ormanian, The Church of Armenia', 'A. R. Mowbray, London, 1912', {'desc': 'By a former Armenian patriarch of Constantinople'}),
    'seven-ecumenical-councils': ('selectlibraryofn14scha', 'book', 'The Seven Ecumenical Councils of the Undivided Church, edited by Henry R. Percival', 'Nicene and Post-Nicene Fathers, second series, vol. 14'),
    'saints-in-the-slavic-world': ('saints-slavic-world', 'book', 'Saints in the Slavic Christian World, edited by Emil Hilton Saggau, Wawrzyniec Kowalski and Mihai Dragnea', 'Peter Lang'),
    'white-great-controversy': ('greatcontroversy00whitrich', 'book', 'Ellen G. White, The Great Controversy', 'Pacific Press, 1888'),
    'moravian-manual': ('moravianmanualco00desc_0', 'book', 'Edmund de Schweinitz, The Moravian Manual, second edition', 'Moravian Publication Office, Bethlehem, 1869'),
    'subbotin-belokrinitsa': ('istoriabielokri00subbgoog', 'book', 'N. I. Subbotin, Istoriya Belokrinitskoi ierarkhii (History of the Belokrinitsa hierarchy), vol. 1, in Russian', 'Moscow, 1874', {'desc': 'By a writer of the Russian state church, an opponent of the Old Believers'}),
    'ugcc-diaspora': ('ugcc-diaspora', 'article', 'Anatolii Babynskyi, The Quest for Unity and Autonomy: The Ukrainian Greek Catholic Church in the Diaspora', 'Religions (MDPI)'),
    'mozarabic-toledo': ('mozarabic-toledo-mdpi', 'article', 'Nathan P. Chase, Crisis, Liturgy, and Communal Identity: The Celebration of the Hispano-Mozarabic Rite in Toledo, Spain', 'Religions (MDPI)'),
    'moravian-history-de-schweinitz': ('historyofchurchk00desc', 'book', 'Edmund de Schweinitz, The History of the Church known as the Unitas Fratrum, second edition', 'Moravian Publication Concern, Bethlehem, Pennsylvania, 1901'),
    'waldensian-church-in-piedmont': ('thewaldensianchu00willuoft', 'book', 'Jane Louisa Willyams, The Waldensian Church in the Valleys of Piedmont', 'Religious Tract Society, 1878'),
    'moravian-liturgy-and-hymns': ('liturgyandhymns00unknuoft', 'book', 'Liturgy and Hymns of the Moravian Church or Unitas Fratrum', 'Moravian Church, 1908'),
    'saeki-nestorian-monument': ('nestorianmove00saekuoft', 'book', 'P. Y. Saeki, The Nestorian Monument in China', 'S.P.C.K., London, 1916'),
    'semirechye-epitaphs': ('semirechye-630-epitaphs', 'article', 'Philip Slavin, A rise and fall of a Chaghadaid community: demographic growth and crisis in late-medieval Semirech’ye, circa 1248–1345', 'Journal of the Royal Asiatic Society 33, 2023'),
    'knanaya-christians': ('knanaya-mdpi', 'article', 'Sinu Rose, Endogamy and Religious Boundaries in a Transnational Context: The Case of Knanaya Christians in North America', 'Religions (MDPI)'),
    'baptist-encyclopaedia': ('baptistencyclope01cathuoft', 'encyclopedia', 'William Cathcart (editor), The Baptist Encyclopaedia, volume 1 of the work', 'Louis H. Everts, Philadelphia, 1881'),
    'dictionary-of-hymnology': ('bub_gb_I-0sAAAAYAAJ', 'encyclopedia', 'John Julian (editor), A Dictionary of Hymnology', 'Charles Scribner’s Sons, New York, 1892'),
    'baptist-women-in-orissa': ('orissa-baptist-women-mdpi', 'article', 'Ian Randall, General Baptist Women in Orissa, India: Initiatives in Female Education, 1860s–1880s', 'Religions (MDPI)'),
    'kirishitan-villages': ('kirishitan-villages-mdpi', 'article', 'Tinka Delakorda Kawashima, The Authenticity of the Hidden Christians’ Villages in Nagasaki', 'Sustainability (MDPI)'),
    'underwood-of-korea': ('underwoodofkorea00unde', 'book', 'Lillias H. Underwood, Underwood of Korea', 'Fleming H. Revell, New York, 1918'),
    'fifteen-years-among-the-top-knots': ('fifteenyearsamon1908unde', 'book', 'Lillias H. Underwood, Fifteen Years among the Top-Knots, or Life in Korea', 'American Tract Society, New York, 1908'),
    'iglesia-ni-cristo-in-greece': ('inc-filipinas-greece-mdpi', 'article', 'Pinelopi Topali, Silent Bodies in Religion and Work: Migrant Filipinas and the Construction of Relational Power', 'Religions 4, 2013'),
    'pentecostal-magazines-chile': ('orellana-gaona-2024', 'article', 'Luis Orellana and others, Las revistas pentecostales en Chile como objeto sociohistórico, 1909–1932 (in Spanish)', '2024'),
    'watt-town-pilgrimage': ('watt-town-pilgrimage', 'article', 'David Brown, Cultural Interruption and the 2003 UNESCO Convention: The Case of the Pilgrimage to Watt Town, St. Ann (Jamaica)', 'Antropologia e Teatro'),
    'payne-history-of-the-ame-church': ('historyofafrican00payn', 'book', 'Daniel A. Payne, History of the African Methodist Episcopal Church', 'A.M.E. Sunday-School Union, Nashville, 1891'),
    'du-bois-negro-church': ('negrochurchrepor00dubo', 'book', 'W. E. B. Du Bois (editor), The Negro Church', 'Atlanta University Press, 1903'),
    'gift-of-tongues-1909': ('jstor-3155190', 'article', 'Frederick G. Henke, The Gift of Tongues and Related Phenomena at the Present Day', 'The American Journal of Theology, 1909'),
    'roberts-history-of-the-church': ('historyofchurcho02robe', 'book', 'History of the Church of Jesus Christ of Latter-day Saints, vol. 2, introduction and notes by B. H. Roberts', 'Published by the church, Salt Lake City, 1904'),
    'kimbanguist-europe': ('kimbanguist-europe-scielo', 'article', 'Ana Paula Poll, Do Congo ao Coração da Europa, outros discursos para antigas diferenças raciais (in Portuguese)', 'SciELO, 2021'),
    'african-missionary-heroes': ('africanmissiona00kummgoog', 'book', 'H. K. W. Kumm, African Missionary Heroes and Heroines', 'Macmillan, New York, 1917'),
    'christ-apostolic-prayer-mountains': ('cac-prayer-mountains-mdpi', 'article', 'Enoch Olujide Gbadegesin and Elizabeth Ayoola Adeyemi-Adejolu, Women and the Exclusionary Practices of the Christ Apostolic Church Prayer Mountains', 'Religions (MDPI)'),
    'portal-uganda-1893': ('britishmissionto00portuoft', 'book', 'Gerald Portal, The British Mission to Uganda in 1893', 'Edward Arnold, London, 1894'),
    'basel-mission-gold-coast': ('baselmissionongo00scho', 'book', 'Otto Schott, The Basel Mission on the Gold-Coast, Western Africa, on the 1st January, 1879', '1879'),
    'lovedale-institution': ('lovedalemissiona00stew', 'book', 'James Stewart, Lovedale Missionary Institution, South Africa', '1894'),
    'brief-history-of-missions': ('briefhistoryofmi00worl', 'book', 'A Brief History of Missionary Enterprise: lecture memoranda', 'World Missionary Conference, Edinburgh, 1910'),
    'zionism-and-scripture': ('zionism-scriptura-resane', 'article', 'African Zionism and its contribution to African Christianity in South Africa', 'Scriptura'),
    'shembe-hymns': ('shembe-hymns-literator', 'article', 'Nkosinathi Sithole, Beyond African nationalism: Isaiah Shembe’s hymns and African literature', 'Literator'),
    'armstrong-melanesian-mission': ('historyofmelanes00arms', 'book', 'E. S. Armstrong, The History of the Melanesian Mission', 'Isbister, London, 1900'),
    'farmer-tonga': ('tongafriendlyisl00farm', 'book', 'Sarah S. Farmer, Tonga and the Friendly Islands', 'Hamilton, Adams, 1855'),
    'dyson-samoan-methodism': ('mystorysamoanme00dysogoog', 'book', 'Martin Dyson, My Story of Samoan Methodism', 'Melbourne, 1875'),
    'religious-freedom-report-2023': ('us-state-department-irf-2023-countries', 'reference', '2023 Report on International Religious Freedom', 'United States Department of State', {'desc': 'A government report. It names religious groups and gives estimates of their size, country by country'}),
    'hill-diatessaron': ('adissertationont00hilluoft', 'book', 'J. Hamlyn Hill, A Dissertation on the Gospel Commentary of S. Ephraem the Syrian', 'T. & T. Clark, Edinburgh, 1896'),
}
TABLE_NO_FILE = {
    'geonames': {'id': 'source/geonames', 'kind': 'gazetteer', 'label': 'GeoNames', 'desc': 'A gazetteer of the places of the world; the daily extract of 26 December 2026', 'lic': 'cc-by', 'url': 'https://download.geonames.org/export/dump/', 'publisher': 'GeoNames'},
}


def SOURCES(slugs):
    out = []
    for s in dict.fromkeys(slugs):
        if s in TABLE_NO_FILE:
            out.append(TABLE_NO_FILE[s])
        elif s in TABLE:
            sid, kind, label, publisher, *more = TABLE[s]
            out.append(h.source(sid, s, kind, label, publisher, **(dict(more[0]) if more else {})))
        elif s not in ('pleiades', 'walters-open-access', 'wikidata', 'church-years-table'):
            h.fail(f'the source {s} is in no table')
    return out
