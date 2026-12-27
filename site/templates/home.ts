// The first screen: one text in many churches' languages, and four ways in.
import type { Ctx } from '#engine/site/kit/museum.ts';
import { figure } from '#engine/site/kit/parts.ts';
import { recordView } from '#engine/site/kit/views.ts';
import { hasPage } from '#engine/site/lib/floor.ts';
import { h, num, type Raw } from '#engine/site/lib/html.ts';
import { byImportance, type R } from '#engine/site/lib/store.ts';
import { beside, forms } from './record.ts';
import { row } from './shell.ts';

const COUNT = ['', '', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven', 'twelve'];

export function home(ctx: Ctx): { title: string; main: Raw } {
  const { store } = ctx;
  const of = (cls: string) => (store.byClass.get(cls) ?? []).filter((r) => hasPage(store, r)).sort(byImportance);
  const texts = of('passage').map((r) => recordView(store, r)).filter((v) => v.reader).sort((a, b) => b.reader!.versions.length - a.reader!.versions.length);
  const v = texts[0];
  const langs = new Set(v?.reader?.versions.map((e) => e.lang)).size;
  const best = (cls: string, ...more: ((r: R) => boolean)[]) => { const list = of(cls); return list.find((r) => more.every((f) => f(r))) ?? list[0]; };
  const way = (k: string, r: R | undefined): Raw | '' => {
    if (!r) return '';
    const x = recordView(store, r);
    return h`<li><span class="k">${k}</span>${x.pictures.lead ? figure(store, x.pictures.lead, { of: r, sizes: '20rem' }) : ''}<h2 class="h3"><a href="${r.url}">${r.label}</a></h2>${forms({ forms: x.forms.map((n) => ({ ...n, note: undefined })) })}<p>${x.desc || x.kept || x.kind}</p></li>`;
  };
  const named = (r: R) => Boolean(r.names?.length);
  const main = h`${v ? h`${row(v.title, h`<h1>The same words, in ${COUNT[langs] ?? num(langs)} languages in which Christians read them</h1><p class="lede">This museum sets the churches beside each other. Each keeps its own words. You see where they agree, and where one stands alone.</p>`, { cls: 'first', small: v.kind })}
${row('Set beside', beside(v.reader!, v.r.url), { id: 'h-reader', cls: 'full', small: 'choose the columns' })}` : row('', h`<h1>Side by Side</h1>`, { cls: 'first' })}
${row('Ways in', h`<ul class="ways">${way('A church', best('tradition', (r) => r.kind !== 'family', named))}${way('A place', best('place'))}${way('A day', best('feast'))}${way('An object', best('object', (r) => Boolean(r.img)))}${way('A life', best('person'))}${texts[1] ? way('A text', texts[1].r) : v ? way('A text', v.r) : ''}</ul>`, { id: 'h-ways' })}`;
  return { title: 'Side by Side', main };
}
