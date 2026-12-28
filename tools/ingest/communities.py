"""R-04: the communities of the museum, for ingest/selected/communities.json.

A sentence of the museum's own is carried by words that are looked up in the harvested source before anything is written
(harvest.py). What a community says of itself stands in `said`, with that community as its owner. The names in a
community's own languages are the labels that Wikidata holds; nothing else is taken from there.

    MUSEUM_CACHE=<folder> python3 tools/ingest/communities.py
"""
import gzip, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harvest as h
from sources import SOURCES, CE, S

F = lambda words, part=None: S('fortescue-orthodox-eastern-church', 'orthodoxeasternc00fortuoft', words, part)
IRF = lambda words, land: S('religious-freedom-report-2023', 'us-state-department-irf-2023-countries', words, land)
EC = lambda words: CE(5, words, 'Eastern Churches')

T = []


def C(slug, kind, label, q, langs, parent, desc, where, *said, rel=(), inside=(), more=()):
    """One community. `said`: (kind of saying, owner or None, sentence, source). `rel`: (predicate, id, source or None)."""
    T.append(dict(slug=slug, kind=kind, label=label, q=q, langs=langs, parent=parent, desc=desc, where=where, said=said, rel=rel, inside=inside, more=more))


# ---- Eastern Orthodox
EO = 'eastern-orthodox-church'
C(EO, 'family', 'Eastern Orthodox Church', 'Q35032', ['el', 'ru', 'ar'], None,
  'A family of churches that each govern themselves. Adrian Fortescue listed sixteen of them in 1908.', F(r'16\. The Church of Hercegovina and Bosnia \(1880\)', 'contents'),
  ('taught', 'self', 'An Orthodox catechism from Athens calls the Church a community of people who share one faith in Jesus Christ and the same sacraments, under canonical bishops.', S('moschake-orthodox-catechism', 'catechismofortho00mosc', r'The Church is a community of men who are bound together by the same faith')), inside=['moschake-orthodox-catechism'])
C('ecumenical-patriarchate-of-constantinople', 'church', 'Ecumenical Patriarchate of Constantinople', 'Q211004', ['el', 'tr'], EO,
  'The church of the patriarch of Constantinople. In Fortescue’s list of 1908 it is the first of the Orthodox churches.', F(r'1\. The Political Situation and the Great Church', 'contents'),
  rel=[('seat_at', 'place/constantinople', None)])
C('greek-orthodox-patriarchate-of-alexandria', 'church', 'Greek Orthodox Patriarchate of Alexandria', 'Q251268', ['el', 'ar'], EO,
  'The Orthodox church of Egypt that is in communion with Constantinople. Fortescue’s book of 1908 gives it about thirty-seven thousand people.', F(r'Orthodox Patriarch of Alexandria has only a small flock'),
  ('told', 'self', 'The patriarch says that he is the successor of Mark. The Coptic pope says the same of himself.', F(r'claims, of course, to be St\. Mark.s successor')), rel=[('seat_at', 'place/alexandria', 0)])
C('greek-orthodox-patriarchate-of-antioch', 'church', 'Greek Orthodox Patriarchate of Antioch', 'Q=Antioch', ['ar', 'el'], EO,
  'The Orthodox patriarchate that bears the name of the old city of Antioch. Before the Council of Ephesus it covered a much larger land.', F(r'The Orthodox Church of Antioch is now only a shadow'), rel=[('related_to', 'place/antioch', 0)])
C('greek-orthodox-patriarchate-of-jerusalem', 'church', 'Greek Orthodox Patriarchate of Jerusalem', 'Q632602', ['el', 'ar'], EO,
  'Fortescue’s book of 1908 says that the patriarch lived beside the Church of the Holy Sepulchre. It says that the patriarchs were Greeks and the people were Arabs of Syria.', F(r'He lives by the Orthodox monastery of the Holy Sepulchre'), rel=[('seat_at', 'place/jerusalem', 0)])
C('russian-orthodox-church', 'church', 'Russian Orthodox Church', 'Q60995', ['ru'], EO,
  'The Russians date their conversion to the year 988.', F(r'The Russians date their conversion since the year 988'),
  ('record', None, 'In a poll of the Levada Center in May 2023, 72 percent of the people asked in Russia said that they were Orthodox Christians.', IRF(r'72 percent of respondents identified as Orthodox Christian', 'Russia')),
  rel=[('seat_at', 'place/moscow', None)])
C('serbian-orthodox-church', 'church', 'Serbian Orthodox Church', 'Q188814', ['sr'], EO,
  'The Orthodox church of the Serbs. The centre of an older Serbian church was Ipek. In 1879 the church of the new Serbian state became independent.', F(r'In 1810 a part of the lands occupied by Serbs became independent'))
C('romanian-orthodox-church', 'church', 'Romanian Orthodox Church', 'Q181901', ['ro'], EO,
  'The Orthodox church of Romania. Fortescue gives 1885 as the year of its independence.', F(r'15\. The Roumanian Church \(1885\)', 'contents'))
C('bulgarian-orthodox-church', 'church', 'Bulgarian Orthodox Church', 'Q242758', ['bg'], EO,
  'The Bulgarian church got a head of its own, the exarch, in 1870. When Fortescue wrote in 1908 it was still not in communion with Constantinople.', F(r'The question of the Bulgarian Church, still in schism'),
  ('record', None, 'In the census of 2021, 69.3 percent of the people of Bulgaria were Eastern Orthodox, most of them of this church.', IRF(r'69\.3 percent of the population are Eastern Orthodox Christian', 'Bulgaria')))
C('georgian-orthodox-church', 'church', 'Georgian Orthodox Church', 'Q192173', ['ka'], EO,
  'It had its own head, the katholikos of Tiflis, and its own worship in Georgian. In 1908 Fortescue wrote that it no longer existed as a church of its own.', F(r'The Church of Georgia under the Katholikos of Tiflis'),
  ('record', None, 'In the census of 2014 its members were 83.4 percent of the people of Georgia.', IRF(r'GOC members constitute 83\.4 percent of the population', 'Georgia')),
  ('record', None, 'A report on the year 2023 says that the laws of Georgia give this church rights that no other has.', IRF(r'Laws and policies grant the GOC unique privileges', 'Georgia')),
 )
C('church-of-cyprus', 'church', 'Church of Cyprus', 'Q59776', ['el'], EO,
  'The bishops of Cyprus say that their church comes from the apostle Barnabas. The Council of Ephesus recognised it as independent of Antioch.', F(r'the Cypriote bishops, on the strength of their succession from St\. Barnabas'),
  rel=[('related_to', 'place/ephesus', 0)])
C('church-of-greece', 'church', 'Church of Greece', 'Q59778', ['el'], EO,
  'When the Greeks fought for their own state, they declared their church free from the patriarch of Constantinople.', F(r'the Greeks declared their Church free from the Patriarch of Constantinople'),
  rel=[('related_to', 'tradition/ecumenical-patriarchate-of-constantinople', 0)])
C('orthodox-autocephalous-church-of-albania', 'church', 'Orthodox Autocephalous Church of Albania', 'Q323819', ['sq'], EO,
  'The state of Albania has agreements with five religious groups. This church is one of them.', IRF(r'Albanian Autocephalous Orthodox Church \(AOC\)', 'Albania'))
C('polish-orthodox-church', 'church', 'Polish Orthodox Church', 'Q463406', ['pl'], EO,
  'The second largest religious group in Poland, with about half a million members (report of 2023).', IRF(r'Polish Orthodox Church, with approximately a half million members', 'Poland'))
C('orthodox-church-of-the-czech-lands-and-slovakia', 'church', 'Orthodox Church of the Czech Lands and Slovakia', 'Q475683', ['cs', 'sk'], EO,
  'In 1951 its head asked the church of Cyprus to recognise its independence. The patriarch of Moscow supported him.', S('czech-autocephaly', 'czech-autocephaly-cyprus', r'recognition of Czechoslovak autocephaly by the Cypriot Church in 1951'))
C('orthodox-church-of-ukraine', 'church', 'Orthodox Church of Ukraine', 'Q59493657', ['uk'], EO,
  'The Ecumenical Patriarch gave this church a decree of independence in 2019. The Russian Orthodox Church does not recognise it.', IRF(r'the OCU was granted a tomos \(decree\) of Autocephaly', 'Ukraine'),
  ('record', None, 'In a poll of 2023, 42.2 percent of the people asked in Ukraine said that they belonged to this church.', IRF(r'42\.2 percent OCU', 'Ukraine')),
  rel=[('received_from', 'tradition/ecumenical-patriarchate-of-constantinople', 0, 'evidence')])
C('ukrainian-orthodox-church', 'church', 'Ukrainian Orthodox Church', 'Q752474', ['uk'], EO,
  'An Orthodox church of Ukraine that was tied to the patriarchate of Moscow. A draft law of 2023 speaks of groups that are still under the Russian church.', IRF(r'which stated it had severed ties with the Moscow Patriarchate in 2022', 'Ukraine'),
  ('told', 'self', 'The church says that it left the patriarchate of Moscow in 2022.', IRF(r'which stated it had severed ties with the Moscow Patriarchate in 2022', 'Ukraine')),
  ('record', None, 'In a poll of 2023, 5.6 percent of the people asked in Ukraine said that they belonged to this church.', IRF(r'5\.6 percent UOC', 'Ukraine')),
 )
C('finnish-orthodox-church', 'church', 'Finnish Orthodox Church', 'Q752470', ['fi'], EO,
  'About 1.1 percent of the people of Finland belong to this church.', IRF(r'1\.1 percent to the Finnish Orthodox Church', 'Finland'))
C('estonian-apostolic-orthodox-church', 'church', 'Estonian Apostolic Orthodox Church', 'Q744826', ['et'], EO,
  'One of the two Orthodox churches of Estonia. In the census of 2021, 2.3 percent of the people named it.', IRF(r'2\.3 percent to the AEOC', 'Estonia'))
C('estonian-orthodox-church-of-the-moscow-patriarchate', 'church', 'Estonian Orthodox Church of the Moscow Patriarchate', 'Q2356956', ['et', 'ru'], EO,
  'One of the two Orthodox churches of Estonia. In the census of 2021, 13.9 percent of the people named it.', IRF(r'13\.9 percent of the population belong to the EOCMP', 'Estonia'))
C('orthodox-church-in-japan', 'church', 'Orthodox Church in Japan', 'Q=Japan', ['ja'], EO,
  'It began with a mission of the Russian church. Fortescue’s book of 1908 says that a Russian bishop in Tokyo had twenty-five thousand converts.', F(r'governs twentyfive thousand Orthodox converts'),
  rel=[('received_from', 'tradition/russian-orthodox-church', 0, 'evidence')])
C('orthodox-church-in-america', 'church', 'Orthodox Church in America', 'Q694002', ['en'], EO,
  'It began as a mission of the Russian church. Fortescue’s book of 1908 says that the Russian bishop of Alaska lived in San Francisco.', F(r'the Bishop of Alaska, who resides at San Francisco'),
  rel=[('received_from', 'tradition/russian-orthodox-church', 0, 'evidence'), ('related_to', 'place/sitka', None)])
C('old-believers', 'movement', 'Old Believers', 'Q223710', ['ru'], EO,
  'In the seventeenth century Patriarch Nikon of Moscow changed the Russian books of worship. The people who kept the old books are called Old Believers.', F(r'The Raskol schism began in the 17th century when Nikon'),
  rel=[('parted_from', 'tradition/russian-orthodox-church', 0, 'evidence'), ('related_to', 'place/bila-krynytsia', None)])
C('monks-of-mount-athos', 'community', 'Monks of Mount Athos', None, [], EO,
  'Monks live in twenty-one monasteries on this mountain, by a book of 1902. The book says that women may not enter.', S('hore-orthodox-church', 'studentshistoryo00hore', r'with its twenty-one establishments'), rel=[('seat_at', 'place/mount-athos', None)])
C('church-of-sinai', 'church', 'Church of Sinai', None, [], EO,
  'Its archbishop is the head of the monks of Mount Sinai. Fortescue wrote in 1908 that this church of a handful of monks stands on the same plane as the church of Russia.', F(r'Mount Sinai is recognized as an independent Church'),
  rel=[('seat_at', 'place/saint-catherines-monastery-sinai', None)])

# ---- Oriental Orthodox
OO = 'oriental-orthodox-churches'
C(OO, 'family', 'Oriental Orthodox Churches', 'Q49377', ['ar'], None,
  'A family of churches of Egypt, Ethiopia, Syria, Armenia and India. They accept three general councils: Nicaea, Constantinople and Ephesus. They do not accept the council of Chalcedon.', S('anglican-oriental-orthodox-2022', 'anglican-oriental-orthodox-councils-2022', r'tal Orthodox Churches accept three Ecumenical Councils only'),
  rel=[('related_to', 'place/chalcedon', None)])
C('coptic-orthodox-church', 'church', 'Coptic Orthodox Church', 'Q198998', ['ar', 'cop'], OO,
  'The church of most Christians in Egypt.', IRF(r'Approximately 90 percent of Christians belong to the Coptic Orthodox Church', 'Egypt'),
  ('record', None, 'In April 2023 the pope of this church estimated that 15 million Copts live in Egypt.', IRF(r'Pope Tawadros estimated that 15 million Copts live in the country', 'Egypt')),
  ('told', 'self', 'The evangelist Mark sowed the seed of the church in Egypt.', S('butler-coptic-churches', 'ancientcopticchu01butliala', r'seed sown by St\. Mark')),
  rel=[('related_to', 'place/wadi-al-natrun', None), ('related_to', 'place/alexandria', None)])
C('eritrean-orthodox-tewahedo-church', 'church', 'Eritrean Orthodox Tewahedo Church', 'Q844083', ['ti'], OO,
  'Most Christians of Eritrea belong to this church.', IRF(r'The Christian population is predominantly Eritrean Orthodox', 'Eritrea'),
  ('record', None, 'A parish in Berlin had to go through a long process before it received its tabot from the main church in Asmara.', S('eritrean-orthodox-berlin', 'eritrean-berlin', r'to receive a tabot from the main church in Asmara')),
  rel=[('seat_at', 'place/asmara', 1)])
C('armenian-apostolic-church', 'church', 'Armenian Apostolic Church', 'Q683724', ['hy'], OO,
  'The church of the Armenians. Its patriarchal seat went back to Etchmiadzin in 1441.', S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'patriarchal seat reverted once more to Etchmiadzin'),
  ('told', 'self', 'The church names the apostles Thaddeus and Bartholomew as its founders.', S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'acknowledges as original founders the apostles St\. Thaddeus and St\. Bartholomew')),
  ('record', None, 'In the census of 2022, about 97.5 percent of the people of Armenia named this church.', IRF(r'97\.5 percent of the population identify as Armenian Apostolic', 'Armenia')),
  rel=[('seat_at', 'place/etchmiadzin', 0), ('related_to', 'place/dvin', None), ('related_to', 'place/ani', None)], inside=['ormanian-church-of-armenia'])
C('armenian-catholicosate-of-cilicia', 'church', 'Armenian Catholicosate of the Great House of Cilicia', 'Q693678', ['hy', 'ar'], OO,
  'A seat of the Armenian Church. The Armenian patriarchs lived at Sis in Cilicia from 1293 to 1441. Then the main seat went back to Etchmiadzin.', S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'Afterwards they settled at Sis, the capital of the kingdom of Cilicia'),
  rel=[('related_to', 'tradition/armenian-apostolic-church', 0)])
C('syriac-orthodox-church', 'church', 'Syriac Orthodox Church', 'Q210540', ['syc', 'ar'], OO,
  'Older books call its members Jacobites, after Jacob Baradaeus, who organised the church in the sixth century.', CE(8, r'Jacob Barad.{1,4}us, the organizer of the Jacobite Church'),
  rel=[('related_to', 'place/antioch', None), ('seat_at', 'place/dayr-al-zafaran', None)])
C('malankara-orthodox-syrian-church', 'church', 'Malankara Orthodox Syrian Church', 'Q532662', ['ml'], OO,
  'An Oriental Orthodox church of India. It sends its own members to the talks with the Anglicans.', S('anglican-oriental-orthodox-2022', 'anglican-oriental-orthodox-councils-2022', r'Malankara Orthodox Syrian Church His Eminence'),
 )
C('jacobite-syrian-christian-church', 'church', 'Jacobite Syrian Christian Church', 'Q1077454', ['ml'], None,
  'A church of the Thomas Christians of southern India. Some of the Knanaya Christians belong to it, others are Catholics.', S('knanaya-christians', 'knanaya-mdpi', r'whose overall population \(Catholic and Jacobite subgroups combined\)'),
  rel=[('related_to', 'tradition/knanaya-christians', 0)])

# ---- Church of the East
CoE = 'church-of-the-east'
C(CoE, 'church', 'Church of the East', 'Q989799', ['syc'], None,
  'A Syriac church that grew east of the Roman empire. Its communities reached Socotra, Malabar and China. Older books call it Nestorian.', CE(14, r'the Christianity of Socotra, such as it was'),
  rel=[('seat_at', 'place/ctesiphon', None), ('related_to', 'place/nisibis', None), ('related_to', 'place/merv', None)])
C('assyrian-church-of-the-east', 'church', 'Assyrian Church of the East', 'Q203179', ['syc', 'ar'], CoE,
  'Nearly one in five Christians of Iraq belongs to this church.', IRF(r'nearly 20 percent are members of the Assyrian Church of the East', 'Iraq'),
  ('taught', 'self', 'The catechism of the church says that its ancient list has 22 books of the New Testament.', S('assyrian-church-catechism', 'assyrian-church-catechism-vol1-2025.pdf', r'ancient list contains 22 New Testament books')), inside=['assyrian-church-catechism'])
C('church-of-the-east-in-china', 'community', 'Church of the East in China', 'Q13417194', ['zh'], CoE,
  'A stone at Xi’an tells that Olopen came to the Chinese capital in 635 and that the emperor had a minister receive him.', CE(3, r'Olopen arrived from Ta Ts.in at Ch.ang-ngan in the ninth year', 'China'),
  ('record', None, 'The stone dates itself to the year 781.', S('holm-nestorian-monument', 'nestorianmonume00holmgoog', r'of the Tang dynasty \(A\. ?D\. 781\)')),
  rel=[('related_to', 'place/xian', None), ('related_to', 'place/dunhuang', None)])
C('church-of-the-east-in-central-asia', 'community', 'Church of the East in Central Asia', None, [], CoE,
  'Hundreds of gravestones in what is now Kyrgyzstan name men, women and children of this community between 1248 and 1345.', S('semirechye-epitaphs', 'semirechye-630-epitaphs', r'circa 1248.1345'),
  rel=[('related_to', 'place/kara-djigach', None)])
C('knanaya-christians', 'community', 'Knanaya Christians', None, [], None,
  'A community among the Thomas Christians of southern India whose members marry within the group. They tell that Thomas of Cana led their first families from Persia to Malabar.', S('knanaya-christians', 'knanaya-mdpi', r'represent a distinct endogamous group within the wider community of Saint Thomas Christians'),
  rel=[('related_to', 'place/kottayam', None)])

# ---- Eastern Catholic
EK = 'eastern-catholic-churches'
C(EK, 'family', 'Eastern Catholic Churches', 'Q49376', [], 'catholic-church',
  'Churches of the East that are in communion with the pope and keep their own rites and leaders. Older books call them Uniat.', EC(r'a Christian of any Eastern rite in union with the pope'))
C('maronite-church', 'church', 'Maronite Church', 'Q64900', ['ar', 'syc'], EK,
  'The largest Christian group of Lebanon, with 52.5 percent of its Christians (report of 2023).', IRF(r'Maronite Catholics are the largest Christian group', 'Lebanon'),
  ('told', 'self', 'The Maronites say that they always kept the communion with Rome.', EC(r'The Maronites think they have, but they are mistaken')),
  ('found', None, 'The Catholic Encyclopedia of 1909 answers that they are mistaken in this.', EC(r'The Maronites think they have, but they are mistaken')))
C('melkite-greek-catholic-church', 'church', 'Melkite Greek Catholic Church', 'Q64885', ['ar', 'el'], EK,
  'In 1724 the patriarchate of Antioch parted into two lines. Cyril VI began the line that is in communion with Rome.', CE(10, r'with him begins the line of Melchite patriarchs in the new sense', 'Melchites'),
  rel=[('parted_from', 'tradition/greek-orthodox-patriarchate-of-antioch', 0, 'evidence')])
C('chaldean-catholic-church', 'church', 'Chaldean Catholic Church', 'Q64868', ['ar', 'syc'], EK,
  'About two thirds of the Christians of Iraq belong to this church.', IRF(r'67 percent of Christians are Chaldean Catholics', 'Iraq'),
  rel=[('related_to', 'place/alqosh', None)])
C('syriac-catholic-church', 'church', 'Syriac Catholic Church', 'Q755970', ['ar', 'syc'], EK,
  'In 1781 the Syriac Orthodox chose Ignatius Giarve, who joined Rome. The other bishops chose another patriarch. Since then there have been two lines.', CE(11, r'In 1781 Ignatius Giarve, Jacobite Bishop of Aleppo, was elected canonically Patriarch of Antioch', 'Patriarch'),
  rel=[('parted_from', 'tradition/syriac-orthodox-church', 0, 'evidence')])
C('armenian-catholic-church', 'church', 'Armenian Catholic Church', 'Q64842', ['hy'], EK,
  'Armenians in communion with the pope. The Catholic Encyclopedia of 1909 says that their patriarch always takes the name Peter.', EC(r'He always takes the name Peter'),
  rel=[('related_to', 'place/san-lazzaro-degli-armeni', None)])
C('coptic-catholic-church', 'church', 'Coptic Catholic Church', 'Q49378', ['ar'], EK,
  'Copts in communion with the pope. Pope Leo XIII set up their patriarchate again in 1895.', EC(r'Leo XIII in 1895 restored the Uniat patriarchate'),
 )
C('ethiopian-catholic-church', 'church', 'Ethiopian Catholic Church', 'Q64849', ['am'], EK,
  'Latin missionaries built up a church of the Ethiopian rite in communion with Rome. Around 1909 its bishop lived at Keren.', EC(r'They have an Apostolic vicar at Keren'))
C('eritrean-catholic-church', 'church', 'Eritrean Catholic Church', 'Q18813575', ['ti'], EK,
  'The Eastern Catholic church of Eritrea. Around 1909 the bishop for Ethiopia and Eritrea together lived at Keren.', EC(r'They have an Apostolic vicar at Keren'))
C('syro-malabar-church', 'church', 'Syro-Malabar Church', 'Q64871', ['ml'], EK,
  'Thomas Christians of India in communion with the pope. The Synod of Diamper of 1599 changed their old books of prayer.', CE(14, r'the revision was authorized by the Synod of Diamper in 1599'),
  rel=[('related_to', 'place/udayamperoor', 0)])
C('syro-malankara-catholic-church', 'church', 'Syro-Malankara Catholic Church', 'Q256178', ['ml'], EK,
  'The church keeps 20 September as the day of its reunion with Rome in 1930.', S('syro-malankara-lectionary', 'syro-malankara-lectionary-2025-2026.pdf', r'The Syro-Malankara Re-union Day \(1930\)'))
C('ukrainian-greek-catholic-church', 'church', 'Ukrainian Greek Catholic Church', 'Q472189', ['uk'], EK,
  'In 1596 the Synod of Brest made a union between Rome and the Ruthenians, who then lived under Poland.', CE(11, r'the Synod of Brest \(1596\) had brought about union between its inhabitants and Rome', 'Nikon'),
  rel=[('related_to', 'place/lviv', None)])
C('romanian-greek-catholic-church', 'church', 'Romanian Greek Catholic Church', 'Q856349', ['ro'], EK,
  'Romanians in communion with the pope. The communist state outlawed this church in 1948.', S('romanian-greek-catholic-synods', 'romanian-gc-synodality', r'having been outlawed since 1948'))

# ---- Catholic
C('catholic-church', 'church', 'Catholic Church', 'Q9592', ['la', 'it', 'es', 'pt', 'fr'], None,
  'The church that is in communion with the pope, the bishop of Rome. It holds the Latin church and the Eastern Catholic churches together.', EC(r'tlie authority of the pope as visible head|the authority of the pope as visible head|authority of the pope as visible head'),
  rel=[('seat_at', 'place/rome', None), ('related_to', 'place/trent', None)], inside=[])
LC = 'latin-church'
C(LC, 'church', 'Latin Church', 'Q597526', ['la'], 'catholic-church',
  'The western part of the Catholic Church. The Catholic Encyclopedia calls the pope the patriarch of the West too.', EC(r'pope.s position as patriarch of the West'), rel=[('seat_at', 'place/rome', None)])
C('benedictines', 'order', 'Benedictines', 'Q131132', ['la'], 'catholic-church',
  'Monks who live by the Rule of Benedict. Monte Cassino in Italy is their great monastery.', CE(1, r'the Benedictine monks whose great monastery of Monte Cassino'),
  rel=[('related_to', 'place/monte-cassino', 0), ('related_to', 'place/new-norcia', None)], inside=[])
C('franciscans', 'order', 'Franciscans', 'Q165005', ['la', 'it'], 'catholic-church',
  'The order that Francis of Assisi founded. He was born in 1181 or 1182 and died in 1226.', CE(6, r'Francis of Assisi, Saint, founder of the Franciscan Order', 'Francis of Assisi'))
C('poor-clares', 'order', 'Poor Clares', 'Q733658', ['la'], 'catholic-church',
  'Women who follow Francis of Assisi. Clare founded this order in 1212 under his direction.', CE(11, r'St\. Clare founded in 1212 the Second Order of Franciscans'), rel=[('related_to', 'tradition/franciscans', 0)])
C('dominicans', 'order', 'Dominicans', 'Q131479', ['la'], 'catholic-church', 'The Order of Preachers. Dominic, who was born in Castile and died in 1221, founded it.', CE(5, r'Dominic, Saint, founder of the Order of Preachers', 'Dominic'))
C('jesuits', 'order', 'Society of Jesus', 'Q36380', ['la'], 'catholic-church',
  'Ignatius Loyola was the first general of this order, from 1541 to 1556. When he died it had provinces in Italy, Spain, Germany, France, Portugal, India and Brazil.', CE(14, r'St\. Ignatius Loyola \(q\. v\.\), 19 April, 1541', 'Society of Jesus'))
C('mozarabic-christians-of-toledo', 'community', 'Mozarabic community of Toledo', None, [], 'catholic-church',
  'Christians who keep the old rite of Spain. It is still celebrated in a chapel of the cathedral of Toledo.', S('mozarabic-toledo', 'mozarabic-toledo-mdpi', r'mass were occurring in the Mozarabic Chapel'), rel=[('seat_at', 'place/toledo', 0)])
C('ambrosian-church-of-milan', 'community', 'Ambrosian church of Milan', None, [], 'catholic-church',
  'The Catholic Encyclopedia of 1907 says that the church of Milan keeps its own liturgy, named after its bishop Ambrose. No direct evidence shows that he wrote it.', CE(1, r'There is no direct evidence that the Rite was in any way', 'Ambrosian Liturgy and Rite'))
C('old-catholic-churches', 'family', 'Old Catholic Churches', 'Q=OldCath', ['de', 'nl'], None,
  'In September 1870 nearly 1,400 Germans declared that they rejected the dogma that the pope cannot err. They called it an innovation. The Old Catholic churches grew from this.', CE(11, r'nearly 1400 Germans issued, in September, 1870, a declaration', 'Old Catholics'),
  rel=[('parted_from', 'tradition/catholic-church', 0, 'evidence')])

# ---- Before the Reformation
C('waldensians', 'church', 'Waldensians', 'Q201620', ['it', 'fr'], None,
  'A movement that began in the second half of the twelfth century and lives on today. It was called the Poor Men of Lyons and took its name from its founder, Waldes.', CE(15, r'The name was derived from Waldes their founder', 'Waldenses'),
  ('told', 'self', 'Some Waldensians told that the apostle Paul founded their first churches on his way to Spain.', CE(15, r'some Waldenses claimed for their churches', 'Waldenses')),
  rel=[('related_to', 'place/torre-pellice', None)])
C('lollards', 'movement', 'Lollards', 'Q731652', ['en'], None, 'People in England who followed the teaching of John Wyclif.', CE(4, r'attempts to repress the Lollards'))
C('hussites', 'movement', 'Hussites', 'Q131372', ['cs'], None, 'Followers of Jan Hus in Bohemia. A history of the Moravian Church counts their time from his death in 1415 to 1457.', S('moravian-history-de-schweinitz', 'historyofchurchk00desc', r'The History of the Hussites'), rel=[('related_to', 'place/prague', None)])
C('moravian-church', 'church', 'Moravian Church', 'Q159318', ['cs', 'de'], None,
  'The Unity of the Brethren. Followers of Jan Hus founded it in Bohemia. Its followers came from Bohemia and Moravia.', S('moravian-history-de-schweinitz', 'historyofchurchk00desc', r'coming of the Unitas Fratrum whicli was founded by his followers'),
  ('taught', 'self', 'A minister declares at the ordination that the Bible is the only rule of faith and conduct.', S('moravian-manual', 'moravianmanualco00desc_0', r'the Holy Scriptures a,s the only rule of faith')),
  rel=[('grew_from', 'tradition/hussites', 0, 'evidence'), ('related_to', 'place/herrnhut', None), ('related_to', 'place/kunvald', None), ('related_to', 'place/bethlehem-pennsylvania', None)],
  inside=['moravian-history-de-schweinitz', 'moravian-manual', 'moravian-liturgy-and-hymns'])

# ---- Lutheran
LU = 'lutheran-churches'
C(LU, 'family', 'Lutheran Churches', 'Q75809', ['de'], None,
  'Churches that hold the Augsburg Confession and the other texts of the Book of Concord.', S('book-of-concord', 'thebookofconcord00unknuoft', r'Augsburg Confession'),
  ('taught', 'self', 'The confession teaches that the church is the congregation of saints.', S('book-of-concord', 'thebookofconcord00unknuoft', r'the Church is the congregation of saints')),
  rel=[('related_to', 'place/wittenberg', None)], inside=['book-of-concord'])
C('evangelical-church-in-germany', 'church', 'Evangelical Church in Germany', None, [], None,
  'A union of Lutheran, Reformed and United regional churches. By figures of 2022 about 23 percent of the people of Germany belonged to it.', IRF(r'23 percent belongs to the Evangelical Church in Germany', 'Germany'),
  rel=[('related_to', 'tradition/lutheran-churches', 0), ('related_to', 'tradition/reformed-churches', 0)])
C('church-of-sweden', 'church', 'Church of Sweden', 'Q749243', ['sv'], LU,
  'It came under the influence of the Lutheran Reformation in the sixteenth century.', S('swedish-rite', 'swedishritetrans00luthuoft', r'The Church of Sweden came under the influence of the Lutheran Reformation in the sixteenth century'),
  ('record', None, 'The church counts about 53 percent of the citizens of Sweden as members (report of 2023).', IRF(r'approximately 53 percent of citizens are members', 'Sweden')))
C('evangelical-lutheran-church-in-tanzania', 'church', 'Evangelical Lutheran Church in Tanzania', 'Q1379898', ['sw'], LU,
  'The Lutheran church of Tanzania. Its northern diocese works in the lands of Meru and Kilimanjaro.', S('lutherans-in-meru', 'akeri-1896-mdpi', r'co-worker of the ELCT-Northern Diocese'))
C('ethiopian-evangelical-church-mekane-yesus', 'church', 'Ethiopian Evangelical Church Mekane Yesus', 'Q940272', ['am'], LU,
  'A church of Ethiopia that was established on 21 January 1959. Ethiopians and Lutheran missionaries wrote its constitution together.', S('mekane-yesus-pastor-or-prophet', 'mekane-yesus-pastor-prophet-book', r'was established on 21 January 1959'))
C('batak-christian-protestant-church', 'church', 'Batak Christian Protestant Church (HKBP)', 'Q3498417', ['bbc', 'id'], LU,
  'The church of the Batak people. Its church buildings may follow the plan of the Batak house, with three rooms.', S('hkbp-architecture', 'hkbp-architecture-dunamis', r'struktur bangunan gereja yang mengikuti struktur Jabu Batak yang terdiri dari tiga ruang'), rel=[('seat_at', 'place/tarutung', None)])
C('lutherans-of-namibia', 'community', 'Lutherans of Namibia', None, [], LU,
  'About half of the people of Namibia are Lutherans, by a survey of 2013.', IRF(r'approximately 50 percent identify as Lutheran', 'Namibia'))

# ---- Reformed
RE = 'reformed-churches'
C(RE, 'family', 'Reformed and Presbyterian Churches', 'Q101849', ['de', 'fr', 'nl'], None,
  'Churches in the line of John Calvin, who worked in Geneva.', CE(3, r'Calvinism\. — No better account'), rel=[('related_to', 'place/geneva', None)])
C('huguenots', 'movement', 'Huguenots', 'Q101935', ['fr'], RE, 'Protestants of France. The Edict of Nantes, which had protected them, was withdrawn in 1685.', CE(6, r'after the abrogation of the Edict of Nantes \(1685\)'))
C('church-of-scotland', 'church', 'Church of Scotland', 'Q922480', ['gd'], RE,
  'In the census of 2011 it was the largest church of Scotland, with 32 percent of the people.', IRF(r'Church of Scotland \(32 percent\)', 'United Kingdom'))
C('reformed-church-in-hungary', 'church', 'Reformed Church in Hungary', 'Q921579', ['hu'], RE,
  'The largest Protestant church of Hungary. In the census of 2022, 16 percent of those who answered the question about religion named it.', IRF(r'16 percent as Hungarian Reformed Church', 'Hungary'))
C('dutch-reformed-church', 'church', 'Dutch Reformed Church in South Africa', 'Q515880', ['af'], RE,
  'The church of the Dutch settlers at the Cape. At the end of the eighteenth century it had seven congregations and ten ministers there.', S('mccarter-dutch-reformed-church', 'dutchreformedch00mcagoog', r'There were now seven Dutch Reformed congregations'))
C('uniting-reformed-church-in-southern-africa', 'church', 'Uniting Reformed Church in Southern Africa', 'Q7893691', ['af'], RE,
  'The report of the Truth and Reconciliation Commission says that this church produced the Belhar Confession in 1982.', S('truth-commission-report-4', 'trc-report-volume-4', r'produced the .Belhar Confession., the first church confession'))
C('presbyterian-church-of-korea', 'church', 'Presbyterian Church of Korea', 'Q15242980', ['ko'], RE,
  'The first presbytery of Korea was formed in 1907, and the first seven Korean pastors were ordained. The first General Assembly met in 1912.', S('unity-of-the-presbyterian-church-of-korea', 'pck-unity-ve', r'In 1912 the first General Assembly'))
C('presbyterian-church-of-ghana', 'church', 'Presbyterian Church of Ghana', 'Q7240760', ['en'], RE,
  'The first church of a new kind of mission that came to Ghana from Protestant Europe. After 1840 freed Africans worked in it as missionaries.', S('medical-mission-in-ghana', 'pcg-medivangelism-noyam', r'was the first church to be founded under this paradigm'), rel=[('related_to', 'place/akropong', None)])

# ---- Anglican
AN = 'anglican-communion'
C(AN, 'family', 'Anglican Communion', 'Q6423963', ['en'], None, 'The Church of England and the churches in communion with it.', CE(1, r'Anglicanism\. — A term used to denote the religious belief and position', 'Anglicanism'))
C('church-of-england', 'church', 'Church of England', 'Q82708', ['en'], AN, 'The established church of England.', CE(1, r'Anglicanism\. — A term used to denote the religious belief and position', 'Anglicanism'))
C('church-of-nigeria', 'church', 'Church of Nigeria (Anglican Communion)', 'Q576827', ['yo', 'ig'], AN, 'Its history began in 1842, when missionaries of the Church Missionary Society landed at Badagry.', S('anglican-church-in-nigeria', 'nigeria-anglican-oyebanjo', r'The history of the Church began from 1842'), rel=[('related_to', 'place/abeokuta', None)])
C('church-of-uganda', 'church', 'Church of Uganda', 'Q1723759', ['lg'], AN,
  'The Anglican church of Uganda. In the census of 2014, 32 percent of the people named it.', IRF(r'followed by Anglican at 32 percent', 'Uganda'), rel=[('seat_at', 'place/namirembe', None)])
C('anglican-church-of-melanesia', 'church', 'Anglican Church of Melanesia', 'Q1089823', ['en'], AN, 'In the Solomon Islands 32 percent of the people belong to this church, by the census of 2019.', IRF(r'members of the Anglican Church of Melanesia, 32 percent of the population', 'Solomon Islands'), rel=[('related_to', 'place/norfolk-island', None)])
C('united-church-of-south-india-1908', 'church', 'United Church of South India (1908)', None, [], None,
  'In 1908 three groups of churches formed a united church of South India.', S('native-churches', 'nativechurchesin00rowl', r'But in 1908 the United Church of South India'))
C('church-of-north-india', 'church', 'Church of North India', 'Q1089797', ['hi'], None,
  'The Baptist mission of Orissa in time went into this united church.', S('baptist-women-in-orissa', 'orissa-baptist-women-mdpi', r'eventually happening through the Church of North India'), rel=[('related_to', 'place/cuttack', 0)])

# ---- Peace churches
C('mennonites', 'church', 'Mennonites', 'Q110223', ['nl', 'de'], None,
  'They began in Switzerland in the sixteenth century. Their name comes from Menno Simons, their leader in Holland.', CE(10, r'derived its name from Menno Simons, its leader in Holland', 'Mennonites'),
  ('told', 'self', 'A great book of the Mennonites tells the history of Christians who were against the baptism of infants and against war, from the apostles on.', S('cassel-mennonites', 'historyofmennoni00cass', r'were opposed to the baptism of infants and to warfare')),
  inside=['cassel-mennonites'])
C('amish', 'community', 'Amish', 'Q104444', ['de', 'pdc'], None, 'A branch of the Mennonites. Their third settlement in Ohio was in Butler county.', S('grubb-mennonites-of-butler-county', 'historyofmennoni00grub', r'third of the Amish branch of the Mennonite Church'), rel=[('related_to', 'tradition/mennonites', 0)])
C('schwarzenau-brethren', 'church', 'Church of the Brethren', 'Q1089826', ['de'], None, 'A church that began in Germany and came to Pennsylvania. Its members were called Dunkers or Tunkers.', S('holsinger-tunkers', 'holsingershistor00hols', r'founders of the church'), inside=['holsinger-tunkers'])
C('quakers', 'community', 'Religious Society of Friends', 'Q170208', ['en'], None,
  'Its members are often called Quakers. George Fox began to preach in public in 1647.', S('holder-quakers', 'quakersingreatbr00hold', r'the founder of Quakerism, who began to preach in public in 1647'),
  ('taught', 'self', 'Friends say that God reveals himself to every person through the light of Christ in the heart.', S('holder-quakers', 'quakersingreatbr00hold', r'revealed himself to every man through the light of Christ in the heart')))

# ---- Baptist, Methodist, Holiness, Salvation Army
C('baptists', 'family', 'Baptists', 'Q93191', ['en'], None, 'Churches that baptise by putting the whole body under water.', S('baptist-encyclopaedia', 'baptistencyclope01cathuoft', r'the figure of this washing must be a complete submersion|the figure of this washing must be'), rel=[('related_to', 'place/serampore', None), ('related_to', 'place/savannah', None)], inside=['baptist-encyclopaedia'])
C('methodists', 'family', 'Methodist Churches', 'Q33203', ['en'], None,
  'John Wesley began this movement in the Anglican church in 1739. Later many separate churches came from it.', CE(10, r'originated in 1739 by John Wesley', 'Methodism'), rel=[('related_to', 'tradition/church-of-england', 0)])
C('african-methodist-episcopal-church', 'church', 'African Methodist Episcopal Church', 'Q384121', ['en'], 'methodists',
  'Richard Allen and fifteen others organised this church in Philadelphia in 1816.', S('ame-catechism', '29504276.4764.emory.edu', r'Rev\. Richard Allen and fifteen others'),
  ('told', 'self', 'The catechism of the church says why: white Christians did not let them worship and take communion as equals.', S('ame-catechism', '29504276.4764.emory.edu', r'denied equal privilege in worship and communion')),
  rel=[('founded_in', 'place/philadelphia', 0)], inside=['ame-catechism'])
C('national-baptist-convention', 'church', 'National Baptist Convention', None, [], 'baptists',
  'Black Baptist churches of the United States organised this convention at Atlanta on 28 September 1895.', S('du-bois-negro-church', 'negrochurchrepor00dubo', r'The National Baptist Convention was organized at Atlanta'))
C('salvation-army', 'church', 'The Salvation Army', 'Q=SA', ['en'], None,
  'William Booth began his mission in the East of London in 1865.', S('begbie-life-of-booth', 'lifeofgeneralwil01begbuoft', r'THE FIRST LONDON MISSION 1865'))
C('revival-zion', 'community', 'Revival Zion', None, [], None, 'A Black Jamaican faith that joins the God and the saints of Christianity with African traditions of the spirits.', S('watt-town-pilgrimage', 'watt-town-pilgrimage', r'ability to co-mingle the saints and the God of Christianity'), rel=[('related_to', 'place/watt-town', 0)])

# ---- Adventist, Restoration, Brethren
C('seventh-day-adventist-church', 'church', 'Seventh-day Adventist Church', 'Q104319', ['en'], None,
  'It grew from the preaching of William Miller, who began in 1831 to say that Christ would soon return.', CE(1, r'religious agitation begun by William Miller', 'Adventists'),
  ('told', 'self', 'The summer of 1844 was a time of trial for the Adventists. The day that they had waited for passed.', S('olsen-adventists', 'historyoforiginp00olse', r'The summer of 1844 was a trying one for the Adventists')),
  inside=['olsen-adventists'])
C('churches-of-christ', 'family', 'Disciples of Christ and Churches of Christ', 'Q1541206', ['en'], None,
  'A book of 1861 tells that Thomas Campbell laid the foundation of this movement in America and that his son Alexander carried it on.', S('memoirs-of-thomas-campbell', 'memoirsofelderth00campiala', r'laying the foundation of the present Scriptural reformation in America, that his son, Alexander Campbell'),
  ('told', 'self', 'Alexander Campbell wrote that they wanted to leave the creeds behind and build on the apostles and prophets alone.', S('campbell-christian-system', 'christiansystem010camp', r'to restore primitive Christianity')), inside=['campbell-christian-system'])
C('plymouth-brethren', 'community', 'Plymouth Brethren', 'Q685812', ['en'], None, 'A movement that grew from small meetings. A history of 1901 names those of Dublin, Plymouth and Bristol, between 1825 and 1832, as the ones that mattered later.', S('neatby-plymouth-brethren', 'ahistoryoftheply00neatuoft', r'those of Dublin, Plymouth and Bristol'))

# ---- Pentecostal and charismatic
PE = 'pentecostal-churches'
C(PE, 'family', 'Pentecostal Churches', 'Q483978', ['en', 'es', 'pt'], None, 'Churches where people speak in tongues and expect gifts of the Spirit. A paper of 1909 puts the likely start of the movement in Los Angeles in April 1906.', S('gift-of-tongues-1909', 'jstor-3155190', r'negro prayer meeting in Los Angeles'), rel=[('related_to', 'place/los-angeles', 0)])
C('azusa-street-mission', 'community', 'Apostolic Faith Mission of Azusa Street', None, [], PE,
  'In April 1906 people at a Black prayer meeting in Los Angeles began to speak in tongues. In 1909 the mission at 312 Azusa Street was the main voice of the movement.', S('gift-of-tongues-1909', 'jstor-3155190', r'Apostolic Faith Mission, 312 Azusa Street'), rel=[('seat_at', 'place/los-angeles', 0)])
C('redeemed-christian-church-of-god', 'church', 'Redeemed Christian Church of God', 'Q846770', ['yo'], PE,
  'Josiah Olufemi Akindayomi founded this church in Nigeria in 1952. It grew from a prayer group of twelve men.', S('redeemed-church-diakonia', 'rccg-diakonia-mdpi', r'The denomination was founded in 1952'))
C('church-of-pentecost', 'church', 'The Church of Pentecost', 'Q5117007', ['en'], PE, 'A Pentecostal church of Ghana. James McKeown founded it.', S('church-of-pentecost-and-trees', 'cop-eco-mission-mdpi', r'The founder of the church, Reverend James McKeown'))
C('yoido-full-gospel-church', 'church', 'Yoido Full Gospel Church', 'Q485338', ['ko'], PE,
  'A Pentecostal church that was founded in Korea and is one of the largest in the world. By 2024 it had ten congregations in the Russian Far East.', S('true-jesus-church-in-moscow', 'tjc-moscow-mdpi', r'the Yoido Full Gospel Church, one of the world.s largest'))
C('pentecostals-of-chile', 'community', 'Pentecostals of Chile', None, [], PE,
  'The movement had its own magazine, Chile Pentecostal. From 1918 the pastor Willis Hoover of Valparaíso edited it.', S('pentecostal-magazines-chile', 'orellana-gaona-2024', r'Willis Collins Hoover \(1858-1936\) en Valpara'), rel=[('related_to', 'place/valparaiso', 0)])
C('catholic-charismatics-of-timbunmeli', 'community', 'Catholic charismatics of Timbunmeli', None, [], 'catholic-church',
  'A Catholic charismatic movement reached this village in Papua New Guinea in the 1990s.', S('women-and-spirits-in-the-sepik', 'png-sepik-mary-mdpi', r'Catholic charismatic movement that reached their village in the 1990s'))

# ---- African Instituted Churches
AI = 'african-instituted-churches'
C(AI, 'family', 'African Instituted Churches', None, [], None,
  'Churches that Africans began by themselves, and not missionaries from another continent.', IRF(r'churches started in Africa independently by Africans rather than chiefly by missionaries', 'Kenya'),
  ('record', None, 'In South Africa 51 percent of the Christians belong to African Independent Churches, by an estimate of 2020.', IRF(r'Adherents of African Independent Churches constitute 51 percent', 'South Africa')))
C('kimbanguist-church', 'church', 'Kimbanguist Church', 'Q1549204', ['fr', 'kg'], AI,
  'It grew from the preaching of Simon Kimbangu. A war court sentenced him to prison for life after he gave himself up in 1921. He died in prison thirty years later.', S('kimbanguist-europe', 'kimbanguist-europe-scielo', r'Kimbangu entregou-se voluntariamente'), rel=[('seat_at', 'place/nkamba', 0)])
C('zion-christian-church', 'church', 'Zion Christian Church', 'Q205330', ['nso'], AI,
  'Engenas Lekganyane left another church in 1925 and founded this one in South Africa. In 1930 he bought the farm that he named Moria.', S('zionism-and-scripture', 'zionism-scriptura-resane', r'who seceded from Zion Apostolic Faith Mission in 1925'), rel=[('seat_at', 'place/moria-limpopo', 0)])
C('aladura-churches', 'family', 'Aladura Churches', 'Q738020', ['yo'], AI, 'Churches of the Yoruba lands of Nigeria. They grew fast during a revival in the 1930s.', S('aladura-and-covid', 'aladura-covid-tv', r'Aladura churches rapidly expanded throughout'),
  ('taught', 'self', 'The Church of the Lord (Aladura) baptises believers only, by putting them under water.', S('aladura-articles-of-faith', 'aladura-article-of-faith', r'water baptism by immersion for the believers only')), inside=['aladura-articles-of-faith'])
C('christ-apostolic-church', 'church', 'Christ Apostolic Church', 'Q1077958', ['yo'], 'aladura-churches', 'A great revival at Ilesa in 1930 led to this church. The young man Joseph Ayo Babalola led it.', S('christ-apostolic-prayer-mountains', 'cac-prayer-mountains-mdpi', r'the event that led to the formation of the church was the great revival of 1930'),
  ('told', 'self', 'The church itself begins its history about 1918, with a prayer group in Ijebu-Ode that called itself the Precious Stone Society.', S('christ-apostolic-church-about', 'christ-apostolic-church-about', r'about the year 1918, had a burden')), rel=[('related_to', 'place/ilesa', None)], inside=['christ-apostolic-church-about'])
C('cherubim-and-seraphim', 'church', 'Cherubim and Seraphim Church', None, [], 'aladura-churches', 'Moses Orimolade Tunolase and Christianah Abiodun Akinsowon founded this church in Nigeria. It later parted into many groups.', S('cherubim-and-seraphim-unification', 'cs-unification-adabiya', r'the founder, Moses Orimolade Tunolase wrote to the co-founder'))
C('harrist-church', 'church', 'Harrist Church', None, [], AI,
  'It grew in Côte d’Ivoire from the ministry of William Wadé Harris of Liberia. In eighteen months, from 1913 to 1915, he baptised between 100,000 and 200,000 people.', S('harrist-worship', 'harrist-worship-mdpi', r'who baptized between 100,000 and 200,000 people'),
  ('told', 'self', 'The church tells that Simon of Cyrene, who carried the cross, asked Jesus to send a Black prophet for his people.', S('harrist-church-about', 'eglise-harriste-a-propos', r'celle de leur envoyer un Proph.te Noir')), inside=['harrist-church-about'])
C('nazareth-baptist-church', 'church', 'Nazareth Baptist Church', None, [], AI,
  'The church of Isaiah Shembe. Its members sing the hymns that he made.', S('shembe-hymns', 'shembe-hymns-literator', r'They are generally songs of worship for the members to sing'),
  ('record', None, 'The church says that it has 8 million followers (report of 2023).', IRF(r'The Nazareth Baptist Church states it has 8 million followers', 'South Africa')), rel=[('seat_at', 'place/ekuphakameni', None)])

# ---- Asia and the Pacific
C('three-self-patriotic-movement', 'movement', 'Three-Self Patriotic Movement', 'Q3355100', ['zh'], None,
  'The body of all Protestant churches that the state of China recognises. In 2017 it named 20 million members on its website.', IRF(r'20 million Protestants affiliated with the Three Self-Patriotic Movement', 'China'))
C('house-churches-of-china', 'community', 'House churches of China', None, [], None,
  'Protestant churches of China that do not join the body that the state recognises, the Three-Self Patriotic Movement.', IRF(r'ongoing efforts to crack down on house churches that refused to join the TSPM', 'China'), rel=[('related_to', 'tradition/three-self-patriotic-movement', 0)])
C('true-jesus-church', 'church', 'True Jesus Church', 'Q1859', ['zh'], None,
  'A church that was founded in China in 1917 and had chapters across the country within thirty years.', S('true-jesus-church-and-the-bible', 'tjc-bible-mdpi', r'It was founded in 1917 and grew into a large denomination'),
  ('taught', 'self', 'The church explains its name: the God whom it worships is the true God, so his church is the true church.', S('true-jesus-church-beliefs', 'true-jesus-church-beliefs-about', r'thus His church is the true church')), inside=['true-jesus-church-beliefs'])
C('kakure-kirishitan', 'community', 'Kakure Kirishitan', 'Q1524983', ['ja'], None, 'Christians of the Nagasaki region who kept their faith in secret while it was banned, from the seventeenth to the nineteenth century.', S('kirishitan-villages', 'kirishitan-villages-mdpi', r'who secretly practiced their faith despite a ban on Christianity'), rel=[('related_to', 'place/nagasaki', None)])
C('philippine-independent-church', 'church', 'Philippine Independent Church', 'Q771902', ['fil', 'es'], None,
  'The church began in 1902 with the Filipino priest Gregorio Aglipay.', CE(11, r'schism of 1902, started by'),
  ('record', None, 'The Catholic Encyclopedia of 1911 calls this a schism. It says that Aglipay had been put out of the Catholic Church.', CE(11, r'schism of 1902, started by')),
  rel=[('parted_from', 'tradition/catholic-church', 0, 'evidence')], inside=['aglipay-biography'],
  more=[('told', 'self', 'The church’s own life of Aglipay says that he was ordained a priest in 1889.', S('aglipay-biography', 'ajh3760.0001.001.umich.edu', r'elevado al Sacerdocio en el a.o 1889'))])
C('iglesia-ni-cristo', 'church', 'Iglesia ni Cristo', 'Q1138908', ['fil'], None,
  'Felix Manalo founded this church in Manila on 27 July 1914. He had been a Catholic, then a Methodist. Its members hold that he was the last prophet.', S('iglesia-ni-cristo-in-greece', 'inc-filipinas-greece-mdpi', r'founded in Manila on the 27th of July, 1914'), rel=[('founded_in', 'place/manila', 0)])
C('methodist-church-in-fiji', 'church', 'Methodist Church in Fiji and Rotuma', 'Q6823757', ['fj'], 'methodists',
  'Two Wesleyan missionaries came to Lakeba in Fiji in 1835.', S('brief-history-of-missions', 'briefhistoryofmi00worl', r'landed at Lakemba, one of the Fiji group'),
  ('record', None, 'Methodists are 34.6 percent of the people of Fiji.', IRF(r'34\.6 percent are Methodist', 'Fiji')))
C('congregational-christian-church-of-samoa', 'church', 'Congregational Christian Church of Samoa', None, [], None,
  'In the census of 2021, 27 percent of the people of Samoa named this church.', IRF(r'Congregational Christians constitute 27 percent of the population', 'Samoa'))
C('free-wesleyan-church-of-tonga', 'church', 'Free Wesleyan Church of Tonga', 'Q5500150', ['to'], 'methodists',
  'The largest church of Tonga. In the census of 2021, 34.2 percent of the people named it.', IRF(r'Free Wesleyan Church of Tonga, 34\.2 percent of the population', 'Tonga'))
C('united-church-in-papua-new-guinea', 'church', 'United Church in Papua New Guinea', None, [], None,
  'It grew from the London Missionary Society and from Methodist and Presbyterian missions. About 10 percent of the people belong to it.', IRF(r'United Church \(an offshoot of the London Missionary Society', 'Papua New Guinea'))

# ---- No longer living, or almost
C('church-of-nubia', 'church', 'Church of Makuria', None, [], None,
  'The church of a kingdom in Nubia, from the middle of the sixth century to 1113 and later. It stood close to the church of Alexandria.', S('church-of-makuria', 'pam-makuria-church', r'from the conversion of the kingdom to Christianity until the death'), rel=[('seat_at', 'place/old-dongola', None), ('related_to', 'place/faras', None)])
C('church-of-caucasian-albania', 'church', 'Church of Caucasian Albania', None, [], None,
  'A church by the Caspian Sea with a patriarch of its own. In the early eighth century the Armenian catholicos kept it in communion with the Armenian church.', S('ormanian-church-of-armenia', 'thechurchofarmen00ormauoft', r'to retain Caspian Albania in the communion of the Armenian Church'), rel=[('related_to', 'tradition/armenian-apostolic-church', 0)])
C('christians-of-socotra', 'community', 'Christians of Socotra', None, [], CoE,
  'A Christian community on the island of Socotra. It died out about the seventeenth century.', CE(14, r'the Christianity of Socotra, such as it was, died out about the seventeenth century'))
C('gothic-christians', 'community', 'Gothic Christians', None, [], None,
  'Ulfilas, who lived from 311 to 388, put the Bible into Gothic and taught the Goths across the Danube.', CE(1, r'taught the Goths across the Danube an Homoean theology', 'Arianism'))
C('ebionites', 'movement', 'Ebionites', 'Q208171', [], None,
  'A name for one or more early Christian groups that were close to Judaism. It comes from an Aramaic word for poor men. Irenaeus is the first to use it.', CE(5, r'meaning .poor men.', 'Ebionites'))
C('gnostics', 'movement', 'Gnostics', 'Q48420', [], None,
  'A name for many early groups. Their teaching was that knowledge saves the soul. The Greek word for knowledge is gnosis.', CE(6, r'Gnosticism, the doctrine of salvation by knowledge', 'Gnosticism'))
C('marcionites', 'movement', 'Marcionites', 'Q754941', [], None, 'Followers of Marcion, a shipmaster from Pontus. Tertullian, who wrote against him, is a main source.', S('tertullian-against-marcion', 'antenicenefather03robeuoft', r'Where was Marcion'))
C('donatists', 'church', 'Donatists', 'Q203204', [], None,
  'A church of Roman North Africa. At the conference of Carthage in 411 it had 279 bishops and the Catholics had 286.', CE(5, r'in the presence of 286 Catholic and 279 Donatist bishops'), rel=[('related_to', 'place/carthage', 0), ('related_to', 'place/timgad', None)])
C('montanists', 'movement', 'Montanists', 'Q138681', [], None,
  'A movement of the second century. Its prophets were Montanus and two women, Maximilla and Prisca. At first people called it the Phrygians.', CE(10, r'founded by a prophet, Montanus, and two prophetesses', 'Montanists'))
C('cathars', 'movement', 'Cathars', 'Q161696', ['fr'], None, 'A movement of the Middle Ages. The Greek word behind the name means pure. The first country where it appeared was in Eastern Europe.', CE(3, r'Cathari \(from the Greek', 'Cathari'))
C('bogomils', 'movement', 'Bogomils', 'Q204095', ['bg'], None,
  'A movement of the Balkans that existed perhaps as early as the tenth century. Later it had many members in Bulgaria.', CE(3, r'perhaps existed as early as the tenth century', 'Cathari'))
C('paulicians', 'movement', 'Paulicians', 'Q334727', ['hy'], None,
  'A movement in Armenia. Only its opponents seem to have used this name.', CE(11, r'the name seems to have been used only by their opponents', 'Paulicians'),
  ('found', None, 'F. C. Conybeare read an Armenian book, the Key of Truth, as a book of their own. In it people are baptised as adults, by their own wish.', S('key-of-truth', 'keyoftruthmanual00paul_0', r'the faithful and penitent adult')))

# ---- Membership disputed
C('latter-day-saints', 'church', 'The Church of Jesus Christ of Latter-day Saints', 'Q42504', ['en'], None,
  'The church was organised on 6 April 1830.', S('history-of-the-church-1', 'historyofchurcho01robe', r'since the Church was organized April 6th, 1830'),
  ('taught', 'self', 'A summary of 1834, signed by Oliver Cowdery, says that they believe in God and in his Son Jesus Christ.', S('roberts-history-of-the-church', 'historyofchurcho02robe', r'We believe in God, and His Son Jesus Christ')), rel=[('related_to', 'place/salt-lake-city', None)], inside=['roberts-history-of-the-church', 'history-of-the-church-1'])
C('jehovahs-witnesses', 'church', 'Jehovah’s Witnesses', 'Q35269', ['en'], None, 'The movement grew around a paper, Zion’s Watch Tower. C. T. Russell edited it in Pittsburgh from 1879.', S('zions-watch-tower', 'magazines-zions-watchtower-and-herald-christ-presence-1879', r'Published Monthly, 101 Fifth Avenue, Pittsburgh'),
  ('told', 'self', 'Their society was chartered in 1881, in its own words, to promote Christian knowledge.', S('watch-tower-1909', 'magazines-the-watchtower-and-herald-christ-presence-1909', r'For the Promotion of Christian Knowledge')), inside=['zions-watch-tower', 'watch-tower-1909'])
C('christian-science', 'church', 'Christian Science', 'Q624477', ['en'], None, 'A movement founded by Mary Baker Eddy. Its textbook is Science and Health, with a part called Key to the Scriptures.', S('mary-baker-eddy-and-her-book', 'mary-baker-eddy-and-her-book-science-and', r'The Christian Science text-book is divided into two parts'), inside=[])
C('unitarians', 'movement', 'Unitarians', 'Q106687', ['hu', 'en'], None,
  'They believe in one God who is one person, not three. In 1568 Transylvania recognised their churches.', CE(15, r'The year 1568 saw the establishment and official recognition of such congregations', 'Unitarians'),
  ('taught', 'self', 'The Racovian Catechism, for the churches of Poland, confesses one God the Father, his only-begotten Son, and the Holy Spirit.', S('racovian-catechism', 'racoviancatechis00reesuoft', r'one God the Father, his only begotten Son')), inside=['racovian-catechism'])
C('messianic-jews', 'movement', 'Messianic Jews', 'Q216952', ['he-Latn'], None, 'Jews who believe in Jesus. A conference of Hebrew Christians was called to Mountain Lake Park in Maryland for July 1903.', S('hebrew-christian-conference-1903', 'MN41741ucmf_0', r'Hebrew-Christian Conference .{0,6}to Mountain Lake Park, Md\., to meet July 28-30'), inside=['hebrew-christian-conference-1903'])

# ---- Between and across
C('ecumenical-movement', 'movement', 'Ecumenical movement', None, [], None,
  'Work for unity between the churches. A large mission conference met in Edinburgh in 1910.', S('edinburgh-1910', 'edinburgh1910ana00gairuoft', r'World Missionary Conference met in Edinburgh in the year 1910'))


# ---- WRITE: the lines above become the list, the sources and the rows of the must-have list
# A label of Wikidata that is the word for a teaching, a machine's words, the English label again, or a name that the church itself does not use.
NOT_A_NAME = {'lollards', 'hussites', 'reformed-churches', 'lutheran-churches', 'dutch-reformed-church', 'church-of-north-india', 'unitarians', 'pentecostal-churches',
              'ukrainian-orthodox-church', 'churches-of-christ', 'cathars', 'anglican-communion', 'united-church-of-south-india-1908', 'messianic-jews'}
SKIP = {('waldensians', 'it'), ('church-of-nigeria', 'ig'), ('church-of-pentecost', 'en'), ('jehovahs-witnesses', 'en'), ('methodists', 'en')}
# Where the words of the first source do not show to which family a community belongs: the words that do.
FAMILY = {
    'russian-orthodox-church': F(r'The Church of Russia', 'contents'),
    'church-of-the-east-in-china': S('saeki-nestorian-monument', 'nestorianmove00saekuoft', r'the old Nestorian Church in China'),
    'batak-christian-protestant-church': S('hkbp-in-malaya', 'hkbp-malaya-vocatio-dei', r'identitas denominasi HKBP sebagai bagian dari gereja Lutheran'),
    'church-of-scotland': CE(5, r'nearer agreement with the Church of Scotland and other Reformed Churches'),
    'huguenots': CE(3, r'See Predestination; Eucharist; Church; Grace; Huguenots', 'Calvinism'),
    'aladura-churches': S('aladura-and-covid', 'aladura-covid-tv', r'African Indigenous Churches \(Aladura churches\)'),
    'christ-apostolic-church': S('aladura-and-covid', 'aladura-covid-tv', r'Christ Apostolic Church \(CAC\); Celestial Church of Christ'),
    'harrist-church': S('harrist-worship', 'harrist-worship-mdpi', r'African Independent Churches \(AICs\)'),
    'nazareth-baptist-church': S('shembe-hymns', 'shembe-hymns-literator', r'African Initiated Churches \(AICs\) in South Africa'),
}

# Row of the must-have list: the communities that stand for it.
HAS = {k: v for k, v in (l.split(': ', 1) for l in """
family/eastern-orthodox: eastern-orthodox-church
family/eastern-orthodox/constantinople-alexandria-antioch-jerusalem: ecumenical-patriarchate-of-constantinople greek-orthodox-patriarchate-of-alexandria greek-orthodox-patriarchate-of-antioch greek-orthodox-patriarchate-of-jerusalem
family/eastern-orthodox/russia-serbia-romania-bulgaria-georgia-cyprus-greece: russian-orthodox-church serbian-orthodox-church romanian-orthodox-church bulgarian-orthodox-church georgian-orthodox-church church-of-cyprus church-of-greece orthodox-autocephalous-church-of-albania polish-orthodox-church orthodox-church-of-the-czech-lands-and-slovakia
family/eastern-orthodox/ukraine-with-its-present-divisions-told-by: orthodox-church-of-ukraine ukrainian-orthodox-church
family/eastern-orthodox/finland-estonia-japan-africa: finnish-orthodox-church estonian-apostolic-orthodox-church estonian-orthodox-church-of-the-moscow-patriarchate orthodox-church-in-japan greek-orthodox-patriarchate-of-alexandria
family/eastern-orthodox/the-orthodox-in-america: orthodox-church-in-america
family/eastern-orthodox/old-believers: old-believers
family/eastern-orthodox/mount-athos-and-sinai: monks-of-mount-athos church-of-sinai
family/oriental-orthodox: oriental-orthodox-churches
family/oriental-orthodox/coptic: coptic-orthodox-church
family/oriental-orthodox/ethiopian-tewahedo: ethiopian-orthodox-tewahedo-church
family/oriental-orthodox/eritrean-tewahedo: eritrean-orthodox-tewahedo-church
family/oriental-orthodox/armenian-apostolic-etchmiadzin-and-cilicia: armenian-apostolic-church armenian-catholicosate-of-cilicia
family/oriental-orthodox/syriac-orthodox: syriac-orthodox-church
family/oriental-orthodox/malankara-orthodox-syrian-and-the-jacobite-syrian: malankara-orthodox-syrian-church knanaya-christians
family/church-of-the-east: church-of-the-east
family/church-of-the-east/assyrian-church-of-the-east: assyrian-church-of-the-east
family/church-of-the-east/its-medieval-mission-along-the-silk-road: church-of-the-east-in-china church-of-the-east-in-central-asia
family/eastern-catholic: eastern-catholic-churches
family/eastern-catholic/maronite-melkite-chaldean-syriac-catholic-armenian-catholic: maronite-church melkite-greek-catholic-church chaldean-catholic-church syriac-catholic-church armenian-catholic-church coptic-catholic-church ethiopian-catholic-church eritrean-catholic-church syro-malabar-church syro-malankara-catholic-church ukrainian-greek-catholic-church romanian-greek-catholic-church
family/latin-catholic: catholic-church latin-church
family/latin-catholic/the-papacy: catholic-church
family/latin-catholic/monastic-and-mendicant-orders-womens-orders-among: benedictines franciscans poor-clares dominicans jesuits
family/latin-catholic/the-mozarabic-ambrosian-and-other-western-rites: mozarabic-christians-of-toledo ambrosian-church-of-milan
family/latin-catholic/old-catholics: old-catholic-churches
family/before-the-reformation: waldensians lollards hussites
family/before-the-reformation/waldensians-lollards-hussites-and-the-moravians: waldensians lollards hussites moravian-church
family/lutheran: lutheran-churches
family/lutheran/germany-the-nordic-lands-the-baltic: evangelical-church-in-germany church-of-sweden
family/lutheran/tanzania-ethiopia-mekane-yesus-indonesia-batak-namibia: evangelical-lutheran-church-in-tanzania ethiopian-evangelical-church-mekane-yesus batak-christian-protestant-church lutherans-of-namibia
family/reformed-and-presbyterian: reformed-churches
family/reformed-and-presbyterian/switzerland-france-huguenots-the-netherlands-scotland-hungary: huguenots church-of-scotland reformed-church-in-hungary
family/reformed-and-presbyterian/korea-ghana-south-africa-apartheid-and-its: presbyterian-church-of-korea presbyterian-church-of-ghana dutch-reformed-church uniting-reformed-church-in-southern-africa
family/anglican: anglican-communion
family/anglican/england-and-the-communion-in-nigeria-uganda: church-of-england church-of-nigeria church-of-uganda anglican-church-of-melanesia
family/anglican/the-united-churches-of-south-and-north: united-church-of-south-india-1908 church-of-north-india
family/anabaptist-and-peace-churches: mennonites quakers
family/anabaptist-and-peace-churches/mennonites-amish-hutterites-brethren: mennonites amish schwarzenau-brethren
family/anabaptist-and-peace-churches/quakers: quakers
family/baptist-methodist-holiness-salvation-army: baptists methodists salvation-army
family/baptist-methodist-holiness-salvation-army/with-the-black-church-in-america-and: african-methodist-episcopal-church national-baptist-convention revival-zion
family/adventist-restoration-and-brethren-movements: seventh-day-adventist-church churches-of-christ plymouth-brethren
family/adventist-restoration-and-brethren-movements/seventh-day-adventists-churches-of-christ-disciples: seventh-day-adventist-church churches-of-christ plymouth-brethren
family/evangelical-and-pentecostal: pentecostal-churches
family/evangelical-and-pentecostal/azusa-street: azusa-street-mission
family/evangelical-and-pentecostal/brazil-nigeria-ghana-korea-the-philippines-guatemala: redeemed-christian-church-of-god church-of-pentecost yoido-full-gospel-church pentecostals-of-chile
family/evangelical-and-pentecostal/charismatic-movements-within-older-churches: catholic-charismatics-of-timbunmeli
family/african-instituted-churches: african-instituted-churches
family/african-instituted-churches/kimbanguist-zion-christian-church-aladura-harrist-nazareth: kimbanguist-church zion-christian-church aladura-churches christ-apostolic-church cherubim-and-seraphim harrist-church nazareth-baptist-church
family/independent-and-local-churches-of-asia-and: three-self-patriotic-movement philippine-independent-church true-jesus-church
family/independent-and-local-churches-of-asia-and/house-churches-and-the-three-self-church: three-self-patriotic-movement house-churches-of-china
family/independent-and-local-churches-of-asia-and/the-philippine-independent-church: philippine-independent-church
family/independent-and-local-churches-of-asia-and/iglesia-ni-cristo-membership-to-be-described: iglesia-ni-cristo
family/independent-and-local-churches-of-asia-and/the-churches-of-fiji-samoa-tonga-and: methodist-church-in-fiji congregational-christian-church-of-samoa free-wesleyan-church-of-tonga united-church-in-papua-new-guinea
family/extinct-or-almost-extinct: church-of-nubia donatists gnostics
family/extinct-or-almost-extinct/nubia-roman-north-africa-caucasian-albania-socotra: church-of-nubia donatists church-of-caucasian-albania christians-of-socotra gothic-christians church-of-the-east-in-central-asia
family/extinct-or-almost-extinct/jewish-christian-and-gnostic-groups: ebionites gnostics
family/extinct-or-almost-extinct/marcionites-donatists-montanists-cathars-bogomils-paulicians-each: marcionites donatists montanists cathars bogomils paulicians
family/membership-disputed: latter-day-saints jehovahs-witnesses christian-science unitarians messianic-jews
family/membership-disputed/latter-day-saints-jehovahs-witnesses-christian-science: latter-day-saints jehovahs-witnesses christian-science unitarians messianic-jews
family/between-and-across: ecumenical-movement
family/between-and-across/the-ecumenical-movement-united-churches-taize: ecumenical-movement united-church-of-south-india-1908 church-of-north-india
""".strip().split('\n'))}
LEFT = {
    'family/church-of-the-east/ancient-church-of-the-east': 'No file of the harvest says anything of this church; it needs a source from the church itself.',
    'family/latin-catholic/lay-movements': 'No file of the harvest is about a lay movement of the Catholic Church.',
    'family/latin-catholic/catholic-africa-asia-latin-america-and-oceania': 'The files speak of single places (Nagasaki, Goa, Manila, Tepeyac, Beijing), which have records; none describes the Catholics of a whole continent.',
    'family/between-and-across/converts': 'No file of the harvest is about converts as a group.',
    'family/between-and-across/people-of-christian-culture-without-belief': 'No file of the harvest is about them.',
}


def names_of(t):
    """The names in the community's own languages, as Wikidata holds them, and the row that carries them."""
    q = t['q']
    if not q or '=' in q or t['slug'] in NOT_A_NAME:
        return [], None
    e = labels().get(q)
    if not e:
        return [], None
    out = []
    for l in t['langs']:
        w = e['l'].get(l)
        if w and w != t['label'] and (t['slug'], l) not in SKIP and w.lower() not in [x['t'].lower() for x in out]:
            out.append({'t': w, 'lang': l})
    return out, {'id': 'source/wikidata', 'line': 'wikidata/' + e['f'], 'loc': q, 'url': f'https://www.wikidata.org/wiki/{q}'}


_LABELS = {}


def labels():
    """Labels of the entities that are asked for, read from the harvested entities (or from the index of them in MUSEUM_CACHE)."""
    if not _LABELS:
        index = os.path.join(h.CACHE, 'wd/idx.json') if h.CACHE else ''
        if index and os.path.exists(index):
            _LABELS.update(json.load(open(index)))
        else:
            want = {t['q'] for t in T if t['q']}
            folder = os.path.join(h.RAW, 'wikidata/entities')
            for f in sorted(x for x in os.listdir(folder) if x.endswith('.jsonl.gz') and not x.startswith('.')):
                for line in gzip.open(os.path.join(folder, f), 'rt'):
                    e = json.loads(line)
                    if e.get('id') in want:
                        _LABELS[e['id']] = {'f': 'entities/' + f, 'l': {k: v['value'] for k, v in e['labels'].items()}}
    return _LABELS


def main():
    places = {r['id']: r for r in json.load(open(os.path.join(h.ROOT, 'ingest/selected/places.json')))['records']}
    first = {r['id']: r for r in json.load(open(os.path.join(h.ROOT, 'ingest/selected/first.json')))['records']}
    known = {'tradition/' + t['slug'] for t in T} | set(places) | set(first)
    records, used = [], set()
    for t in T:
        rid = 'tradition/' + t['slug']
        if rid in first:
            h.fail(f'{rid} stands in first.json')
        src = []

        def put(row):
            for i, r in enumerate(src):
                if r == row:
                    return i
            src.append(row)
            return len(src) - 1

        put(h.row(*t['where']))
        used.add(t['where'][0])
        said = []
        for k, by, words, where in list(t['said']) + list(t['more']):
            said.append({'k': k, 't': words, 's': put(h.row(*where)), **({'by': rid if by == 'self' else by} if by else {})})
            used.add(where[0])
        rel = []
        if t['parent']:
            n = 0
            if t['slug'] in FAMILY:
                n = put(h.row(*FAMILY[t['slug']]))
                used.add(FAMILY[t['slug']][0])
            rel.append(['member_of', 'tradition/' + t['parent'], {'s': n}])
        for pred, target, s, *basis in t['rel']:
            if target not in known:
                h.fail(f'{rid}: there is no {target}')
            if s is None:                       # the sentence of the place carries the relation: its own row
                p = places[target] if target in places else places['place/dayr-al-zafaran']
                n = p.get('x', {}).get('s', {}).get('tie', 0)
                s = put(p['src'][n])
                used.add(p['src'][n]['id'])
            rel.append([pred, target, {'s': s, **({'basis': basis[0]} if basis else {})}])
        if not rel:
            rel.append(['related_to', 'tradition/christianity', {'s': 0}])
        names, row = names_of(t)
        if names:
            n = put(row)
            for x in names:
                x['s'] = n
        one = len(src) == 1
        r = {'id': rid, 'kind': 'sect' if t['kind'] == 'community' else t['kind'], 'label': t['label']}
        if names:
            r['names'] = names
        # These sources allow facts and links only.
        if t['slug'] not in (OO, 'malankara-orthodox-syrian-church',
                             'syro-malankara-catholic-church', 'uniting-reformed-church-in-southern-africa'):
            r['desc'] = t['desc']
        if said:
            r['said'] = said
        r['rel'] = rel
        if one:
            for x in rel:
                if x[0] in ('received_from', 'parted_from', 'grew_from'):
                    continue
                x[2].pop('s')
                if not x[2]:
                    x.pop()
        else:
            r['x'] = {'s': {'desc': 0}}
        if any(x['id'] == 'source/shembe-hymns' for x in src):
            r['unfiled'] = 'The article names no version of the licence. Its pages are cited for facts only.'
        r['src'] = src
        records.append(r)

    # A source from inside a community: the engine counts it for every page that cites it, so it is only named when no page of another community does.
    cites = {}
    for r in records:
        for s in r['src']:
            cites.setdefault(s['id'], set()).add(r['id'])
    inside, left = {}, []
    for t in T:
        for slug in t['inside']:
            sid = f'source/{slug}'
            if 'tradition/' + t['slug'] not in cites.get(sid, ()):
                h.fail(f'{t["slug"]} does not cite its own source {slug}')
            inside.setdefault(sid, set()).add('tradition/' + t['slug'])
    rows = SOURCES(sorted(s[7:] for s in used))
    for s in rows:
        if s['id'] in inside:
            others = cites[s['id']] - inside[s['id']]
            if others:
                left.append((s['id'], sorted(others)))
            else:
                s['inside'] = sorted(inside[s['id']])
    h.write_sources(rows)
    records.sort(key=lambda r: r['id'])
    h.write_list('communities', 'Communities of every family of the must-have list, by the alphabet. A sentence of belief stands in "said" with the community that says it.', records)
    write_gaps(known)
    print(len({r['id'] for r in records if any(s['id'] in inside and not any(s['id'] == l[0] for l in left) for s in r['src'])}), 'with a source from inside')
    for l in left:
        print('not named as a source from inside:', *l)


def write_gaps(known):
    path = os.path.join(h.ROOT, 'schema/gaps.json')
    g = json.load(open(path))
    rows = {w['id']: w for w in g['wanted'] if w['id'].startswith('family/')}
    for k in set(HAS) | set(LEFT):
        if k not in rows:
            h.fail(f'the must-have list has no row {k}')
    for k, w in rows.items():
        if k in HAS:
            has = ['tradition/' + s for s in HAS[k].split()]
            for x in has:
                if x not in known:
                    h.fail(f'{k}: there is no {x}')
            w['has'] = has
            w.pop('left', None)
        elif k in LEFT:
            w['left'] = LEFT[k]
        elif 'has' not in w:
            h.fail(f'the row {k} has neither a record nor a reason')
    with open(path, 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')


if __name__ == '__main__':
    main()
