// The page shell of "Side by Side". Every page is rows: a margin column that directs (red), and the words (black).
import { html, raw, esc, str, t, ph, src, head } from '../../../religions-engine/prototype-kit/kit.mjs';
export { html, raw, esc, str, t, ph, src };

export const SITE = 'Side by Side: a museum of Christianity';
export const NAV = [
  ['/churches/', 'Churches'], ['/beside/', 'Set beside'], ['/feasts/', 'Feasts'],
  ['/texts/', 'Texts'], ['/atlas/', 'Atlas'], ['/gatherings/', 'Gatherings'],
];

/** One row of a page: `m` stands in the margin, `w` are the words. */
export const row = (m, w, cls = '') => html`<section class="row ${cls}"><div class="m">${m}</div><div class="w">${w}</div></section>`;

/** A sentence with its kind. kind: teaching (a church's own teaching), finding (what scholars find),
 *  view (one side's view), record (what a record or a report states). `who` says whose it is. */
const KIND = { teaching: 'Teaching', finding: 'Finding', view: 'View', record: 'Record' };
export const said = (kind, who, body) => html`<div class="said" data-kind="${kind}"><div class="k"><b>${KIND[kind]}</b> ${who}</div><div class="t">${body}</div></div>`;

/** A picture with everything that must stand beside it. p: { file, w, h, alt, title, kept, by, licence, source, note } */
export function figure(p, { lazy = true } = {}) {
  return html`<figure><img src="/pictures/${p.file}" width="${p.w}" height="${p.h}" alt="${p.alt}"${raw(lazy ? ' loading="lazy" decoding="async"' : '')}>
<figcaption><b>${p.title}</b> ${p.kept ? html` · With ${p.kept}` : ''} · Picture: ${p.by}, ${p.licence}${p.note ? html` · ${p.note}` : ''}</figcaption></figure>`;
}

export function page({ path, title, desc, body, crumb = [], wide = false }) {
  const cur = NAV.find(([u]) => path.startsWith(u));
  return html`${head({ title, site: SITE, desc, css: ['/assets/fonts/fonts.css', '/assets/site.css'], path })}<body>
<a class="skip" href="#main">Skip to the page</a>
<header class="head">
<a class="name" href="/"><b>Side by Side</b> <span>a museum of Christianity</span></a>
<nav aria-label="Parts of the museum"><ul>${NAV.map(([u, w]) => html`<li><a href="${u}"${raw(cur && cur[0] === u ? ' aria-current="true"' : '')}>${w}</a></li>`)}<li class="s"><a href="/search/">Search</a></li></ul></nav>
<form class="find" role="search" action="/search/" data-ui="search" data-index="/search-index.json"><label class="vh" for="q">Find a church, a place or a name</label> <input id="q" name="q" type="search" placeholder="Find a church, a place or a name" autocomplete="off"><button type="submit">Find</button></form>
<button class="theme" type="button" data-ui="theme" hidden>Theme</button>
</header>
<main id="main"${raw(wide ? ' class="wide"' : '')}>
${crumb.length ? html`<p class="crumb">${crumb.map(([u, w], i) => html`${i ? ' › ' : ''}<a href="${u}">${w}</a>`)}</p>` : ''}
${body}
</main>
<footer class="foot">
<div><p><b>Built by AI agents.</b> No person has yet checked the words, the dates or the pictures of this prototype. <a href="/about/method/">How it was made, and what is not checked</a>.</p></div>
<div><p>A sister of <a href="https://islam.museum/">islam.museum</a>. The museum speaks in a neutral voice; each church describes itself.</p>
<p>Text in square brackets with a dashed line is a placeholder: the material is not there yet.</p></div>
<div><p><a href="/concordance/">Everything by name</a> · <a href="/search/">Search</a> · <a href="/about/method/">Sources and method</a></p></div>
</footer>
<script type="module" src="/ui/boot.js"></script>
</body></html>
`;
}
