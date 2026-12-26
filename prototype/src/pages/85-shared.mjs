// Subjects shared with the sister museums. Each museum tells its own faith's account; Islam's own is a link.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { tt, langName, wd, quote, scroll, bodies, bodyName, licence, missing } from './00-words.mjs';

export default function (ctx) {
  const J = ctx.content('places').places.find((p) => p.place.startsWith('Jerusalem'));
  const H = J.church_of_the_holy_sepulchre, near = J.churches_present_in_the_data;
  const rec = (d) => J.records.find((r) => r.dataset.startsWith(d));
  const syr = rec('Syriac'), beta = rec('Beta'), ple = rec('Pleiades');
  const cite = (r) => src({ title: `${r.dataset}, ${String(r.id).replace('http://syriaca.org/', '')}`, licence: licence(r.licence), checked: false });

  const rows = [
    ...syr.names.map((n) => [n.language, n.name, '', syr]),
    ['gez', beta.names[1].name, beta.names[2].name, beta],
    ...ple.names.filter((n) => n.attested && n.language === 'grc').map((n) => ['grc', n.attested, n.transliterated, ple]),
    ...ple.names.filter((n) => !n.attested && ['la', 'hbo', 'heb', 'akk', 'arb'].includes(n.language) && /^(Aelia|Yǝrušȧlayim|Ursalimmu|Urusalim|al-Quds)/.test(n.transliterated)).map((n) => [n.language, n.language === 'la' ? n.transliterated : null, n.language === 'la' ? '' : n.transliterated, ple]),
  ].sort((a, b) => langName(a[0]).localeCompare(langName(b[0]), 'en'));

  const HS = ['el', 'grc', 'ar', 'hy', 'ka', 'la', 'arc', 'ru', 'fr', 'en'].filter((l) => H.labels[l]).sort((a, b) => langName(a).localeCompare(langName(b), 'en'));
  const listed = H.churches_P140.map((c) => c.value);
  const known = listed.filter((v) => !missing(v.label_en)).map((v) => v.label_en).sort(), unnamed = listed.filter((v) => missing(v.label_en));

  const jerusalem = html`
${row(html`Shared subject<small>a city</small>`, html`<h1>Jerusalem</h1>
<p class="lede">Jerusalem is holy to more than one faith. This page tells only what our records say of the city and its churches. Each sister museum tells its own.</p>`, 'first')}
${row(html`For Christians`, html`
${said('finding', 'the Syriac Gazetteer', html`${quote(syr.abstract.quote)}${cite(syr)}`)}
<p>${ph('what the city means in each church’s own words to come', 'no text by a church about Jerusalem is harvested yet')}</p>`)}
${row(html`Names<small>A to Z by language</small>`, html`
${scroll('Names of Jerusalem', html`<table class="wraps"><caption>The city’s names in the records. They belong to several communities, and none stands first by rule. This is a choice from a longer list.</caption>
<thead><tr><th scope="col">Language</th><th scope="col">Name</th><th scope="col">In Latin letters, as the record gives it</th><th scope="col">Source</th></tr></thead>
<tbody>${rows.map(([l, n, r, s]) => html`<tr><th scope="row">${langName(l)}</th><td>${n ? tt(n, l) : ph('in its script to come', 'the record gives Latin letters only')}</td><td>${r || '–'}</td><td>${cite(s)}</td></tr>`)}</tbody></table>`)}`)}
${row(html`The Church of the Holy Sepulchre`, html`
<dl class="facts">${HS.map((l) => html`<dt>${langName(l)}</dt><dd>${tt(H.labels[l], l)}</dd>`)}</dl>
${said('record', 'Wikidata', html`<p>The record names these bodies at the church: ${known.join('; ')}. It names the Greek Orthodox Patriarchate of Jerusalem and the Latin Patriarchate of Jerusalem beside them. ${unnamed.length ? bodyName({ id: unnamed[0].id }) : ''}</p>
<p><b>This list is not complete.</b> The record does not say how the building is shared. Other churches may have a part in it. No file that we have opened says so, one way or the other.</p>${wd(H.id, H.name_en)}`)}
<p>${ph('all who pray there, and how they share it, to come', 'this needs a source from each of the churches')}</p>`)}
${row(html`Churches in the city<small>A to Z</small>`, html`
${scroll('Churches that the data finds in Jerusalem', html`<table class="wraps"><caption>Bodies that our copy of Wikidata names within 6 kilometres of the old city’s point, with one or two examples each. The names are the data’s; some overlap. A body that is missing here proves nothing.</caption>
<thead><tr><th scope="col">Church or tradition, as named</th><th scope="col">Examples</th></tr></thead>
<tbody>${bodies(near).map((b) => html`<tr><th scope="row">${bodyName(b)}</th><td>${b.examples.map((x) => x.name_en).join('; ')}</td></tr>`)}</tbody></table>`)}${src({ title: `Wikidata, ${near.items} items`, licence: 'CC0 1.0', checked: false })}`)}
${row(html`In the sister museums`, html`<ul class="plain">
<li><a href="https://islam.museum/">islam.museum</a> tells of the city in Islam. This museum does not retell it.</li>
<li>The museum of Judaism tells of the city in Judaism. ${ph('link to come', 'that museum is not open yet')}</li>
<li>${ph('one shared table of dates to come', 'the museums will write it together, in neutral words')}</li></ul>`)}
${row(html`Further`, html`<p><a href="/atlas/#jerusalem">Jerusalem in the atlas</a></p>`)}`;

  const landing = html`
${row(html`Shared`, html`<h1>Shared with the sister museums</h1>
<p class="lede">Some places, people and books are holy to more than one faith. No faith is told here on behalf of another. Each museum tells its own account and links to the others.</p>`, 'first')}
${row(html`In this prototype<small>1 subject</small>`, html`<ul class="ways">
<li class="e"><span class="k">A city</span><h2 class="h3"><a href="/shared/jerusalem/">Jerusalem</a></h2><p>Its names in the records, and the churches that the data finds there.</p></li>
<li><span class="k">To come</span><p>${ph('other shared subjects to come', 'the museums have a list; the pages are not written')}</p></li></ul>`)}
${row(html`The museums`, html`<ul class="plain">
<li><a href="https://islam.museum/">islam.museum</a></li>
<li>The museum of Judaism. ${ph('link to come', 'not open yet')}</li>
<li>The museum of Hinduism. ${ph('link to come', 'not open yet')}</li>
<li>The museum of Buddhism. ${ph('link to come', 'not open yet')}</li></ul>`)}`;

  return {
    pages: {
      '/shared/': () => page({ path: '/shared/', title: 'Shared with the sister museums', desc: 'Subjects that are holy to more than one faith. Each museum tells its own account.', body: landing }),
      '/shared/jerusalem/': () => page({ path: '/shared/jerusalem/', title: 'Jerusalem', desc: 'Jerusalem: its names in the records and the churches that the data finds there.', body: jerusalem, crumb: [['/shared/', 'Shared']] }),
    },
    records: [{ url: '/shared/jerusalem/', title: 'Jerusalem', kind: 'Subject', desc: 'shared with the sister museums', names: [...rows.flatMap(([, n, r]) => [n, r]).filter(Boolean), ...HS.map((l) => H.labels[l]), 'Holy Sepulchre'] }],
  };
}
