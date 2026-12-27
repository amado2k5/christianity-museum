// "Side by Side", a museum of Christianity. The engine writes the pages; the form of each stands in templates/ and styles/ (docs/engineering/03-structure.md).
import { museumOf } from '#engine/site/design/layout.ts';
import { home } from './templates/home.ts';
import { list, names } from './templates/lists.ts';
import { record } from './templates/record.ts';
import { shell } from './templates/shell.ts';

export default museumOf({
  site: import.meta.dirname,
  sheet: ['fonts.css', 'colours.css', 'layout.css'],
  firstFonts: ['Vollkorn', 'Fira Sans'],
  themeColour: { dark: '#152A3D', light: '#E1EAFB' },
  lists: {
    tradition: { base: '/churches/', title: 'Churches', lede: 'The churches in one table, one row for each. No church stands before another.' },
    feast: { base: '/feasts/', title: 'Feasts', lede: 'The days that churches keep. Two churches can keep one feast on two days.' },
    passage: { base: '/texts/', title: 'Texts', lede: 'Passages in the languages in which churches read them, each from a named edition.' },
    place: { base: '/atlas/', title: 'Atlas', lede: 'Places on a map and in a list. The map keeps every land at its true size against the others.' },
    person: { base: '/lives/', title: 'Lives', lede: 'People, with what is known of them and who says so.' },
    object: { base: '/objects/', title: 'Objects', lede: 'Things that people made for prayer, for reading and for the feast days, and who keeps them now.' },
  },
  names: { base: '/concordance/', title: 'Concordance', lede: 'Every page by name, from A to Z.' },
  nav: ['tradition', 'feast', 'passage', 'place', 'person', 'object'],
  shell, record, list, namesPage: names, home,
});
