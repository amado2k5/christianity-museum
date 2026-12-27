// Small helpers for the record pages. No page of its own: the build asks every file here for { pages, records }.
import { html, raw, esc, src, t, ph } from '../chrome.mjs';

export default function () { return { pages: {}, records: [] }; }

// Languages that write from right to left and that the kit's table does not hold.
const RTL = new Set(['fa', 'arz', 'arb', 'ota', 'ur', 'pnb', 'ckb']);
/** Like t(), with the direction right for every language in the content files. */
export function tt(text, lang) {
  return RTL.has(String(lang).split('-')[0]) ? raw(`<bdi class="t" lang="${esc(lang)}" dir="rtl">${esc(text)}</bdi>`) : t(text, lang);
}

const LANG = {
  am: 'Amharic', akk: 'Akkadian', ar: 'Arabic', arb: 'Arabic', arc: 'Aramaic', arz: 'Egyptian Arabic', bg: 'Bulgarian', cop: 'Coptic', de: 'German', el: 'Greek',
  en: 'English', es: 'Spanish', fa: 'Persian', fr: 'French', gez: 'Geʿez', grc: 'Ancient Greek', ha: 'Hausa', hbo: 'Ancient Hebrew', heb: 'Hebrew', he: 'Hebrew',
  hi: 'Hindi', hy: 'Armenian', hyw: 'Western Armenian', ig: 'Igbo', it: 'Italian', ja: 'Japanese', ka: 'Georgian', kg: 'Kongo', ko: 'Korean', la: 'Latin', ln: 'Lingala',
  mk: 'Macedonian', ml: 'Malayalam', om: 'Oromo', ota: 'Ottoman Turkish', pl: 'Polish', pt: 'Portuguese', ro: 'Romanian', ru: 'Russian', sr: 'Serbian', sw: 'Swahili',
  syr: 'Syriac', ta: 'Tamil', tr: 'Turkish', uk: 'Ukrainian', yo: 'Yoruba', zh: 'Chinese',
};
export const langName = (code) => {
  if (code === 'syr-Syrj') return 'Syriac, with West Syriac vowels';
  if (code === 'syr-Syrn') return 'Syriac, with East Syriac vowels';
  if (code === 'zh-hant') return 'Chinese, traditional characters';
  return LANG[code] || LANG[String(code).split('-')[0]] || code;
};
/** True when a name is written in a script other than the Latin one. */
export const otherScript = (s) => /[^\u0000-\u024f\u02b0-\u036f\u1e00-\u1eff\u2000-\u206f]/.test(s);

export const missing = (v) => v == null || v === 'not_on_the_drive' || v === '';
export const licence = (s) => String(s || '').replace(/ \(.*$/, '').replace(/^cc-by-4\.0$/, 'CC BY 4.0');
/** The source line of a Wikidata item. */
export const wd = (id, name) => src({ title: `Wikidata${name ? `: ${name}` : ''}`, where: `number ${id}`, licence: 'CC0 1.0', checked: false });

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
/** A date value of a record, no more exact than the record says. */
export function day(v) {
  const [, y, m, d] = v.time.match(/^\+?(-?\d+)-(\d\d)-(\d\d)/);
  if (v.precision === 'day') return `${Number(d)} ${MONTHS[Number(m) - 1]} ${Number(y)}`;
  if (v.precision === 'month') return `${MONTHS[Number(m) - 1]} ${Number(y)}`;
  return String(Number(y));
}
export const yearOf = (v) => Number(v.time.match(/^\+?(-?\d+)/)[1]);

/** A quotation, exactly as the file gives it. */
export const quote = (text, lang = 'en') => html`<blockquote${raw(lang === 'en' ? '' : ` lang="${esc(lang)}"`)}>${/^[a-z]/.test(text) ? '… ' : ''}${text}</blockquote>`;

export const scroll = (label, body) => html`<div class="scroll" role="region" aria-label="${label}" tabindex="0">${body}</div>`;
export const az = (key) => (a, b) => key(a).localeCompare(key(b), 'en');
export const slug = (s) => s.normalize('NFD').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

/** The bodies that Wikidata names at a place, in alphabetical order, so that none stands first by size. */
export function bodies(found) {
  return found.by_P140.map((b) => ({ ...b, name: missing(b.label_en) ? null : b.label_en }))
    .sort((a, b) => (a.name ? 0 : 1) - (b.name ? 0 : 1) || (a.name || '').localeCompare(b.name || '', 'en'));
}
export const bodyName = (b) => b.name || ph('the name of one body', `our files give this body only a number, ${b.id}, and no name`);
/** Every distinct name of a place in the records. */
export function placeNames(place) {
  const out = [];
  for (const r of place.records) {
    if (r.dataset === 'Wikidata') continue; // these are names of one church building, not of the place
    for (const n of r.names || []) {
      const text = n.attested || n.name || n.transliterated;
      out.push({ text, lang: n.language && n.language !== 'not stated' ? n.language : null, roman: n.attested ? n.transliterated : null, r });
    }
  }
  return out;
}
