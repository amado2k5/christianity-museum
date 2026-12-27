// Feasts: the landing page with one sound, and one feast.
import { html, row, page, said, ph, src } from '../chrome.mjs';
import { tt, langName, wd, quote, scroll } from './00-words.mjs';

export default function (ctx) {
  const F = ctx.content('feast').feast;
  const S = ctx.content('sound').audio[0];

  const sound = html`<figure class="sound" data-ui="sound">
<figcaption><b>Martyrs prayer, Monday Vespers, Chaldean rite</b> · Sung by the ${S.author} · ${S.date} · ${S.licence}</figcaption>
<audio controls preload="none" src="/pictures/chaldean-monday-vespers.ogg"></audio>
<p data-sound-away hidden>The sound cannot be played just now. What we know of it stands below.</p>
</figure>`;

  const landing = html`
${row(html`Feasts`, html`<h1>Feasts</h1><p class="lede">A feast is shown with its names, its old witnesses, and the day in the calendars of the churches.</p>`, 'first')}
${row(html`In this prototype<small>1 feast</small>`, html`<ul class="ways">
<li class="e"><span class="k">A day</span><h2 class="h3"><a href="/feasts/epiphany/">Epiphany, Theophany, Timkat</a></h2><p>${tt(F.names.el, 'el')} · ${tt(F.names.ar, 'ar')} · ${tt(F.names.ka, 'ka')} · ${tt(F.names.ru, 'ru')}</p></li>
<li><span class="k">To come</span><p>${ph('Easter, Pascha', 'no table of its dates is on file')}</p></li>
<li><span class="k">To come</span><p>${ph('the year of each church', 'we have no Coptic, Ethiopian or Armenian church calendar yet')}</p></li>
</ul>`)}
${row(html`Sound<small>evening prayer, not a feast</small>`, html`<h2>A prayer from Monday Vespers</h2>
<p>This is a prayer for an ordinary week: the evening service of a Monday. It is a recording of worship. It plays only if you start it.</p>
${sound}
<dl class="facts">
<dt>Who sings</dt><dd>${S.author}</dd>
<dt>Tradition</dt><dd>${S.tradition}</dd>
<dt>When</dt><dd>${S.date}, as the file states</dd>
<dt>Where</dt><dd>The name of the ensemble places it in Jönköping. ${ph('place of the recording', 'the file does not state it')}</dd>
<dt>Words</dt><dd>“Attributed to Maruthas of Martyropolis”, says the file. ${ph('the words', 'nobody has written them down for this museum yet')}</dd>
<dt>Length</dt><dd>5 minutes 46 seconds; a large file of 15 megabytes</dd>
<dt>Not checked</dt><dd>Nobody who works on this museum has listened to this recording yet. The credit names a page of a web forum as its origin. The ensemble should be asked before the museum opens.</dd>
</dl>${src({ title: 'Wikimedia Commons, “Chaldean Rite Martyrs prayer - Monday Vespers.ogg”', by: S.author, licence: S.licence, checked: false })}
<p>${ph('chant of other churches', 'no recording or score of Ethiopian, Coptic, Byzantine, Armenian or Indian chant is on file')}</p>`)}`;

  // ---------- Epiphany ----------
  const W = F.old_witnesses;
  const rec = (id, n = 0) => W.filter((w) => w.record === id)[n];
  const cite = (w) => src({ title: `Cult of Saints, record ${w.record}`, where: `doi ${w.doi}`, licence: 'CC0 1.0', checked: false });
  const witnesses = [
    ['No later than 411', 'Edessa', 'A list of martyrs in Syriac', html`<p>${tt(rec('E01405').quote, 'syc')}</p><p>${ph('these words in English', 'the source has a translation by Sergey Minov, which may keep its own rights')}</p>`, 'E01405'],
    ['447', 'Rome', 'A letter of Leo, number 16', rec('E05482').quote, 'E05482'],
    ['536', 'Oxyrhynchus, Egypt', 'A calendar of church services, in Greek. The words in square brackets were supplied by the editor.', rec('E00164').quote, 'E00164'],
    ['6th or 7th century', ph('its place', 'our file does not state it'), 'A list of martyrs in Latin, in a version of that time', rec('E04589').quote, 'E04589'],
    [ph('its date', 'our file does not state it'), ph('its place', 'our file does not state it'), 'The calendar of Willibrord, in Latin. The 6 is the day of the month.', rec('E05840').quote, 'E05840'],
    [ph('its date', 'our file does not state it'), ph('its place', 'our file does not state it'), 'A sermon of John Chrysostom, as our source sums it up', rec('E02260').quote, 'E02260'],
  ];
  const R = F.orthodox_russian_use;
  const typ = (what) => src({ title: `Typikon corpus, ${what}`, where: 'Zenodo record 25199431', licence: 'CC BY 4.0', checked: false });
  const syr = F.syriac_service_books;
  const [headEn, ...headSyr] = syr.example_heading.split(/(?=[\u0700-\u074f])/);
  const order = Object.keys(F.names).sort((a, b) => langName(a).localeCompare(langName(b), 'en'));

  const epiphany = html`
${row(html`Feast<small>January</small>`, html`<h1>Epiphany, Theophany, Timkat</h1>
<p class="lede">${tt(F.names.el, 'el')} · ${tt(F.names.ar, 'ar')} · ${tt(F.names.ka, 'ka')} · ${tt(F.names.hy, 'hy')}</p>
<p>One feast with many names, and not one day for all. Some old witnesses below place it on 6 January. In Ethiopia it is Timkat, on 11 Terr, which is 19 January in most years. This page cannot yet say how each church keeps it.</p>`, 'first')}
${row(html`Timkat<small>Ethiopia</small>`, html`
${said('teaching', 'Mahibere Kidusan, a society within the Ethiopian Orthodox Tewahedo Church', html`<p>The feast remembers the baptism of Jesus in the river Jordan. It is kept on 11 Terr, also written Tir, of the Ethiopian calendar. Its eve belongs to it, and for some churches a third day.</p>
<p>Priests carry the Tabot of their church in procession to the water. A Tabot stands for the Ark of the Covenant. Thousands of people go with them.</p>${src({ title: 'The Festival of Timket', by: 'Mahibere Kidusan', where: 'https://eotcmk.org/e/the-festival-of-timket/', licence: 'told in our own words', checked: false })}`)}
${said('record', 'the Library of Congress, and a list of holidays', html`<p>The day is 19 January in the civil calendar. In some years it is 20 January, as in 2024 and 2028.</p>${src({ title: 'Epiphany and Timkat in Ethiopia', by: 'Fentahun Tiruneh, Library of Congress', where: 'https://blogs.loc.gov/international-collections/2022/01/epiphany-and-timkat-in-ethiopia-the-city-of-gondar-hosts-annual-epiphany-celebrations/', licence: 'told in our own words', checked: false })}${src({ title: 'Epiphany in Ethiopia', by: 'timeanddate.com', where: 'https://www.timeanddate.com/holidays/ethiopia/epiphany', checked: false })}`)}
<p>${ph('the name Timkat in Ethiopic letters, and the prayers of the day', 'we have no text of this church for the feast yet')}</p>`)}
${row(html`Names<small>${order.length} of ${F.all_label_languages} languages</small>`, html`
${scroll('Names of the feast', html`<table class="wraps"><caption>The name in each language, as Wikidata gives it. Order: the alphabet. The names do not all mean the same. No reader has checked them.</caption>
<thead><tr><th scope="col">Language</th><th scope="col">Name</th><th scope="col">Other names</th></tr></thead>
<tbody>${order.map((l) => html`<tr><th scope="row">${langName(l)}</th><td>${tt(F.names[l], l)}</td><td>${(F.aliases[l] || []).filter((a) => !(l === 'sr' && /[\u0370-\u03ff]/.test(a))).map((a, i) => html`${i ? ' · ' : ''}${tt(a, l)}`)}</td></tr>`)}</tbody></table>`)}
<p>${ph('its names in Amharic, Tigrinya and classical Syriac', 'Wikidata has none')}</p>${wd(F.wikidata_item)}`)}
${row(html`Old witnesses<small>6 records</small>`, html`
${scroll('Old witnesses to the feast', html`<table class="wraps"><caption>What old texts say, as one research project gives it. Those with a date come first.</caption>
<thead><tr><th scope="col">Date</th><th scope="col">Place</th><th scope="col">What it is</th><th scope="col">Words in the record</th><th scope="col">Record</th></tr></thead>
<tbody>${witnesses.map(([d, p, what, q, id]) => html`<tr><th scope="row">${d}</th><td>${p}</td><td>${what}</td><td>${q}</td><td>${cite(rec(id))}</td></tr>`)}</tbody></table>`)}
${said('record', 'British Library, Syriac manuscripts', html`<p>In the catalogue data, ${syr.files_with_the_word_Epiphany} files hold the word “Epiphany”. One is ${syr.example_shelfmark}. Its heading reads: ${headEn.trim()}, ${tt(headSyr.join(''), 'syc')}</p>${src({ title: 'British Library Syriac manuscripts, catalogue of Wright, as data', where: 'file 1034', licence: syr.licence, checked: false })}`)}`)}
${row(html`One church’s rule<small>Russian Orthodox</small>`, html`
${said('record', 'the Typikon, as one data project gives it', html`<p>Under month 1, day 6, the day is called:</p>
<blockquote>${tt(R.day.record.name, 'ru')}</blockquote>${typ('signs')}
<p>The project gives the day the mark of a great vigil. The Gospel reading is Matthew 3:13–17. It is read at the ninth hour of the eve, and at the Liturgy of the feast.</p>${typ('pericopes')}
<p>${ph('a check of these lines', 'the project is new; these lines must be compared with a printed edition before anyone relies on them')}</p>`)}`)}
${row(html`One day in the calendars of the churches`, html`
<p>The day that the Gregorian calendar calls 6 January 2027, in other calendars:</p>
<div data-ui="calendars" data-cals="gregorian,julian,coptic,ethiopic" data-date="2027-01-06" data-as="dl" data-names='{"gregorian":"Gregorian","julian":"Julian","coptic":"Coptic","ethiopic":"Ethiopian"}'>${ph('the dates', 'this page computes them in your browser; without scripts it shows none')}</div>
<p>The day of Timkat in 2027, 19 January, in the same calendars:</p>
<div data-ui="calendars" data-cals="ethiopic,gregorian,julian,coptic" data-date="2027-01-19" data-as="dl" data-names='{"gregorian":"Gregorian","julian":"Julian","coptic":"Coptic","ethiopic":"Ethiopian"}'>${ph('the dates', 'this page computes them in your browser; without scripts it shows none')}</div>
<p>The first list does not say that a church keeps the feast on that day. Your browser computes the dates. Nobody has compared them with a printed calendar.</p>
<p>${ph('the Armenian calendar', 'we have no tested rule for it yet')}</p>`)}
${row(html`What no file states`, html`<ul class="plain">
<li>${ph('which other churches keep the feast on which day', 'our sources name the day for the Russian and the Ethiopian church only')}</li>
<li>${ph('what the feast means in each church', 'no file we hold sets the churches of East and West side by side')}</li>
<li>${ph('the practice of the Armenian Church', 'we have no source on it yet')}</li>
<li>${ph('how the Eritrean church and the Coptic church keep the day', 'we have no source on this yet')}</li></ul>`)}`;

  return {
    pages: {
      '/feasts/': () => page({ path: '/feasts/', title: 'Feasts', desc: 'Feasts of the churches: names, old witnesses and calendars. With one recording of evening prayer.', body: landing }),
      '/feasts/epiphany/': () => page({ path: '/feasts/epiphany/', title: 'Epiphany, Theophany, Timkat', desc: 'The feast of Epiphany, Theophany or Timkat: its names in many languages, old witnesses, and its days.', body: epiphany, crumb: [['/feasts/', 'Feasts']] }),
    },
    records: [{ url: '/feasts/epiphany/', title: 'Epiphany, Theophany, Timkat', kind: 'Feast', desc: 'in January; in Ethiopia on 11 Terr', names: [...Object.values(F.names), ...Object.values(F.aliases).flat(), 'Theophany', 'Timkat', 'Timket'] }],
  };
}
