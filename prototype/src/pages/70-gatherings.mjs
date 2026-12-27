// Gatherings and partings: councils and a creed as rows, the seven churches as columns. A cell has a state only where
// a harvested statement supports it; the statement stands under the table with its number.
import { html, row, page, said, ph, src, blank } from '../chrome.mjs';
import { wd, quote, scroll, az, yearOf } from './00-words.mjs';

export default function (ctx) {
  const C = ctx.content('councils');
  const churches = [...ctx.content('churches').churches].sort(az((c) => c.name_to_use));
  const council = (id) => C.councils.find((c) => c.id === id);
  const cen = (part) => C.statements_1916_census.find((s) => s.quote.includes(part));
  const wiki = (item) => C.wikidata_statements.find((s) => s.item === item);
  const census = (s) => src({ title: 'Religious Bodies 1916, Part II, United States Bureau of the Census', where: `page ${s.printed_page}`, licence: 'public domain', checked: false });
  const own = html`<p>${ph('the churches’ own statements', 'we have none yet')}</p>`;

  const three = cen('first three General Councils'), notAdopted = cen('not adopted the formulae'), synod = cen('491 A. D.'), creed = cen('founded on the Nicene Creed');
  const two = wiki('Q3562325'), ori = wiki('Q49377');
  const WHO = 'United States census of religious bodies, 1916';
  const notes = [
    ['record', WHO, html`<p>On the Armenian Church:</p>${quote(three.quote)}${census(three)}`],
    ['record', WHO, html`<p>On the Armenian Church and the Council of Chalcedon:</p>${quote(notAdopted.quote)}${census(notAdopted)}`],
    ['record', WHO, html`<p>On the Armenian Church and the Council of Chalcedon:</p>${quote(synod.quote)}${census(synod)}`],
    ['record', 'Wikidata', html`<p>On the Assyrian Church of the East and the Ancient Church of the East:</p>${quote(two.quote)}<p>The word “only” is why later councils stand here as not received. Chalcedon is left open, because accounts differ (note 7). Wikidata gives no document for its words.</p>${wd(two.item, two.name_en)}`],
    ['record', 'Wikidata', html`<p>On the Oriental Orthodox churches together. Wikidata counts the Armenian, Ethiopian and Malankara churches among them. The words are Spanish. They say that these churches accept the first three ecumenical councils:</p>${quote(ori.quote, 'es')}<p>This is said of the whole family, not of one church alone.</p>${wd(ori.item, ori.name_en)}`],
    ['record', WHO, html`<p>On the Armenian Church and the Nicene Creed:</p>${quote(creed.quote)}${census(creed)}`],
    ['finding', 'Sebastian Brock, scholar of Syriac', html`<p>On the Church of the East and the Council of Chalcedon:</p><p>This church rejected the Council of Ephesus of 431. About Chalcedon it was less clear. Its profession of faith of the year 554 comes close to what Chalcedon said. Yet Patriarch Ishoʿyahb II, who led it from 628 to 646, wrote that the bishops at Chalcedon meant to restore the faith and still slipped away from it, because their words were weak.</p>${src({ title: 'The Christology of the Church of the East in the Synods of the Fifth to Early Seventh Centuries', by: 'S. Brock, in Aksum–Thyateira, London 1985', where: 'https://www.gospelstudies.org.uk/biblicalstudies/pdf/aksum-thyatiera/aksum-thyateira_02-brock.pdf', licence: 'told in our own words', checked: false })}${src({ title: 'The Christology of the Church of the East', by: 'S. P. Brock, Religions 15 (2024), 457', where: 'https://www.mdpi.com/2077-1444/15/4/457', licence: 'CC BY', checked: false })}`],
  ];

  const R = 'received', N = 'not-received', OPEN = 'open';
  // rows: [Wikidata item, { church: [state, notes…] }]
  const first3 = { Armenian: [R, 1, 5], Ethiopian: [R, 5], Malankara: [R, 5] };
  const later = { Assyrian: [N, 4] };
  const rows = [
    ['Q133331', { ...first3, Assyrian: [R, 4] }],
    ['Q179826', { ...first3, Assyrian: [R, 4] }],
    ['Q184332', { ...first3, ...later }],
    ['Q1258045', {}],
    ['Q170531', { Assyrian: [OPEN, 4, 7], Armenian: [N, 2, 3] }],
    ['Q2991988', {}],
    ['Q205227', later], ['Q208037', later], ['Q187201', later],
  ];
  const years = (c) => {
    if (c.date === 'not_on_the_drive') return c.description_en.match(/^\d+/)[0];
    const v = (k) => (c.date[k] || []).map((x) => yearOf(x.value));
    const from = v('P580')[0] ?? v('P585')[0], to = v('P582').at(-1) ?? from;
    return from === to ? String(from) : `${from}–${to}`;
  };
  const refs = (ns) => html` <small class="ui">${ns.map((n, i) => html`${i ? ', ' : ''}<a href="#note-${n}">note ${n}</a>`)}</small>`;
  const cell = (c, map) => { const k = Object.keys(map).find((n) => c.name_to_use.startsWith(n));
    return k && map[k][0] === OPEN ? html`<td>Accounts differ${refs(map[k].slice(1))}</td>` : k ? html`<td data-state="${map[k][0]}">${refs(map[k].slice(1))}</td>` : html`<td>${blank('we have no statement yet', 'no source we have says whether this church receives this council')}</td>`; };

  const main = html`${scroll('Councils and one creed, by church', html`<table class="wraps">
<caption>Read down a column for one church. A sign stands only where a source says so; the note gives its words. “Accounts differ” means that sources do not agree. A dashed cell does not mean that a church refuses a council. It means that we have no statement.</caption>
<thead><tr><th scope="col">Gathering</th>${churches.map((c) => html`<th scope="col">${c.name_to_use}</th>`)}</tr></thead>
<tbody>${rows.map(([id, map]) => { const c = council(id); return html`<tr><th scope="row">${c.name_en}<br>${years(c)}</th>${churches.map((x) => cell(x, map))}</tr>`; })}
<tr><th scope="row">Nicene Creed<br>381, as two files say</th>${churches.map((x) => cell(x, { Armenian: [R, 6] }))}</tr></tbody></table>`)}`;

  const eo = cen('seven Ecumenical'), lith = cen('first seven'), pol = cen('first four'), nic2 = wiki('Q187201');
  const others = html`
${said('record', WHO, html`<p>On the Eastern Orthodox Churches:</p>${quote(eo.quote)}${census(eo)}`)}
${said('record', WHO, html`<p>On the Lithuanian National Catholic Church:</p>${quote(lith.quote)}${census(lith)}`)}
${said('record', WHO, html`<p>On the Polish National Catholic Church of America:</p>${quote(pol.quote)}${census(pol)}`)}
${said('record', 'Wikidata', html`<p>On the ${nic2.name_en}:</p>${quote(nic2.quote)}${wd(nic2.item, nic2.name_en)}`)}`;

  // the councils that no statement ties to one of the seven churches
  const shown = new Set(rows.map(([id]) => id));
  const rest = C.councils.filter((c) => !shown.has(c.id) && c.id !== 'Q17012765').sort((a, b) => parseInt(years(a), 10) - parseInt(years(b), 10));
  const TWO = { // the years in the description of a record and in its date field differ
    Q321032: 'One field says 1431–1445, another 1431–1449', Q1076411: 'One field says 1341–1368, another 1341–1351', Q190857: 'One field says 1869–1870, another gives 1871 as a second end' };
  const restTable = scroll('Other councils in the records', html`<table class="wraps"><caption>Years as one record states them. No file we hold says which of the seven churches receive these.</caption>
<thead><tr><th scope="col">Gathering</th><th scope="col">Years, as stated</th><th scope="col">What the record calls it</th></tr></thead>
<tbody>${rest.map((c) => html`<tr><th scope="row">${c.name_en}</th><td>${TWO[c.id] || years(c)}</td><td>${c.description_en}</td></tr>`)}</tbody></table>`);

  // creeds and confessions that stand in both files, so that the years can be compared
  const Y = (id) => C.creeds_and_confessions.find((x) => x.id === id).year_as_stated;
  const both = [
    ['Apostles’ Creed', null], ['Athanasian Creed', 'athanasian_creed.json', 'athanasian-traditional.json'], ['Nicene Creed', 'nicene_creed.json', 'nicene-381.json'],
    ['Chalcedonian Definition', 'chalcedonian_definition.json', 'chalcedon-451.json'], ['Zwingli’s 67 Articles', 'zwinglis_67_articles.json', 'zwingli-67-1523.json'],
    ['Ten Theses of Berne', 'ten_theses_of_berne.json', 'berne-1528.json'], ['Heidelberg Catechism', 'heidelberg_catechism.json', 'heidelberg-1563.json'],
    ['Westminster Confession of Faith', 'westminster_confession_of_faith.json', 'wcf-1646.json'], ['Westminster Larger Catechism', 'westminster_larger_catechism.json', 'wlc-1648.json'],
    ['Westminster Shorter Catechism', 'westminster_shorter_catechism.json', 'wsc-1648.json'], ['Keach’s Catechism', 'keachs_catechism.json', 'keach-1677.json'], ['1689 London Baptist Confession', 'london_baptist_1689.json', 'lbcf-1689.json'],
  ].sort((a, b) => a[0].localeCompare(b[0], 'en'));
  const yr = ([, a, b]) => !a ? ph('the year', 'two files differ by centuries; a scholar must decide') : String(Y(a)) === String(Y(b)) ? `${Y(a)}, in both files` : `One file says ${Y(a)}, another says ${Y(b)}`;
  const creeds = html`${scroll('Creeds and confessions', html`<table class="wraps"><caption>Creeds and confessions that stand in two collections of texts, with the year that each collection gives.</caption>
<thead><tr><th scope="col">Text</th><th scope="col">Year</th><th scope="col">Churches that receive it</th></tr></thead>
<tbody>${both.map((x) => html`<tr><th scope="row">${x[0]}</th><td>${yr(x)}</td><td>${x[0] === 'Nicene Creed' ? html`Armenian Apostolic Church, as a record of 1916 says (<a href="#note-6">note 6</a>). ` : ''}${ph(x[0] === 'Nicene Creed' ? 'the other churches' : 'the churches', 'no source we have says which church receives this text')}</td></tr>`)}</tbody></table>`)}
${src({ title: 'Creeds.json and christian-standards, two collections of creeds as data', licence: 'mixed, stated text by text', checked: false })}
<p>${ph('the texts', 'the Nicene Creed is said with and without one added word, the “Filioque”; which form a file holds must be checked first')}</p>`;

  const body = html`
${row(html`Gatherings<small>and partings</small>`, html`<h1>Gatherings and partings</h1>
<p class="lede">Churches met in councils. Some received what a council said, and some did not. Read across for one council, and down for one church.</p>
<p>This question matters more to some churches than to others. A Kimbanguist or a Pentecostal reader might ask first about healing, baptism, the Spirit, or who may preach.</p>
<p>${ph('a table like this one for healing, baptism, the Spirit, and who may preach', 'we have no statements of the churches on these questions yet')}</p>`, 'first')}
${row(html`Set beside<small>${rows.length} councils, 1 creed, ${churches.length} churches</small>`, main, 'full')}
${row(html`Notes<small>the words behind the signs</small>`, html`${notes.map((n, i) => html`<div id="note-${i + 1}"><p class="rub ui">Note ${i + 1}</p>${said(...n)}</div>`)}
<p>All seven are words about a church from outside it.</p>${own}`)}
${row(html`Two rows without a sign`, html`
<p>For the Second Council of Ephesus, one record marks a line as supported by the Oriental Orthodox churches and disputed by “Chalcedonian Christianity”. It does not say plainly that they receive the council, so no cell is filled.</p>${wd('Q170531', 'Council of Chalcedon')}
<p>The Synod of Beth Lapat was a “council of the Church of the East”. That historical church is the common past of several churches, so the row is not given to one of them.</p>${wd('Q2991988', 'Synod of Beth Lapat')}`)}
${row(html`Said of other churches`, others)}
${row(html`Other councils<small>${rest.length} in the records</small>`, html`${restTable}${src({ title: 'Wikidata, one item for each council', licence: 'CC0 1.0', checked: false })}`)}
${row(html`Creeds and confessions<small>${both.length} of them</small>`, creeds)}
${row(html`Further`, html`<p><a href="/beside/councils-received/">The same question, with the words set beside each other</a></p>`)}`;

  return {
    pages: { '/gatherings/': () => page({ path: '/gatherings/', title: 'Gatherings and partings', desc: 'Councils and a creed as rows, seven churches as columns. A sign stands only where a record says so.', body }) },
    records: [...rows.map(([id]) => council(id)).map((c) => ({ url: '/gatherings/', title: c.name_en, kind: 'Gathering', desc: `${years(c)}, a row in the table of gatherings`, names: [c.name_en, c.description_en] })),
      { url: '/gatherings/', title: 'Nicene Creed', kind: 'Gathering', desc: 'a row in the table of gatherings', names: ['Niceno-Constantinopolitan Creed'] }],
  };
}
