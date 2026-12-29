'use strict';
const $ = id => document.getElementById(id);
const entry = $('entry'), night = $('night');
const Y = window.YOKAI;
Y.forEach((y, i) => { y.no = i + 1; y.old = window.TALES[y.no]; });

const TYPES = {
  O: ['#a3283c', 'M5 10 3 3l6 4h6l6-4-2 7v5l-4 6H9l-4-6zM9 12h1M14 12h1M9 17h6'],
  G: ['#5b6b80', 'M5 21c2-3 1-6 1-11a6 6 0 0 1 12 0c0 5-2 8-7 11 1-2 0-3-1-3s-3 1-5 3zM10 10h.5M14 10h.5'],
  S: ['#b8651b', 'M4 3l4 5h8l4-5v9l-8 9-8-9zM8.500 12h1M14.500 12h1M11 17h2'],
  W: ['#1f5f9e', 'M2 9c4 0 4-4 8-4 3 0 4 2 4 4-2-1-4 0-4 2 0 3 7 3 12 0M2 15c4 3 6 0 10 0s6 3 10 0M2 20c4 2 6 0 10 0s6 2 10 0'],
  M: ['#2f6b4a', 'M1 20 9 5l5 9 3-5 6 11zM6.500 10l2.500 2 2-2.500'],
  T: ['#7a4a86', 'M2 13C3 6 7 3 12 3s9 3 10 10zM12 13v6a2 2 0 0 0 4 0M12 1v2M12 7.500a1.500 1.500 0 1 0 .1 0'],
  F: ['#cf4a2a', 'M12 2c1 5 6 7 6 13a6 6 0 0 1-12 0c0-3 2-4 2-7 2 1 3 2 3 4 1-3 2-5 1-10z'],
  H: ['#7c5a2c', 'M2 11 12 3l10 8M5 9v12h14V9M10 21v-7h4v7'],
  K: ['#3f5f8c', 'M12 3a5 5 0 1 0 .1 0M12 6.500a1.500 1.500 0 1 0 .1 0M4 21c0-5 3-8 8-8s8 3 8 8'],
  C: ['#6b3a5e', 'M12 2v6M8 5h8M12 8v7M7 11h10M12 15l-4 7M12 15l4 7'],
  B: ['#8a6d1f', 'M6 21C3 16 3 9 6 3M12 21c-2-5-2-13 0-19M18 21c3-5 3-12 0-18'],
  D: ['#b08a12', 'M2 5c6 1.500 14 1.500 20 0M4 10h16M7 6v15M17 6v15'],
  P: ['#33788a', 'M4 9v6h4l6 5V4L8 9zM17 9c1.500 2 1.500 4 0 6M20 6c3 4 3 8 0 12'],
  U: ['#444b57', 'M6 2h12v20H6zM9 5h6v6H9zM10 15h.5M13.500 15h.5M10 18h.5M13.500 18h.5'],
};

/* Language. L holds the plain strings, tr() turns one into HTML with furigana. */
const root = document.documentElement;
let ja = root.lang === 'ja', L = window.STRINGS[root.lang];
const tr = (key, ...a) => ruby(typeof L[key] === 'function' ? L[key](...a) : L[key]);
const num = n => n.toLocaleString('en');
const store = (k, v) => { try { localStorage.setItem('yokaidex.' + k, v); } catch { /* private mode */ } };
const nameOf = y => ja ? y.ja : y.name;
const nameHTML = y => ja ? (!/\p{Script=Han}/u.test(y.ja) || !/^[ぁ-ゖァ-ヺー・ ]+$/.test(y.kana) ? esc(y.ja) : `<ruby>${esc(y.ja)}<rt>${esc(y.kana)}</rt></ruby>`) : esc(y.name);
const textOf = y => ja && y.textJa || y.text;
const capOf = y => ja && y.capJa || y.cap;

// Fold macrons and katakana so "oni", "Ōni", おに and オニ all match.
const fold = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').normalize('NFC')
  .replace(/[ァ-ヶ]/g, c => String.fromCharCode(c.charCodeAt(0) - 96)).replace(/[-'’\s]+/g, ' ');
Y.forEach(y => {
  y.nameKey = [fold(y.name), fold(y.name).replace(/ /g, ''), fold(y.ja), fold(y.kana)].join('|');
  y.key = y.nameKey + '|' + fold(y.text);
});

/* Saved seals. Stored by Japanese name + reading so edits to the list don't shift them. */
const uid = y => y.ja + '/' + y.kana;
let sealed;
try { sealed = new Set(JSON.parse(localStorage.getItem('yokaidex.sealed') || '[]')); } catch { sealed = new Set(); }
const save = () => { try { localStorage.setItem('yokaidex.sealed', JSON.stringify([...sealed])); } catch { /* private mode */ } };

const icon = t => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${TYPES[t][1]}"/></svg>`;
const thumb = y => y.drawn ? y.img.replace('art/', 'art/t/') : y.img.replace('/500px-', '/250px-');
const commons = y => /^https:/.test(y.file) ? y.file : 'https://commons.wikimedia.org/wiki/File:' + encodeURIComponent(y.file.replace(/ /g, '_'));
function print(y) {
  return `<span class="print" lang="ja" style="--ink:${TYPES[y.type][0]};--n:${[...y.ja].length}"><b>${esc(y.ja)}</b>${icon(y.type)}</span>`;
}
const picture = y => print(y) + (y.img ? `<img src="${esc(thumb(y))}" alt="" loading="lazy" decoding="async">` : '')
  + (sealed.has(uid(y)) ? `<span class="ofuda" lang="ja" title="${esc(L.sealTitle)}">封印</span>` : '');
// The printed name underneath shows until the picture arrives, and stays if it can't load.
document.addEventListener('load', e => { if (e.target.tagName === 'IMG') e.target.classList.add('here'); }, true);
document.addEventListener('error', e => { if (e.target.tagName === 'IMG') e.target.remove(); }, true);

/* Index */
const state = { type: '', list: Y, current: null };
// Everything on the page that is words, redrawn when the language changes.
function labels() {
  const keep = ['region', 'danger', 'show'].map(id => [id, $(id).value]);
  const options = list => list.map(([v, s]) => `<option value="${v}">${esc(plain(s))}</option>`).join('');
  document.title = $('title').textContent = L.title;
  $('spine').textContent = L.spine;
  $('blurb').innerHTML = tr('blurb', num(Y.length), Object.keys(window.TALES).length);
  $('walk').innerHTML = tr('walk');
  $('q').placeholder = L.search; $('q').setAttribute('aria-label', L.searchLabel);
  $('theme').title = L.dark; $('theme').setAttribute('aria-label', L.dark);
  $('lang').textContent = L.other; $('lang').lang = ja ? 'en' : 'ja';
  $('furigana').textContent = L.furigana; $('furigana').hidden = !ja;
  $('region').innerHTML = options([['', L.everyRegion], ...L.regions.map((s, i) => [i, s])]);
  $('danger').innerHTML = options([['', L.anyDanger], ...L.dangers.slice(1).map((s, i) => [i + 1, s])]);
  $('show').innerHTML = options([['', L.showAll], ['old', L.showOld], ['art', L.showArt], ['drawn', L.showDrawn], ['sealed', L.showSealed], ['free', L.showFree]]);
  keep.forEach(([id, v]) => { $(id).value = v; $(id).setAttribute('aria-label', plain(L[id])); });
  $('types').innerHTML = `<button data-t="" aria-pressed="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h6v7H4zM14 4h6v7h-6zM4 15h6v5H4zM14 15h6v5h-6z"/></svg><span>${tr('all')}</span><i>${Y.length.toLocaleString()}</i></button>` + Object.entries(TYPES).map(([k, t]) => `<button data-t="${k}" aria-pressed="false" style="--ink:${t[0]}">${icon(k)}<span>${ruby(L.types[k])}</span><i>${Y.filter(y => y.type === k).length}</i></button>`).join('');
  $('types').setAttribute('aria-label', plain(L.type));
  $('footer').innerHTML = tr('footer');
  entry.setAttribute('aria-label', L.entryLabel); night.setAttribute('aria-label', L.nightLabel);
  document.querySelectorAll('#parade button').forEach(b => { const n = nameOf(Y[b.dataset.no - 1]); b.title = n; b.setAttribute('aria-label', n); });
  markType(); showFurigana();
}
function showFurigana() {
  document.querySelectorAll('[data-act=furigana]').forEach(b => b.setAttribute('aria-pressed', root.dataset.furigana === 'on'));
}

function filter() {
  const q = fold($('q').value.trim()), r = $('region').value, d = $('danger').value, s = $('show').value;
  let list = Y.filter(y => (!state.type || y.type === state.type) && (!r || y.region === +r) && (!d || y.danger === +d)
    && (!q || y.key.includes(q) || ja && y.keyJa?.includes(q))
    && (!s || (s === 'old' ? !!y.old : s === 'art' ? !!y.img && !y.drawn : s === 'drawn' ? !!y.drawn : (s === 'sealed') === sealed.has(uid(y)))));
  if (q) {
    const rank = y => y.nameKey.split('|').includes(q) ? 0 : y.nameKey.startsWith(q) ? 1 : y.nameKey.includes(q) ? 2 : 3;
    list = list.map(y => [rank(y), y]).sort((a, b) => a[0] - b[0] || a[1].no - b[1].no).map(x => x[1]);
  }
  state.list = list;
  $('count').innerHTML = list.length === Y.length ? tr('count', num(Y.length)) : tr('some', num(list.length), num(Y.length));
  $('grid').innerHTML = list.map(y => `<button class="card" data-no="${y.no}"><span class="pic">${picture(y)}</span><strong>${nameHTML(y)}</strong><small>${ja ? `<span lang="en">${esc(y.name)}</span>` : `<span lang="ja">${esc(y.ja)}</span>`}</small></button>`).join('')
    || `<p class="empty">${tr('none')} <button id="reset">${tr('clear')}</button></p>`;
}
function progress() {
  $('progress').innerHTML = sealed.size ? tr('sealed', Y.filter(y => sealed.has(uid(y))).length, num(Y.length)) : tr('sealHint');
}
const markType = () => document.querySelectorAll('.types button').forEach(b => b.setAttribute('aria-pressed', b.dataset.t === state.type));
// After a filter change deep in the list, go back to its start.
const toStart = () => { if ($('index').getBoundingClientRect().top < 0) $('index').scrollIntoView(); };
function reset() {
  state.type = ''; $('q').value = $('region').value = $('danger').value = $('show').value = '';
  markType(); filter();
}

/* Entry */
const eye = on => `<svg viewBox="0 0 20 14"${on ? ' class="on"' : ''} aria-hidden="true"><path d="M1 7c4-7 14-7 18 0-4 7-14 7-18 0z"/>${on ? '<circle cx="10" cy="7" r="3.200"/>' : ''}</svg>`;
function open(y, showTale = false) {
  stopVoice();
  state.current = y;
  entry.setAttribute('aria-label', nameOf(y));
  entry.innerHTML = `<div class="spread">
    <div class="plate">${print(y)}
      ${y.img ? `<img src="${esc(y.img)}" alt="${esc(plain(capOf(y) || L[y.drawn ? 'altDrawn' : 'altArt'](nameOf(y))))}">` : ''}
      ${sealed.has(uid(y)) ? `<span class="ofuda" lang="ja" title="${esc(L.sealTitle)}">封印</span>` : ''}
    </div>
    <div class="slip" lang="ja" aria-hidden="true" style="--n:${[...y.ja].length + 2}">${esc(y.ja)}</div>
    <div class="page">
      <div class="story">
        <div class="head"><span>${tr('no', String(y.no).padStart(4, '0'))}</span>
          <span class="tools">${ja ? `<button data-act="furigana">${esc(L.furigana)}</button>` : ''}<button data-act="lang" lang="${ja ? 'en' : 'ja'}">${esc(L.other)}</button><button class="close" data-act="close">${tr('close')}</button></span></div>
        <div><h2>${esc(nameOf(y))}</h2>
          <p class="kana">${ja ? (/\p{Script=Han}/u.test(y.ja) ? esc(y.kana) + '　' : '') + `<span lang="en">${esc(y.name)}</span>` : `<span lang="ja">${esc(y.ja)}${y.kana === y.ja ? '' : `（${esc(y.kana)}）`}</span>`}</p></div>
        <p class="telling">${ruby(textOf(y))}</p>
        <dl class="facts">
          <dt>${tr('type')}</dt><dd>${ruby(L.types[y.type])}</dd>
          <dt>${tr('found')}</dt><dd>${ruby(L.regions[y.region])}</dd>
          <dt>${tr('danger')}</dt><dd><span class="eyes">${[1, 2, 3, 4, 5].map(i => eye(i <= y.danger)).join('')}</span>${ruby(L.dangers[y.danger])}</dd>
        </dl>
        ${'speechSynthesis' in window ? `<div class="row"><button data-act="speak">${tr('speak')}</button></div>` : ''}
        <section class="tale">${y.old ? oldHead(y) : `<div class="row"><button data-act="tale" aria-controls="tale"></button></div>`}<div id="tale"></div></section>
        <p class="credit">${y.wiki ? `<a href="https://ja.wikipedia.org/wiki/${encodeURIComponent(y.wiki)}" target="_blank" rel="noopener">${tr('wiki')}<span lang="ja">${esc(y.wiki)}</span></a><br>` : ''}
          ${y.drawn ? tr('drawn') : y.img ? `${y.cap ? ruby(capOf(y)) + L.stop : ''}${tr('picture')}${y.by ? esc(y.by) : tr('unknown')}, <a href="${esc(commons(y))}" target="_blank" rel="noopener">${esc(y.lic || 'Wikimedia Commons')}</a>` : tr('noPicture')}</p>
      </div>
      <div class="turn row"><button data-act="prev">${tr('prev')}</button><button data-act="next">${tr('next')}</button></div>
    </div></div>`;
  showFurigana();
  if (!entry.open) entry.showModal();
  toggleTale(!!y.old || showTale);
  history.replaceState(null, '', '#' + y.no);
}
/* Stories. 42 entries have an old tale, one file each. The rest have an AI-written story, 50 to a file,
   fetched only when the reader asks for it. */
function oldHead(y) {
  const [, title, book, part, titleJa] = y.old, [by, name, year] = window.BOOKS[book];
  return `<h3>${ja ? ruby(titleJa) : esc(title)}</h3><p class="note">${tr('oldBy', by, name, year)} <a href="https://www.gutenberg.org/ebooks/${book}" target="_blank" rel="noopener">${tr(part ? 'oldPart' : 'oldBook')}</a></p>`
    + (L.oldLead[y.no] ? `<p class="note">${ruby(L.oldLead[y.no])}</p>` : '') + (L.oldNote ? `<p class="note">${tr('oldNote')}</p>` : '');
}
const shelves = {};
const PER = 50;
function shelf(path, as = 'json') {
  const url = `stories/${path}?v=6`;
  return shelves[url] ||= fetch(url).then(r => { if (!r.ok) throw r.status; return r[as](); }).catch(e => { delete shelves[url]; throw e; });
}
function toggleTale(show) {
  const y = state.current, b = entry.querySelector('[data-act=tale]'), box = $('tale');
  if (b) { b.innerHTML = tr(show ? 'hideStory' : 'story'); b.setAttribute('aria-expanded', show); }
  box.hidden = !show;
  if (show) tell(y); else box.innerHTML = '';
}
async function tell(y) {
  const box = $('tale'), i = Math.floor((y.no - 1) / PER), k = (y.no - 1) % PER;
  box.innerHTML = `<p class="note">${tr('loading')}</p>`;
  box.setAttribute('aria-busy', true);
  let html;
  try {
    if (y.old) {
      const own = ja && await shelf(`tales/ja/${y.old[0]}.txt`, 'text').catch(() => '');
      html = own ? rich(own) : `${ja ? `<p class="note">${tr('missing')}</p>` : ''}<div lang="en">${rich(await shelf(`tales/${y.old[0]}.txt`, 'text'))}</div>`;
    } else {
      const own = (await shelf(`${root.lang}/${i}.json`))[k];
      html = `<p class="note">${tr('storyNote')}</p>` + (own ? rich(own) : `<p class="note">${tr('missing')}</p><div lang="en">${rich((await shelf(`en/${i}.json`))[k])}</div>`);
    }
  } catch { html = `<p class="note">${tr('failed')}</p>`; }
  if ($('tale') !== box || box.hidden) return; // the reader has turned the page or closed the story
  box.innerHTML = html;
  box.removeAttribute('aria-busy');
}
// Runs however the entry was closed: button, Escape or a click outside it.
entry.addEventListener('close', () => {
  stopVoice();
  history.replaceState(null, '', location.pathname + location.search);
  const card = document.querySelector(`.card[data-no="${state.current.no}"]`);
  card?.scrollIntoView({ block: 'nearest' });
  card?.focus({ preventScroll: true });
});
function step(n) {
  const l = state.list.length ? state.list : Y, i = l.indexOf(state.current);
  open(l[i < 0 ? 0 : (i + n + l.length) % l.length]);
  entry.querySelector(`[data-act=${n < 0 ? 'prev' : 'next'}]`).focus(); // redrawn, so keep the keyboard's place
}

/* Voice */
function stopVoice() { if ('speechSynthesis' in window) speechSynthesis.cancel(); }
// Browsers may default to a novelty voice (macOS "Albert" wheezes), so name the clear ones and never use the rest.
const VOICES = {
  ja: ['Google 日本語', 'Kyoko', 'O-Ren', 'Otoya', 'Nanami', 'Haruka', 'Ayumi'],
  en: ['Daniel', 'Google UK English Male', 'Samantha', 'Karen', 'Moira', 'Tessa', 'Ryan', 'Guy', 'Aria', 'David', 'Zira'],
};
const NOVELTY = /^(Albert|Bad News|Bahh|Bells|Boing|Bubbles|Cellos|Fred|Good News|Jester|Junior|Kathy|Organ|Ralph|Superstar|Trinoids|Whisper|Wobble|Zarvox)\b/;
function voiceFor(lang) {
  const all = speechSynthesis.getVoices().filter(v => v.lang.toLowerCase().startsWith(lang) && !NOVELTY.test(v.name));
  for (const n of VOICES[lang]) {
    const m = all.filter(v => v.name.includes(n));
    if (m.length) return m.find(v => /premium|enhanced|natural/i.test(v.name)) || m[0];
  }
  return all.find(v => v.default) || all[0];
}
function speak(y) {
  stopVoice();
  const say = (text, lang) => {
    const u = new SpeechSynthesisUtterance(text), v = voiceFor(lang);
    if (v) u.voice = v;
    u.lang = v ? v.lang : lang === 'ja' ? 'ja-JP' : 'en-GB';
    speechSynthesis.speak(u);
  };
  say(y.kana, 'ja');
  if (ja && y.textJa) return say(plain(y.textJa), 'ja');
  say(y.text.normalize('NFD').replace(/[\u0300-\u036f]/g, ''), 'en'); // English voices stumble on macrons
}
if ('speechSynthesis' in window) speechSynthesis.getVoices(); // starts loading the list early

/* Night walk: name a yokai from its story to seal it */
let round = null;
const pick = a => a[Math.floor(Math.random() * a.length)];
const safe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function hideName(y) {
  if (ja && y.textJa) {
    // Find the name in the plain text, then blank every written piece that touches it, furigana and all.
    const parts = y.textJa.split(/(\{[^{}|]+\|[^{}|]+\})/).flatMap(p => p[0] === '{' ? [p] : [...p]).map(s => [s, plain(s)]);
    const whole = parts.map(p => p[1]).join(''), gone = new Set();
    for (const n of new Set([y.ja, y.kana])) for (const m of whole.matchAll(new RegExp(safe(n), 'g'))) {
      let at = 0;
      parts.forEach((p, i) => { if (at < m.index + n.length && at + p[1].length > m.index) gone.add(i); at += p[1].length; });
    }
    return parts.map((p, i) => !gone.has(i) ? p[0] : gone.has(i - 1) ? '' : '…').join('');
  }
  let t = y.text;
  for (const n of [y.name, ...y.name.split(/[\s-]+/).filter(w => w.length > 4)]) t = t.replace(new RegExp(safe(n), 'gi'), '…');
  return t;
}
function meet() {
  const free = Y.filter(y => !sealed.has(uid(y)) && y.text.length > 45);
  const y = pick(free.length ? free : Y);
  const pool = Y.filter(o => o !== y && o.type === y.type && o.name !== y.name && o.ja !== y.ja && o.wiki !== y.wiki);
  const opts = [y];
  while (opts.length < 4) { const o = pick(pool); if (!opts.some(p => p.name === o.name)) opts.push(o); }
  opts.sort(() => Math.random() - .5);
  round = { y, opts, done: false };
  night.innerHTML = `<div class="night">
    <header><h2>${tr('out')}</h2><button class="leave" data-act="leave">${tr('home')}</button></header>
    <p class="telling">${ruby(hideName(y))}</p>
    <p class="where">${[L.types[y.type], L.regions[y.region], L.dangers[y.danger]].map(s => ruby(s) + L.stop).join('')}</p>
    <div class="choices">${opts.map((o, i) => `<button data-i="${i}">${nameHTML(o)}${ja ? `<span lang="en">${esc(o.name)}</span>` : `<span lang="ja">${esc(o.ja)}</span>`}</button>`).join('')}</div>
    <div id="reveal" aria-live="polite"></div></div>`;
  if (!night.open) night.showModal();
  night.scrollTop = 0;
}
function answer(i) {
  if (!round || round.done) return;
  round.done = true;
  const { y, opts } = round, ok = opts[i] === y;
  night.querySelectorAll('.choices button').forEach((b, j) => {
    b.disabled = true;
    if (opts[j] === y) b.classList.add('right'); else if (j === i) b.classList.add('wrong');
  });
  if (ok) { sealed.add(uid(y)); save(); progress(); }
  $('reveal').innerHTML = `<div class="reveal"><div class="pic">${picture(y)}</div><div>
    <h2>${tr(ok ? 'won' : 'lost', nameOf(y))}</h2>
    <div class="row"><button class="primary" data-act="again">${tr('again')}</button><button data-act="read">${tr('read')}</button></div></div></div>`;
  $('reveal').querySelector('.primary').focus({ preventScroll: true });
  $('reveal').scrollIntoView({ block: 'nearest' });
}
night.addEventListener('close', filter);
night.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.i) return answer(+b.dataset.i);
  if (b.dataset.act === 'again') meet();
  if (b.dataset.act === 'leave') night.close();
  if (b.dataset.act === 'read') { const y = round.y; night.addEventListener('close', () => open(y), { once: true }); night.close(); }
});

/* Events */
let timer;
$('q').addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(() => { filter(); toStart(); }, 120); });
['region', 'danger', 'show'].forEach(id => $(id).addEventListener('change', () => { filter(); toStart(); }));
$('types').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  state.type = state.type === b.dataset.t ? '' : b.dataset.t;
  markType(); filter(); toStart();
});
$('grid').addEventListener('click', e => {
  if (e.target.closest('#reset')) return reset();
  const c = e.target.closest('.card'); if (c) open(Y[c.dataset.no - 1]);
});
entry.addEventListener('click', e => {
  if (e.target === entry) return entry.close();
  const a = e.target.closest('[data-act]')?.dataset.act;
  if (a === 'speak') speak(state.current); if (a === 'prev') step(-1); if (a === 'next') step(1); if (a === 'close') entry.close(); if (a === 'lang') setLang(); if (a === 'furigana') setFurigana(); if (a === 'tale') toggleTale($('tale').hidden);
});
$('walk').addEventListener('click', meet);
addEventListener('keydown', e => {
  if (night.open || e.metaKey || e.ctrlKey || e.altKey) return;
  if (/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
  if (!entry.open) { if (e.key === '/') { e.preventDefault(); $('q').focus(); } return; }
  if (e.key === 'ArrowRight') step(1);
  if (e.key === 'ArrowLeft') step(-1);
});
const fromHash = () => Y[parseInt(location.hash.slice(1), 10) - 1];
addEventListener('hashchange', () => { const y = fromHash(); if (y) open(y); });

/* Cover: Toriyama Sekien's ink drawings, printed on the cover colour */
const PARADE = ['Kasha', 'Aoandon', 'Kamaitachi', 'Itsumade', 'Wanyūdō', 'Kejōrō'];
$('parade').innerHTML = PARADE.map(n => Y.find(y => y.name === n)).filter(Boolean)
  .map(y => `<button data-no="${y.no}"><img src="${esc(y.img)}" alt=""></button>`).join('');
$('parade').addEventListener('click', e => { const b = e.target.closest('button'); if (b) open(Y[b.dataset.no - 1]); });

/* Theme: follows the device until the reader picks one */
function setTheme(t) {
  root.dataset.theme = t;
  $('theme').setAttribute('aria-checked', t === 'dark');
  document.querySelector('meta[name=theme-color]').content = t === 'dark' ? '#26337a' : '#f6c61b';
}
$('theme').addEventListener('click', () => {
  const t = root.dataset.theme === 'dark' ? 'light' : 'dark';
  setTheme(t);
  store('theme', t);
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
  let saved; try { saved = localStorage.getItem('yokaidex.theme'); } catch { /* private mode */ }
  if (!saved) setTheme(e.matches ? 'dark' : 'light');
});
setTheme(root.dataset.theme);

/* Language and furigana: Japanese browsers start in Japanese, and the choice is remembered */
let entriesJa;
function loadJa() { // the 1,005 entries themselves, in Japanese
  return entriesJa ||= fetch('stories/ja/entries.json?v=6').then(r => { if (!r.ok) throw r.status; return r.json(); })
    .then(list => list.forEach(([text, cap], i) => {
      const y = Y[i]; y.textJa = text; y.capJa = cap;
      y.keyJa = fold(plain(text)) + '|' + fold(kana(text));
    })).catch(() => { entriesJa = null; }); // entries stay in English until it can be fetched
}
async function draw() {
  L = window.STRINGS[root.lang];
  if (ja) await loadJa();
  labels(); filter(); progress();
}
async function setLang() {
  const inEntry = entry.open && entry.contains(document.activeElement);
  ja = !ja; root.lang = ja ? 'ja' : 'en';
  store('lang', root.lang);
  await draw();
  if (entry.open) { const list = state.list; open(state.current, !$('tale').hidden); state.list = list; if (inEntry) entry.querySelector('[data-act=lang]').focus(); }
}
function setFurigana() {
  root.dataset.furigana = root.dataset.furigana === 'on' ? 'off' : 'on';
  store('furigana', root.dataset.furigana);
  showFurigana();
}
$('lang').addEventListener('click', setLang);
$('furigana').addEventListener('click', setFurigana);

draw().then(() => { if (fromHash()) open(fromHash()); });
