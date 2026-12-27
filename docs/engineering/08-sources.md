# The sources: what was harvested, from where, under which terms

Written on 27 December 2026 by the ground-work session. **AI agents did this. No person has checked it.** The files are not in this
repository: books, scans, sound and pictures stay on the harvest drive. The museum takes a file only when a line of a harvest manifest
names it; the last line for a path wins.

The counts were read on 27 December 2026 from the manifests.

## What is saved

| Source | What | Count | Terms |
|---|---|---|---|
| Internet Archive | books of 1930 or earlier, chosen title by title, small and Eastern churches first | 561 books | public domain by the catalogue's date; eight to read only |
| [eBible](https://ebible.org/) | Bible translations that may be reused | 450 files, one for each translation | public domain, CC BY, CC BY-SA |
| Git repositories | Syriac, Ethiopic, Coptic, Armenian, Georgian and Slavonic texts, creeds, hymns, liturgy | 32 datasets, packed | each its own; packs marked `mixed` need their note read |
| Zenodo | bishops' sees of the Church of the East, Nubian names, Orthodox churches with coordinates, a Syriac manuscript in pictures | 58 files | CC BY and CC0; one set ODbL, kept apart |
| Cult of Saints, Oxford | early evidence for saints | 5,671 records | CC0 |
| National Baptist Convention | yearbooks, 1897 to 1930 without 1906 and 1913 | 32 volumes | public domain |
| Truth and reconciliation, boarding schools | official reports of Canada and the United States | 15 files | terms of each government |
| American Religious Ecologies, MIT | US census of religious bodies, 1906 to 1936: denominations, membership in cities and populated places | 7 files; 860 denomination lines, 27,254 city-membership lines, 191,334 place lines | MIT licence, in `LICENSE.txt` |
| Abuse inquiries | Australia (CC BY 4.0), New Zealand and Ireland (cite only), South Africa's Truth Commission on the churches (cite only) | 80 files | see each line |
| Articles | thin and Eastern churches | 62 files | CC BY and CC BY-SA; 12 of AOSIS: read and cite only, no text mining |
| [GregoBase](https://gregobase.selapa.net/) | Latin Gregorian chant: scores, sources and tags | 20,994 chants, 72 sources | CC0 |
| Church calendars | calendars and rules of the Armenian, Assyrian, Coptic, Syriac Orthodox and three Indian churches; the Aleppo statement on a common Easter | 14 files | cite only |
| [DOAJ](https://doaj.org/) | records of open articles with abstracts | 6,115 | CC0 for the records; the article's own licence is read before use |
| Wikidata | churches, people, orders, feasts, councils | in 111 packed files | CC0 |
| The Met, Cleveland, National Gallery of Art | pictures of objects | 1,504 looked at, 1,338 to use | CC0 |

Waiting for its turn: a list of pictures on Wikimedia Commons, above all for Ethiopia, Armenia, India, Africa and the Pacific.

## How a file was chosen

- Two source lists were made, one for the East and one for the West and the world. The licence of each source to be harvested was compared
  with the live page.
- Books were chosen title by title. Hate literature was left out. Four works written against a church are in on purpose, marked `HOSTILE`.
- "Not for commercial use", "no changes" and "unknown" were not taken as open.
- A programme obeys `robots.txt` and says who it is. A site behind a bot check was left alone.

## What a builder must keep to

1. **Licence and credit of each file.** They stand in its manifest line.
2. **Pictures.** `sources/pictures-christianity-review.jsonl` on the drive decides, not the first list. A picture with `holy-figure` or a flag
   (violent, nude, `passion`, `antijewish`, children) is never a preview. Three pictures of Saint James fighting Muslims are on hold.
3. **Mission reports** speak about Africans, Asians and Indigenous people in the words of their time. They are never quoted as neutral.
4. **Abuse reports** hold accounts of harm to children. Summarise with care and name no victim.
5. **Living people.** A stated religion on Wikidata never makes a living person a record by itself.
6. **Old church addresses.** Several now lead to gambling or adverts. Every link is opened before it goes live.
7. **Every quotation is screened** before it is used. The books' own text is raw machine reading: compare it with the page.

## Gaps

| Missing or thin | What was tried |
|---|---|
| African Instituted Churches in their own words before 1931 | the Internet Archive has nothing. Statements of four such churches are saved, cite only |
| a first-hand paper of the Azusa Street revival; Iglesia ni Cristo | the Internet Archive, two source lists |
| the Ancient Church of the East, Ethiopian and Eritrean Catholics, the Serbian and Czech Orthodox: an inside source | the Eastern source list |
| chant of the Eastern churches that may be reused | the Eastern source list; the Latin chant is held |
| the Ethiopian and Eritrean churches' own calendar; which Orthodox church keeps which calendar | a web search: its results contradict each other, so nothing was taken |
| museum objects of Armenia, Georgia, South India, Ethiopia and Southeast Asia | five museum catalogues: nine or fewer from each |
| founding years of churches | a first table from open leads only, not checked for every church |

## What was checked

Every recorded file has the size that its line gives (4,515 files, 27 December). The 178 files recorded after 11:30 UTC also agree with their
checksums. The abuse-inquiry PDFs have 7,180 pages; their extracted texts were screened in 80 files with 0 hits (`sources/screen-abuse-inquiries.jsonl`).
The earlier count of 25 pages without text has not been rechecked. The pictures were looked at on contact sheets. Nobody has read the books.
