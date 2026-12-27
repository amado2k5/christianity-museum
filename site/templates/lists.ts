// The lists: the churches as a table, the places on a map and in a list, everything else in rows; and every page by name.
import { landCredit, placeMap } from '#engine/site/design/map.ts';
import { rows, type ListSheet, type NamesSheet } from '#engine/site/design/layout.ts';
import { name } from '#engine/site/kit/parts.ts';
import type { Row } from '#engine/site/kit/views.ts';
import { langName } from '#engine/site/lib/labels.ts';
import { h, type Raw } from '#engine/site/lib/html.ts';
import { row } from './shell.ts';

const table = (list: readonly Row[]): Raw => h`<div class="scroll" role="region" aria-label="The churches in one table" tabindex="0"><table class="wraps">
<caption>What the records state. The order is the alphabet and nothing else.</caption>
<thead><tr><th scope="col">Name used here</th><th scope="col">In its own languages</th><th scope="col">What it is</th><th scope="col">In time</th></tr></thead>
<tbody>${list.map((x) => h`<tr><th scope="row">${x.url ? h`<a href="${x.url}">${x.label}</a>` : x.label}</th><td>${x.names.length ? x.names.map((n) => h`<p>${name(n.text, n.lang)} <small class="ui">${langName(n.lang)}</small></p>`) : h`<span class="ph"><span class="ph-w">Blank:</span> its own name</span>`}</td><td>${x.kind}${x.desc ? h`<p class="note">${x.desc}</p>` : ''}</td><td>${x.when || h`<span class="ph"><span class="ph-w">Blank:</span> its beginning</span>`}</td></tr>`)}</tbody></table></div>`;

export function list(p: ListSheet): Raw {
  const { store, cls, page } = p;
  const first = row(p.list.title, h`<h1>${p.list.title}</h1><p class="lede">${p.list.lede}</p>`, { cls: 'first', small: p.count });
  if (cls === 'tradition') return h`${p.crumbs}${first}${row('Set beside', h`${table(page.rows)}${p.pager}`, { id: 'h-list', cls: 'full', small: 'A to Z' })}`;
  const entries = p.kinds.length > 1 ? h`${p.kinds.map((k) => row(k.label, rows(store, k.rows), { id: `h-${k.rows[0]!.r.kind}` }))}` : row('A to Z', rows(store, page.rows), { id: 'h-list' });
  if (cls !== 'place') return h`${p.crumbs}${first}${entries}${p.pager}`;
  const map = page.n === 1 ? placeMap(store, p.items, { projection: 'equalEarth', lon0: 10, graticule: 30, tol: 0.8, label: 'World map with the places of the museum. The list below holds the same places.', words: { closer: '+', farther: '−', whole: 'Whole world' } }) : '';
  const places = h`<ol class="plain places">${page.rows.map((x) => h`<li data-place="${x.r.slug}"><h3>${x.url ? h`<a href="${x.url}">${x.label}</a>` : x.label}</h3><p class="ui">${[x.kind, x.when].filter(Boolean).join(' · ')}${x.names.map((n) => h` ${name(n.text, n.lang)}`)}</p>${x.desc ? h`<p>${x.desc}</p>` : ''}</li>`)}</ol>${p.pager}`;
  return h`${p.crumbs}${first}<div data-ui="map">
${map ? row('The map', h`<figure class="atlas">${map}</figure><p class="note in">Choose a mark to open its page. With scripts you can come closer, and drag the map. It shows no borders of states. ${landCredit}</p>`, { id: 'h-map', cls: 'full' }) : ''}
${row('The places', places, { id: 'h-list', small: 'A to Z' })}</div>`;
}

export const names = (p: NamesSheet): Raw => h`${p.crumbs}
${row(p.title, h`<h1>${p.title}</h1><p class="lede">${p.lede}</p>${p.letters}`, { cls: 'first', small: p.count })}
${p.parts.map((x) => row(x.letter, rows(p.store, x.rows), { id: `h-l-${x.letter.toLowerCase()}` }))}${p.pager}`;
