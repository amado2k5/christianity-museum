// Texts: the landing page and one passage with every edition beside the others.
import { html, raw, row, page, said, ph, src, t } from '../chrome.mjs';
import { besideTable } from '../reader.mjs';

export default function (ctx) {
  const p = ctx.content('passage');
  const editions = html`<div class="scroll" role="region" aria-label="The editions used" tabindex="0"><table>
<caption>What each file says about itself. The words in the last column are copied from the file or from its manifest line.</caption>
<thead><tr><th scope="col">Language</th><th scope="col">Edition, as the file names it</th><th scope="col">Editor or translator, as stated</th><th scope="col">Year, as stated</th><th scope="col">Rights, in the file's words</th></tr></thead>
<tbody>${p.versions.map((v) => html`<tr><th scope="row">${v.language}</th><td lang="${v.lang}" dir="${v.dir}">${v.edition_as_in_the_file}</td><td>${v.by_as_in_the_file || ph('not stated in the file')}</td><td>${v.year_as_in_the_file || ph('not stated in the file')}</td><td>${v.licence_words_in_the_file}</td></tr>`)}</tbody></table></div>`;

  const text = html`
${row(html`Mark 4:26–29<small>${p.versions.length} editions</small>`, html`<h1>Mark 4:26–29, set beside itself</h1>
<p class="lede">Four verses of ${p.book}, one column for each language. Choose the columns; touch a verse number to light that verse in every column.</p>`, 'first')}
${row(html`The text`, html`${besideTable(p, { shown: ['grc', 'syc', 'cop', 'la', 'en-web'], group: 'columns' })}`, 'full')}
${row(html`How to read this page`, html`
${said('record', 'this museum, about its own page', html`<p>${p.made_by}</p><p>The verse numbers are those of each file. Where editions divide a verse differently, the columns still stand in the same row; nothing was moved to make them fit.</p>`)}
<p>${ph('section numbers to come', 'the numbers of the old canon tables, which set this passage beside the other gospels, were not found on the drive')}</p>
<p>${ph('who reads which edition', 'no harvested record states which church reads which of these editions in worship; the columns are named by language, not by church')}</p>`)}
${row(html`The editions`, editions)}
${row(html`Held back<small>${p.held_back.length + p.not_on_the_drive.length} texts</small>`, html`
<p>These languages belong beside the others. They are not shown, and this is why.</p>
<ul class="plain">${p.held_back.map((h) => html`<li><b>${h.language}</b>: ${h.why}. ${ph('text to come', 'the rights must be settled first')}</li>`)}
${p.not_on_the_drive.map((n) => html`<li><b>${n.what}</b>: ${n.reason}</li>`)}</ul>`)}`;

  const landing = html`
${row(html`Texts`, html`<h1>Texts</h1><p class="lede">A text is shown in its original and in translations, side by side. The edition, the translator and the licence are always in sight.</p>`, 'first')}
${row(html`In this prototype<small>1 passage</small>`, html`<ul class="ways">
<li class="e"><span class="k">Gospel</span><h2 class="h3"><a href="/texts/mark-4-26-29/">Mark 4:26–29</a></h2><p>${p.versions.length} editions: ${[...new Set(p.versions.map((v) => v.language.replace(/,.*$/, '')))].join(', ')}.</p></li>
<li><span class="k">To come</span><p>${ph('creeds and confessions to come', 'the harvest lists them; which church receives which is not yet stated in a harvested file')}</p></li>
<li><span class="k">To come</span><p>${ph('hymns and prayers to come', 'scores are harvested, each with its own licence; none is set as text yet')}</p></li>
</ul>`)}`;

  return {
    pages: {
      '/texts/': () => page({ path: '/texts/', title: 'Texts', desc: 'Texts of the churches in the original and in translation, side by side.', body: landing }),
      '/texts/mark-4-26-29/': () => page({ path: '/texts/mark-4-26-29/', title: 'Mark 4:26–29, set beside itself', desc: `Mark 4:26–29 in ${p.versions.length} editions side by side, each with its edition and licence.`, body: text, crumb: [['/texts/', 'Texts']] }),
    },
    records: [{ url: '/texts/mark-4-26-29/', title: 'Mark 4:26–29', kind: 'Text', desc: `${p.versions.length} editions side by side`, names: ['Gospel of Mark', 'Mark 4', 'Marcus', 'Κατὰ Μᾶρκον', 'Markus', 'seed', 'gospel'] }],
  };
}
