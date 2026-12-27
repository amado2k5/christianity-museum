// The first small piece of the museum: the plain pages of the engine in the museum's own colours. The layouts of site/design.json are not built yet.
import { firstPiece } from '#engine/site/faith/museum.ts';

export default firstPiece({
  site: import.meta.dirname,
  sheet: ['fonts.css', 'colours.css', 'pages.css'],
  firstFonts: ['Vollkorn', 'Fira Sans'],
  themeColour: { dark: '#152A3D', light: '#E1EAFB' },
  nav: [
    ["/all/tradition/", "Churches"],
    ["/all/passage/", "Texts"],
    ["/all/feast/", "The year"],
    ["/all/place/", "Places"],
    ["/all/", "All records"],
    ["/search/", "Search"],
  ],
});
