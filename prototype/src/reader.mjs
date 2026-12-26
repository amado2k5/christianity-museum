// A text set beside itself: one column for each language, one row for each verse, the verse number in the margin.
// Without scripts every column of `ids` is shown. With scripts the visitor chooses the columns (ui/choose.js) and
// a verse is lit across the columns (ui/reader.js).
import { html, raw, t } from './chrome.mjs';

export const ORDER = ['grc', 'syc', 'cop', 'la', 'en-web', 'ar', 'ml', 'yo', 'ig', 'sw', 'ta', 'hi', 'zh', 'ko', 'tl', 'es', 'en-kjv'];

export function besideTable(passage, { shown, all = ORDER, label = 'The same verses, one column for each language', group = 'columns' }) {
  const by = Object.fromEntries(passage.versions.map((v) => [v.id, v]));
  const vs = all.map((id) => by[id]).filter(Boolean);
  const refs = vs[0].verses.map(([n]) => n);
  const chapter = passage.passage.replace(/^.*\s(\d+):.*$/, '$1');
  return html`<div data-ui="reader" data-title="${passage.passage}" data-say-at="At verse {ref}" data-say-copied="Reference copied">
<details class="pick in"><summary>Choose the columns</summary>
<fieldset data-ui="choose" data-group="${group}" data-min="1" data-say="{n} columns shown" hidden>
<legend class="vh">Columns shown</legend>
<div class="picks">${vs.map((v) => html`<label><input type="checkbox" value="${v.id}"${raw(shown.includes(v.id) ? ' checked' : '')}> ${v.language}</label>`)}</div>
<p class="live" data-live></p>
</fieldset></details>
<div class="scroll" role="region" aria-label="${label}" tabindex="0">
<table class="beside">
<caption>${passage.passage}. Each column keeps the verse limits of its own edition. Move sideways for more columns.</caption>
<thead><tr><th scope="col"><span class="vh">Verse</span></th>${vs.map((v) => html`<th scope="col" data-in="${group}:${v.id}" data-version="${v.id}" data-cite="${v.edition}. ${v.licence}">${v.language}<cite>${v.edition} · ${v.licence}</cite></th>`)}</tr></thead>
<tbody>${refs.map((n, i) => html`<tr><th scope="row" id="v${n}" data-seg="${chapter}:${n}"><a href="#at=${chapter}:${n}" data-ref><span class="vh">Verse </span> ${n}</a></th>${vs.map((v) => html`<td data-in="${group}:${v.id}" data-seg="${chapter}:${n}" lang="${v.lang}" dir="${v.dir}">${v.verses[i] ? v.verses[i][1] : ''}</td>`)}</tr>`)}</tbody>
</table></div>
<p class="live" data-live></p>
</div>`;
}
