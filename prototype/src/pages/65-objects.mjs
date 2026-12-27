// Objects: a table of twelve from open catalogues, and one object in full.
import { html, row, page, said, figure, ph, src } from '../chrome.mjs';
import { scroll, az, slug } from './00-words.mjs';

export default function (ctx) {
  const objects = [...ctx.content('objects').objects].sort(az((o) => o.title));
  const O = objects.find((o) => o.object_id === '132025');
  const url = '/objects/coptic-homily-leaves/';
  const CITY = { 'The Cleveland Museum of Art': 'Cleveland, OH', 'The Metropolitan Museum of Art': 'New York, NY', 'The Walters Art Museum': 'Baltimore' };
  const cite = (o) => src({ title: `${o.museum}, open catalogue`, where: `object ${o.object_id}`, licence: o.licence.replace(/ \(.*$/, ''), checked: false });
  // The people's own name first; then the name that the holding museum uses.
  const from = (o) => { const c = [o.culture].flat().join('; '); return c === 'Maliseet' ? html`Wolastoqiyik. The museum writes “Maliseet”, a name that others gave to this people.${src({ title: 'Our story', by: 'Wolastoqiyik Wahsipekuk First Nation', where: 'https://wolastoqiyikwahsipekuk.ca/en/our-story-maison-denis-launiere', licence: 'told in our own words', checked: false })}` : c; };
  const picture = (o) => o === O ? html`<a href="${url}">Open the page<span class="vh">: ${o.title}</span></a>`
    : /^YES/.test(o.figure) ? ph('its page', 'the picture shows a holy figure and needs a note before it')
      : typeof o.picture_on_drive === 'string' ? ph('its page', 'no picture is on file') : ph('its page', 'the picture is on file');

  const landing = html`
${row(html`Objects<small>${objects.length} in the list</small>`, html`<h1>Objects</h1>
<p class="lede">Things that Christians made and used, each with the museum that holds it. One has a page so far.</p>`, 'first')}
${row(html`Set beside<small>A to Z</small>`, scroll('The objects of this prototype', html`<table class="wraps"><caption>Titles, dates and places as the holding museums state them.</caption>
<thead><tr><th scope="col">Title</th><th scope="col">Date, as stated</th><th scope="col">From, as stated</th><th scope="col">With</th><th scope="col">Page</th></tr></thead>
<tbody>${objects.map((o) => html`<tr id="${slug(o.title)}-${o.object_id}"><th scope="row">${o.title}</th><td>${o.date}</td><td>${from(o)}</td><td>${o.museum}, ${CITY[o.museum]}. Number ${o.accession}${cite(o)}</td><td>${picture(o)}</td></tr>`)}</tbody></table>`))}
${row(html`Not found yet`, html`<ul class="plain">
<li>${ph('a khachkar, a Syriac manuscript, a hymnal and a communion token', 'we found none with a picture that anyone may use')}</li></ul>`)}`;

  const pic = { ...ctx.pictures['coptic-homily'], note: html`accession number ${O.accession} · earlier owners: ${ph('who held it before', 'the museum’s catalogue leaves this empty')}` };
  const one = html`
${row(html`Object<small>Egypt</small>`, html`<h1>${O.title}</h1>
<p class="lede">Writing in ink on vellum, from Egypt. The museum that holds it dates it to the ${O.date}.</p>`, 'first')}
${row(html`Seen`, figure(pic, { lazy: false }))}
${row(html`What the museum states`, html`<dl class="facts">
<dt>Title</dt><dd>${O.title}</dd>
<dt>Date</dt><dd>${O.date}</dd>
<dt>From</dt><dd>${O.culture[0]}</dd>
<dt>Made of</dt><dd>${O.medium}</dd>
<dt>Size</dt><dd>${O.dimensions}</dd>
<dt>With</dt><dd>${O.museum}, ${CITY[O.museum]}</dd>
<dt>Accession number</dt><dd>${O.accession}</dd>
<dt>How the museum got it</dt><dd>A gift from a private giver</dd>
<dt>Picture</dt><dd>CC0: the museum lets anyone use it</dd>
</dl>${cite(O)}`)}
${row(html`How it came there`, html`<p>${ph('who held the leaves before the gift, and how they left Egypt', 'the museum’s catalogue does not say')}</p>`)}
${row(html`What it says`, html`<p>${ph('the words and their meaning', 'no transcription or translation is on file')}</p>
<p>${ph('the church that used it', 'the catalogue says “Coptic period” and names no church')}</p>`)}
${row(html`Set beside`, html`<p>The page of <a href="/texts/mark-4-26-29/">Mark 4:26–29</a> has a column in Coptic (Bohairic). Whether this leaf is in the same form of Coptic is not stated.</p><p><a href="/objects/">All ${objects.length} objects</a></p>`)}`;

  return {
    pages: {
      '/objects/': () => page({ path: '/objects/', title: 'Objects', desc: 'Things that Christians made and used, with the museums that hold them.', body: landing }),
      [url]: () => page({ path: url, title: O.title, desc: 'Writing in ink on vellum, from Egypt, with the Cleveland Museum of Art.', body: one, crumb: [['/objects/', 'Objects']] }),
    },
    records: objects.map((o) => ({ url: o === O ? url : `/objects/#${slug(o.title)}-${o.object_id}`, title: o.title, kind: 'Object', desc: `${o.date}, ${o.museum}`, names: [o.kind, o.region, o.accession, ...(o.culture === 'Maliseet' ? ['Wolastoqiyik', 'Maliseet'] : [])] })),
  };
}
