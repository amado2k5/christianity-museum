// Lives: a table of twelve people, and two pages in full.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { tt, langName, quote, scroll, az, slug } from './00-words.mjs';

export default function (ctx) {
  const key = (p) => p.name_en.replace(/^[ʾʿ]/, '');
  const people = [...ctx.content('people').people].sort(az(key));
  const by = (n) => people.find((p) => p.name_en.includes(n));
  const P = by('Perpetua'), E = by('Ǝleni');
  const PAGES = new Map([[P, '/lives/perpetua/'], [E, '/lives/eleni/']]);
  const id = (r) => r.replace(/ \(figshare.*$/, '').replace('http://syriaca.org/', 'Syriaca.org, ').replace(/PRS\w+/, 'record $&');
  const cite = (p) => src({ title: id(p.record_id), licence: p.licence.replace(/ \(.*$/, ''), checked: false });

  const none = html`the record states no church`;
  // What each record says of the person and of a church. Nothing is added to a record that is silent.
  const WHAT = {
    Perpetua: ['A married laywoman, and “purportedly” the writer of a diary', none],
    Golinduch: ['In a life of a saint: a Persian princess who “became a Christian”', none],
    Theodora: ['Roman empress', html`${none}; it says whom she protected`],
    Walatta: ['A religious figure, venerated as a saint', 'Ethiopian Orthodox Tewahedo Church'],
    'Ǝleni': ['A royal lady; governor', 'Ethiopian Orthodox Tewahedo Church'],
    Jarena: ['American preacher', 'Methodism, with the African Methodist Episcopal Church'],
    Mahalia: ['American gospel singer', 'Baptists'],
    Kimbangu: ['Congolese religious leader', html`<a href="/churches/kimbanguist/">Kimbanguist Church</a>`],
    'Tim-Oi': ['Priest', 'Anglicanism'],
    Seymour: ['American minister', 'Pentecostalism; Holiness movement'],
    Egeria: ['Woman of the Western Roman world, “widely regarded” as the writer of an account of a pilgrimage', ph('not shown', 'the record names a church by import from an encyclopedia; she lived before the later divisions')],
    Guo: ['A Catholic sister; regional superior', 'Catholic'],
  };
  const said1 = (p) => WHAT[Object.keys(WHAT).find((k) => p.name_en.includes(k))];
  const imported = (p) => Array.isArray(p.church) && p.church.some((c) => JSON.stringify(c.references).includes('imported from'));
  const own = (p) => { const k = Object.keys(p.names).find((l) => ['gez', 'syr', 'zh-hant'].includes(l)); return k ? html`<br>${tt(p.names[k], k)}` : ''; };

  const landing = html`
${row(html`Lives<small>${people.length} people</small>`, html`<h1>Lives</h1>
<p class="lede">Twelve people, ten of them women. Five were neither clergy, monks nor nuns, as far as the records say.</p>
<p>A church stands beside a name only where the record states one. Nothing is guessed.</p>`, 'first')}
${row(html`Set beside<small>A to Z</small>`, html`
${scroll('The people of this prototype', html`<table class="wraps"><caption>What each record calls the person. The words are the record’s, not a title given by this museum.</caption>
<thead><tr><th scope="col">Name</th><th scope="col">What the record calls the person</th><th scope="col">Church, if the record states one</th><th scope="col">Source</th></tr></thead>
<tbody>${people.map((p) => html`<tr id="${slug(p.name_en)}"><th scope="row">${PAGES.has(p) ? html`<a href="${PAGES.get(p)}">${p.name_en}</a>` : p.name_en}${own(p)}</th><td>${said1(p)[0]}</td><td>${said1(p)[1]}${imported(p) && !p.name_en.includes('Egeria') ? html` <small class="ui">(imported from an encyclopedia)</small>` : ''}</td><td>${cite(p)}</td></tr>`)}</tbody></table>`)}`)}
${row(html`Missing`, html`<ul class="plain">
<li>${ph('people of Latin America and Oceania to come', 'none is in this first list')}</li>
<li>${ph('lives in people’s own words to come', 'one collection waits for a decision about its rights')}</li>
<li>${ph('ten more pages to come', 'two people have a page so far')}</li></ul>`)}`;

  const perpetua = html`
${row(html`Life<small>Carthage</small>`, html`<h1>Perpetua</h1>
<p class="lede">${tt(P.names.la, 'la')}</p>
<p>A married laywoman and mother. The record places her among the martyrs of Carthage.</p>`, 'first')}
${row(html`What the record states`, html`<dl class="facts">
<dt>Full name</dt><dd>${tt(P.names.la, 'la')}</dd>
<dt>Died</dt><dd>203. The record says “ob. 203” and names no calendar. It dates the text itself between ${P.other_dates.evidence_not_before} and ${P.other_dates.evidence_not_after}.</dd>
<dt>Places</dt><dd>Thuburbo Minus; Carthage. Latin North Africa.</dd>
<dt>With her</dt><dd>The record is about “Perpetua, Felicitas and their companions”.</dd>
<dt>Listed under</dt><dd>“Unbaptized Christians”, “Women”, “Slaves/ servants”. These headings are for the whole group. They do not say which word fits which person.</dd>
<dt>Church</dt><dd>The record states no church, and this page gives her none.</dd>
</dl>${cite(P)}`)}
${row(html`How the text presents her`, html`
${said('record', 'the Latin text, as the record quotes it', html`${quote(P.quotations[0].quote, 'la')}<p>${ph('English to come', 'the record’s file on our drive gives no translation that we may use')}</p>${cite(P)}`)}`)}
${row(html`Her diary`, html`
${said('finding', 'the Cult of Saints project', html`${quote(P.quotations[1].quote)}<p>“Purportedly” is the project’s word. It means that the diary is said to be hers.</p>${cite(P)}`)}
<p>${ph('words from the diary to come', 'no edition with an open licence is chosen yet')}</p>`)}
${row(html`Set beside`, html`<ul class="plain">
<li>${ph('how the churches remember her to come', 'no content file states which churches keep her day')}</li>
<li>${ph('Felicitas to come', 'her own record is not in this prototype')}</li>
<li>${ph('a picture to come', 'none is chosen; no likeness from her own time is on file')}</li></ul>
<p><a href="/lives/">All twelve people</a></p>`)}`;

  const eleni = html`
${row(html`Life<small>Ethiopia</small>`, html`<h1>${E.name_en}</h1>
<p class="lede">${tt(E.names.gez, 'gez')}</p>
<p>A king’s daughter and a governor. The record tells of her part in politics and in a dispute about teaching.</p>`, 'first')}
${row(html`What the record states`, html`<dl class="facts">
<dt>Name, Geʿez</dt><dd>${tt(E.names.gez, 'gez')}</dd>
<dt>Name in Latin letters</dt><dd>${E.names['gez, transcribed']}</dd>
<dt>Office</dt><dd>governor</dd>
<dt>Active</dt><dd>1682 to 1708 (no calendar named)</dd>
<dt>Died</dt><dd>1708 (no calendar named)</dd>
<dt>Church</dt><dd><a href="/churches/ethiopian-orthodox-tewahedo/">Ethiopian Orthodox Tewahedo Church</a>, stated in the record as “EOTC”</dd>
</dl>${cite(E)}`)}
${row(html`Her story<small>as the record tells it</small>`, html`
${said('finding', 'Beta maṣāḥǝft', html`${quote(E.quotations[0].quote)}
<p>She was a daughter of Yoḥannǝs I and a sister of Iyasu I. After his coronation in 1682 he gave her the title of a governor.</p>
<p>After 1685 she held no post at court. She still took an active part in religious disputes. The record says that these made the Ethiopian Church a firm follower of a teaching called Qǝbāt.</p>
<p>Her brother’s son refused to proclaim Qǝbāt as the teaching of the state. The record says that she and her nephew by marriage began a conspiracy in 1706. It failed. She was sent into exile and died there.</p>${cite(E)}`)}
<p>${ph('the other side to come', 'this is one project’s short account; it names one article, Chernetsov 2005, which is not harvested')}</p>
<p>${ph('what Qǝbāt teaches to come', 'in the words of those who held it, and of those who did not; no file states it')}</p>
<p>${ph('the places she governed and died in to come', 'the record gives them only as codes')}</p>`)}
${row(html`Set beside`, html`<p><a href="/lives/#${slug(by('Walatta').name_en)}">${by('Walatta').name_en}</a> is the other person of this church in the list.</p>
<p>${ph('a picture to come', 'none is on file')}</p>
<p><a href="/lives/">All twelve people</a></p>`)}`;

  return {
    pages: {
      '/lives/': () => page({ path: '/lives/', title: 'Lives', desc: 'Twelve people, ten of them women, with what the records call them.', body: landing }),
      '/lives/perpetua/': () => page({ path: '/lives/perpetua/', title: 'Perpetua', desc: 'Vibia Perpetua, a married laywoman: what the record states about her.', body: perpetua, crumb: [['/lives/', 'Lives']] }),
      '/lives/eleni/': () => page({ path: '/lives/eleni/', title: E.name_en, desc: 'ʾƎleni, a king’s daughter and a governor in Ethiopia: what the record states about her.', body: eleni, crumb: [['/lives/', 'Lives']] }),
    },
    records: people.map((p) => ({ url: PAGES.get(p) || `/lives/#${slug(p.name_en)}`, title: p.name_en, kind: 'Life', desc: PAGES.has(p) ? '' : 'a row in the table of lives',
      names: [...Object.values(p.names), ...(p.aliases_en || [])] })),
  };
}
