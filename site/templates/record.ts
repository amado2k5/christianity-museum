// The page of one record: its name in its own letters, the words set beside each other, and what other records say of it.
import { at, citeOf, editions, facing, link, readerNotes, tongue, versionHead, versionLine, type Block, type Version } from '#engine/site/design/blocks.ts';
import type { RecordPage } from '#engine/site/design/layout.ts';
import { cites, name } from '#engine/site/kit/parts.ts';
import type { RecordView } from '#engine/site/kit/views.ts';
import { h, join, num, raw, type Raw } from '#engine/site/lib/html.ts';
import type { Store } from '#engine/site/lib/store.ts';
import { blank, row } from './shell.ts';

export const block = (b: Block | undefined, cls = ''): Raw | '' => (b ? row(b.label, b.body, { id: at(b), ...(cls ? { cls } : {}), ...(b.n && b.n > 1 ? { small: num(b.n) } : {}) }) : '');

/** The names in their own letters, each with its language. */
export const forms = (v: Pick<RecordView, 'forms'>): Raw | '' => (v.forms.length ? h`<ul class="forms">${join(v.forms.map((n) => h`<li><span>${name(n.text, n.lang)}${n.latin ? h` ${name(n.latin, n.latinLang)}` : ''}${cites(n.note)}</span><span class="meta">${n.langName}</span></li>`), '')}</ul>` : '');

const SHOWN = 5;
const chapter = (ref: string): [string, string] => { const i = ref.lastIndexOf(':'); return i < 0 ? ['', ref] : [ref.slice(0, i + 1), ref.slice(i + 1)]; };

const anchor = (ref: string): string => `v-${ref.toLowerCase().replace(/[^a-z0-9]+/g, '-')}`;

/** The versions that count alike, one column each and one row for each verse; the verse stands in the margin column. */
export function beside(x: NonNullable<RecordView['reader']>, way?: string): Raw {
  const f = facing(x);
  const cell = (e: Version, ref: string, text: string | undefined) => h`<td data-in="columns:${e.id}" data-seg="${ref}" dir="${e.dir}"><span lang="${e.lang}">${text ?? ''}</span></td>`;
  const table = f.alike.length ? h`<details class="pick in"><summary>Choose the columns</summary>
<fieldset data-ui="choose" data-group="columns" data-min="1" data-say="{n} columns shown" hidden><legend class="vh">Columns shown</legend>
<div class="picks">${f.alike.map((e, i) => h`<label><input type="checkbox" value="${e.id}"${i < SHOWN ? raw(' checked') : ''}> ${tongue(e)}</label>`)}</div><p class="live" data-live></p></fieldset></details>
<div class="scroll" role="region" aria-label="The same verses, one column for each language" tabindex="0"><table class="beside">
<caption>${x.title}. Each column keeps the verse limits of its own edition.${f.alike.length > 3 ? ' Move sideways for more columns.' : ''}</caption>
<thead><tr><th scope="col"><span class="vh">Verse</span></th>${f.alike.map((e) => h`<th scope="col" data-in="columns:${e.id}" data-version="${e.id}" data-align="ref" data-cite="${citeOf(e)}">${tongue(e)}<cite>${versionHead(e)}</cite></th>`)}</tr></thead>
<tbody>${f.rows.map((r) => { const [before, n] = chapter(r.ref); return h`<tr><th scope="row" id="${anchor(r.ref)}" data-seg="${r.ref}"><a href="#${anchor(r.ref)}" data-ref><span class="vh">Verse ${before}</span>${n}</a></th>${f.alike.map((e, i) => cell(e, r.ref, r.cells[i]))}</tr>`; })}</tbody>
</table></div>` : '';
  const apart = f.apart.map((e) => h`<article class="in" data-version="${e.id}" data-align="none" data-cite="${citeOf(e)}"><h3>${tongue(e)}</h3><p class="note">${versionLine(e)} A parallel text: nothing is matched verse by verse.</p>${e.lines.map(([ref, words]) => h`<p><span class="meta">${ref}</span> <span lang="${e.lang}" dir="${e.dir}">${words}</span></p>`)}</article>`);
  return h`<div data-ui="reader" data-title="${x.title}" data-say-at="At verse {ref}" data-say-copied="Reference copied">${table}${apart}<p class="live" data-live></p><div class="in">${way ? h`<p class="note">Every verse was copied by a program from a named edition. <a href="${way}">The page of this text names each edition and its rights</a>.</p>` : h`${f.alike.length ? h`<details class="care"><summary>The editions, and what each says of its rights</summary>${editions(f.alike)}</details>` : ''}${readerNotes(x)}`}</div></div>`;
}

/** A sentence that belongs to someone: the kind and the owner stand in the margin, and the shape of the line says the kind too. */
const SHAPE: Record<string, string> = { told: 'teaching', taught: 'teaching', found: 'finding', record: 'record', view: 'view', witness: 'witness' };
export const said = (store: Store, list: RecordView['said']): Raw => h`${list.map((x) => h`<div class="said" data-kind="${SHAPE[x.key] ?? 'record'}"><div class="k"><b>${x.kind}</b> ${x.by ? link(store, x.by) : ''}</div><div class="t"><p>${x.text}${cites(x.note)}</p></div></div>`)}`;

/** What a page of this class should hold and does not yet. */
function blanks(cls: string, v: RecordView, by: RecordPage['parts']['by']): Raw[] {
  const out: Raw[] = [];
  const need = (missing: boolean, what: string, why: string) => { if (missing) out.push(blank(what, why)); };
  if (cls === 'tradition') need(!v.said.length && !by.account, 'what this church teaches, in its own words', 'We have no text from inside on file yet');
  if (cls === 'tradition') need(!v.dates.length, 'when it began, as it tells it and as records state it', 'No source on file says it');
  if (cls === 'feast') need(!v.feastDays.length, 'the day of the feast in each church', 'The tables of days are not ready yet');
  if (cls === 'place') need(!v.groups.length, 'which churches are present here', 'No record of the museum says it yet');
  if (cls === 'passage') need(!v.said.length, 'which churches read these words, and when', 'We have no lectionary on file yet');
  if (cls === 'object') need(!by.pictures, 'a picture of it', 'None has been chosen yet');
  if (cls === 'person') need(!v.said.length && !by.account, 'their own words', 'We have no text on file yet');
  return out;
}

export function record({ store, r, v, parts, crumbs }: RecordPage): Raw {
  const { by } = parts;
  const gaps = blanks(r.cls, v, by);
  const small = [v.area?.label, v.when].filter(Boolean).join(' · ');
  return h`${crumbs}
${row(v.kind, h`<h1>${v.title}</h1>${forms(v)}${v.desc ? h`<p class="lede">${v.desc}</p>` : ''}${v.kept ? h`<p>${v.kept}</p>` : ''}${v.tie ? h`<p>${v.tie}</p>` : ''}${parts.notices}`, { cls: 'first', ...(small ? { small } : {}) })}
${v.reader ? row('Set beside', beside(v.reader), { id: 'h-reader', cls: 'full', small: 'choose the columns' }) : ''}
${block(by.pictures)}${block(by.core)}${block(by.account)}${block(by.views)}${block(by.stone)}
${v.said.length ? row('In whose words', said(store, v.said), { id: 'h-said', cls: 'full' }) : ''}
${block(by.days)}${block(by.facts)}${block(by.names)}${block(by.stops)}${block(by.lines)}
${parts.groups.map((g) => block(g))}
${block(by.near)}${block(by.library)}
${gaps.length ? row('Blanks on this page', h`${gaps}`, { id: 'h-blanks' }) : ''}
${by.ways ? row('Stay with', by.ways.body, { id: 'h-ways' }) : ''}
${block(by.ids)}${block(by.remarks)}${block(by.sources)}
${parts.end ? row('', parts.end) : ''}`;
}
