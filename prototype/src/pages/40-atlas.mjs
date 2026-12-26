// The atlas: the world on an equal-area map, the same places as a list, and one place in full.
import { html, raw, row, page, said, figure, ph, src } from '../chrome.mjs';
import { mapper, landPath } from '../../../../religions-engine/prototype-kit/map.mjs';
import { tt, langName, wd, scroll, slug, otherScript, bodies, bodyName, placeNames, licence, az } from './00-words.mjs';

const LAND = '/Volumes/LaCie/religion-museums/datasets/places/natural-earth/ne_110m_land.geojson';
// Which side of its mark a name stands on, so that names near each other do not touch.
const SIDE = { antioch: ['end', -8, -1], edessa: ['start', 8, 7], etchmiadzin: ['start', 8, -3], jerusalem: ['end', -8, 7], lalibela: ['start', 8, -2], 'addis-ababa': ['start', 8, 10], rome: ['end', -8, 4], lagos: ['end', -8, 4] };
const SHORT = { 'Kodungallur (Cranganore) and Kottayam': 'Kodungallur, Kottayam', 'Jerusalem, with the Church of the Holy Sepulchre': 'Jerusalem', 'Antioch (Antakya)': 'Antioch', 'Edessa (Şanlıurfa)': 'Edessa', 'Etchmiadzin (Vagharshapat)': 'Etchmiadzin', 'Lagos (Nigeria)': 'Lagos' };

export default function (ctx) {
  const data = ctx.content('places').places;
  const E = ctx.content('churches').churches.find((c) => c.name_to_use.startsWith('Ethiopian'));
  /** The first point that a record of the place itself gives; else the point of a church there. */
  const point = (p) => {
    // Muziris stands first in this entry's records, but the file does not decide whether it is the same town.
    const records = p.place.startsWith('Kodungallur') ? p.records.filter((r) => String(r.id).endsWith('/4430')) : p.records;
    for (const r of records) {
      if (r.dataset === 'Wikidata') continue;
      if (r.latitude != null) return { lat: r.latitude, lon: r.longitude, r };
      if (Array.isArray(r.coordinates)) return { lat: r.coordinates[0].latitude, lon: r.coordinates[0].longitude, r };
    }
    const r = p.records.find((x) => Array.isArray(x.coordinates));
    return r ? { lat: r.coordinates[0].latitude, lon: r.coordinates[0].longitude, r, church: r.name_en } : null;
  };
  const LINK = { Lalibela: '/atlas/lalibela/', 'Jerusalem, with the Church of the Holy Sepulchre': '/shared/jerusalem/' };
  const places = data.map((p) => ({ p, name: SHORT[p.place] || p.place, id: slug((SHORT[p.place] || p.place).split(',')[0]), at: point(p), link: LINK[p.place] })).sort(az((x) => x.name));
  const recSrc = (r) => src({ title: `${r.dataset}, ${String(r.id).replace('http://syriaca.org/', '')}`, licence: licence(r.licence), checked: false });

  const m = mapper({ projection: 'equalEarth', lon0: 10, width: 1000 });
  const land = landPath(LAND, m, 0.6);
  const marks = places.filter((x) => x.at).map((x) => {
    const [cx, cy] = m.pt(x.at), [anchor, dx, dy] = SIDE[x.id] || ['start', 8, 4];
    return html`<a class="pl" data-place="${x.id}" href="${x.link || '#' + x.id}" aria-label="${x.name}"><circle cx="${cx}" cy="${cy}" r="4.5"/><text x="${cx}" y="${cy}" text-anchor="${anchor}" style="--dx:${dx}px;--dy:${dy}px" aria-hidden="true">${x.name}</text></a>`;
  });
  const drawing = html`<figure class="atlas" aria-label="Map of the places in this prototype">
<svg viewBox="0 0 ${m.width} ${m.height}" role="group" aria-label="World map with ${marks.length} places. The list below holds the same places."><path class="grat" d="${m.graticule(30)}"/><path class="land" d="${land}"/>${marks}</svg>
<div class="tools" data-map-tools hidden><button type="button" data-zoom="in" aria-label="Closer">+</button><button type="button" data-zoom="out" aria-label="Farther">−</button><button type="button" data-zoom="reset">Whole world</button></div>
</figure>`;

  const scripts = (p) => { const seen = new Set(); return placeNames(p).filter((n) => n.lang && n.lang !== 'ota' && n.r.id !== 'LOC1890BetaMa' && otherScript(n.text) && !/^(ܡܕܝܢܬܐ)$/.test(n.text) && !seen.has(n.text) && seen.add(n.text)); };
  const counted = (f) => f.by_P140.length ? html`${bodies(f).map((b, i) => html`${i ? '; ' : ''}${bodyName(b)} ${b.items}`)}.` : html`none in our copy. That is a gap in the data, not a statement about the place.`;
  const entry = (x) => html`<li id="${x.id}" data-place="${x.id}"><h2>${x.link ? html`<a href="${x.link}">${x.name}</a>` : x.name}</h2>
${scripts(x.p).length ? html`<p>${scripts(x.p).slice(0, 6).map((n, i) => html`${i ? ' · ' : ''}${tt(n.text, n.lang)}`)}</p>` : ''}
${x.name === 'Etchmiadzin' ? html`<p>The mark and the Armenian name are those of the cathedral.</p>` : ''}
${x.at.church ? html`<p>The mark stands at one church: ${x.at.church}. ${ph('point of the town to come', 'no record of the town itself on file gives one')}</p>` : ''}
<p class="ui">Latitude ${x.at.lat.toFixed(2)}, longitude ${x.at.lon.toFixed(2)}</p>${recSrc(x.at.r)}
<p>Churches in the data nearby: ${counted(x.p.churches_present_in_the_data)}</p>
${x.p.churches_present_Kottayam ? html`<p>Near Kottayam: ${counted(x.p.churches_present_Kottayam)} The mark on the map stands at Kodungallur; at this size the two would cover each other.</p>` : ''}
${x.name === 'Jerusalem' ? html`<p>At the Church of the Holy Sepulchre the data names some bodies, and the list is not complete. <a href="/shared/jerusalem/">The page on Jerusalem says more</a>.</p>` : ''}</li>`;

  const landing = html`
${row(html`Atlas<small>${places.length} places</small>`, html`<h1>Atlas</h1>
<p class="lede">Ten places, on the map and in a list. The map keeps every land at its true size against the others. It shows no borders of states.</p>`, 'first')}
<div data-ui="map">
${row(html`The map`, html`${drawing}
<p class="note in">Choose a mark to go to its entry. With scripts you can come closer, and drag the map. The list below holds the same places. ${src({ title: 'Land: Natural Earth, 1:110 million', licence: 'public domain' })}</p>`, 'full')}
${row(html`The same places<small>A to Z</small>`, html`
<p>The numbers count entries in our copy of Wikidata near each point: churches, but also some orders, dioceses and institutions. They do not count people. A church that is missing here proves nothing.</p>
<ol class="plain places">${places.map(entry)}</ol>${src({ title: 'Counts of churches: Wikidata', licence: 'CC0 1.0', checked: false })}`)}
</div>
${row(html`Not here yet`, html`<p>${ph('more places to come', 'ten stand here to show the pattern; the Americas and Oceania have none yet')}</p>`)}`;

  // ---------- Lalibela ----------
  const L = data.find((p) => p.place === 'Lalibela');
  const at = point(L), found = L.churches_present_in_the_data;
  const mary = L.records.find((r) => r.id === 'LOC1890BetaMa');
  const george = E.related_items.places_most_labels_first.find((x) => x.name_en === 'Church of Saint George');
  // The Beta maṣāḥǝft records give a name in script and then the same name in Latin letters.
  const pairs = [];
  for (const r of L.records) {
    if (r.dataset === 'Pleiades') { pairs.push({ what: 'Place', lang: 'en', text: r.names[0].attested, roman: '', r }); continue; }
    for (let i = 0; i < r.names.length; i++) { const n = r.names[i], next = r.names[i + 1];
      if (otherScript(n.name)) { pairs.push({ what: r === mary ? 'A church there' : /site/.test(next.name) ? 'Archaeological site' : 'Town', lang: n.language, text: n.name, roman: next.name.replace(/ \(.*\)$/, ''), r }); i++; }
      else pairs.push({ what: 'A church there', lang: null, text: n.name, roman: '', r }); }
  }
  const lalibela = html`
${row(html`Place<small>Ethiopia</small>`, html`<h1>Lalibela</h1><p class="lede">${tt('ላሊበላ፡', 'gez')}</p>`, 'first')}
${row(html`Seen`, figure(ctx.pictures.lalibela, { lazy: false }))}
${row(html`Churches there<small>as the data finds them</small>`, html`
${scroll('Churches that the data finds at Lalibela', html`<table class="wraps"><caption>Every church that our copy of Wikidata names within 5 kilometres. ${found.by_P140.length === 1 ? 'It names one.' : ''} A church that is missing here proves nothing.</caption>
<thead><tr><th scope="col">Church</th><th scope="col">Buildings named</th><th scope="col">Point, latitude and longitude</th><th scope="col">Source</th></tr></thead>
<tbody>${found.by_P140.map((b) => html`<tr><th scope="row"><a href="/churches/ethiopian-orthodox-tewahedo/">${b.label_en}</a></th><td>${b.examples.map((x) => html`<p>${x.name_en}</p>`)}</td>
<td><p>Beta Māryām: ${mary.coordinates[0].latitude.toFixed(4)}, ${mary.coordinates[0].longitude.toFixed(4)}</p><p>Church of Saint George: ${george.coordinates.latitude.toFixed(4)}, ${george.coordinates.longitude.toFixed(4)}</p></td>
<td>${b.examples.map((x) => wd(x.id))}${recSrc(mary)}</td></tr>`)}</tbody></table>`)}
<p>${ph('other communities to come', 'the data names a church for a building; it does not say who lives and prays in the town')}</p>`)}
${row(html`Names`, scroll('Names of Lalibela', html`<table class="wraps"><caption>The names in the records, each in the script of the record.</caption>
<thead><tr><th scope="col">What is named</th><th scope="col">Name</th><th scope="col">In Latin letters</th><th scope="col">Language, as stated</th><th scope="col">Source</th></tr></thead>
<tbody>${pairs.map((x) => html`<tr><th scope="row">${x.what}</th><td>${x.lang ? tt(x.text, x.lang) : x.text}</td><td>${x.roman || '–'}</td><td>${x.lang ? langName(x.lang) : 'not stated'}</td><td>${recSrc(x.r)}</td></tr>`)}</tbody></table>`))}
${row(html`Where`, html`<p>Latitude ${at.lat.toFixed(4)}, longitude ${at.lon.toFixed(4)}.</p>${recSrc(at.r)}<p><a href="/atlas/#lalibela">In the list of places</a></p>`)}
${row(html`To come`, html`<ul class="plain">
<li>${ph('when the churches were cut, and by whom, to come', 'no content file states it; 69 article titles are listed and not yet read')}</li>
<li>${ph('pilgrimage and worship today to come', 'no source from the church is harvested')}</li></ul>`)}`;

  return {
    pages: {
      '/atlas/': () => page({ path: '/atlas/', title: 'Atlas', desc: 'Ten places on an equal-area map and in a list, with the churches that the data finds there.', body: landing }),
      '/atlas/lalibela/': () => page({ path: '/atlas/lalibela/', title: 'Lalibela', desc: 'Lalibela in Ethiopia: its names in the records and the churches that the data finds there.', body: lalibela, crumb: [['/atlas/', 'Atlas']] }),
    },
    records: places.filter((x) => x.name !== 'Jerusalem').map((x) => ({ url: x.link || `/atlas/#${x.id}`, title: x.name, kind: 'Place', desc: x.link ? '' : 'an entry in the atlas',
      names: [x.p.place, ...placeNames(x.p).flatMap((n) => [n.text, n.roman]).filter(Boolean)] })),
  };
}
