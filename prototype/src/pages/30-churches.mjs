// Churches: the table of all seven, one full page, and one page for which there is very little material.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { tt, langName, wd, day, scroll, az, slug, quote } from './00-words.mjs';

export default function (ctx) {
  const churches = [...ctx.content('churches').churches].sort(az((c) => c.name_to_use));
  const councils = ctx.content('councils');
  const people = ctx.content('people').people;
  const places = ctx.content('places').places;
  const by = (n) => churches.find((c) => c.name_to_use.startsWith(n));
  const E = by('Ethiopian'), K = by('Kimbanguist');
  const PAGES = { [E.wikidata]: '/churches/ethiopian-orthodox-tewahedo/', [K.wikidata]: '/churches/kimbanguist/' };
  const census = 'Religious Bodies 1916, Part II, United States Bureau of the Census';

  const label = (c, codes) => codes.filter((l) => c.labels[l]).map((l) => html`<p>${tt(c.labels[l], l)} <small class="ui">${langName(l)}</small></p>`);
  const own = {
    Armenian: (c) => label(c, ['hy']),
    Assyrian: (c) => { const v = c.names_in_own_language['P1705 native label'][0].value; return html`<p>${tt(v.text, v.language)} <small class="ui">Syriac</small></p>`; },
    'Church of South India': (c) => label(c, ['ml', 'ta']),
    Ethiopian: (c) => { const v = c.names_in_own_language['P1705 native label'][0].value; return html`<p>${tt(v.text, v.language)} <small class="ui">Amharic</small></p>`; },
    Kimbanguist: (c) => label(c, ['kg', 'ln']),
    Malankara: (c) => label(c, ['ml']),
    Redeemed: () => html`<p>The record gives its official name in English.</p>`,
  };
  const founders = (c) => c.founder_as_stated.map((f) => f.value.label_en).join(', ');
  const beginning = {
    Armenian: (c) => html`<p>Two records differ. One says “1st century” (proleptic Julian calendar) and gives no reference. The census of 1916 tells of Gregory, “about the year 285 A. D.”</p><p>Named as founder: ${founders(c)}.</p>
${src({ title: census, where: 'page 36', licence: 'public domain' })}`,
    Assyrian: (c) => html`<p>The record gives no date. It names these founders: ${founders(c)}.</p>`,
    'Church of South India': (c) => html`<p>The record states the year ${day({ ...c.inception[0].value, precision: 'year' })} (proleptic Gregorian calendar).</p><p>${ph('day to come', 'the day in the record was imported from an encyclopedia and must be checked')}</p>`,
    Ethiopian: (c) => html`<p>The record names ${founders(c)} as founder.</p><p>${ph('year to come', 'the record holds a year without any reference; it waits for a second source')}</p>`,
    Kimbanguist: (c) => html`<p>The record states ${day(c.inception[0].value)} (proleptic Gregorian calendar), and names ${founders(c)} as founder.</p>`,
    Malankara: () => ph('to come', 'the record states no date and no founder'),
    Redeemed: (c) => html`<p>The record states the year ${day(c.inception[0].value)} (proleptic Gregorian calendar).</p>`,
  };
  const pick = (o, c) => o[Object.keys(o).find((k) => c.name_to_use.startsWith(k))](c);

  const landing = html`
${row(html`Churches<small>${churches.length} in this prototype</small>`, html`<h1>Churches</h1>
<p class="lede">Seven churches in one table, one row for each. The order is the alphabet and nothing else.</p>`, 'first')}
${row(html`Set beside<small>A to Z</small>`, html`
${scroll('The churches of this prototype', html`<table class="wraps">
<caption>What the records state. A record is not the church’s own voice. “Beginning” is what the record says, not a finding of this museum.</caption>
<thead><tr><th scope="col">Name used here</th><th scope="col">In its own languages</th><th scope="col">Beginning, as the record states it</th><th scope="col">Page</th></tr></thead>
<tbody>${churches.map((c) => html`<tr id="${slug(c.name_to_use)}"><th scope="row">${c.name_to_use}</th><td>${pick(own, c)}</td><td>${pick(beginning, c)}${wd(c.wikidata)}</td><td>${PAGES[c.wikidata] ? html`<a href="${PAGES[c.wikidata]}">Open the page<span class="vh">: ${c.name_to_use}</span></a>` : ph('page to come', 'this prototype has two church pages')}</td></tr>`)}</tbody></table>`)}
<p class="note">Dates in Wikidata mostly have no document behind them. Where the record’s own reference is only an import from an encyclopedia, treat the date as a lead.</p>`)}
${row(html`Not here yet`, html`<ul class="plain">
<li>${ph('other churches to come', 'seven stand here to show the pattern; a church that is missing is not less a church')}</li>
<li>${ph('members to come', 'the records hold figures without a date, so none is shown')}</li>
</ul>`)}
${row(html`Further`, html`<p><a href="/beside/councils-received/">Which councils do the records say each church receives?</a></p>`)}`;

  // ---------- the full page ----------
  const beta = E.other_datasets.find((d) => d.dataset.startsWith('Beta maṣāḥǝft Persons'));
  const women = beta.what.match(/: (\d+)$/)[1];
  const art = E.other_datasets.find((d) => d.quote);
  const family = councils.wikidata_statements.find((s) => s.item === 'Q49377');
  const lal = places.find((p) => p.place === 'Lalibela');
  const found = lal.churches_present_in_the_data.by_P140[0];
  const eleni = people.find((p) => p.name_en.startsWith('ʾƎleni')), walatta = people.find((p) => p.name_en.startsWith('Walatta'));
  const addis = places.find((p) => p.place === 'Addis Ababa').records.find((r) => r.same_as_wikidata === 'Q3624');
  const n = (x) => Number(x).toLocaleString('en');
  const eOwn = E.names_in_own_language['P1705 native label'][0].value;

  const full = html`
${row(html`Church<small>Ethiopia</small>`, html`<h1>${E.name_to_use}</h1>
<p class="lede">${tt(eOwn.text, eOwn.language)}</p>
<p>This page sets out what the records state about this church. Its own account of itself is still to come, and the page says where.</p>`, 'first')}
${row(html`Names`, html`<dl class="facts">
<dt>Its own name, Amharic</dt><dd>${tt(eOwn.text, eOwn.language)}</dd>
${['en', 'am', 'ar', 'fr', 'hy', 'hyw', 'ml'].map((l) => html`<dt>${langName(l)}</dt><dd>${tt(E.labels[l], l)}</dd>`)}
</dl>
<p>The record holds names in ${E.number_of_label_languages} languages. These are the ones our file carries. No reader of these languages has checked them.</p>${wd(E.wikidata)}`)}
${row(html`What it teaches`, html`<p>${ph('its own words to come', 'no text by this church about itself is harvested yet')}</p>`)}
${row(html`What the records state`, html`
${said('record', 'Wikidata', html`<p>The record names ${founders(E)} as founder. The reference is an import from an encyclopedia.</p>
<p>${ph('year of its beginning to come', 'the record holds a year without a reference')}</p>
<p>${ph('number of members to come', 'the record holds a figure without a known date')}</p>${wd(E.wikidata)}`)}
${said('record', 'Wikidata and Beta maṣāḥǝft', html`<p>The seat of the church is item Q3624 in the first record. The second record gives that number to Addis Ababa, ${tt(addis.names[0].name, 'am')}.</p>
${src({ title: `Beta maṣāḥǝft Places, ${addis.id}`, licence: addis.licence, checked: false })}`)}
${said('finding', 'an article in the journal Religions', html`${quote(art.quote)}<p>${ph('names of the authors and the page to come', 'our file does not carry them')}</p>
${src({ title: 'Article on African churches, Religions', licence: 'CC BY 4.0', checked: false })}`)}`)}
${row(html`People`, html`
<p>One research project, Beta maṣāḥǝft, holds ${n(beta.count)} records of persons whose faith is given as this church. ${women} of them are women.</p>
<ul class="ways">
<li class="e"><span class="k">A life</span><h2 class="h3"><a href="/lives/eleni/">${eleni.name_en}</a></h2><p>${tt(eleni.names.gez, 'gez')}</p><p>A king’s daughter who held office as governor.</p></li>
<li><span class="k">Also in the list</span><h2 class="h3"><a href="/lives/#${slug(walatta.name_en)}">${walatta.name_en}</a></h2><p>${tt(walatta.names.gez, 'gez')}</p><p>Venerated as a saint, as her record says.</p></li>
</ul>${src({ title: beta.dataset, licence: beta.licence, checked: false })}`)}
${row(html`Places`, html`<p><a href="/atlas/lalibela/">Lalibela</a> ${tt('ላሊበላ፡', 'gez')}. The data names two churches there: ${found.examples.map((x) => x.name_en).join(' and ')}.</p>
<p>Our copy of Wikidata holds ${E.related_items.places_with_coordinates} places with a point on the map that are tied to this church. The five with names in the most languages:</p>
<ul class="plain">${E.related_items.places_most_labels_first.map((x) => html`<li>${x.name_en}</li>`)}</ul>${wd(E.wikidata)}`)}
${row(html`A day`, html`<p><a href="/feasts/epiphany/">Epiphany</a> is the one feast in this prototype.</p>
<p>${ph('how this church keeps the day to come', 'no harvested file states the practice of the Ethiopian and Eritrean churches')}</p>`)}
${row(html`Set beside`, html`
${said('record', 'Wikidata, about the Oriental Orthodox churches together', html`<p>The record counts this church among the Oriental Orthodox churches. In Spanish it says that these churches accept the first three ecumenical councils:</p>${quote(family.quote, 'es')}${wd(family.item, family.name_en)}`)}
<p><a class="btn" href="/beside/councils-received/">Beside the other churches</a> <a class="btn" href="/gatherings/">In the table of gatherings</a></p>`)}
${row(html`To come`, html`<ul class="plain">
<li>${ph('its worship and its chant to come', 'no recording or score of Ethiopian chant is on file')}</li>
<li>${ph('its life today to come', 'the harvest holds titles of 91 articles; none is read yet')}</li>
</ul>`)}`;

  // ---------- the page with very little material ----------
  const kim = people.find((p) => p.name_en === 'Simon Kimbangu');
  const thin = html`
${row(html`Church<small>little on file</small>`, html`<h1>${K.name_to_use}</h1>
<p class="lede">${tt(K.labels.kg, 'kg')}</p>
<p>The records hold very little about this church. That is a gap in our collecting. It says nothing about the church.</p>`, 'first')}
${row(html`Names`, html`<dl class="facts">
${['kg', 'ln', 'fr', 'en'].map((l) => html`<dt>${langName(l)}</dt><dd>${tt(K.labels[l], l)}</dd>`)}
<dt>Longer name, English</dt><dd>${K.aliases_en.find((a) => a.startsWith('Jesus'))}</dd>
</dl>${wd(K.wikidata)}`)}
${row(html`What the records state`, html`
${said('record', 'Wikidata, about the church', html`<p>It gives ${day(K.inception[0].value)} as the beginning (proleptic Gregorian calendar). The reference is an import from an encyclopedia. It names Simon Kimbangu as founder, without a reference.</p>${wd(K.wikidata)}`)}
${said('record', 'Wikidata, about Simon Kimbangu', html`<p>${kim.quotations[0].quote}. The record gives ${day(kim.born[0].value)} as the day of birth. It gives two days of death, each with a reference: ${day(kim.died[1].value)} and ${day(kim.died[0].value)}. We do not choose between them.</p>${wd('Q742357', 'Simon Kimbangu')}`)}`)}
${row(html`How little`, html`<dl class="facts">
<dt>Records tied to it</dt><dd>${K.related_items.items}, both of them people</dd>
<dt>Places on the map</dt><dd>${K.related_items.places_with_coordinates === 0 ? 'none' : K.related_items.places_with_coordinates}</dd>
<dt>Articles listed, not read</dt><dd>${K.other_datasets[0].records}</dd>
<dt>Sources from inside the church</dt><dd>none</dd>
</dl>`)}
${row(html`To come`, html`<ul class="plain">
<li>${ph('its own words to come', 'no source from inside the church is on file')}</li>
<li>${ph('its worship and feasts to come', 'nothing is harvested')}</li>
<li>${ph('its seat to come', 'the record names a place by number only, without a name or a point')}</li>
<li>${ph('which councils and creeds it receives to come', 'no harvested file states it')}</li>
<li>${ph('members to come', 'the record states no figure')}</li>
<li>${ph('a picture to come', 'none with an open licence is on file')}</li>
</ul>`)}
${row(html`Set beside`, html`<p><a href="/churches/">All seven churches in one table</a></p>`)}`;

  const names = (c) => [...Object.entries(c.labels).filter(([l]) => l !== 'te').map(([, v]) => v), ...c.aliases_en,
    ...(typeof c.names_in_own_language === 'object' ? Object.values(c.names_in_own_language).flat().map((x) => x.value.text) : [])];
  return {
    pages: {
      '/churches/': () => page({ path: '/churches/', title: 'Churches', desc: 'Seven churches in one table: the name of each, its name in its own languages, and what the records state.', body: landing }),
      '/churches/ethiopian-orthodox-tewahedo/': () => page({ path: '/churches/ethiopian-orthodox-tewahedo/', title: E.name_to_use, desc: 'Names, people, places and records of the Ethiopian Orthodox Tewahedo Church.', body: full, crumb: [['/churches/', 'Churches']] }),
      '/churches/kimbanguist/': () => page({ path: '/churches/kimbanguist/', title: K.name_to_use, desc: 'What the records hold about the Kimbanguist Church, and what is still to come.', body: thin, crumb: [['/churches/', 'Churches']] }),
    },
    records: churches.map((c) => ({ url: PAGES[c.wikidata] || `/churches/#${slug(c.name_to_use)}`, title: c.name_to_use, kind: 'Church', desc: PAGES[c.wikidata] ? '' : 'a row in the table of churches', names: names(c) })),
  };
}

