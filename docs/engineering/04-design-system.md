# Side by Side: the design system

The values are in `site/design.json`, in the shape of `registry/designs/` of `museum-engine`. The prototype's stylesheet
holds the same values: a program compared the two on 26 December 2026 and found no difference.

## Idea

A written page with two inks. Black holds the words. Red says what a part is and what to do with it: the rubric. The page
is a table: churches in columns, subjects in rows, one heavy line under a head, hairlines between columns, no cards.

## Colour

| | Light | Dark |
|---|---|---|
| Ground, second ground | `#E1EAFB`, `#D2DFF5` | `#152A3D`, `#1F3850` |
| Words, quiet words | `#10151C`, `#3D4654` | `#EEF2F8`, `#B7C3D2` |
| Red: links and rubrics | `#A82410` | `#FF9478` |
| Visited | `#6E2A52` | `#E7A7C6` |
| Lines | `#5E6B80` | `#8296AE` |
| Focus | `#0A3A9E` | `#FFE08A` |

Lowest contrast of any text: 5.34 to 1 (light), 5.61 to 1 (dark); WCAG AA asks 4.5. The concept said "linen white". The
measurement against the ten existing museums left no free place near white linen, so the ground became the blue-white of
laid paper. Red is never the only sign of anything: rubrics also have their place in the margin, links their underline.

## Type

| Script | Typeface | Note |
|---|---|---|
| Latin, reading | Vollkorn | old-style figures in text |
| Latin, interface | Fira Sans | |
| Greek | GFS Didot | accents and breathings |
| Syriac | Noto Sans Syriac, with Eastern and Western forms | a church's own form is chosen by its record |
| Coptic, Gothic | Noto Sans Coptic, Noto Sans Gothic | |
| Ethiopic | Noto Serif Ethiopic | |
| Armenian, Georgian | Noto Serif Armenian, Noto Serif Georgian | |
| Church Slavonic | Monomakh Unicode | letters above letters |
| Arabic | Mirza | |
| Chinese, Japanese, Korean, Malayalam and others | the reader's own system faces | a web face for each is too heavy |

Base 17.5 px, scale 1.189, measure 58 characters, line height 1.5. From 1600 px width all sizes grow together, up to a wall
display. All faces are under open licences, with the licence file beside each font.

**Budget:** 24 font files, 879,288 bytes in all; an English page loads 88,564 bytes. Scripts load only when a page uses them.

## Shapes, spacing, texture, motion

- Corners: 1 px on controls, none elsewhere. No shadow, no card, no gradient.
- Space comes from the table: a margin column, a body, one hairline between rows.
- No texture. No drawn ornament: no window, scroll, quill, dove or cross as decoration.
- On a phone the six parts stand in a table of three by two, with the search field under it. Two columns of a text fit beside each other,
  the second one English.
- The atlas draws the land under a net of meridians and parallels.
- The foot of the page is a table too: three rows, each with its word in the margin.
- No motion carries meaning. With "reduce motion" set, smooth scrolling is off as well.

## Kinds of sentence

A word in the margin and the shape of the line beside the paragraph: **teaching** (two lines), **finding** (thin line),
**view** (dotted line), **record** (heavy line), **witness** (very heavy line). Each names whose it is. Never by colour.
Words from a record are never set larger than a church's own words.

**A gap** is named in one short phrase, after the word "Blank:". The reasons stand once, at the end of the page. A person who lived through something has a kind of their
own (**Witness**), so that nobody who was harmed stands under "One view".
An empty cell of a table is a dash, and a screen reader hears the words.

## Signature interactions

1. **Set beside:** choose churches, and the columns come and go. The address keeps the choice.
2. **The section mark:** a small reference in the margin of every passage; it copies the citation with its edition.
3. **One day in five calendars:** a feast in the reckonings that the browser knows, named as computed and unchecked.

## Sizes

Checked at 360×740, 740×360, 844×390, 768×1024, 1280×800, 1920×1080 and 3840×2160: see
`religions-engine/docs/engineering/03-four-designs-compared.md` for the results.
