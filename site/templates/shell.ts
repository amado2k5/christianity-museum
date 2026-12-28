// The shell of "Side by Side": the running head is one row of a table, and every page is rows with a margin column that directs.
import { crumbs, findForm, navItems, themeButton, type Link, type ShellPage } from '#engine/site/design/layout.ts';
import { h, raw, type Raw } from '#engine/site/lib/html.ts';
export { crumbs };

/** One row of a page: `m` stands in the margin and is its heading, `w` are the words. */
export const row = (m: Raw | string, w: Raw | string, o: { id?: string; cls?: string; small?: Raw | string } = {}): Raw =>
  h`<section class="row${o.cls ? ` ${o.cls}` : ''}"${o.id ? h` aria-labelledby="${o.id}"` : ''}>${o.id ? h`<h2 class="m" id="${o.id}">${m}${o.small ? h`<small>${o.small}</small>` : ''}</h2>` : h`<div class="m">${m}${o.small ? h`<small>${o.small}</small>` : ''}</div>`}<div class="w">${w}</div></section>`;
/** Something that the museum does not have yet, said where it is missing. */
export const blank = (what: string, why: string): Raw => h`<p class="ph"><span class="ph-w">Blank:</span> ${what}. ${why}.</p>`;

const links = (list: readonly Link[]): Raw => h`${list.map(([href, words], i) => h`${i ? ' · ' : ''}<a href="${href}">${words}</a>`)}`;

export function shell(p: ShellPage): Raw {
  const f = p.foot;
  const foot = (m: string, w: Raw) => h`<div class="row"><div class="m">${m}</div><div class="w"><p>${w}</p></div></div>`;
  return h`<header class="site-head">
<a class="name" href="/"${p.url === '/' ? raw(' aria-current="page"') : ''}><b>Side by Side</b> <span>a museum of Christianity</span></a>
<nav aria-label="Parts of the museum"><ul>${navItems(p.nav)}</ul></nav>
${findForm({ label: 'Find a church, a place or a name', placeholder: 'A church, a place, a name', button: 'Find' })}
${themeButton()}
</header>
<main id="main" tabindex="-1">
${p.own ? p.main : h`<div class="row first plain-page"><div class="m"></div><div class="w">${p.main}</div></div>`}
</main>
<footer class="site-foot">
${foot('Who made this', h`${f.unchecked} ${links(f.about)}`)}
${foot('All names', links([f.names, ...f.lists]))}
${foot('Listen, give, write', h`${links([...(f.sounds ? [f.sounds] : []), ...(f.support ? [f.support] : []), ...(f.shop ? [f.shop] : [])])}${f.email ? h` · <a href="mailto:${f.email}">${f.email}</a>` : ''} · <a href="${f.code[0]}" rel="external">${f.code[1]}</a>`)}
${foot('Beside this museum', h`<a href="${f.parent.url}" rel="external">${f.parent.name}</a>${f.sisters.map((s) => h` · ${s.url ? h`<a href="${s.url}" rel="external">${s.name}</a>` : s.name}`)}`)}
${foot('Terms', f.terms)}
</footer>`;
}
