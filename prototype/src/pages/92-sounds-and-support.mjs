// The sounds library, which only sends visitors to where a recording can be heard, and the page of the donation channels.
// The museum serves no sound file (the founder, 27 December 2026). The channels stand once, in registry/support.json of the engine.
import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { html, row, page, ph } from '../chrome.mjs';

const LEDE = 'Places where you can listen. The museum keeps no sound files of its own: each link leads to the site that holds the recording.';
const GIVE = 'This museum is free. It has no accounts and no advertisements. It belongs to the family of islam.museum, and the channels below are those of islam.museum: what you give goes there.';

export default function (ctx) {
  const { channels } = JSON.parse(readFileSync(join(ctx.engine, 'registry', 'support.json'), 'utf8'));
  const list = html`<ul>${ctx.content('sounds').map((s) => html`<li><p><a href="${s.url}" rel="external"><b>${s.title}</b></a>, at ${s.at}</p><p>Our file describes it as ${s.about}. ${s.seconds} seconds. Recording: ${s.by}, ${s.licence}. ${s.care ?? ''} Nobody of the museum has listened to it.</p></li>`)}</ul>`;
  const more = ph('chant of the Ethiopian, Coptic, Byzantine, Armenian and Indian churches', 'we have found no page to send you to yet');
  const ways = html`<ul>${channels.map((c) => html`<li><a href="${c.url}" rel="external">${c.name}</a>: ${c.how}</li>`)}</ul>`;
  const p = (path, title, desc, body) => [path, () => page({ path, title, desc, body })];
  return {
    pages: Object.fromEntries([
      p('/sounds/', 'Sounds library', 'Places where you can listen. The museum keeps no sound files of its own.', html`${row(html`Sounds library`, html`<h1>Sounds library</h1><p class="lede">${LEDE}</p>`, 'first')}
${row(html`Where to listen<small>${ctx.content('sounds').length} to hear</small>`, list)}
${row(html`To come`, html`<p>${more}</p>`)}`),
      p('/about/support/', 'Support the museum', 'The donation channels of islam.museum, to which this museum belongs.', html`${row(html`Support`, html`<h1>Support the museum</h1><p class="lede">${GIVE}</p>`, 'first')}
${row(html`Ways to give`, html`${ways}<p>Giving is your choice. It gives no say over what the museum shows.</p>`)}`),
    ]),
    records: [{ url: '/sounds/', title: 'Sounds library', kind: 'About', desc: 'links to where you can listen', own: [], names: ['sound', 'music', 'chant', 'recording', 'listen', ...ctx.content('sounds').map((s) => s.title)] },
      { url: '/about/support/', title: 'Support the museum', kind: 'About', desc: 'the donation channels', own: [], names: ['donate', 'donation', 'give', 'support'] }],
  };
}
