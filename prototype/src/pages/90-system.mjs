// Pages about the museum itself: search (three states), everything by name, sources and method, not found.
import { html, raw, row, page, said, ph } from '../chrome.mjs';

export default function (ctx) {
  const words = { idle: 'Type a name: a church, a place, a person, a feast or a text.', loading: 'Looking through the list of names…',
    none: 'Nothing here is called “{q}”.', hint: 'Try another spelling, or a name without its accents. The list by name below holds everything in this prototype.',
    one: '1 record found', many: '{n} records found',
    away: 'The search is away just now. Nothing is lost: the list by name below holds everything in this prototype.' };

  const byName = () => { const r = [...ctx.records].sort((a, b) => a.title.localeCompare(b.title, 'en'));
    return html`<ul class="results">${r.map((x) => html`<li><span class="k">${x.kind}</span> <span><a href="${x.url}">${x.title}</a> ${x.desc ? html` · ${x.desc}` : ''}</span></li>`)}</ul>`; };

  const search = () => html`
${row(html`Search`, html`<h1>Find a church, a place or a name</h1>
<p class="lede">The search knows names with and without their accents, and in several spellings and scripts. It runs on your own device; nothing you type is sent anywhere.</p>`, 'first')}
${row(html`Answer`, html`<div data-search-out aria-live="polite" data-words='${JSON.stringify(words)}'><p>Without scripts the search cannot run. The list by name below holds everything in this prototype.</p></div>`)}
${row(html`By name<small>${ctx.records.length} records</small>`, byName())}`;

  const list = () => html`
${row(html`Everything by name<small>${ctx.records.length} records</small>`, html`<h1>Everything by name</h1>
<p class="lede">Every record of this prototype in one list. It is short: a prototype shows one of each kind.</p>`, 'first')}
${row(html`A to Z`, byName())}`;

  const method = html`
${row(html`About`, html`<h1>Sources, method, and what no person has checked</h1>
<p class="lede">This museum was built by AI agents. This page says plainly what that means, where every word comes from, and what is not checked.</p>`, 'first')}
${row(html`Who built it`, html`
${said('record', 'this museum, about itself', html`<p>AI agents (Claude models of Anthropic) designed these pages, chose the records and wrote the words that are not quotations. A founder commissioned the work and decides what is published.</p>
<p><b>No person has checked</b> the words, the dates, the texts in their languages, or the pictures of this prototype. No member of any church has read its page. Where a reader of a language or a member of a church finds a fault, the museum is wrong, not the church.</p>
<p>Nothing a visitor does here calls an AI model. The search runs on your own device.</p>`)}`)}
${row(html`Real or marked`, html`<p>Every sentence, date, name, number and picture comes from a file we hold with a licence line, and the source stands beside it. Where the material is not there yet, the page says so, like this: ${ph('a text', 'this one is only an example')}. The reasons stand together at the end of each page. Nothing stands between the two.</p>`)}
${row(html`Kinds of sentence`, html`<p>A word in the margin and the shape of the line beside a paragraph say what kind of sentence it is. Colour is never the only sign.</p>
${said('teaching', 'a named church', html`<p>What a church teaches about itself, in its own words or from its own document.</p>`)}
${said('finding', 'named scholars', html`<p>What historians and other scholars find, with their names.</p>`)}
${said('view', 'one side', html`<p>What one side holds where the sides differ. The other side stands beside it, and the museum gives no verdict.</p>`)}
${said('witness', 'a person who was there', html`<p>What a person who lived through something says about it. It is never set down as one view among others.</p>`)}
${said('record', 'a named record or report', html`<p>What a record, a census or a commission states. Established crimes are stated as facts.</p>`)}`)}
${row(html`Sacred texts`, html`<p>No verse on these pages was typed, completed or corrected from memory. Each was copied by a program from a named edition, and the column head names the edition and its licence. A translation names its translator where the file does.</p>`)}
${row(html`Pictures`, html`<p>A picture stands with its maker, its licence and, for an object, its holder. Each picture was looked at before use. A picture of a holy figure is shown only with a note, never on the first screen and never in a link preview.</p>`)}
${row(html`Write to us`, html`<p><a href="mailto:christianity@islam.museum">christianity@islam.museum</a></p>`)}
${row(html`Not yet here`, html`<ul class="plain">
<li>${ph('numbers', 'we have no world figure for all Christians in a usable table; for a few countries we have national tables')}</li>
<li>${ph('the churches’ own voices', 'no file we hold states in a church’s own words which councils it receives')}</li>
<li>${ph('calendars', 'no church calendar is collected as data, and no date on these pages is compared with a printed calendar')}</li>
</ul>`)}`;

  const notFound = html`
${row(html`Blank page`, html`<h1>Nothing is written at this address</h1>
<p class="lede">This prototype holds one page of each kind. Everything it holds is in the list by name.</p>
<p><a class="btn go" href="/">To the first page</a> <a class="btn" href="/concordance/">Everything by name</a> <a class="btn" href="/search/">Search</a></p>`, 'first')}`;

  return {
    pages: {
      '/search/': () => page({ path: '/search/', title: 'Search', desc: 'Find a church, a place, a person, a feast or a text by name.', body: search() }),
      '/concordance/': () => page({ path: '/concordance/', title: 'Everything by name', desc: 'Every record of this prototype in one list.', body: list() }),
      '/about/method/': () => page({ path: '/about/method/', title: 'Sources, method, and what no person has checked', desc: 'AI agents built this museum. Where every word comes from, and what is not checked.', body: method }),
      '/404.html': () => page({ path: '/404.html', title: 'A blank page', desc: 'Nothing is written at this address.', body: notFound }),
    },
    records: [{ url: '/about/method/', title: 'Sources and method', kind: 'About', desc: 'Who built this, and what is not checked', names: ['AI', 'method', 'sources', 'about', 'who made this'] }],
  };
}
