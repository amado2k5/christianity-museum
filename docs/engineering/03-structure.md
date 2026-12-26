# Side by Side: the structure

## Page types

Every page type has a margin column (what this part is, in red) and a body (the words, in black). Every record can carry
names in its own scripts, sources with licence, care flags and "no person has checked this".

| Page type | Address | Purpose | Fields it needs |
|---|---|---|---|
| First screen | `/` | One subject in many churches' words | one text, 3 or more versions, 4 ways in |
| Set beside (list, one subject) | `/beside/`, `/beside/<subject>/` | One question, the churches in columns | question; for each church: kind of sentence, words, source, or the reason why the cell is empty |
| Churches (list, one) | `/churches/`, `/churches/<slug>/` | A church in its own words | own names by language, what it teaches (own text), beginning as it tells it and as records state it, sees, places, people, feasts, texts; `membership: disputed` where it applies |
| Texts (list, one passage) | `/texts/`, `/texts/<slug>/` | The reader | versions with language, edition, translator, licence; segments with reference; which churches read it |
| Feasts (list, one) | `/feasts/`, `/feasts/<slug>/` | A feast or practice | names by language, rule of the day for each church, old witnesses |
| Atlas (map, one place) | `/atlas/`, `/atlas/<slug>/` | A place and every church present there | names by language and claim, point, precision, churches with source |
| Gatherings | `/gatherings/` | Time: councils, confessions, unions and partings as a table | date and calendar, place, and for each church: received, not received, absent, not yet founded, not stated |
| Lives (list, one) | `/lives/`, `/lives/<slug>/` | A person | names, dates with calendar and precision, church only with a source, places, own words |
| Objects (list, one) | `/objects/`, `/objects/<slug>/` | A thing | holder, number, date as the holder states it, material, provenance, picture with licence |
| Hard histories (list, one) | `/histories/`, `/histories/<slug>/` | Painful history | what was found (facts, by whom), when, voices with their side, words used, help |
| Shared subjects | `/shared/`, `/shared/<slug>/` | What sister museums tell too | what this museum tells, who tells the rest |
| Concordance | `/concordance/` | Every page by name, in every script | all names |
| Search | `/search/` | Names in several spellings and scripts | the names list |
| Sources and method | `/about/method/` | Who made this, and what is unchecked | read from the data |
| Not found | `/404.html` | Three ways on | none |

## Navigation

Six words in the header: Churches, Set beside, Feasts, Texts, Atlas, Gatherings. Lives, Objects, Hard histories and Shared
subjects are reached from records and from the footer; six is what a phone can hold.

**How one record leads to the next.** Two moves only:

- **Set beside:** another church on this same subject. Across the table.
- **Stay with:** this same church on the next subject. Down the column.

A page with no church of its own (a place, an object) offers "Set beside" with the subjects that name it.

## When a page has little

1. The page says in its first sentence that the record is thin, and that this is a gap of the museum, not of the church.
   See `/churches/kimbanguist/`.
2. Each missing part is a marked placeholder with its reason. A part without a reason is left out.
3. A record with a name and a source only gets no page of its own. It is a row in its list and in the concordance.
4. A page is made when at least one part holds the words of the church or of a named scholar, or a text, a place with a
   point, or an object. This threshold is a proposal for step 2.

## Time

The museum has no single time line. `/gatherings/` is a table: events in rows, churches in columns. Read down a column for
one church's story. Where the harvest does not say whether a church received a council, the cell says "not stated". A
tree with a trunk is never drawn.

## The world

`/atlas/` uses the Equal Earth projection, so Africa, Asia and Latin America have their true size against the others. It shows
no borders of states and no areas of "Christian lands". A place page lists every church present there, by the alphabet.
