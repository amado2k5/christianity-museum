// Subjects shared with the sister museums. Each museum tells its own faith's account; Islam's own is a link.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { tt, langName, wd, quote, scroll, bodies, bodyName, licence, missing } from './00-words.mjs';

export default function (ctx) {
  const J = ctx.content('places').places.find((p) => p.place.startsWith('Jerusalem'));
  const H = J.church_of_the_holy_sepulchre, near = J.churches_present_in_the_data;
  const rec = (d) => J.records.find((r) => r.dataset.startsWith(d));
  const syr = rec('Syriac'), beta = rec('Beta'), ple = rec('Pleiades');
  const cite = (r) => src({ title: `${r.dataset}, ${String(r.id).replace('http://syriaca.org/', '')}`, licence: licence(r.licence), checked: false });

  const rows = [
    ...syr.names.map((n) => [n.language, n.name, '', syr]),
    ['gez', beta.names[1].name, beta.names[2].name, beta],
    ...ple.names.filter((n) => n.attested && n.language === 'grc').map((n) => ['grc', n.attested, n.transliterated, ple]),
    ...ple.names.filter((n) => !n.attested && ['la', 'hbo', 'heb', 'akk', 'arb'].includes(n.language) && /^(Aelia|Yǝrušȧlayim|Ursalimmu|Urusalim|al-Quds)/.test(n.transliterated)).map((n) => [n.language, n.language === 'la' ? n.transliterated : null, n.language === 'la' ? '' : n.transliterated, ple]),
  ].sort((a, b) => langName(a[0]).localeCompare(langName(b[0]), 'en'));

  const HS = ['el', 'grc', 'ar', 'hy', 'ka', 'la', 'arc', 'ru', 'fr', 'en'].filter((l) => H.labels[l]).sort((a, b) => langName(a).localeCompare(langName(b), 'en'));
  const listed = H.churches_P140.map((c) => c.value);
  const known = listed.filter((v) => !missing(v.label_en)).map((v) => v.label_en).sort(), unnamed = listed.filter((v) => missing(v.label_en));

  const jerusalem = html`
${row(html`Shared subject<small>a city</small>`, html`<h1>Jerusalem</h1>
<p class="lede">Jerusalem is holy to more than one faith. This page tells only what our sources say of the city and its churches. Each sister museum tells its own.</p>`, 'first')}
${row(html`For Christians`, html`
${said('finding', 'the Syriac Gazetteer', html`${quote(syr.abstract.quote)}${cite(syr)}`)}
<p>${ph('what the city means in each church’s own words', 'we have no text by a church about Jerusalem yet')}</p>`)}
${row(html`Names<small>A to Z by language</small>`, html`
${scroll('Names of Jerusalem', html`<table class="wraps"><caption>The city’s names in our sources. They belong to several communities, and none stands first by rule. This is a choice from a longer list.</caption>
<thead><tr><th scope="col">Language</th><th scope="col">Name</th><th scope="col">In Latin letters, as the source gives it</th><th scope="col">Source</th></tr></thead>
<tbody>${rows.map(([l, n, r, s]) => html`<tr><th scope="row">${langName(l)}</th><td>${n ? tt(n, l) : ph('the name in its own script', 'the source gives Latin letters only')}</td><td>${r || '–'}</td><td>${cite(s)}</td></tr>`)}</tbody></table>`)}`)}
${row(html`The Church of the Holy Sepulchre`, html`
<dl class="facts">${HS.map((l) => html`<dt>${langName(l)}</dt><dd>${tt(H.labels[l], l)}</dd>`)}</dl>
${said('record', 'Wikidata', html`<p>The record names these bodies at the church: ${known.join('; ')}. It names the Greek Orthodox Patriarchate of Jerusalem and the Latin Patriarchate of Jerusalem beside them. ${unnamed.length ? bodyName({ id: unnamed[0].id }) : ''}</p>
<p><b>This list is not complete.</b> Wikidata does not say how the building is shared. The Ethiopian and the Coptic church, for example, are missing from its list; the next part tells of them.</p>${wd(H.id, H.name_en)}`)}
<p>${ph('all who pray there, and how they share it', 'this needs a source from each of the churches')}</p>`)}
${row(html`Deir es-Sultan<small>on the roof</small>`, html`
${said('record', 'news and legal reports', html`<p>Deir es-Sultan is a small monastery on top of a chapel of the Church of the Holy Sepulchre. Ethiopian monks live there. The Ethiopian Church and the Coptic Church of Egypt both say that it belongs to them.</p>
<p>In 1961 a decision of the government of Jordan spoke of it as Ethiopian. In 1970 the Ethiopian monks changed the locks. In 1971 the Supreme Court of Israel told them to give the new keys back. It left the question of who owns the place to the government. By 2023 the government had not decided it.</p>${src({ title: 'In Israel, Christians Feud Over Holy Site', by: 'AP, on CBS News, 25 October 2008', where: 'https://www.cbsnews.com/news/in-israel-christians-feud-over-holy-site/', licence: 'told in our own words', checked: false })}${src({ title: 'In the Holy Land, Six Christian Faiths Jockey for Power at the Church of the Holy Sepulchre', by: 'New Lines Magazine, April 2023', where: 'https://newlinesmag.com/spotlight/in-the-holy-land-six-christian-faiths-jockey-for-power-at-the-church-of-the-holy-sepulchre/', licence: 'told in our own words', checked: false })}${src({ title: 'Jurisdiction and Holiness: Reflections on the Coptic-Ethiopian Case, extract and notes', by: 'W. Zander, Israel Law Review 17/3, 1982', where: 'https://www.cambridge.org/core/journals/israel-law-review/article/abs/jurisdiction-and-holiness-reflections-on-the-copticethiopian-case/521E85051A618C5DB8E940A1B98059DB', licence: 'told in our own words', checked: false })}`)}
<p>${ph('the claim of the Ethiopian Church and the claim of the Coptic Church, each in its own words', 'we have no text of either church on this yet')}</p>
<p>${ph('how things stand today', 'our newest source is of 2023')}</p>`)}
${row(html`Churches in the city<small>A to Z</small>`, html`
${scroll('Churches that the data finds in Jerusalem', html`<table class="wraps"><caption>Bodies that Wikidata names within 6 kilometres of the old city’s point, with one or two examples each. The names are the data’s; some overlap. If a church is missing here, the data is not complete. It does not mean that the church is not there.</caption>
<thead><tr><th scope="col">Church or tradition, as named</th><th scope="col">Examples</th></tr></thead>
<tbody>${bodies(near).map((b) => html`<tr><th scope="row">${bodyName(b)}</th><td>${b.examples.map((x) => x.name_en).join('; ')}</td></tr>`)}</tbody></table>`)}${src({ title: `Wikidata, ${near.items} items`, licence: 'CC0 1.0', checked: false })}`)}
${row(html`In the sister museums`, html`<ul class="plain">
<li><a href="https://islam.museum/">islam.museum</a> tells of the city in Islam. This museum does not retell it.</li>
<li>The museum of Judaism tells of the city in Judaism. ${ph('a link to it', 'that museum is not open yet')}</li>
<li>${ph('one shared table of dates', 'the museums will write it together, in neutral words')}</li></ul>`)}
${row(html`Further`, html`<p><a href="/atlas/#jerusalem">Jerusalem in the atlas</a></p>`)}`;

  const landing = html`
${row(html`Shared`, html`<h1>Shared with the sister museums</h1>
<p class="lede">Some places, people and books are holy to more than one faith. No faith is told here on behalf of another. Each museum tells its own account and links to the others.</p>`, 'first')}
${row(html`In this prototype<small>1 subject</small>`, html`<ul class="ways">
<li class="e"><span class="k">A city</span><h2 class="h3"><a href="/shared/jerusalem/">Jerusalem</a></h2><p>Its names, and the churches that the data finds there.</p></li>
<li><span class="k">To come</span><p>${ph('other shared subjects', 'the museums have a list; the pages are not written')}</p></li></ul>`)}
${row(html`The museums`, html`<ul class="plain">
<li><a href="https://islam.museum/">islam.museum</a></li>
<li>The museum of Judaism. ${ph('a link to it', 'that museum is not open yet')}</li>
<li>The museum of Hinduism. ${ph('a link to it', 'that museum is not open yet')}</li>
<li>The museum of Buddhism. ${ph('a link to it', 'that museum is not open yet')}</li></ul>`)}`;

  return {
    pages: {
      '/shared/': () => page({ path: '/shared/', title: 'Shared with the sister museums', desc: 'Subjects that are holy to more than one faith. Each museum tells its own account.', body: landing }),
      '/shared/jerusalem/': () => page({ path: '/shared/jerusalem/', title: 'Jerusalem', desc: 'Jerusalem: its names and the churches that the data finds there.', body: jerusalem, crumb: [['/shared/', 'Shared']] }),
    },
    records: [{ url: '/shared/jerusalem/', title: 'Jerusalem', kind: 'Subject', desc: 'shared with the sister museums', names: [...rows.flatMap(([, n, r]) => [n, r]).filter(Boolean), ...HS.map((l) => H.labels[l]), 'Holy Sepulchre'] }],
  };
}
