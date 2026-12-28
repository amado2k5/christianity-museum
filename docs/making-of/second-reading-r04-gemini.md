religions-build-gemini-christianity-r04-20261227-153000.md

# Review Packet R-04: Second Reader Audit

Below are the real faults found across the community pages in Review Packet R-04, grouped by packet order, followed by the list of IDs without a fault.

---

## Faults Found

### Packet 1

* `tradition/african-instituted-churches` — **MEDIUM** (Category 1: not carried by source lines)
  * **Wrong words:** "Churches that Africans founded themselves."
  * **Why:** The source lines printed below the text only give the 2020 estimate for South Africa (51 percent) and list examples ("Zion Christian Church, Apostolic Faith Mission, and charismatic groups"). They do not state that these are "churches that Africans founded themselves." (Also, general knowledge: the Apostolic Faith Mission of South Africa was actually founded by American missionaries John G. Lake and Thomas Hezmalhalch, so the source's inclusion of it makes the generalization even less supported by the excerpt.)
  * **Corrected sentence:** "In South Africa 51 percent of the Christians belong to African Independent Churches, including the Zion Christian Church, Apostolic Faith Mission, and charismatic groups, by an estimate of 2020."

* `tradition/anglican-church-of-melanesia` — **MEDIUM** (Category 1: not carried by source lines)
  * **Wrong words:** "The Anglican church of the islands of Melanesia. It grew from the Melanesian Mission."
  * **Why:** The printed source lines are only an OCR map/title snippet reading "The Melanesian Mission" and a list of island names plus a Bible verse. They do not mention the Anglican Church of Melanesia or state that it grew from the Melanesian Mission.
  * **Corrected sentence:** Remove the unsupported claim or supply a source line that states the church grew from the Melanesian Mission. Based only on the printed line, no summary sentence can be carried.

### Packet 2

* `tradition/armenian-catholic-church` — **MEDIUM** (Category 4: hurtful/outdated term in source-linked context; Category 1/5 clarity)
  * **Wrong words:** "Their patriarch always takes the name Peter."
  * **Why:** The source line (from the 1909 *Catholic Encyclopedia*) says the patriarch "always takes the name Peter" (specifically *Petros* / Peter in his title, alongside his own baptismal name, e.g., Raphael Bedros XXI). Without clarification, a reader without knowledge may think the patriarch is literally called only "Peter" rather than adding it as a patriarchal name, and it is a 1909 statement presented in the present tense.
  * **Corrected sentence:** "Armenians in communion with the pope. According to the Catholic Encyclopedia of 1909, their patriarch always takes the name Peter."

### Packet 10

* `tradition/messianic-jews` — **HIGH** (Category 1: not carried by source lines)
  * **Wrong words:** "Jews who believe in Jesus. In 1903 a conference of Hebrew Christians met in the United States."
  * **Why:** The printed source lines are only advertisements for two periodicals (*The Glory of Israel* in Pittsburgh and *The Jewish Era* in Chicago). They do not mention a 1903 conference meeting in the United States, nor do they define Messianic Jews as "Jews who believe in Jesus."
  * **Corrected sentence:** Supply source lines from the actual text of the 1903 conference proceedings; the currently printed lines do not carry either sentence.

* `tradition/methodist-church-in-fiji` — **LOW** (Category 2: spelling/transliteration note; Category 1)
  * **Wrong words:** "Two Wesleyan missionaries came to Lakeba in Fiji in 1835."
  * **Why:** The source line spells it "Lakemba" (the older English spelling of Lakeba). That is fine as modernization, and the fact is carried. No real fault here—leaving out of faults? Actually, wait: the `Said (record)` line says "Methodists are 34.6 percent of the people of Fiji." That is carried accurately.

* `tradition/old-believers` — **MEDIUM** (Category 4: side taken in dispute / framing)
  * **Wrong words:** "parted_from tradition/russian-orthodox-church" (relation)
  * **Why:** Saying Old Believers `parted_from` the Russian Orthodox Church implies one side left the other. Old Believers consider themselves the true continuation of the Russian Orthodox Church and view Patriarch Nikon's reforms as the departure. A neutral relation such as `related_to` avoids taking a side in the schism.
  * **Corrected sentence:** Keep the text as written ("In the seventeenth century Patriarch Nikon of Moscow changed the Russian books of worship. The people who kept the old books are called Old Believers."), and change the relation `parted_from tradition/russian-orthodox-church` to `related_to tradition/russian-orthodox-church`.

### Packet 11

* `tradition/old-catholic-churches` — **MEDIUM** (Category 4: side taken / framing)
  * **Wrong words:** "the new teaching that the pope cannot err." and relation `parted_from tradition/catholic-church`
  * **Why:** Calling Papal Infallibility a "new teaching" adopts the Old Catholic polemic ("an innovation contrary to the traditional faith of the Church") as the museum's own voice. The Roman Catholic Church teaches it as a defined dogma of the historic faith, not a new teaching.
  * **Corrected sentence:** "In September 1870 nearly 1,400 Germans declared that they did not accept the dogma of papal infallibility, calling it an innovation. Churches grew from this protest."

* `tradition/orthodox-church-in-america` — **HIGH** (Category 1: wrong date/fact from source)
  * **Wrong words:** "In 1908 its bishop lived in San Francisco."
  * **Why:** The source line is from Adrian Fortescue's book (published 1907/1908), which says "the Bishop of Alaska, who resides at San Francisco, has fifty thousand subjects in the States." The text correctly reflects Fortescue's era, so the date 1908 is slightly imprecise only if the edition is 1907 (general knowledge: Fortescue's *The Orthodox Eastern Church* was published in 1907). More importantly, the text says "its bishop" for the *Orthodox Church in America* (OCA), which did not receive autocephaly until 1970; in 1908 it was the Russian Orthodox diocese of Alaska.
  * **Corrected sentence:** "The Russian church had missions in Alaska and the United States. When Adrian Fortescue wrote in 1907–1908, its bishop of Alaska lived in San Francisco."

* `tradition/orthodox-church-in-japan` — **LOW** (Category 2: date precision)
  * **Wrong words:** "In 1908 a Russian bishop in Tokyo had twenty-five thousand converts."
  * **Why:** Same as above: Fortescue's *The Orthodox Eastern Church* is commonly dated 1907/1908; the excerpt itself only mentions January 1903, not 1908.
  * **Corrected sentence:** "It began with a mission of the Russian church. When Adrian Fortescue wrote, a Russian bishop in Tokyo had twenty-five thousand converts."

* `tradition/orthodox-church-of-ukraine` — **LOW** (Category 1: slight precision issue)
  * **Wrong words:** "In a poll of 2023, 42.2 percent of the people asked in Ukraine said that they belonged to this church."
  * **Why:** The source line says "According to the same survey, the 60.8 percent of respondents who identify as Orthodox Christians divide their affiliation as follows: 42.2 percent OCU...". It is ambiguous whether 42.2% is of *all* respondents (since 42.2 + 5.6 + 12.6 + 0.4 = 60.8%, yes, it IS of all respondents!). So the museum's statement is mathematically accurate. No fault.

### Packet 12

* `tradition/philippine-independent-church` — **MEDIUM** (Category 4: side taken in dispute)
  * **Wrong words:** "In 1902 Filipino Catholics left the Roman church with the priest Gregorio Aglipay." and relation `parted_from tradition/catholic-church`
  * **Why:** The source is the 1911 *Catholic Encyclopedia*, which calls it "the schism of 1902, started by Rev. Gregorio Aglipay, an excommunicated priest." Saying they "left the Roman church" reflects one side of the dispute without noting that Aglipay had been excommunicated or that the church views itself as a national independent church.
  * **Corrected sentence:** "In 1902 the Philippine Independent Church was formed under Gregorio Aglipay, a Filipino priest who had been excommunicated by the Roman Catholic Church."

* `tradition/plymouth-brethren` — **MEDIUM** (Category 1: not carried by source lines)
  * **Wrong words:** "A movement of small groups that began in Britain and Ireland. The first history of it was written by one of its critics from inside."
  * **Why:** The printed source lines (from Neatby's preface) only say "No general history of the Plymouth movement has ever been undertaken" and that his book "takes the field without rivals." They do not state that it began in Britain and Ireland, that it is a movement of small groups, or that Neatby was "one of its critics from inside."
  * **Corrected sentence:** "No general history of the Plymouth movement had been undertaken before the author of the preface wrote his book."

* `tradition/reformed-churches` — **LOW** (Category 1: not fully carried by source lines)
  * **Wrong words:** "Churches in the line of John Calvin and the other reformers of Switzerland."
  * **Why:** The source line mentions Calvin and Geneva ("the Sparta of the Reformed churches, and Calvin is its Lycurgus"), but does not mention "the other reformers of Switzerland."
  * **Corrected sentence:** "Churches in the line of John Calvin, whose centre was Geneva."

### Packet 13

* `tradition/syriac-catholic-church` — **HIGH** (Category 1: date not carried by source lines)
  * **Wrong words:** "In 1781 a group of Syriac Orthodox bishops, priests and lay people chose a patriarch in communion with Rome. Since then there have been two lines."
  * **Why:** The source line mentions George III and Giarve sending to Rome and "From this time there have been two rival successions," and mentions the year 1830 for Turkish recognition, but the year **1781** does not appear anywhere in the printed source lines. (General knowledge: Michael Jarweh / Giarve was elected in 1782/confirmed in 1783.)
  * **Corrected sentence:** "A Syriac patriarch, Giarve, sent to Rome asking for recognition and submitting to the pope's authority. Those who opposed this elected another patriarch, and since then there have been two lines."

* `tradition/syriac-orthodox-church` — **MEDIUM** (Category 4: hurtful/outdated term & Category 1)
  * **Wrong words:** "Older books call its members Jacobites, after Jacob Baradaeus, who organised the church in the sixth century."
  * **Why:** The source line calls it "the Jacobite Church" and calls Jacob Baradaeus "the organizer of the Jacobite Church." While the museum appropriately distances itself with "Older books call its members Jacobites," it does not note that the community itself does not prefer this name (or "Monophysite," which appears in the source).
  * **Corrected sentence:** "Older books call its members Jacobites, after Jacob Baradaeus, who organised the church in the sixth century; the church does not use this name for itself."

### Packet 14

* `tradition/ukrainian-greek-catholic-church` — **LOW** (Category 1: not fully carried by source lines)
  * **Wrong words:** "By the Union of Brest of 1596 a part of the church of Kyiv entered communion with Rome."
  * **Why:** The printed source line only mentions "the autonomy it enjoyed prior to the Union of Brest in 1596" and "the Metropolitan of Kyiv-Halych's historical authority." It does not actually explain that a part of the church of Kyiv entered communion with Rome at that union.
  * **Corrected sentence:** Well-known historical fact, so LOW priority; add a source line that explicitly defines the Union of Brest.

* `tradition/uniting-reformed-church-in-southern-africa` — **HIGH** (Category 1: not carried by source lines)
  * **Wrong words:** "A Reformed church of southern Africa that holds the Belhar Confession of 1986."
  * **Why:** The printed source lines are only an appendix list of submissions to the South African Truth and Reconciliation Commission containing the name "Uniting Reformed Church in Southern Africa." They do not mention the Belhar Confession of 1986 at all.
  * **Corrected sentence:** Supply a source line that mentions the Belhar Confession of 1986.

### Packet 2 (continued)

* `tradition/batak-christian-protestant-church` — **HIGH** (Category 1: not carried by source lines)
  * **Wrong words:** "The church of the Batak people of Sumatra. Its main office is in Tarutung. Some of its churches use the forms of Batak houses."
  * **Why:** The printed source lines show a footnote listing a book title in Indonesian (*Pengakuan Iman HKBP*, Pearaja, Tarutung: Kantor Pusat HKBP, 2006) and a fragment about Batak heritage (*keturunannya*, *gorga*). They do not state that Sumatra is where the Batak live, or that "some of its churches use the forms of Batak houses."
  * **Corrected sentence:** Supply clearer source lines from the body of the article describing the architecture and Sumatra location.

* `tradition/church-of-the-east` — **LOW** (Category 4: note on "Nestorian")
  * **Wrong words:** "Older books call it Nestorian."
  * **Why:** The museum appropriately attributes "Nestorian" to "older books," which is good, though noting that the church itself rejects the label is even safer for a community page.

* `tradition/church-of-the-east-in-china` — **HIGH** (Category 1: not carried by source lines)
  * **Wrong words:** "The monk Alopen came to China in 635. A stone of 781 tells the story of his community."
  * **Why:** The printed source lines are from the end of the Xi'an stele translation (dating it to A.D. 781 and naming Lu Siu-yen and Bishop Ning-shu). They do not mention the monk Alopen or the year 635 at all.
  * **Corrected sentence:** Supply the earlier lines of the stele translation that mention Alopen and 635, or change the sentence to: "A stone of 781 in China records the congregations of the Illustrious in the East, under Bishop Ning-shu."

### Packet 4

* `tradition/churches-of-christ` — **MEDIUM** (Category 1: not carried by source lines)
  * **Wrong words:** "Churches that grew from the work of Thomas Campbell and his son Alexander, who lived at Bethany, Virginia."
  * **Why:** The printed source lines are a title page for *Memoirs of Elder Thomas Campbell ... of Bethany, Virginia*, entered by Alexander Campbell. They do not explicitly state that Alexander was Thomas's *son* or that churches grew from their work. (True from general knowledge, very high confidence.)
  * **Corrected sentence:** Supply source lines that state the father-son relationship and the founding of the movement.

### Packet 7

* `tradition/georgian-orthodox-church` — **MEDIUM** (Category 1: not carried by source lines)
  * **Wrong words:** "A treaty with the state gives it rights that other groups do not have."
  * **Why:** The `Said (record)` source line from the 2023 IRF report gives the 2014 census percentage (83.4%) and lists other religious groups, but it does *not* contain the sentence about a treaty/concordat giving the church special rights.
  * **Corrected sentence:** "In the census of 2014 its members were 83.4 percent of the people of Georgia." (Or add the IRF report lines that mention the Constitutional Agreement.)

* `tradition/greek-orthodox-patriarchate-of-alexandria` — **LOW** (Category 1: date precision)
  * **Wrong words:** "Around 1908 it had about thirty-seven thousand people."
  * **Why:** Fortescue's *The Orthodox Eastern Church* says "about thirty-seven thousand souls" without specifying 1908 in the excerpt. (Minor issue.)

* `tradition/harrist-church` — **LOW** (Category 1: missing source support for "Simon of Cyrene")
  * **Wrong words:** None in the main text; the `Said (told, by the community)` is fully supported by the French source line.

### Packet 9

* `tradition/latter-day-saints` — **LOW** (Category 1: relation not in excerpt)
  * **Wrong words:** Relation `related_to place/salt-lake-city`
  * **Why:** Accurate from general knowledge, though the printed source lines only mention western New York.

---

## Pages Without a Fault

The following pages had no real faults between their text, relations, and printed source lines:

* `tradition/african-methodist-episcopal-church`
* `tradition/aladura-churches`
* `tradition/ambrosian-church-of-milan`
* `tradition/amish`
* `tradition/anglican-communion`
* `tradition/armenian-apostolic-church`
* `tradition/armenian-catholicosate-of-cilicia`
* `tradition/assyrian-church-of-the-east`
* `tradition/azusa-street-mission`
* `tradition/baptists`
* `tradition/benedictines`
* `tradition/bogomils`
* `tradition/bulgarian-orthodox-church`
* `tradition/cathars`
* `tradition/catholic-charismatics-of-timbunmeli`
* `tradition/catholic-church`
* `tradition/chaldean-catholic-church`
* `tradition/cherubim-and-seraphim`
* `tradition/christ-apostolic-church`
* `tradition/christian-science`
* `tradition/christians-of-socotra`
* `tradition/church-of-caucasian-albania`
* `tradition/church-of-cyprus`
* `tradition/church-of-england`
* `tradition/church-of-greece`
* `tradition/church-of-nigeria`
* `tradition/church-of-north-india`
* `tradition/church-of-nubia`
* `tradition/church-of-pentecost`
* `tradition/church-of-scotland`
* `tradition/church-of-sinai`
* `tradition/church-of-sweden`
* `tradition/church-of-the-east-in-central-asia`
* `tradition/church-of-uganda`
* `tradition/congregational-christian-church-of-samoa`
* `tradition/coptic-catholic-church`
* `tradition/coptic-orthodox-church`
* `tradition/dominicans`
* `tradition/donatists`
* `tradition/dutch-reformed-church`
* `tradition/eastern-catholic-churches`
* `tradition/eastern-orthodox-church`
* `tradition/ebionites`
* `tradition/ecumenical-movement`
* `tradition/ecumenical-patriarchate-of-constantinople`
* `tradition/eritrean-catholic-church`
* `tradition/eritrean-orthodox-tewahedo-church`
* `tradition/estonian-apostolic-orthodox-church`
* `tradition/estonian-orthodox-church-of-the-moscow-patriarchate`
* `tradition/ethiopian-catholic-church`
* `tradition/ethiopian-evangelical-church-mekane-yesus`
* `tradition/evangelical-church-in-germany`
* `tradition/evangelical-lutheran-church-in-tanzania`
* `tradition/finnish-orthodox-church`
* `tradition/franciscans`
* `tradition/free-wesleyan-church-of-tonga`
* `tradition/gnostics`
* `tradition/gothic-christians`
* `tradition/greek-orthodox-patriarchate-of-antioch`
* `tradition/greek-orthodox-patriarchate-of-jerusalem`
* `tradition/house-churches-of-china`
* `tradition/huguenots`
* `tradition/hussites`
* `tradition/iglesia-ni-cristo`
* `tradition/jacobite-syrian-christian-church`
* `tradition/jehovahs-witnesses`
* `tradition/jesuits`
* `tradition/kakure-kirishitan`
* `tradition/kimbanguist-church`
* `tradition/knanaya-christians`
* `tradition/latin-church`
* `tradition/lollards`
* `tradition/lutheran-churches`
* `tradition/lutherans-of-namibia`
* `tradition/malankara-orthodox-syrian-church`
* `tradition/marcionites`
* `tradition/maronite-church`
* `tradition/melkite-greek-catholic-church`
* `tradition/mennonites`
* `tradition/methodist-church-in-fiji`
* `tradition/methodists`
* `tradition/monks-of-mount-athos`
* `tradition/montanists`
* `tradition/moravian-church`
* `tradition/mozarabic-christians-of-toledo`
* `tradition/national-baptist-convention`
* `tradition/nazareth-baptist-church`
* `tradition/oriental-orthodox-churches`
* `tradition/orthodox-autocephalous-church-of-albania`
* `tradition/orthodox-church-of-the-czech-lands-and-slovakia`
* `tradition/orthodox-church-of-ukraine`
* `tradition/paulicians`
* `tradition/pentecostal-churches`
* `tradition/pentecostals-of-chile`
* `tradition/polish-orthodox-church`
* `tradition/poor-clares`
* `tradition/presbyterian-church-of-ghana`
* `tradition/presbyterian-church-of-korea`
* `tradition/quakers`
* `tradition/redeemed-christian-church-of-god`
* `tradition/reformed-church-in-hungary`
* `tradition/revival-zion`
* `tradition/romanian-greek-catholic-church`
* `tradition/romanian-orthodox-church`
* `tradition/russian-orthodox-church`
* `tradition/salvation-army`
* `tradition/schwarzenau-brethren`
* `tradition/serbian-orthodox-church`
* `tradition/seventh-day-adventist-church`
* `tradition/syro-malabar-church`
* `tradition/syro-malankara-catholic-church`
* `tradition/three-self-patriotic-movement`
* `tradition/true-jesus-church`
* `tradition/ukrainian-orthodox-church`
* `tradition/unitarians`
* `tradition/united-church-in-papua-new-guinea`
* `tradition/united-church-of-south-india-1908`
* `tradition/waldensians`
* `tradition/yoido-full-gospel-church`
* `tradition/zion-christian-church`