'use strict';
const $ = id => document.getElementById(id);
const Y = window.YOKAI;
Y.forEach((y, i) => { y.no = i + 1; });

const TYPES = {
  O: ['Oni and demons', '#a3283c', 'M5 10 3 3l6 4h6l6-4-2 7v5l-4 6H9l-4-6zM9 12h1M14 12h1M9 17h6'],
  G: ['Ghosts', '#5b6b80', 'M5 21c2-3 1-6 1-11a6 6 0 0 1 12 0c0 5-2 8-7 11 1-2 0-3-1-3s-3 1-5 3zM10 10h.5M14 10h.5'],
  S: ['Shapeshifters', '#b8651b', 'M4 3l4 5h8l4-5v9l-8 9-8-9zM8.500 12h1M14.500 12h1M11 17h2'],
  W: ['Water', '#1f5f9e', 'M2 9c4 0 4-4 8-4 3 0 4 2 4 4-2-1-4 0-4 2 0 3 7 3 12 0M2 15c4 3 6 0 10 0s6 3 10 0M2 20c4 2 6 0 10 0s6 2 10 0'],
  M: ['Mountain and forest', '#2f6b4a', 'M1 20 9 5l5 9 3-5 6 11zM6.500 10l2.500 2 2-2.500'],
  T: ['Haunted objects', '#7a4a86', 'M2 13C3 6 7 3 12 3s9 3 10 10zM12 13v6a2 2 0 0 0 4 0M12 1v2M12 7.500a1.500 1.500 0 1 0 .1 0'],
  F: ['Strange fires', '#cf4a2a', 'M12 2c1 5 6 7 6 13a6 6 0 0 1-12 0c0-3 2-4 2-7 2 1 3 2 3 4 1-3 2-5 1-10z'],
  H: ['House spirits', '#7c5a2c', 'M2 11 12 3l10 8M5 9v12h14V9M10 21v-7h4v7'],
  K: ['Strange folk', '#3f5f8c', 'M12 3a5 5 0 1 0 .1 0M12 6.500a1.500 1.500 0 1 0 .1 0M4 21c0-5 3-8 8-8s8 3 8 8'],
  C: ['Curses and plagues', '#6b3a5e', 'M12 2v6M8 5h8M12 8v7M7 11h10M12 15l-4 7M12 15l4 7'],
  B: ['Beasts', '#8a6d1f', 'M6 21C3 16 3 9 6 3M12 21c-2-5-2-13 0-19M18 21c3-5 3-12 0-18'],
  D: ['Gods and sacred beasts', '#b08a12', 'M2 5c6 1.500 14 1.500 20 0M4 10h16M7 6v15M17 6v15'],
  P: ['Sounds and omens', '#33788a', 'M4 9v6h4l6 5V4L8 9zM17 9c1.500 2 1.500 4 0 6M20 6c3 4 3 8 0 12'],
  U: ['Urban legends', '#444b57', 'M6 2h12v20H6zM9 5h6v6H9zM10 15h.5M13.500 15h.5M10 18h.5M13.500 18h.5'],
};
const REGIONS = ['All over Japan, or place unknown', 'Hokkaidō and the Ainu north', 'Tōhoku', 'Kantō and the Izu Islands', 'Chūbu', 'Kansai and Mie', 'Chūgoku', 'Shikoku', 'Kyūshū', 'Okinawa and Amami'];
const DANGER = ['', 'Harmless', 'Mischievous', 'Troublesome', 'Dangerous', 'Deadly'];

const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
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

const icon = t => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="${TYPES[t][2]}"/></svg>`;
const thumb = y => y.drawn ? y.img.replace('art/', 'art/t/') : y.img.replace('/500px-', '/250px-');
const commons = y => /^https:/.test(y.file) ? y.file : 'https://commons.wikimedia.org/wiki/File:' + encodeURIComponent(y.file.replace(/ /g, '_'));
function print(y) {
  return `<span class="print" lang="ja" style="--ink:${TYPES[y.type][1]};--n:${[...y.ja].length}"><b>${esc(y.ja)}</b>${icon(y.type)}</span>`;
}
const picture = y => print(y) + (y.img ? `<img src="${esc(thumb(y))}" alt="" loading="lazy" decoding="async">` : '')
  + (sealed.has(uid(y)) ? '<span class="ofuda" lang="ja" title="Sealed">封印</span>' : '');
// If a picture can't load, the printed name underneath shows instead.
document.addEventListener('error', e => { if (e.target.tagName === 'IMG') e.target.remove(); }, true);

/* Index */
const state = { type: '', list: Y, current: null };
$('region').innerHTML = '<option value="">Every region</option>' + REGIONS.map((r, i) => `<option value="${i}">${r}</option>`).join('');
$('danger').innerHTML = '<option value="">Any danger</option>' + DANGER.slice(1).map((d, i) => `<option value="${i + 1}">${d}</option>`).join('');
$('types').innerHTML = Object.entries(TYPES).map(([k, t]) => `<button data-t="${k}" aria-pressed="false" style="--ink:${t[1]}">${icon(k)}${t[0]}</button>`).join('');

function filter() {
  const q = fold($('q').value.trim()), r = $('region').value, d = $('danger').value, s = $('show').value;
  let list = Y.filter(y => (!state.type || y.type === state.type) && (!r || y.region === +r) && (!d || y.danger === +d)
    && (!q || y.key.includes(q))
    && (!s || (s === 'art' ? !!y.img && !y.drawn : s === 'drawn' ? !!y.drawn : (s === 'sealed') === sealed.has(uid(y)))));
  if (q) {
    const rank = y => y.nameKey.split('|').includes(q) ? 0 : y.nameKey.startsWith(q) ? 1 : y.nameKey.includes(q) ? 2 : 3;
    list = list.map(y => [rank(y), y]).sort((a, b) => a[0] - b[0] || a[1].no - b[1].no).map(x => x[1]);
  }
  state.list = list;
  $('count').textContent = list.length === Y.length ? `${Y.length.toLocaleString()} yokai, in Japanese reading order` : `${list.length.toLocaleString()} of ${Y.length.toLocaleString()} yokai`;
  $('grid').innerHTML = list.map(y => `<button class="card" data-no="${y.no}"${y === state.current ? ' aria-current="true"' : ''}><span class="pic">${picture(y)}</span><strong>${esc(y.name)}</strong><small><span lang="ja">${esc(y.ja)}</span></small></button>`).join('')
    || '<p class="empty">No yokai match these filters. <button id="reset">Clear the filters</button></p>';
}
function progress() {
  $('progress').textContent = sealed.size ? `${Y.filter(y => sealed.has(uid(y))).length} of ${Y.length.toLocaleString()} sealed` : 'Name a yokai from its story to seal it';
}
function reset() {
  state.type = ''; $('q').value = $('region').value = $('danger').value = $('show').value = '';
  document.querySelectorAll('.types button').forEach(b => b.setAttribute('aria-pressed', 'false'));
  filter();
}

/* Entry */
const eye = on => `<svg viewBox="0 0 20 14" aria-hidden="true"><path d="M1 7c4-7 14-7 18 0-4 7-14 7-18 0z" fill="${on ? '#fff' : 'none'}" stroke="#7fa3c4" stroke-width="1.300"/>${on ? '<circle cx="10" cy="7" r="3.200" fill="#d93a5e"/>' : ''}</svg>`;
function open(y, { reading = true, hash = true } = {}) {
  stopVoice();
  state.current = y;
  const isSealed = sealed.has(uid(y));
  $('entry').innerHTML = `
    <div class="plate">${print(y)}
      ${y.img ? `<img src="${esc(y.img)}" alt="${esc(y.cap || (y.drawn ? 'AI-generated picture of ' : 'Picture of ') + y.name)}"><span class="title-slip" lang="ja">${esc(y.ja)}</span>` : ''}
      ${isSealed ? '<span class="ofuda" lang="ja" title="Sealed">封印</span>' : ''}
      <button class="close" data-act="close">Back to the list</button>
    </div>
    <div class="story">
      <div><p class="no">No. ${String(y.no).padStart(4, '0')}</p><h2>${esc(y.name)}</h2>
        <p class="kana" lang="ja">${esc(y.ja)}${y.kana === y.ja ? '' : `（${esc(y.kana)}）`}</p></div>
      <p class="telling">${esc(y.text)}</p>
      <dl class="facts">
        <dt>Type</dt><dd>${TYPES[y.type][0]}</dd>
        <dt>Found</dt><dd>${REGIONS[y.region]}</dd>
        <dt>Danger</dt><dd><span class="eyes">${[1, 2, 3, 4, 5].map(i => eye(i <= y.danger)).join('')}</span>${DANGER[y.danger]}</dd>
      </dl>
      <div class="row">
        ${'speechSynthesis' in window ? '<button data-act="speak">Read aloud</button>' : ''}
        <button data-act="prev">Previous</button><button data-act="next">Next</button>
      </div>
      <p class="credit">${y.wiki ? `<a href="https://ja.wikipedia.org/wiki/${encodeURIComponent(y.wiki)}" target="_blank" rel="noopener">Japanese Wikipedia: <span lang="ja">${esc(y.wiki)}</span></a><br>` : ''}
        ${y.drawn ? 'AI-generated picture (FLUX.2 klein), made from the description above. Not traditional art, and details may differ' : y.img ? `${y.cap ? esc(y.cap) + '. ' : ''}Picture: ${esc(y.by || 'unknown artist')}, <a href="${esc(commons(y))}" target="_blank" rel="noopener">${esc(y.lic || 'Wikimedia Commons')}</a>` : 'No picture of this one on file'}</p>
    </div>`;
  $('entry').scrollTop = 0;
  document.querySelector('.card[aria-current]')?.removeAttribute('aria-current');
  document.querySelector(`.card[data-no="${y.no}"]`)?.setAttribute('aria-current', 'true');
  if (reading && matchMedia('(max-width: 900px)').matches) { document.body.classList.add('reading'); $('entry').focus({ preventScroll: true }); }
  if (hash) history.replaceState(null, '', '#' + y.no);
}
function close() {
  stopVoice(); document.body.classList.remove('reading');
  document.querySelector('.card[aria-current]')?.focus();
}
function step(n) {
  const l = state.list.length ? state.list : Y, i = l.indexOf(state.current);
  const y = l[i < 0 ? 0 : (i + n + l.length) % l.length];
  open(y);
  document.querySelector(`.card[data-no="${y.no}"]`)?.scrollIntoView({ block: 'nearest' });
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
  say(y.text.normalize('NFD').replace(/[\u0300-\u036f]/g, ''), 'en'); // English voices stumble on macrons
}
if ('speechSynthesis' in window) speechSynthesis.getVoices(); // starts loading the list early

/* Night walk: name a yokai from its story to seal it */
const night = $('night');
let round = null;
const pick = a => a[Math.floor(Math.random() * a.length)];
function hideName(y) {
  let t = y.text;
  const names = [y.name, ...y.name.split(/[\s-]+/).filter(w => w.length > 4)];
  for (const n of names) t = t.replace(new RegExp(n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), '…');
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
    <header><h2>Something is out there</h2><button class="leave" data-act="leave">Go home</button></header>
    <p class="telling">${esc(hideName(y))}</p>
    <p class="where">${TYPES[y.type][0]}. ${REGIONS[y.region]}. ${DANGER[y.danger]}.</p>
    <div class="choices">${opts.map((o, i) => `<button data-i="${i}">${esc(o.name)}<span lang="ja">${esc(o.ja)}</span></button>`).join('')}</div>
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
    <h2>${ok ? `You sealed ${esc(y.name)}` : `It got away. That was ${esc(y.name)}`}</h2>
    <div class="row"><button class="primary" data-act="again">Keep walking</button><button data-act="read">Read its entry</button></div></div></div>`;
  $('reveal').querySelector('.primary').focus({ preventScroll: true });
  $('reveal').scrollIntoView({ block: 'nearest' });
}
night.addEventListener('close', () => { filter(); if (state.current) open(state.current, { reading: false }); });
night.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  if (b.dataset.i) return answer(+b.dataset.i);
  if (b.dataset.act === 'again') meet();
  if (b.dataset.act === 'leave') night.close();
  if (b.dataset.act === 'read') { const y = round.y; night.addEventListener('close', () => open(y), { once: true }); night.close(); }
});

/* Events */
let timer;
$('q').addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(filter, 120); });
['region', 'danger', 'show'].forEach(id => $(id).addEventListener('change', filter));
$('types').addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  state.type = state.type === b.dataset.t ? '' : b.dataset.t;
  document.querySelectorAll('.types button').forEach(x => x.setAttribute('aria-pressed', x.dataset.t === state.type));
  filter();
});
$('grid').addEventListener('click', e => {
  if (e.target.id === 'reset') return reset();
  const c = e.target.closest('.card'); if (c) open(Y[c.dataset.no - 1]);
});
$('entry').addEventListener('click', e => {
  const a = e.target.closest('[data-act]')?.dataset.act;
  if (a === 'speak') speak(state.current); if (a === 'prev') step(-1); if (a === 'next') step(1); if (a === 'close') close();
});
$('walk').addEventListener('click', meet);
addEventListener('keydown', e => {
  if (night.open || e.metaKey || e.ctrlKey || e.altKey) return;
  if (e.key === 'Escape' && document.body.classList.contains('reading')) return close();
  if (/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)) return;
  if (e.key === '/') { e.preventDefault(); $('q').focus(); }
  if (e.key === 'ArrowRight') step(1);
  if (e.key === 'ArrowLeft') step(-1);
});
const fromHash = () => Y[parseInt(location.hash.slice(1), 10) - 1];
addEventListener('hashchange', () => { const y = fromHash(); if (y) open(y, { hash: false }); });

filter(); progress();
open(fromHash() || Y.find(y => y.name === 'Nekomata') || Y[0], { reading: !!fromHash(), hash: false });
