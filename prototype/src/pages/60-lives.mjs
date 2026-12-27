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

  const none = html`no church is stated`;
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
    Egeria: ['Woman of the Western Roman world, “widely regarded” as the writer of an account of a pilgrimage', ph('her church', 'Wikidata took a church for her from an encyclopedia, but she lived before the churches parted')],
    Guo: ['A Catholic sister; regional superior', 'Catholic'],
  };
  const said1 = (p) => WHAT[Object.keys(WHAT).find((k) => p.name_en.includes(k))];
  const imported = (p) => Array.isArray(p.church) && p.church.some((c) => JSON.stringify(c.references).includes('imported from'));
  // Chinese letters stand only beside people whose own name is Chinese; other spellings serve the search.
  const own = (p) => { const k = Object.keys(p.names).find((l) => ['gez', 'syr'].includes(l) || (l === 'zh-hant' && /Tim-Oi|Guo/.test(p.name_en))); return k ? html`<br>${tt(p.names[k], k)}` : ''; };

  const landing = html`
${row(html`Lives<small>${people.length} people</small>`, html`<h1>Lives</h1>
<p class="lede">Twelve people, ten of them women. Five were neither clergy, monks nor nuns, as far as the records say.</p>
<p>A church stands beside a name only where the source states one. Nothing is guessed.</p>`, 'first')}
${row(html`Set beside<small>A to Z</small>`, html`
${scroll('The people of this prototype', html`<table class="wraps"><caption>What the source of each line calls the person. The words are the source’s, not a title given by this museum.</caption>
<thead><tr><th scope="col">Name</th><th scope="col">What the source calls the person</th><th scope="col">Church, if the source states one</th><th scope="col">Source</th></tr></thead>
<tbody>${people.map((p) => html`<tr id="${slug(p.name_en)}"><th scope="row">${PAGES.has(p) ? html`<a href="${PAGES.get(p)}">${p.name_en}</a>` : p.name_en}${own(p)}</th><td>${said1(p)[0]}</td><td>${said1(p)[1]}${imported(p) && !p.name_en.includes('Egeria') ? html` <small class="ui">(imported from an encyclopedia)</small>` : ''}</td><td>${cite(p)}</td></tr>`)}</tbody></table>`)}`)}
${row(html`Missing`, html`<ul class="plain">
<li>${ph('people of Latin America and Oceania', 'nobody from there is in this first list')}</li>
<li>${ph('lives in people’s own words', 'the rights in one collection must be settled first')}</li>
<li>${ph('the pages of the other ten people', 'two of the twelve people have a page so far')}</li></ul>`)}`;

  const perpetua = html`
${row(html`Life<small>Carthage</small>`, html`<h1>Perpetua</h1>
<p class="lede">${tt(P.names.la, 'la')}</p>
<p>A married laywoman and mother. The record places her among the martyrs of Carthage.</p>`, 'first')}
${row(html`What our source states`, html`<dl class="facts">
<dt>Full name</dt><dd>${tt(P.names.la, 'la')}</dd>
<dt>Died</dt><dd>203. The record says “ob. 203” and names no calendar. It dates the text itself between ${P.other_dates.evidence_not_before} and ${P.other_dates.evidence_not_after}.</dd>
<dt>Places</dt><dd>Thuburbo Minus; Carthage. Latin North Africa.</dd>
<dt>With her</dt><dd>The record is about “Perpetua, Felicitas and their companions”.</dd>
<dt>Listed under</dt><dd>“Unbaptized Christians”, “Women”, “Slaves/ servants”. These headings are for the whole group. They do not say which word fits which person.</dd>
<dt>Church</dt><dd>The record states no church, and this page gives her none.</dd>
</dl>${cite(P)}`)}
${row(html`How the text presents her`, html`
${said('record', 'the Latin text, as our source quotes it', html`${quote(P.quotations[0].quote, 'la')}<p>Our source takes the Latin from the edition of J. Farrell and C. Williams, in “Perpetua’s Passions”, Oxford University Press, 2012, pages 1–34.</p><p>${ph('these words in English', 'the translation in the record belongs to its publisher')}</p>${cite(P)}`)}`)}
${row(html`Her diary`, html`
${said('finding', 'the Cult of Saints project', html`${quote(P.quotations[1].quote)}<p>“Purportedly” is the project’s word. It means that the diary is said to be hers.</p>${cite(P)}`)}
<p>${ph('words from the diary', 'we have not yet chosen an edition that anyone may use')}</p>`)}
${row(html`Set beside`, html`<ul class="plain">
<li>${ph('how the churches remember her', 'no source we have says which churches keep her day')}</li>
<li>${ph('Felicitas', 'she has no page in this prototype')}</li>
<li>${ph('a picture', 'none is chosen; no likeness from her own time is on file')}</li></ul>
<p><a href="/lives/">All twelve people</a></p>`)}`;

  const eleni = html`
${row(html`Life<small>Ethiopia</small>`, html`<h1>${E.name_en}</h1>
<p class="lede">${tt(E.names.gez, 'gez')}</p>
<p>A king’s daughter and a governor. The record tells of her part in politics and in a dispute about teaching.</p>`, 'first')}
${row(html`What our source states`, html`<dl class="facts">
<dt>Name, Geʿez</dt><dd>${tt(E.names.gez, 'gez')}</dd>
<dt>Name in Latin letters</dt><dd>${E.names['gez, transcribed']}</dd>
<dt>Office</dt><dd>governor</dd>
<dt>Active</dt><dd>1682 to 1708 (no calendar named)</dd>
<dt>Died</dt><dd>1708 (no calendar named)</dd>
<dt>Church</dt><dd><a href="/churches/ethiopian-orthodox-tewahedo/">Ethiopian Orthodox Tewahedo Church</a>, written “EOTC” in our source</dd>
</dl>${cite(E)}`)}
${row(html`Her story<small>as our source tells it</small>`, html`
${said('finding', 'Beta maṣāḥǝft', html`${quote(E.quotations[0].quote)}
<p>She was a daughter of Yoḥannǝs I and a sister of Iyasu I. After his coronation in 1682 he gave her the title of a governor.</p>
<p>After 1685 she held no post at court. She still took an active part in religious disputes. The project’s account says that these won the Ethiopian Church of her time for a teaching called Qǝbāt.</p>
<p>It is not what the Church teaches today. The next part says what became of it.</p>
<p>Her brother’s son refused to proclaim Qǝbāt as the teaching of the state. The project says that she and her nephew by marriage began a conspiracy in 1706. It failed. She was sent into exile and died there.</p>${cite(E)}`)}
${said('finding', 'scholars of Addis Ababa University', html`<p>Qǝbāt means “unction”. Its question was how the human body of Christ became divine: through the anointing of the Holy Spirit, or through union with the Word of God. Qǝbāt said the first. The Tewahedo teaching, “unity”, is the official teaching of the Ethiopian Church.</p>
<p>Some kings held to Qǝbāt. In 1855 Emperor Tewodros made the Tewahedo teaching the only accepted one, and other teachings were condemned as heresy. In 1878, under Emperor Yohannes IV, the council of Boru Meda met to end the dispute, and Qǝbāt was almost abolished.</p>
${src({ title: 'Re-considering the history and teaching of Qǝbat school of thought, abstract', by: 'Abreham Adugna, thesis, Addis Ababa University, 2007', where: 'https://etd.aau.edu.et/bitstreams/a269aafa-13af-4e6e-94dd-8dfe185dedd1/download', licence: 'told in our own words', checked: false })}
${src({ title: 'Tähadiso Movement a Myth or Reality?', by: 'Meron Zeleke and Kiya Gezahegne, Journal for the Study of the Religions of Africa and its Diaspora 3.1, 2017, page 37', where: 'https://journals.uj.ac.za/index.php/ujsrad/article/download/3487/1956/11228', licence: 'told in our own words', checked: false })}`)}
<p>${ph('what the council of Boru Meda decided, in its own words', 'we have not found its text')}</p>
<p>${ph('Qǝbāt in the words of those who held it', 'the thesis works from their own book, which is not translated for this page')}</p>
<p>${ph('her story as others tell it', 'this is one project’s short account; it names an article by Chernetsov, 2005, which we have not read')}</p>
<p>${ph('the places she governed and died in', 'the source gives them only as codes')}</p>`)}
${row(html`Set beside`, html`<p><a href="/lives/#${slug(by('Walatta').name_en)}">${by('Walatta').name_en}</a> is the other person of this church in the list.</p>
<p>${ph('a picture', 'none is on file')}</p>
<p><a href="/lives/">All twelve people</a></p>`)}`;

  return {
    pages: {
      '/lives/': () => page({ path: '/lives/', title: 'Lives', desc: 'Twelve people, ten of them women, with what the records call them.', body: landing }),
      '/lives/perpetua/': () => page({ path: '/lives/perpetua/', title: 'Perpetua', desc: 'Vibia Perpetua, a married laywoman: what our source states about her.', body: perpetua, crumb: [['/lives/', 'Lives']] }),
      '/lives/eleni/': () => page({ path: '/lives/eleni/', title: E.name_en, desc: 'ʾƎleni, a king’s daughter and a governor in Ethiopia: what our source states about her.', body: eleni, crumb: [['/lives/', 'Lives']] }),
    },
    records: people.map((p) => ({ url: PAGES.get(p) || `/lives/#${slug(p.name_en)}`, title: p.name_en, kind: 'Life', desc: PAGES.has(p) ? '' : 'a row in the table of lives',
      names: [...Object.values(p.names), ...(p.aliases_en || [])] })),
  };
}
