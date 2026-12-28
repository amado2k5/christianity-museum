"""R-03: the places of the museum, for ingest/selected/places.json.

The point and the number of a place are read in Pleiades (the ancient world) or in the daily extract of GeoNames of
26 December 2026. The sentence that ties a place to Christianity is the museum's own; the words that carry it are looked
up in the harvested source before anything is written (harvest.py).

    MUSEUM_CACHE=<folder> python3 tools/ingest/places.py
"""
import csv, gzip, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harvest as h
from sources import SOURCES, CE, S

# id, kind, label, gazetteer ("p:<number>" Pleiades, "g:<number>" GeoNames, or None), names[(text, lang)], region, tie, source, file, words, part
W, E, N, C, B, SL, WE, CA, I, J, SE, LA, NA, AF, O, D = ('West Asia', 'Egypt, Nubia, the Horn', 'North Africa', 'the Caucasus', 'Byzantium and the Balkans', 'the Slavic world', 'Western and Northern Europe', 'Central Asia and China', 'India and Sri Lanka', 'Japan and Korea', 'Southeast Asia', 'Latin America and the Caribbean', 'North America with Indigenous and Black churches', 'sub-Saharan Africa', 'Oceania', 'diasporas')
P = [
 # West Asia
 ('jerusalem', 'city', 'Jerusalem', 'p:687928', [('al-Quds', 'ar-Latn'), ('Hierosolyma', 'la'), ('Ἱεροσόλυμα', 'grc'), ('Yerushalayim', 'he-Latn')], W, 'Constantine built the church of the Holy Sepulchre here in the fourth century. The Greeks call it the Anastasis, the Resurrection.', *CE(8, r'Constantine built the famous church of the Holy Sepulchre', 'Jerusalem')),
 ('bethlehem', 'town', 'Bethlehem', 'p:687856', [], W, 'In the fourth century Helena, the mother of Constantine, came on a pilgrimage and had a church built here.', *CE(8, r'caused churches to be built at Bethlehem', 'Jerusalem')),
 ('nazareth', 'town', 'Nazareth', 'p:678299', [], W, 'The pilgrim Arculf, in the seventh century, found two very large churches in the town.', *S('pilgrims-text-society', 'libraryofpalesti03paleuoft', r'The city of Nazareth, as Arculf who stayed in it relates', 'Arculf, chapter XXIV')),
 ('dura-europos', 'ancient-city', 'Dura-Europos', 'p:893990', [], W, 'One of the first known house churches was found here: a private house that was rebuilt for worship and baptism.', *S('hkbp-architecture', 'hkbp-architecture-dunamis', r'temukan di Dura Europos')),
 ('nisibis', 'ancient-city', 'Nisibis', 'p:874623', [('Νίσιβις', 'grc')], W, 'A school of theology stood here. In the fifth century its bishop was the most important of the Persian church after the one of Seleucia-Ctesiphon.', *CE(11, r'most important episcopal see of the Persian Church', 'Nisibis')),
 ('ctesiphon', 'ancient-city', 'Ctesiphon', 'p:893976', [('Κτησιφῶν', 'grc')], W, 'The head of the church in Persia, the catholicos, had his seat in the double city of Seleucia-Ctesiphon.', *CE(3, r'bishops of Seleucia-Ctesiphon bore the title', 'Catholicos')),
 ('dayr-al-zafaran', 'site', 'Dayr al-Zafaran', 'g:6612034', [('Deyrulzafaran Manastırı', 'tr')], W, 'The Syriac Orthodox patriarch of Antioch lived in this monastery near Mardin at the start of the twentieth century.', *CE(14, r'whose residence is at Der-el-Zafaran', 'Syria')),
 ('alqosh', 'town', 'Alqosh', 'g:99000', [], W, 'The Chaldean Catholic Church had a monastery at Alqosh in the early twentieth century.', *CE(10, r'Catholic Chaldees have three monasteries, Rabban Hormuzd, Alkosh', 'Monasticism, Eastern')),
 ('urmia', 'city', 'Urmia', 'g:121801', [('Orūmīyeh', 'fa-Latn')], W, 'Bishops of the Church of the East at Urmia are named as early as 1111.', *CE(13, r'bishops of Urmia are mentioned as early as', 'Semites')),
 # Egypt, Nubia, the Horn
 ('alexandria', 'city', 'Alexandria', 'p:727070', [], E, 'By a tradition of East and West, Mark the Evangelist founded the church here. It is the seat of a patriarchate.', *CE(1, r'The Church of Alexandria, founded according to the constant tradition', 'Alexandria, The Church of')),
 ('saint-catherines-monastery-sinai', 'site', 'Saint Catherine\'s Monastery, Sinai', 'g:350564', [], E, 'The monastery on Mount Sinai is a church of its own, with one bishop and its monks.', *S('fortescue-orthodox-eastern-church', 'orthodoxeasternc00fortuoft', r'Mount Sinai is recognized as an independent Church')),
 ('wadi-al-natrun', 'site', 'Wadi al-Natrun', 'g:351277', [('Scetis', 'la')], E, 'Old Coptic monasteries stand in this desert valley. Writers also call it Scete or Nitria.', *S('butler-coptic-churches', 'ancientcopticchu01butliala', r'The locality is variously termed the desert of Scete')),
 ('aksum', 'ancient-city', 'Aksum', 'p:39303', [], E, 'Frumentius, the first bishop of Ethiopia, brought Christianity here in the early fourth century.', *S('mekane-yesus-pastor-or-prophet', 'mekane-yesus-pastor-prophet-book', r'Christianity was introduced to Axum by Frumentius')),
 ('faras', 'ancient-city', 'Faras', 'p:795838', [('Pachoras', 'la')], E, 'Pachoras was the seat of a Nubian bishop. Its cathedrals held wall paintings.', *S('church-of-makuria', 'pam-makuria-church', r'The wall paintings from the Cathedrals of Aetios')),
 ('old-dongola', 'ancient-city', 'Old Dongola', 'p:865674318', [('دنقلا العجوز', 'ar')], E, 'This was the centre of the Christian kingdom of Makuria.', *S('church-of-makuria', 'pam-makuria-church', r'transferred from the region of Napata to the territory of Dongola')),
 ('asmara', 'city', 'Asmara', 'g:343300', [], E, 'A new parish of the Eritrean Orthodox Church abroad receives its tabot from the main church in Asmara.', *S('eritrean-orthodox-berlin', 'eritrean-berlin', r'to receive a tabot from the main church in Asmara')),
 # North Africa
 ('carthage', 'ancient-city', 'Carthage', 'p:314921', [('Carthago', 'la')], N, 'Ninety bishops of Roman Africa met here in a council in the third century. Cyprian was bishop after that.', *CE(3, r'Agrippinus, already mentioned, was Bishop of Carthage about 197', 'Carthage')),
 ('hippo-regius', 'ancient-city', 'Hippo Regius', 'p:305090', [('Ἱππὼν βασιλικός', 'grc'), ('هيبون', 'ar')], N, 'Augustine was bishop of Hippo.', *CE(1, r'Adeodatus, son of St\. Augustine, Bishop of Hippo', 'Adeodatus')),
 ('timgad', 'ancient-city', 'Timgad', 'p:334636', [('Thamugadi', 'la')], N, 'Optatus, bishop of this town, was the leader of the Donatists at the end of the fourth century.', *CE(5, r'The leader of the Donatists at this time was Optatus', 'Donatists')),
 # the Caucasus
 ('etchmiadzin', 'city', 'Etchmiadzin', 'g:616062', [('Vagharshapat', 'hy-Latn')], C, 'The catholicos of all Armenians has his seat here, and Armenians come to the cathedral as pilgrims.', *S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'most celebrated places of national pilgrimage are the holy cathedral of Etchmiadzin')),
 ('ani', 'ancient-city', 'Ani', 'p:863739', [], C, 'The head of the Armenian church moved his seat to the city of the Bagratid kings.', *S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'near to Ani, until a palace')),
 ('dvin', 'ancient-city', 'Dvin', 'g:13608006', [], C, 'Bishops of the Armenians, the Georgians and the Caucasian Albanians met here in 506 and accepted the faith of the Council of Ephesus.', *S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'The synod of Armenian, Georgian, and Caspio-Albanian bishops, which assembled at Douine \(506\)')),
 # Byzantium and the Balkans
 ('constantinople', 'ancient-city', 'Constantinople', 'p:520998', [('Constantinopolis', 'la'), ('Istanbul', 'tr')], B, 'The ecumenical patriarch of the Eastern Orthodox has his seat in this city.', *S('fortescue-orthodox-eastern-church', 'orthodoxeasternc00fortuoft', r'Holy Synod of the Oecumenical Patriarchate')),
 ('nicaea', 'ancient-city', 'Nicaea', 'p:511268', [('Nicea', 'la')], B, 'The first general council of bishops met here in 325. Churches of East and West still say the creed that carries its name.', *S('seven-ecumenical-councils', 'selectlibraryofn14scha', r'THE FIRST COUNCIL OF NICE A\.D\. 325')),
 ('ephesus', 'ancient-city', 'Ephesus', 'p:599612', [('Ἔφεσος', 'grc')], B, 'The council of 431 met here. The Church of the East did not accept its judgement of Nestorius.', *CE(14, r'After the Council of Ephesus \(431\), the Church of Seleucia-Ctesiphon', 'Syriac Language and Literature')),
 ('chalcedon', 'ancient-city', 'Chalcedon', 'p:520988', [('Χαλκηδών', 'grc'), ('Kadıköy', 'tr')], B, 'The council of 451 met here. The Armenian church did not accept its judgement of Eutyches.', *CE(13, r'when in 451 the Council of Chalcedon condemned the doctrine of Eutyches', None)),
 ('thessalonica', 'ancient-city', 'Thessalonica', 'p:491741', [], B, 'Paul founded a church here, and two letters to it stand in the New Testament.', *CE(14, r'The establishment of Christianity in Thessalonica seems to date from St\. Paul', 'Thessalonica')),
 ('mount-athos', 'mountain', 'Mount Athos', 'p:501366', [('Άγιον Όρος', 'el')], B, 'Athanasius of Athos founded the Great Laura here, and the mountain became a centre of Orthodox monks.', *CE(10, r'the foundation of the Athos monasteries', 'Monasticism')),
 ('ohrid', 'city', 'Ohrid', 'g:787487', [], B, 'The Bulgarian church had its patriarch here in the tenth century.', *CE(3, r'with its seat at Ochrida', 'Bulgaria')),
 # the Slavic world
 ('kyiv', 'city', 'Kyiv', 'g:703448', [], SL, 'After the baptism of Vladimir and his people in 988, the church had its metropolitan in Kyiv.', *S('fortescue-orthodox-eastern-church', 'orthodoxeasternc00fortuoft', r'A hierarchy was set up under the Metropolitan of Kiev')),
 ('moscow', 'city', 'Moscow', 'g:524901', [], SL, 'The patriarch of Constantinople created the patriarchate of Moscow in 1589.', *CE(13, r'The Patriarchate of Moscow was created in 1589', 'Russia')),
 ('novgorod', 'city', 'Veliky Novgorod', 'g:519336', [], SL, 'In the twelfth century the monk Kirik of Novgorod put questions about daily church life to the archbishop.', *S('saints-in-the-slavic-world', 'saints-slavic-world', r'the monk Kirik')),
 ('prague', 'city', 'Prague', 'g:3067696', [], SL, 'John Hus became the preacher of the Bethlehem Chapel in Prague in 1402.', *S('white-great-controversy', 'greatcontroversy00whitrich', r'preacher of Bethlehem Chapel')),
 ('kunvald', 'village', 'Kunvald', 'g:3072484', [], SL, 'A group from the Theyn Church in Prague settled here in 1456. The Moravian Church counts its beginning from them.', *S('moravian-manual', 'moravianmanualco00desc_0', r'Kunwald became the centre of the colony')),
 ('bila-krynytsia', 'village', 'Bila Krynytsia', 'g:712658', [], SL, 'Old Believers of this village wanted a bishop of their own, so that they would again have priests.', *S('subbotin-belokrinitsa', 'istoriabielokri00subbgoog', r'почему буковинскимъ старо')),
 ('lviv', 'city', 'Lviv', 'g:702550', [], SL, 'In 1946 a meeting under the control of the Soviet secret police was held here, and the Ukrainian Greek Catholic Church was outlawed.', *S('ugcc-diaspora', 'ugcc-diaspora', r'In 1946, its structures were outlawed in Ukraine')),
 # Western and Northern Europe
 ('rome', 'city', 'Rome', 'p:423025', [('Roma', 'it')], WE, 'The bishop of Rome is the pope of the Catholic Church. By tradition the tombs of Peter and Paul are here.', *CE(13, r'The fullest account of the Apostolic tombs', None)),
 ('monte-cassino', 'site', 'Monte Cassino', 'g:3173005', [('Abbazia di Montecassino', 'it')], WE, 'Benedict founded this monastery about 529.', *CE(1, r'Monte Cassino, founded by St\. Benedict himself about 529', 'Abbey')),
 ('canterbury', 'city', 'Canterbury', 'g:2653877', [], WE, 'Augustine, sent by Pope Gregory, converted the king of Kent here in 597.', *CE(3, r'converted the king and many thousands of Saxons in 597', 'Canterbury')),
 ('iona', 'island', 'Iona', 'g:2646069', [], WE, 'Columba, who came from Ireland, was abbot of this island. He died in 597.', *CE(4, r'Columba, Saint, Abbot [Oo][fp] Iona', 'Columba')),
 ('santiago-de-compostela', 'city', 'Santiago de Compostela', 'g:3109642', [], WE, 'Pilgrims come to the church of James the apostle. A tradition says that his body was brought here.', *CE(8, r'his body was translated to Compostela', 'James the Greater')),
 ('toledo', 'city', 'Toledo', 'p:266066', [('Toletum', 'la')], WE, 'The Mozarabic rite, the old rite of Christian Spain, is still celebrated in a chapel of the cathedral.', *S('mozarabic-toledo', 'mozarabic-toledo-mdpi', r'mass were occurring in the Mozarabic Chapel')),
 ('wittenberg', 'town', 'Wittenberg', 'g:7303020', [], WE, 'Martin Luther made his ninety-five theses public here on 31 October 1517.', *CE(13, r'he posted up on this church the ninety-five theses', 'Saxony')),
 ('geneva', 'city', 'Geneva', 'g:2660646', [], WE, 'John Calvin worked here and ordered the life of its church.', *S('moravian-history-de-schweinitz', 'historyofchurchk00desc', r'Calvin returned to Geneva')),
 ('trent', 'city', 'Trent', 'g:3165243', [('Trento', 'it')], WE, 'The Council of Trent met here from 1545 to 1563 and made laws for the Catholic Church.', *CE(1, r'Council of Trent \(1545-63\)', None)),
 ('torre-pellice', 'town', 'Torre Pellice', 'g:3165427', [], WE, 'This is a town of the Waldensian valleys in Piedmont.', *S('waldensian-church-in-piedmont', 'thewaldensianchu00willuoft', r'Torre Pellice')),
 ('herrnhut', 'town', 'Herrnhut', 'g:2905643', [], WE, 'The Moravian Church was renewed here in 1722. Count Zinzendorf wrote many of its hymns.', *S('moravian-liturgy-and-hymns', 'liturgyandhymns00unknuoft', r'Herrnhut, in Saxony, in 1722')),
 # Central Asia and China
 ('merv', 'ancient-city', 'Merv', 'p:961873', [('Ἀντιόχεια', 'grc')], CA, 'Merv had a metropolitan bishop of the Church of the East.', *S('saeki-nestorian-monument', 'nestorianmove00saekuoft', r'metropolitan of Maru or Merv')),
 ('kara-djigach', 'village', 'Kara-Djigach', 'g:1540673', [], CA, 'A graveyard of the Church of the East lies near this village. Two such graveyards of the region hold 630 studied gravestones of the years 1248 to 1345.', *S('semirechye-epitaphs', 'semirechye-630-epitaphs', r'One cemetery is situated outside of Kara-Djigach village')),
 ('xian', 'city', 'Xi\'an', 'g:1790630', [], CA, 'A stone tells that the monk Alopen came to this city from the West in 635 with the Christian scriptures. The city was then called Chang\'an.', *CE(3, r'Olopen arrived from Ta Ts.in at Ch.ang-ngan', 'China')),
 ('beijing', 'city', 'Beijing', 'g:1816670', [], CA, 'The Franciscan John of Montecorvino was made archbishop here in 1308, when the city was called Khanbaliq.', *CE(3, r'Archbishop of Cambaluc', 'China')),
 ('dunhuang', 'city', 'Dunhuang', 'g:1529531', [], CA, 'In 1908 Christian writings in Chinese were found here in a stone cave. One is a hymn to the Trinity.', *S('saeki-nestorian-monument', 'nestorianmove00saekuoft', r'the Tun-huang Stone Cave')),
 # India and Sri Lanka
 ('mylapore', 'town', 'Mylapore', 'g:1262327', [], I, 'The Thomas Christians hold that the apostle Thomas was buried here.', *CE(14, r'The Apostle.s tomb at Mylapur', 'Thomas Christians, Saint')),
 ('kottayam', 'town', 'Kottayam', 'g:1265911', [], I, 'The Knanaya Catholics have their diocese here.', *S('knanaya-christians', 'knanaya-mdpi', r'Catholic eparchy of Kottayam')),
 ('udayamperoor', 'town', 'Udayamperoor', 'g:11184323', [('Diamper', 'pt')], I, 'The Synod of Diamper of 1599 brought the Thomas Christians under the pope.', *CE(6, r'The special Synod of Diamper, held in 1599', 'Goa')),
 ('goa', 'town', 'Old Goa', 'g:11903108', [], I, 'A church of the apostle Thomas was built here to receive relics that were brought from Mylapore in 1560.', *CE(6, r'built to receive the relics of St\. Thomas', 'Goa')),
 ('serampore', 'town', 'Serampore', 'g:1256422', [('Shrīrāmpur', 'bn-Latn')], I, 'The Baptist missionary William Carey and his companions worked here under Danish protection.', *S('baptist-encyclopaedia', 'baptistencyclope01cathuoft', r'the Danish sovereign at Serampore, received Carey')),
 ('tharangambadi', 'town', 'Tharangambadi', 'g:1254904', [('Tranquebar', 'en')], I, 'The Lutheran missionaries Ziegenbalg and Plütschau came here in 1706, sent by the king of Denmark.', *S('dictionary-of-hymnology', 'bub_gb_I-0sAAAAYAAJ', r'Tranquebar, began their labours among the Tamils')),
 ('cuttack', 'city', 'Cuttack', 'g:1273780', [], I, 'This was the centre of the Baptist church in Odisha in the nineteenth century, with schools for boys and girls.', *S('baptist-women-in-orissa', 'orissa-baptist-women-mdpi', r'Church life was centred in Cuttack')),
 # Japan and Korea
 ('kagoshima', 'city', 'Kagoshima', 'g:1860827', [], J, 'Francis Xavier and his companions landed here on 15 August 1549.', *CE(6, r'Kagoshima in Japan, 15 Aug\., 1549', 'Francis Xavier')),
 ('nagasaki', 'city', 'Nagasaki', 'g:1856177', [], J, 'Christians kept their faith in hiding here and in the villages around while it was forbidden, until 1873.', *S('kirishitan-villages', 'kirishitan-villages-mdpi', r'thousands of Christians were found in hiding in Nagasaki')),
 ('seoul', 'city', 'Seoul', 'g:1835848', [], J, 'The missionary Horace G. Underwood had his home here and worked with the first Korean Protestants.', *S('underwood-of-korea', 'underwoodofkorea00unde', r'View of Seoul, Showing Dr\. Underwood.s Home')),
 ('pyongyang', 'city', 'Pyongyang', 'g:1871859', [], J, 'The city church had 1,153 members and catechumens in the first years of the twentieth century.', *S('fifteen-years-among-the-top-knots', 'fifteenyearsamon1908unde', r'Pyeng Yang city church 1,153 members')),
 # Southeast Asia
 ('cebu', 'city', 'Cebu', 'g:1717512', [], SE, 'The Catholic Encyclopedia calls Cebu the birthplace of Christianity in the Philippines.', *CE(3, r'birthplace of the Christian religion in the Philippine Islands', 'Cebú')),
 ('manila', 'city', 'Manila', 'g:1701668', [], SE, 'Iglesia ni Cristo began here on 27 July 1914.', *S('iglesia-ni-cristo-in-greece', 'inc-filipinas-greece-mdpi', r'Filipino church founded in Manila on the 27th of July, 1914')),
 ('tarutung', 'town', 'Tarutung', 'g:1213504', [], SE, 'The head office of the Batak Protestant church, HKBP, is at Pearaja in Tarutung.', *S('hkbp-architecture', 'hkbp-architecture-dunamis', r'Tarutung: Kantor Pusat HKBP')),
 ('malacca', 'city', 'Malacca', 'g:1734759', [('Melaka', 'ms')], SE, 'Francis Xavier wrote from here on 20 June 1549, on his way to Japan.', *CE(6, r'In a letter from Malacca, dated 20 June, 1549', 'Fernandez, Juan')),
 # Latin America and the Caribbean
 ('guadalupe-tepeyac', 'site', 'Basilica of Guadalupe', 'g:13450449', [('Basílica de Guadalupe', 'es')], LA, 'Catholics hold that Mary appeared near here in 1531.', *CE(15, r'the apparition of Our Lady of Guadalupe in 1531', None)),
 ('santo-domingo', 'city', 'Santo Domingo', 'g:3492908', [], LA, 'One of the first three dioceses of the Americas was set up here on 8 August 1511.', *CE(13, r'Santo Domingo, Archdiocese of \(Sancti Domi', 'Santo Domingo')),
 ('valparaiso', 'city', 'Valparaíso', 'g:3868626', [], LA, 'The Pentecostal movement of Chile began here in 1909.', *S('pentecostal-magazines-chile', 'orellana-gaona-2024', r'forma espontánea en Valparaíso, durante el año 1909')),
 ('watt-town', 'village', 'Watt Town', 'g:3488100', [], LA, 'Revival churches of Jamaica gather here four times a year, starting on the first Thursday of March.', *S('watt-town-pilgrimage', 'watt-town-pilgrimage', r'quarterly Revival gatherings have taken place at the site')),
 # North America
 ('philadelphia', 'city', 'Philadelphia', 'g:4560349', [], NA, 'Richard Allen consecrated the first Bethel church here. The African Methodist Episcopal Church grew from it.', *S('payne-history-of-the-ame-church', 'historyofafrican00payn', r'Bishop Allen Consecrates the First Bethel')),
 ('savannah', 'city', 'Savannah', 'g:4221552', [], NA, 'Andrew Bryan organised one of the first Black churches of the United States here in 1788.', *S('du-bois-negro-church', 'negrochurchrepor00dubo', r'in 1788 at Savannah, Ga\., by Rev\. Andrew Bryan')),
 ('los-angeles', 'city', 'Los Angeles', 'g:5368361', [], NA, 'A prayer meeting of Black Christians here in April 1906 led to the Apostolic Faith Mission at 312 Azusa Street.', *S('gift-of-tongues-1909', 'jstor-3155190', r'312 Azusa Street')),
 ('salt-lake-city', 'city', 'Salt Lake City', 'g:5780993', [], NA, 'The Church of Jesus Christ of Latter-day Saints built a temple here.', *S('roberts-history-of-the-church', 'historyofchurcho02robe', r'world-famed temple in Salt Lake City')),
 ('sitka', 'town', 'Sitka', 'g:5557293', [], NA, 'The Russians founded this town in 1804 as New Archangel. The Orthodox mission in Alaska had begun ten years before.', *CE(6, r'the fort and city of New Archangel \(now Sitka\)', None)),
 ('bethlehem-pennsylvania', 'city', 'Bethlehem, Pennsylvania', 'g:5180225', [], NA, 'The Moravian Church in America held its synods here.', *S('moravian-manual', 'moravianmanualco00desc_0', r'Provincial Synod, held at Bethlehem')),
 # sub-Saharan Africa
 ('nkamba', 'village', 'Nkamba', 'g:8328088', [], AF, 'Simon Kimbangu, with whom the Kimbanguist church began, was born here.', *S('kimbanguist-europe', 'kimbanguist-europe-scielo', r'nascido em Nkamba')),
 ('abeokuta', 'city', 'Abeokuta', 'g:2352947', [], AF, 'Henry Townsend and Samuel Crowther came here in 1845 for the Church Missionary Society. Crowther later became an Anglican bishop.', *S('african-missionary-heroes', 'africanmissiona00kummgoog', r'in 1845 these two arrived in Abeokuta')),
 ('ilesa', 'city', 'Ilesa', 'g:2337704', [], AF, 'The revival of 1930 at Oke Ooye, led by Joseph Ayo Babalola, took place here. The Christ Apostolic Church grew from it.', *S('christ-apostolic-prayer-mountains', 'cac-prayer-mountains-mdpi', r'great revival of 1930')),
 ('namirembe', 'site', 'Namirembe', 'g:228174', [], AF, 'Alfred Tucker, the Anglican bishop, had his church at Namirembe in 1893.', *S('portal-uganda-1893', 'britishmissionto00portuoft', r'Bishop Tucker outside his Church at Namirembe')),
 ('akropong', 'town', 'Akropong', 'g:2305027', [], AF, 'Andreas Riis of the Basel Mission founded a station here in 1835.', *S('basel-mission-gold-coast', 'baselmissionongo00scho', r'Akropong, the capital of Aquapim, established by Rev\. A\. Riis in 1835')),
 ('lovedale', 'village', 'Lovedale', 'g:981726', [], AF, 'A mission school opened here in 1841 with eleven African and nine European pupils.', *S('lovedale-institution', 'lovedalemissiona00stew', r'Lovedale, which was founded in 1841')),
 ('bethelsdorp', 'village', 'Bethelsdorp', 'g:1019721', [], AF, 'The London Missionary Society moved its Khoikhoi mission here after 1802.', *S('brief-history-of-missions', 'briefhistoryofmi00worl', r'this was removed to Bethelsdorp')),
 ('moria-limpopo', 'village', 'Moria', 'g:973863', [], AF, 'Engenas Lekganyane bought a farm here in 1930. It is the place of pilgrimage of the Zion Christian Church.', *S('zionism-and-scripture', 'zionism-scriptura-resane', r'named it Moria')),
 ('ekuphakameni', 'village', 'Ekuphakameni', None, [], AF, 'This was the village of Isaiah Shembe, who founded the Nazareth Baptist Church.', *S('shembe-hymns', 'shembe-hymns-literator', r'Isaiah Shembe.s Ekuphakameni')),
 # Oceania
 ('norfolk-island', 'island', 'Norfolk Island', 'g:2155116', [], O, 'The Melanesian Mission moved its school here in 1867.', *S('armstrong-melanesian-mission', 'historyofmelanes00arms', r'1867 S\. Barnabas, Norfolk Island')),
 ('nukualofa', 'town', 'Nuku\'alofa', 'g:4032402', [], O, 'A church stood on the hill of Nuku\'alofa in the middle of the nineteenth century, a few decades after the first missionaries came to Tonga.', *S('farmer-tonga', 'tongafriendlyisl00farm', r'mount of Nukualofa')),
 ('tahiti', 'island', 'Tahiti', 'g:4033649', [], O, 'The mission ship Duff landed four ministers and fourteen others here.', *S('farmer-tonga', 'tongafriendlyisl00farm', r'were landed at Tahiti')),
 ('new-norcia', 'town', 'New Norcia', 'g:2064760', [], O, 'A Benedictine abbey stands here in Western Australia.', *CE(1, r'West Australia the abbey of New Norcia', 'Abbey')),
 ('malua', 'village', 'Malua', 'g:4035234', [], O, 'The London Missionary Society had a school here that trained church workers for Samoa.', *S('dyson-samoan-methodism', 'mystorysamoanme00dysogoog', r'institution of the London Society at Malua')),
 ('kwato', 'island', 'Kwato', 'g:2133081', [], O, 'The Kwato Church of Papua New Guinea carries the name of this island.', *S('religious-freedom-report-2023', 'us-state-department-irf-2023-countries', r'Kwato Church', 'Papua New Guinea')),
 # diasporas
 ('san-lazzaro-degli-armeni', 'island', 'San Lazzaro degli Armeni', 'g:7910519', [], D, 'Armenian monks, the Mekhitarists, have a monastery on this island near Venice. In 1836 they printed works of Ephrem the Syrian in Armenian.', *S('hill-diatessaron', 'adissertationont00hilluoft', r'Mechitarist Fathers at the Armenian monastery of S\. Lazzaro')),
 ('berlin', 'city', 'Berlin', 'g:2950159', [], D, 'Refugees from Eritrea keep an Eritrean Orthodox church here.', *S('eritrean-orthodox-berlin', 'eritrean-berlin', r'St\. Georgis Eritrean')),
 ('athens', 'city', 'Athens', 'g:264371', [], D, 'Filipino women who work in homes in Greece have a congregation of Iglesia ni Cristo here.', *S('iglesia-ni-cristo-in-greece', 'inc-filipinas-greece-mdpi', r'Athens')),
]


def pleiades():
    p = os.path.join(h.CACHE, 'raw/pleiades-places.csv.gz') if h.CACHE else os.path.join(h.SHARED, 'datasets/places/pleiades-places.csv.gz')
    return {r['id']: r for r in csv.DictReader(gzip.open(p, 'rt'))}


def geonames(ids):
    """The rows of the wanted numbers, read from the whole file once."""
    cached = os.path.join(h.CACHE, 'raw/geonames-chosen.tsv') if h.CACHE else ''
    if os.path.exists(cached):
        rows = {l.split('\t')[0]: l.rstrip('\n').split('\t') for l in open(cached)}
        if ids <= set(rows):
            return rows
    z = subprocess.Popen(['unzip', '-p', os.path.join(h.SHARED, 'datasets/places/geonames/allCountries.zip'), 'allCountries.txt'], stdout=subprocess.PIPE)
    rows = {}
    for b in z.stdout:
        n = b.split(b'\t', 1)[0].decode()
        if n in ids:
            rows[n] = b.decode().rstrip('\n').split('\t')
    if cached:
        with open(cached, 'w') as f:
            f.writelines('\t'.join(r) + '\n' for r in rows.values())
    return rows


def main():
    ple = pleiades()
    geo = geonames({p[3][2:] for p in P if p[3] and p[3].startswith('g:')})
    records, regions = [], {}
    for slug, kind, label, gaz, names, region, tie, *where in P:
        if tie is None:
            continue
        r = {'id': f'place/{slug}', 'kind': kind, 'label': label}
        src = []
        if gaz and gaz[0] == 'p':
            n = gaz[2:]; q = ple[n]
            point = [round(float(q['reprLat']), 5), round(float(q['reprLong']), 5)]
            src.append({'id': 'source/pleiades', 'line': 'datasets/places/pleiades-places.csv.gz', 'loc': n, 'url': f'https://pleiades.stoa.org/places/{n}'})
        elif gaz:
            n = gaz[2:]
            if n not in geo:
                h.fail(f'GeoNames has no {n} ({slug})')
            point = [float(geo[n][4]), float(geo[n][5])]
            src.append({'id': 'source/geonames', 'loc': n, 'url': f'https://www.geonames.org/{n}'})
        src.append(h.row(*where))
        t = len(src) - 1
        r['names'] = [{'t': a, 'lang': l, 's': 0} for a, l in names]
        if not r['names']:
            del r['names']
        s = {'tie': t}
        if gaz:
            r['geo'] = point
            s['geo'] = 0
        r['tie'] = tie
        if len(src) > 1:
            r['x'] = {'s': s}
        elif 'names' in r:
            for x in r['names']:
                del x['s']
        if any(x['id'] == 'source/shembe-hymns' for x in src):
            r['unfiled'] = 'The article names no version of the licence. Its pages are cited for facts only.'
        r['src'] = src
        # Every place stands with the religion as a whole; the churches, texts, feasts and objects name it from their side.
        r['rel'] = [['related_to', 'tradition/christianity', {'s': t}] if len(src) > 1 else ['related_to', 'tradition/christianity']]
        records.append(r)
        regions.setdefault(region, []).append(r['id'])
    h.write_sources(SOURCES(['pleiades', 'geonames'] + sorted({p[7][7:] for p in P if p[7]})))
    h.write_list('places', 'Places of Christianity in all sixteen regions of the must-have list, each with the sentence that ties it to the religion.', records)
    gaps = os.path.join(h.ROOT, 'schema/gaps.json')
    g = json.load(open(gaps))
    first = {W: ['place/antioch', 'place/edessa'], E: ['place/lalibela']}
    names = {'west-asia': W, 'egypt-nubia-the-horn': E, 'north-africa': N, 'the-caucasus': C, 'byzantium-and-the-balkans': B, 'the-slavic-world': SL, 'western-and-northern-europe': WE, 'central-asia-and-china': CA, 'india-and-sri-lanka': I, 'japan-and-korea': J, 'southeast-asia': SE, 'latin-america-and-the-caribbean': LA, 'north-america-with-indigenous-and-black-churches': NA, 'sub-saharan-africa': AF, 'oceania': O, 'diasporas': D}
    for w in g['wanted']:
        if w['id'].startswith('axis/regions/'):
            key = names[w['id'].split('/')[-1]]
            w['has'] = first.get(key, []) + regions[key]
    with open(gaps, 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')
    for k, v in regions.items():
        print(len(v), k)


main()
