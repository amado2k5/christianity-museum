// Hard histories. Everything on the full page comes from hard-page.json; established findings stand as facts.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { quote } from './00-words.mjs';

export default function (ctx) {
  const H = ctx.content('hard-page');
  const TRC = H.canada_trc.quotations, US = H.us_boarding_schools.quotations;
  const find = (list, start) => { const q = list.find((x) => x.quote.startsWith(start)); if (!q) throw new Error(`no quotation: ${start}`); return q; };
  const unprinted = (q) => /not printed/i.test(q.page_note || '');
  const where = (q) => `page ${q.printed_page}${unprinted(q) ? ' (the number is not printed on this page)' : ''}`;
  const cite = (q) => {
    const vol4 = q.source_path.includes('Volume_4'), title = q.source_path.includes('nctr-trc')
      ? (vol4 ? 'Final report, volume 4: Missing Children and Unmarked Burials' : 'Honouring the truth, reconciling for the future: summary of the final report (2015)')
      : `Federal Indian Boarding School Initiative Investigative Report, volume ${q.source_path.includes('vii_final') ? 'II' : 'I (May 2022)'}`;
    return src({ title, where: where(q), licence: 'public domain' });
  };
  const c = (start) => { const q = find(TRC, start); return html`${quote(q.quote)}${cite(q)}`; };
  const u = (start) => { const q = find(US, start); return html`${quote(q.quote)}${cite(q)}`; };
  const COM = 'Truth and Reconciliation Commission of Canada', DEP = 'United States Department of the Interior';

  const body = html`
${row(html`A hard history<small>Canada, United States</small>`, html`<h1>The residential schools of Canada</h1>
<div class="warn"><b>Before you read</b> This page is about schools that took Indigenous children from their families, and about children who died there. It says that children were abused, and gives no detail. It names no child. It shows no picture. You can <a href="/histories/">go back</a>.</div>
<p class="lede">Churches ran most of these schools together with the government of Canada. A commission studied what happened. Its findings stand here in its own words.</p>`, 'first')}
${row(html`What was found`, html`
${said('record', COM, html`${c('The establishment and operation')}<p>The Commission says what it means by this term:</p>${c('Cultural genocide is')}<p>On why children were sent to these schools:</p>${c('This was done not to educate')}`)}
${said('record', COM, html`<p>The Commission found that children in these schools were abused, physically and sexually. It began early and did not stop for as long as the schools existed.</p>${src({ title: 'Honouring the truth, reconciling for the future: summary of the final report (2015)', where: 'page 105', licence: 'public domain, told in our own words' })}`)}`)}
${row(html`When`, html`
${said('record', COM, html`${c('When Canada was created')}${c('In 1883')}${c('although most of the schools')}<p>On how long it lasted. The Commission gives the beginning with an “if”:</p>${c('If one dates')}`)}`)}
${row(html`The churches<small>as the Commission names them</small>`, html`
${said('record', COM, html`${c('Roman Catholic, Anglican')}${c('the Catholics quickly')}${c('a local Baptist mission')}${c('The government’s partnership')}`)}`)}
${row(html`Schools and children`, html`
${said('record', COM, html`${c('The Indian Residential Schools Settlement')}<p>This is the list of one legal agreement. It is not every school there ever was:</p>${c('Therefore, the list did not')}${c('According to the Indian Affairs')}`)}
${said('record', `${COM}, repeating an estimate of the federal government`, html`${c('The federal government has estimated')}<p>This is an estimate, not a count by the Commission.</p>`)}`)}
${row(html`Children who died`, html`
${said('record', COM, html`${c('Aboriginal children in residential schools died')}
<p>Two volumes of the report give two numbers. Volume 4 says 3,200. The summary says 3,201. We show both.</p>${c('The Commission has identified 3,200')}${c('The same analysis')}
<p>The Commission says that neither number is the whole:</p>${c('The number of students who died')}${c('There can be no certainty')}${c('The work that the Commission')}`)}`)}
${row(html`Apologies<small>up to 2015, and in 2022</small>`, html`
${said('record', COM, html`${c('Between 1986 and 1998')}${c('Apologies relating specifically')}${c('The apologies were')}`)}
${said('record', 'the Holy See, after this report', html`<p>On 25 July 2022 Pope Francis met First Nations, Métis and Inuit peoples at Maskwacis in Canada. He said that he was deeply sorry. He asked forgiveness for the evil that many Christians had done to Indigenous peoples, and for the part that members of the Church took in the system of residential schools.</p>${src({ title: 'Address to the Indigenous peoples, Maskwacis, 25 July 2022', by: 'Pope Francis', where: 'https://www.vatican.va/content/francesco/en/speeches/2022/july/documents/20220725-popolazioniindigene-canada.html', licence: 'told in our own words', checked: false })}`)}
<p>${ph('how survivors and Indigenous nations answered the apology of 2022', 'their own words must stand here, and we have not asked for them')}</p>
<p>${ph('the churches’ own statements and apologies', 'only the Commission’s words about them are here so far')}</p>`)}
${row(html`Beside it<small>United States</small>`, html`<h2>Boarding schools in the United States</h2>
<p>The government of the United States studied its own schools for Indigenous children. Its report stands beside the Canadian one. The two are not added together: they count different things.</p>
${said('record', DEP, html`${u('The Department found that between')}<p>The first volume, of May 2022, said 408 schools. The second volume corrects this to 417.</p>
${u('The Department was able to identify')}${u('The Department acknowledges')}`)}
${said('record', DEP, html`<p>On children who died:</p>${u('the Department concludes')}${u('This information is not complete')}`)}
${said('record', DEP, html`<p>On religious bodies:</p>${u('The United States at times paid')}${u('the Department contracted')}<p>The list goes on in the report.</p>`)}`)}
${row(html`To come`, html`<ul class="plain">
<li>${ph('the voices of survivors', 'they must be asked first, and they decide what is shown')}</li>
<li>${ph('the voices of Indigenous nations', 'they must be asked first, and they decide what is shown')}</li>
<li>${ph('other lands', 'only Canada and the United States are on file')}</li>
<li>${ph('where to find help', 'no checked address is on file')}</li></ul>
<p>There is no map of schools or of burial places here. The report of the United States keeps the burial places back on purpose, and this museum follows it.</p>`)}`;

  const landing = html`
${row(html`Hard histories`, html`<h1>Hard histories</h1>
<p class="lede">What Christians and churches did, and what was done to them. Where a court or a commission has established what happened, it stands here as fact. Where people differ about causes and meaning, each side is named.</p>`, 'first')}
${row(html`In this prototype<small>1 page</small>`, html`<ul class="ways">
<li class="e"><span class="k">Canada, United States</span><h2 class="h3"><a href="/histories/residential-schools/">The residential schools of Canada</a></h2><p>About children taken from their families, and children who died. It opens with a note. It names no child and has no picture.</p></li>
<li><span class="k">To come</span><p>${ph('other hard histories', 'each needs its own sources from every side; none is ready')}</p></li></ul>`)}`;

  return {
    pages: {
      '/histories/': () => page({ path: '/histories/', title: 'Hard histories', desc: 'What Christians and churches did, and what was done to them, with sources.', body: landing }),
      '/histories/residential-schools/': () => page({ path: '/histories/residential-schools/', title: 'The residential schools of Canada', desc: 'What the Truth and Reconciliation Commission of Canada found, in its own words, with page numbers.', body, crumb: [['/histories/', 'Hard histories']] }),
    },
    records: [{ url: '/histories/residential-schools/', title: 'The residential schools of Canada', kind: 'History', desc: 'opens with a note', names: ['Indian residential schools', 'Truth and Reconciliation Commission', 'TRC', 'Federal Indian boarding schools', 'boarding schools'] }],
  };
}
