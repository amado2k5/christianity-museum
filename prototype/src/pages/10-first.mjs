// The first screen: one text set beside itself in the languages of the churches, then four ways in.
import { html, raw, row, page, figure, ph, src, t } from '../chrome.mjs';
import { besideTable } from '../reader.mjs';

export default function (ctx) {
  const passage = ctx.content('passage');
  const churches = ctx.content('churches').churches;
  const feast = ctx.content('feast').feast;
  const eotc = churches.find((c) => c.name_to_use.startsWith('Ethiopian'));
  const eotcOwn = eotc.names_in_own_language['P1705 native label'][0].value;
  const languages = new Set(passage.versions.map((v) => v.lang.split('-')[0])).size;
  const P = ctx.pictures;

  const body = html`
${row(html`Mark 4:26–29<small>four verses</small>`, html`
<h1>The same four verses, in ${languages} languages in which Christians read them</h1>
<p class="lede">This museum sets the churches beside each other. Each keeps its own words. You see where they agree, and where one stands alone.</p>`, 'first')}
${row(html`Set beside<small>choose the columns</small>`, html`
${besideTable(passage, { shown: ['grc', 'syc', 'cop', 'en-web'] })}
<p class="note in">Every verse was copied by a program from a named edition; the edition and its licence stand at the head of each column. No reader of these languages has checked the texts yet. <a href="/texts/mark-4-26-29/">The text page says what is missing and why</a>.</p>`, 'full')}
${row(html`Four ways in`, html`
<ul class="ways">
<li class="e"><span class="k">A church</span>
<h2 class="h3"><a href="/churches/ethiopian-orthodox-tewahedo/">${eotc.name_to_use}</a></h2>
<p>${t(eotcOwn.text, eotcOwn.language)}</p>
<p>One of ${churches.length} churches in this prototype. Each is described from records that state its own name.</p>
<a class="btn" href="/churches/">All ${churches.length} churches</a></li>
<li><span class="k">A place</span>
${figure(P.lalibela, { lazy: false })}
<h2 class="h3"><a href="/atlas/lalibela/">Lalibela</a></h2>
<p>A place lists every church that the records find there, side by side.</p>
<a class="btn" href="/atlas/">The atlas</a></li>
<li><span class="k">A day</span>
<h2 class="h3"><a href="/feasts/epiphany/">Epiphany, Theophany</a></h2>
<p>${t(feast.names.el, 'el')} · ${t(feast.names.ar, 'ar')} · ${t(feast.names.ka, 'ka')} · ${t(feast.names.ru, 'ru')}</p>
<p>6 January 2027 in the calendars of the churches:</p>
<p data-ui="calendars" data-cals="gregorian,julian,coptic,ethiopic" data-date="2027-01-06" data-as="dl" data-names='{"gregorian":"Gregorian","julian":"Julian","coptic":"Coptic","ethiopic":"Ethiopian"}'>${ph('the dates of this feast', 'this page computes them in your browser; without scripts it shows none, and no date here is yet compared with a printed calendar')}</p>
<p>${ph('Armenian calendar', 'no tested rule is collected yet')}</p>
<a class="btn" href="/feasts/">Feasts</a></li>
<li><span class="k">A text</span>
<h2 class="h3"><a href="/texts/mark-4-26-29/">Mark 4:26–29, all columns</a></h2>
<p>${passage.versions.length} editions side by side, with what each file says about its own rights.</p>
<a class="btn" href="/texts/">Texts</a></li>
</ul>`)}
${row(html`Further in`, html`
<ul class="ways">
<li class="e"><span class="k">A life</span><h2 class="h3"><a href="/lives/perpetua/">Perpetua</a></h2><p>A married laywoman and mother, as her record says; she died in Carthage.</p></li>
<li><span class="k">Gatherings and partings</span><h2 class="h3"><a href="/gatherings/">Which councils does each church receive?</a></h2><p>A table. Read down a column for one church.</p></li>
<li><span class="k">A hard history</span><h2 class="h3"><a href="/histories/residential-schools/">The residential schools of Canada</a></h2><p>What the Truth and Reconciliation Commission found, in its own words.</p></li>
<li><span class="k">Shared with a sister museum</span><h2 class="h3"><a href="/shared/jerusalem/">Jerusalem</a></h2><p>One city in three museums: this one, the museum of Judaism, and islam.museum. Each tells its own.</p></li>
</ul>`)}`;

  return {
    pages: {
      '/': () => page({ path: '/', title: '', desc: 'A museum of Christianity that sets the churches beside each other. Each church keeps its own words.', body }),
    },
    records: [],
  };
}
