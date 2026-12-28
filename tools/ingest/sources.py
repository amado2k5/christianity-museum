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
    'czech-autocephaly': ('czech-autocephaly-cyprus', 'article', 'Nikodim O. Pashkov, The Recognition of the Autocephaly of the Orthodox Church of Czechoslovakia by the Orthodox Church of Cyprus (in Russian)', 'Russian Journal of Church History 6, no. 2, 2025'),
    'hore-orthodox-church': ('studentshistoryo00hore', 'book', 'A. H. Hore, Student’s History of the Greek Church', '1902', {'desc': 'By an Anglican'}),
    'anglican-oriental-orthodox-2022': ('anglican-oriental-orthodox-councils-2022', 'document', 'The Inheritance of Ecumenical Councils: statement of the Anglican and Oriental Orthodox commission', 'Anglican Communion', {'lic': 'read-only'}),
    'holm-nestorian-monument': ('nestorianmonume00holmgoog', 'book', 'The Nestorian Monument: An Ancient Record of Christianity in China, edited by Paul Carus', '1909'),
    'syro-malankara-lectionary': ('syro-malankara-lectionary-2025-2026.pdf', 'document', 'The Syro-Malankara Catholic Church, lectionary for the church year 2025 to 2026', 'Syro-Malankara Catholic Church', {'lic': 'read-only', 'url': 'https://mccna.org/sites/default/files/epl/Panchangom%202025-26%20English.pdf'}),
    'romanian-greek-catholic-synods': ('romanian-gc-synodality', 'article', 'Cristian Barta, Synodality of the Romanian Greek-Catholic Church (1964–2024)', 'Religions (MDPI)'),
    'book-of-concord': ('thebookofconcord00unknuoft', 'book', 'The Book of Concord, or, The Symbolical Books of the Evangelical Lutheran Church', 'United Lutheran Publication House, Philadelphia, 1911'),
    'swedish-rite': ('swedishritetrans00luthuoft', 'book', 'The Swedish Rite: a translation of the Handbok för Svenska kyrkan, by E. E. Yelverton', 'S.P.C.K., London, 1921'),
    'lutherans-in-meru': ('akeri-1896-mdpi', 'article', 'Moritz Fischer, “I Die, but I Thank You”: Leipzig Mission at Akeri 1896', 'Religions (MDPI)'),
    'mccarter-dutch-reformed-church': ('dutchreformedch00mcagoog', 'book', 'John M’Carter, The Dutch Reformed Church in South Africa: An Historical Sketch', '1869'),
    'truth-commission-report-4': ('trc-report-volume-4', 'document', 'Truth and Reconciliation Commission of South Africa, report, fourth volume', 'Truth and Reconciliation Commission, South Africa', {'lic': 'read-only'}),
    'unity-of-the-presbyterian-church-of-korea': ('pck-unity-ve', 'article', 'Jaegeon Ha, Unity and catholicity in the Korean Presbyterian Church: An ecumenical Reformed assessment', 'Verbum et Ecclesia'),
    'medical-mission-in-ghana': ('pcg-medivangelism-noyam', 'article', 'Jacob Kwame Opata, “Medivangelism”: History and Antecedents in Ghana', 'E-Journal of Religious and Theological Studies, 2023'),
    'anglican-church-in-nigeria': ('nigeria-anglican-oyebanjo', 'article', 'Peter Adelaja Oyebanjo, The Church of Nigeria Anglican Communion', 'Database of Religious History, 2024'),
    'native-churches': ('nativechurchesin00rowl', 'book', 'Henry Hosie Rowland, Native Churches in Foreign Fields', 'Methodist Book Concern, New York, 1925'),
    'cassel-mennonites': ('historyofmennoni00cass', 'book', 'Daniel K. Cassel, History of the Mennonites', 'Philadelphia, 1888'),
    'grubb-mennonites-of-butler-county': ('historyofmennoni00grub', 'book', 'W. H. Grubb, History of the Mennonites of Butler County, Ohio', 'Trenton, Ohio, 1916'),
    'holsinger-tunkers': ('holsingershistor00hols', 'book', 'H. R. Holsinger, History of the Tunkers and the Brethren Church', 'Pacific Press, Oakland, 1901', {'desc': 'By a member of the Brethren Church'}),
    'holder-quakers': ('quakersingreatbr00hold', 'book', 'Charles F. Holder, The Quakers in Great Britain and America', '1913'),
    'ame-catechism': ('29504276.4764.emory.edu', 'book', 'The Catechism of the A.M.E. Church', 'A.M.E. Sunday School Union, 1884'),
    'begbie-life-of-booth': ('lifeofgeneralwil01begbuoft', 'book', 'Harold Begbie, The Life of General William Booth, first volume', 'Macmillan, New York, 1920'),
    'olsen-adventists': ('historyoforiginp00olse', 'book', 'M. Ellsworth Olsen, A History of the Origin and Progress of Seventh-day Adventists, second edition', 'Review and Herald, Washington, 1926'),
    'memoirs-of-thomas-campbell': ('memoirsofelderth00campiala', 'book', 'Alexander Campbell, Memoirs of Elder Thomas Campbell', 'H. S. Bosworth, Cincinnati, 1861'),
    'campbell-christian-system': ('christiansystem010camp', 'book', 'Alexander Campbell, The Christian System', 'Forrester & Campbell, Pittsburgh, 1839'),
    'neatby-plymouth-brethren': ('ahistoryoftheply00neatuoft', 'book', 'William Blair Neatby, A History of the Plymouth Brethren', 'Hodder and Stoughton, London, 1901'),
    'redeemed-church-diakonia': ('rccg-diakonia-mdpi', 'article', 'Babatunde Aderemi Adedibu, Nigerian Pentecostal Megachurches and Development: A Diaconal Analysis of the Redeemed Christian Church of God', 'Religions (MDPI)'),
    'church-of-pentecost-and-trees': ('cop-eco-mission-mdpi', 'article', 'Christian Tsekpoe and Emmanuel Awudi, Saving Souls and ‘Trees’: An Emerging Model of Pentecostal-Charismatic Eco-Missions in the Church of Pentecost, Ghana', 'Religions (MDPI)'),
    'true-jesus-church-in-moscow': ('tjc-moscow-mdpi', 'article', 'Zhuoran Xie and Sebastjan Jemec, The Holy Spirit and the Ecclesia Among Chinese Migrants in Moscow: An Ethnographic Study of the True Jesus Church', 'Religions (MDPI)'),
    'true-jesus-church-and-the-bible': ('tjc-bible-mdpi', 'article', 'Pan Zhao, The True Jesus Church and the Bible in Republican China', 'Religions (MDPI), 2020'),
    'women-and-spirits-in-the-sepik': ('png-sepik-mary-mdpi', 'article', 'Christiane Falck, The Gender of God’s Gifts: Dividual Personhood, Spirits and the Statue of Mother Mary in a Sepik Society, Papua New Guinea', 'Religions (MDPI)'),
    'aladura-and-covid': ('aladura-covid-tv', 'article', 'Babatunde A. Adedibu and others, The ‘invisible enemy’ COVID-19 and the responses of Aladura churches in South West Nigeria', 'Theologia Viatorum'),
    'cherubim-and-seraphim-unification': ('cs-unification-adabiya', 'article', 'Oluwasegun P. Aluko, Socio-Historical Analysis of the Cherubim and Seraphim Church Unification', 'Al-Adabiya 17, no. 1, 2022'),
    'harrist-worship': ('harrist-worship-mdpi', 'article', 'James R. Krabill, Multilingual Complexities in the Origins and Development of the Harrist Movement and Its Worship Patterns in Ivory Coast', 'Religions (MDPI)'),
    'aglipay-biography': ('ajh3760.0001.001.umich.edu', 'book', 'Documentos interesantes de la Iglesia Filipina Independiente (in Spanish)', '1906'),
    'tertullian-against-marcion': ('antenicenefather03robeuoft', 'book', 'Tertullian, in The Ante-Nicene Fathers, third volume', 'Christian Literature Publishing Company, Buffalo, 1885'),
    'key-of-truth': ('keyoftruthmanual00paul_0', 'book', 'The Key of Truth, a Manual of the Paulician Church of Armenia, edited by F. C. Conybeare', 'Clarendon Press, Oxford, 1898'),
    'history-of-the-church-1': ('historyofchurcho01robe', 'book', 'History of the Church of Jesus Christ of Latter-day Saints, first volume, introduction and notes by B. H. Roberts', 'Published by the church, Salt Lake City, 1902'),
    'zions-watch-tower': ('magazines-zions-watchtower-and-herald-christ-presence-1879', 'journal', 'Zion’s Watch Tower and Herald of Christ’s Presence, 1879', 'C. T. Russell, Pittsburgh', {'url': 'https://archive.org/details/magazines-zions-watchtower-and-herald-christ-presence-1879'}),
    'watch-tower-1909': ('magazines-the-watchtower-and-herald-christ-presence-1909', 'journal', 'The Watch Tower and Herald of Christ’s Presence, 1909', 'Watch Tower Bible and Tract Society', {'url': 'https://archive.org/details/magazines-the-watchtower-and-herald-christ-presence-1909'}),
    'mary-baker-eddy-and-her-book': ('mary-baker-eddy-and-her-book-science-and', 'book', 'W. D. McCrackan, Mary Baker Eddy and Her Book Science and Health with Key to the Scriptures', 'M. E. Starr, Tamworth, New Hampshire, 1925', {'desc': 'By a Christian Scientist'}),
    'racovian-catechism': ('racoviancatechis00reesuoft', 'book', 'The Racovian Catechism, translated from the Latin by Thomas Rees', 'Longman, London, 1818'),
    'hebrew-christian-conference-1903': ('MN41741ucmf_0', 'document', 'Minutes of the First Hebrew-Christian Conference of the United States, 1903', 'Pittsburgh'),
    'edinburgh-1910': ('edinburgh1910ana00gairuoft', 'book', 'W. H. T. Gairdner, “Edinburgh 1910”: an account and interpretation of the World Missionary Conference', 'Oliphant, Anderson & Ferrier, Edinburgh, 1910'),
    'moschake-orthodox-catechism': ('catechismofortho00mosc', 'book', 'Ignatius Moschake, The Catechism of the Orthodox Eastern Church', 'S.P.C.K., London, 1894', {'desc': 'By a teacher of theology in the University of Athens'}),
    'assyrian-church-catechism': ('assyrian-church-catechism-vol1-2025.pdf', 'book', 'Catechism of the Assyrian Church of the East, 2025', 'Assyrian Church of the East', {'lic': 'read-only'}),
    'aladura-articles-of-faith': ('aladura-article-of-faith', 'document', 'The Church of the Lord (Aladura) Worldwide, Article of Faith', 'The Church of the Lord (Aladura)', {'lic': 'read-only'}),
    'christ-apostolic-church-about': ('christ-apostolic-church-about', 'document', 'Christ Apostolic Church Worldwide, About Us', 'Christ Apostolic Church', {'lic': 'read-only'}),
    'harrist-church-about': ('eglise-harriste-a-propos', 'document', 'Église Harriste, À propos (in French)', 'Église Harriste', {'lic': 'read-only'}),
    'true-jesus-church-beliefs': ('true-jesus-church-beliefs-about', 'document', 'True Jesus Church, Basic Beliefs', 'International Assembly of True Jesus Church', {'lic': 'read-only'}),
    'hkbp-in-malaya': ('hkbp-malaya-vocatio-dei', 'article', 'Ebeneser Lumban Gaol, Nyanyian Tuhan di Negeri Asing: Batak Christians on the Malay Peninsula, 1908 to 1958 (in Indonesian)', 'Vocatio Dei'),
    'slave-songs-1867': ('slavesongsofunit00alle', 'book', 'William Francis Allen, Charles Pickard Ware and Lucy McKim Garrison, Slave Songs of the United States', 'A. Simpson, New York, 1867'),
    'syro-malabar-calendar': ('syro-malabar-calendar-2026-27', 'reference', 'Syro-Malabar Liturgical Calendar, First Set, 2026–2027', 'Commission for Liturgy of the Syro-Malabar Church, Kerala', {'lic': 'read-only', 'inside': ['tradition/syro-malabar-church']}),
    'ethiopian-church-calendar': ('ethiopian-orthodox-calendar.html', 'reference', 'The liturgical year, on the website of the Ethiopian Orthodox Tewahedo Church', 'Ethiopian Orthodox Tewahedo Church', {'lic': 'read-only', 'inside': ['tradition/ethiopian-orthodox-tewahedo-church']}),
    'modern-sons-of-the-pharaohs': ('modernsonsofphar00leeduoft', 'book', 'S. H. Leeder, Modern Sons of the Pharaohs', 'Hodder and Stoughton, London'),
    'butler-coptic-churches-2': ('ancientcopticchu02butliala', 'book', 'Alfred J. Butler, The Ancient Coptic Churches of Egypt, second volume', 'Clarendon Press, Oxford, 1884'),
    'mikhail-copts-and-moslems': ('coptsmoslemsunde00mikh', 'book', 'Kyriakos Mikhail, Copts and Moslems under British Control', 'London, 1911'),
}
TABLE_NO_FILE = {
    'coptic-new-testament': {'id': 'source/coptic-new-testament', 'kind': 'scripture', 'label': 'The New Testament in Coptic', 'lic': 'pd', 'url': 'https://ebible.org/details.php?id=copcnt', 'publisher': 'eBible.org', 'inside': ['tradition/coptic-orthodox-church']},
    'russian-synodal-bible': {'id': 'source/russian-synodal-bible', 'kind': 'scripture', 'label': 'The Bible in Russian, Synodal Translation', 'lic': 'pd', 'url': 'https://ebible.org/details.php?id=russyn', 'publisher': 'eBible.org', 'inside': ['tradition/christianity']},
    'korean-bible-1910': {'id': 'source/korean-bible-1910', 'kind': 'scripture', 'label': 'The 1910 translation of the Bible in Korean', 'lic': 'pd', 'url': 'https://ebible.org/details.php?id=kor', 'publisher': 'eBible.org', 'inside': ['tradition/christianity']},
    'hawaiian-bible-1868': {'id': 'source/hawaiian-bible-1868', 'kind': 'scripture', 'label': 'Baibala Hemolele, the 1868 revision of the Bible in Hawaiian', 'lic': 'pd', 'url': 'https://ebible.org/details.php?id=haw1868', 'publisher': 'eBible.org', 'inside': ['tradition/christianity']},
    'tongan-bible': {'id': 'source/tongan-bible', 'kind': 'scripture', 'label': 'Ko e Tohi Tapu Kātoa, the Bible in Tongan, revised West version', 'lic': 'pd', 'url': 'https://ebible.org/details.php?id=ton', 'publisher': 'eBible.org', 'inside': ['tradition/christianity']},
    'creeds-json': {'id': 'source/creeds-json', 'kind': 'dataset', 'label': 'Creeds.json, a pack of creeds and confessions', 'desc': 'Only files that the pack itself calls public domain are used', 'lic': 'pd', 'url': 'https://github.com/NonlinearFruit/Creeds.json', 'publisher': 'NonlinearFruit'},
    'first1kgreek-didache': {'id': 'source/first1kgreek-didache', 'kind': 'book', 'label': 'Didache, edited by Kirsopp Lake, 1912, in First1KGreek', 'lic': 'cc-by-sa', 'url': 'https://github.com/OpenGreekAndLatin/First1KGreek', 'publisher': 'Open Greek and Latin Project', 'inside': ['tradition/christianity']},
    'ephrem-nativity': {'id': 'source/ephrem-nativity', 'kind': 'book', 'label': 'Ephrem the Syrian, Hymns on the Nativity, in the Digital Syriac Corpus', 'lic': 'cc-by', 'url': 'https://github.com/srophe/syriac-corpus', 'publisher': 'Digital Syriac Corpus', 'inside': ['tradition/syriac-orthodox-church']},
    'lenten-triodion-1915': {'id': 'source/lenten-triodion-1915', 'kind': 'book', 'label': 'Lenten Triodion, Church Slavonic, Synodal Press, 1915', 'lic': 'pd', 'url': 'https://github.com/slavonic/cu-md-sandbox', 'publisher': 'Slavonic Computing Initiative', 'inside': ['tradition/russian-orthodox-church']},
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
