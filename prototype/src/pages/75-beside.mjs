// Set beside: one subject, the churches in columns, each cell a quotation with its source, or a placeholder.
import { html, raw, row, page, said, ph, src, blank } from '../chrome.mjs';
import { wd, quote, az, slug } from './00-words.mjs';

export default function (ctx) {
  const C = ctx.content('councils');
  const passage = ctx.content('passage');
  const churches = ctx.content('churches').churches;
  const cen = (part) => C.statements_1916_census.find((s) => s.quote.includes(part));
  const wiki = (item) => C.wikidata_statements.find((s) => s.item === item);
  const census = (part) => { const s = cen(part); return html`<p class="ui rub">Record: United States census of religious bodies, 1916</p>${quote(s.quote)}${src({ title: 'Religious Bodies 1916, Part II', where: `page ${s.printed_page}`, licence: 'public domain', checked: false })}`; };
  const wikidata = (item, before = '', lang) => { const s = wiki(item); return html`<p class="ui rub">Record: Wikidata</p>${before ? html`<p>${before}</p>` : ''}${quote(s.quote, lang)}${wd(s.item, s.name_en)}`; };
  const no = blank('we have no statement yet', 'no source we have answers this for this church');
  const family = () => wikidata('Q49377', 'Of the Oriental Orthodox churches together, in Spanish: they accept the first three ecumenical councils.', 'es');

  const W = {
    'Armenian Apostolic Church': { councils: () => html`${census('first three General Councils')}${family()}`, chalcedon: () => html`${census('not adopted the formulae')}${census('491 A. D.')}`, creed: () => census('founded on the Nicene Creed') },
    'Assyrian Church of the East': { councils: () => wikidata('Q3562325', 'Of this church and the Ancient Church of the East:'),
      chalcedon: () => html`<p><b>Accounts differ.</b> Wikidata counts only the first two councils. Sebastian Brock, a scholar of Syriac, finds a less clear picture. The church’s profession of faith of 554 comes close to what Chalcedon said. A patriarch of the 7th century wrote that the bishops there meant to restore the faith, but slipped away from it through weak words.</p>${src({ title: 'The Christology of the Church of the East in the Synods of the Fifth to Early Seventh Centuries', by: 'S. Brock, in Aksum–Thyateira, London 1985', where: 'https://www.gospelstudies.org.uk/biblicalstudies/pdf/aksum-thyatiera/aksum-thyateira_02-brock.pdf', licence: 'told in our own words', checked: false })}` },
    'Ethiopian Orthodox Tewahedo Church': { councils: family },
    'Malankara Orthodox Syrian Church': { councils: family },
    'Eastern Orthodox Churches': { councils: () => census('seven Ecumenical'), creed: () => html`<p>Named in the words above: the “Niceo-Constantinopolitan Creed in its original wording”.</p>` },
    'Lithuanian National Catholic Church': { councils: () => census('first seven'), creed: () => html`<p>Named in the words above: the “Niceno-Constantinopolitan creed”.</p>` },
    'Polish National Catholic Church of America': { councils: () => census('first four') },
    'Roman Catholic Church': { councils: () => html`<p>Four councils counted, in four records:</p>${['Q732816', 'Q10951', 'Q543076', 'Q172991'].map((i) => wikidata(i, wiki(i).name_en + ':'))}`, creed: () => census('Athanasian Creed') },
  };
  const cols = [...churches.map((c) => c.name_to_use), 'Eastern Orthodox Churches', 'Lithuanian National Catholic Church', 'Polish National Catholic Church of America', 'Roman Catholic Church']
    .sort(az((x) => x)).map((name) => ({ name, id: slug(name), w: W[name] || {} }));
  const shown = ['Armenian Apostolic Church', 'Assyrian Church of the East', 'Eastern Orthodox Churches', 'Ethiopian Orthodox Tewahedo Church'];
  const ROWS = [['councils', 'Councils it receives'], ['chalcedon', 'The Council of Chalcedon, 451'], ['creed', 'The creed it names'], ['own', 'In its own words']];
  const cell = (c, k) => k === 'own' ? ph('its own statement', 'we have none yet') : c.w[k] ? c.w[k]() : no;
  const group = 'churches';

  const table = html`<div>
<details class="pick in"><summary>Choose the churches</summary>
<fieldset data-ui="choose" data-group="${group}" data-min="1" data-say="{n} churches shown" hidden>
<legend class="vh">Churches shown</legend>
<div class="picks">${cols.map((c) => html`<label><input type="checkbox" value="${c.id}"${raw(shown.includes(c.name) ? ' checked' : '')}> ${c.name}</label>`)}</div>
<p class="live" data-live></p></fieldset></details>
<div class="scroll" role="region" aria-label="Councils received, one column for each church" tabindex="0">
<table class="beside words">
<caption>What records say about ${cols.length} churches and bodies, in the order of the alphabet. The census of 1916 describes a church from outside, in its own time. It is not that church’s voice. Move sideways for more columns.</caption>
<thead><tr><th scope="col"><span class="vh">Question</span></th>${cols.map((c) => html`<th scope="col" data-in="${group}:${c.id}">${c.name}</th>`)}</tr></thead>
<tbody>${ROWS.map(([k, name]) => html`<tr><th scope="row">${name}</th>${cols.map((c) => html`<td data-in="${group}:${c.id}">${cell(c, k)}</td>`)}</tr>`)}</tbody></table></div></div>`;

  const body = html`
${row(html`Set beside<small>one question</small>`, html`<h1>Which councils does each church receive?</h1>
<p class="lede">One question, and the churches in columns. Each cell holds the words of a source, or says that we have none.</p>
<p>This question matters more to some churches than to others. A Kimbanguist or a Pentecostal reader might ask first about healing, baptism, the Spirit, or who may preach.</p>
<p>${ph('the same table for healing, baptism, the Spirit, and who may preach', 'we have no statements of the churches on these questions yet')}</p>`, 'first')}
${row(html`The records<small>choose the churches</small>`, table, 'full')}
${row(html`Where the records agree`, html`
${said('record', 'the records in the table, read together', html`<p>The Armenian, Assyrian, Eastern Orthodox and Oriental Orthodox churches are each said to receive the first two councils. No record in the table says that one of them refuses these two.</p>
<p>They part at the third and the fourth. The Assyrian Church is said to receive two; about the fourth, accounts differ. The Armenian Church is said not to have adopted what the fourth, Chalcedon, said. The Eastern Orthodox are said to follow seven.</p>`)}
<p>This is what outside records say. A church may put it in other words, or see it another way.</p>`)}
${row(html`Whose words`, html`<ul class="plain">
<li>The census of 1916 was made by the government of the United States. It describes churches in that country, in that year.</li>
<li>Wikidata is an open data collection that anyone can edit. These lines name no document as their source.</li>
<li>${ph('each church’s own statement', 'we have none yet')}</li>
<li>${ph('Protestant and Pentecostal churches', 'no source we have says which councils they receive')}</li></ul>`)}
${row(html`Further`, html`<p><a href="/gatherings/">The councils as a table of signs</a></p>`)}`;

  const landing = html`
${row(html`Set beside`, html`<h1>Set beside</h1><p class="lede">One subject, and the churches in columns. You see where they agree, and where one stands alone.</p>`, 'first')}
${row(html`In this prototype`, html`<ul class="ways">
<li class="e"><span class="k">Councils</span><h2 class="h3"><a href="/beside/councils-received/">Which councils does each church receive?</a></h2><p>${cols.length} churches and bodies, in the words of records.</p></li>
<li><span class="k">A text</span><h2 class="h3"><a href="/texts/mark-4-26-29/">Mark 4:26–29</a></h2><p>${passage.versions.length} editions, one column for each language.</p></li>
<li><span class="k">To come</span><p>${ph('healing, baptism, the Spirit, who may preach, and the calendar', 'each needs a statement from at least two churches, and we have none yet')}</p></li></ul>`)}`;

  return {
    pages: {
      '/beside/': () => page({ path: '/beside/', title: 'Set beside', desc: 'One subject at a time, with the churches in columns.', body: landing }),
      '/beside/councils-received/': () => page({ path: '/beside/councils-received/', title: 'Which councils does each church receive?', desc: 'What records say about the councils that each church receives, set beside each other.', body, crumb: [['/beside/', 'Set beside']] }),
    },
    records: [{ url: '/beside/councils-received/', title: 'Which councils does each church receive?', kind: 'Subject', desc: 'the churches in columns', names: ['councils received', 'ecumenical councils', 'Chalcedon', 'Nicaea', 'Ephesus'] }],
  };
}
