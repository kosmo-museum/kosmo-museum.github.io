"""Страницы на общей базе контента (site/data/exhibits.json + app/content.json):
  catalog.html  — все экспонаты, фильтры по этажу и залу, поиск
  exhibit.html  — «дело экспоната», одна страница на любой ?id=
  zal.html      — зал, ?h=<ключ зала>
Каркас (шапка, подвал, мобильный слой) берётся из catalog.html. Данные грузит kbase.js в браузере,
поэтому правка в админке приложения сразу видна и на сайте.

    python3 _tools/pages_base.py
"""
import os, re
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

CSS = r'''
<style id="kb-css">
.kb{font-family:'Geist',system-ui,sans-serif;color:#E6DFE4}
.kb-k{font:400 11px 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;color:#8A8190}
.kb-pad{padding-left:32px;padding-right:32px}
.kb-crumbs{display:flex;gap:10px;padding-top:28px}.kb-crumbs a:hover{color:#E6DFE4}
.kb-load{padding:120px 32px;color:#8A8190}
/* каталог */
.cx-search{display:flex;align-items:center;gap:10px;height:48px;padding:0 14px;border:1px solid #3D3740;border-radius:4px;color:#8A8190}
.cx-search:focus-within{border-color:#E6DFE4}
.cx-search input{flex:1;min-width:0;background:none;border:0;outline:0;color:#E6DFE4;font:400 15px 'Geist'}
.cx-bar{position:sticky;top:80px;z-index:10;background:rgba(16,18,20,.94);backdrop-filter:blur(8px);border-top:1px solid #2A262C;border-bottom:1px solid #2A262C;padding:14px 32px}
.cx-row{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.cx-seg{display:flex;border:1px solid #3D3740;border-radius:4px;overflow:hidden}
.cx-seg button{height:36px;padding:0 14px;background:none;border:0;color:#8A8190;font:500 13px 'Geist';cursor:pointer;white-space:nowrap}
.cx-seg button+button{border-left:1px solid #3D3740}
.cx-seg button[aria-pressed=true]{background:#E6DFE4;color:#101214}
.cx-chips{display:flex;gap:18px;flex-wrap:wrap}
.cx-chips button{padding:6px 0;background:none;border:0;border-bottom:1px solid transparent;color:#8A8190;font:400 14px 'Geist';cursor:pointer;white-space:nowrap}
.cx-chips button[aria-pressed=true]{color:#E6DFE4;border-bottom-color:#E6DFE4}
.cx-chips button:disabled{opacity:.35;cursor:default}
.cx-chips sup{font:400 10px 'Geist Mono';color:#6B6270;margin-left:4px}
.cx-hall{position:relative;display:grid;grid-template-columns:96px minmax(0,1fr) auto;gap:20px;align-items:baseline;padding:18px 0 0;border-top:1px solid #4A4350;margin:72px 0 28px}
.cx-hall::before{content:"";position:absolute;left:0;top:-2px;width:72px;height:3px;background:#FF4F36}
.cx-hall>.kb-k{font:300 28px/1 'Geist'!important;letter-spacing:-.03em!important;text-transform:none!important}
.cx-hall h2{margin:0;font:400 44px/1 'Geist';letter-spacing:-.035em}
.cx-hall p{margin:8px 0 0;font:400 15px/1.5 'Geist';color:#A399A8;max-width:620px}
.cx-hall a{font:500 14px 'Geist';color:#E6DFE4;white-space:nowrap;text-decoration:none;border-bottom:1px solid #4A4350;padding-bottom:2px}
.cx-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.cx-card{display:flex;flex-direction:column;border:1px solid #2A262C;border-radius:2px;background:#121115;transition:border-color .2s}
.cx-card:hover{border-color:#5A5260}
.cx-ph{position:relative;display:block;aspect-ratio:1;background:#07080A;overflow:hidden}
.cx-ph img{width:100%;height:100%;object-fit:cover;transition:transform .5s}
.cx-card:hover .cx-ph img{transform:scale(1.03)}
.cx-meta{padding:14px 16px 18px;display:flex;flex-direction:column;gap:8px;border-top:1px solid #2A262C}
.cx-meta .t{font:400 19px/1.15 'Geist';letter-spacing:-.01em}
.cx-meta .d{font:400 14px/1.45 'Geist';color:#A399A8;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.cx-list a{display:grid;grid-template-columns:64px 160px minmax(0,1.2fr) minmax(0,1.4fr) 24px;gap:22px;align-items:center;padding:14px 0;border-top:1px solid #2A262C}
.cx-list img{width:64px;height:64px;object-fit:cover;background:#07080A}
.cx-list .t{font:300 24px/1.1 'Geist';letter-spacing:-.02em}
.cx-list .d{font:400 14px/1.5 'Geist';color:#A399A8}
.cx-empty{padding:80px 0;display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.cx-empty b{font:300 44px/1 'Geist';letter-spacing:-.035em}
.cx-empty button{height:44px;padding:0 16px;border:1px solid #3D3740;border-radius:4px;background:none;color:#E6DFE4;font:500 14px 'Geist';cursor:pointer}
/* экспонат */
.ex-top{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;padding-top:28px;padding-bottom:72px;align-items:start}
.ex-win{position:relative;background:#07080A;aspect-ratio:3/4;overflow:hidden;border:1px solid #2A262C}
.ex-win img{width:100%;height:100%;object-fit:cover}
.ex-x{position:absolute;width:11px;height:11px;margin:-5px 0 0 -5px;background:linear-gradient(#5A5260,#5A5260) center/1px 100% no-repeat,linear-gradient(#5A5260,#5A5260) center/100% 1px no-repeat}
.ex-label{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;padding:14px 0;border-top:1px solid #E6DFE4;margin-top:14px}
.ex-h1{margin:14px 0 18px;font:300 clamp(40px,5.4vw,80px)/.95 'Geist';letter-spacing:-.05em}
.ex-lead{margin:0;font:400 20px/1.5 'Geist';color:#C8C2CF;max-width:640px}
.ex-nums{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid #2A262C;border-bottom:1px solid #2A262C;margin:36px 0}
.ex-nums div{padding:18px 18px 18px 0}.ex-nums div+div{padding-left:18px;border-left:1px solid #2A262C}
.ex-nums b{display:block;font:300 56px/1 'Geist';letter-spacing:-.04em}.ex-nums b small{font:400 18px 'Geist';margin-left:6px;color:#A399A8}
.ex-sum{margin:0 0 24px;font:400 17px/1.6 'Geist';color:#A399A8;max-width:640px}
.ex-acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px}
.ex-acts a{height:48px;padding:0 18px;border:1px solid #3D3740;border-radius:4px;display:flex;align-items:center;font:500 15px 'Geist'}
.ex-acts a:hover{border-color:#E6DFE4}
.ex-acts a.main{border-color:#E6DFE4;background:#E6DFE4;color:#101214;padding:0 0 0 16px;gap:10px}
.ex-acts a.main>span{display:grid;place-items:center;align-self:stretch;width:48px;margin-left:10px;border-left:1.5px dashed rgba(20,18,22,.3)}
.ex-ic{width:22px;height:22px;color:#101214}.ex-ic .sp{fill:#FF4F36}
.ex-gd{margin:12px 0 0;font:400 11px 'Geist Mono',monospace;letter-spacing:.06em;text-transform:uppercase;color:#8A8190}
.ex-nh{position:relative;display:flex;justify-content:space-between;align-items:baseline;gap:20px;flex-wrap:wrap;border-top:1px solid #4A4350;padding-top:18px;margin-bottom:22px}
.ex-nh::before{content:"";position:absolute;left:0;top:-2px;width:72px;height:3px;background:#FF4F36}
.ex-nh a{font:500 15px 'Geist';color:#E6DFE4;text-decoration:none;border-bottom:1px solid #4A4350;padding-bottom:2px}
/* дело экспоната: крафт-папка с листом фактов */
.ex-case{position:relative;margin:0 32px 96px;background:#CDBF9F;color:#2B2520;border-radius:2px;padding:40px 44px 44px;display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:40px}
.ex-case::before{content:'';position:absolute;left:44px;top:-22px;width:220px;height:24px;background:#CDBF9F;border-radius:6px 6px 0 0}
.ex-case h2{margin:0;font:500 22px/1.2 'Plex';letter-spacing:.02em;text-transform:uppercase}
.ex-case .no{font:500 44px/1 'Plex';margin-top:10px}
.ex-sheet{background:#F2EDE3;padding:28px 32px;box-shadow:0 2px 0 #BFAF8C;transform:rotate(-.4deg)}
.ex-sheet li{font:400 15px/1.55 'Plex';padding:10px 0;border-bottom:1px solid rgba(43,37,32,.16);list-style:none}
.ex-sheet ul{margin:0;padding:0}
.ex-dog{display:flex;gap:18px;align-items:flex-start;margin:0 32px 96px;padding:28px;border:1px solid #2A262C;border-radius:4px;background:#121115}
.ex-dog span.q{font:300 28px/1.25 'Geist';letter-spacing:-.02em;max-width:860px}
.ex-near h2{margin:0;font:400 44px/1 'Geist';letter-spacing:-.035em}
.ex-near{padding-bottom:100px}
/* зал */
.zl-top{position:relative;overflow:hidden;padding-top:28px;padding-bottom:56px;border-bottom:1px solid #2A262C}
.zl-top h1{margin:12px 0 18px;font:300 clamp(48px,7vw,104px)/.92 'Geist';letter-spacing:-.055em;max-width:1000px}
.zl-top p{margin:0;font:400 19px/1.55 'Geist';color:#A399A8;max-width:640px}
.zl-giant{position:absolute;right:-20px;bottom:-50px;font:300 300px/.8 'Geist';letter-spacing:-.07em;color:#1A181D;pointer-events:none}
.zl-nav{display:flex;gap:10px;flex-wrap:wrap;padding-top:22px}
.zl-nav a{padding:8px 14px;border:1px solid #2A262C;border-radius:20px;font:400 14px 'Geist';color:#A399A8}
.zl-nav a[aria-current]{border-color:#E6DFE4;color:#E6DFE4}
@media (max-width:1100px){.cx-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.ex-top{grid-template-columns:1fr}.ex-case{grid-template-columns:1fr}}
@media (max-width:760px){.kb-pad{padding-left:16px;padding-right:16px}.cx-bar{padding:10px 16px;top:64px}.cx-row{gap:12px}
 .cx-chips{flex-wrap:nowrap;overflow-x:auto;padding-bottom:4px;max-width:100%}
 .cx-hall{grid-template-columns:1fr;gap:6px;padding-top:32px}.cx-hall h2{font-size:32px}
 .cx-list a{grid-template-columns:56px minmax(0,1fr) 20px}.cx-list .d,.cx-list .kb-k{display:none}.cx-list img{width:56px;height:56px}
 .cx-grid{gap:12px}.cx-meta .d{display:none}.cx-meta .t{font-size:16px}
 .ex-nums b{font-size:36px}.ex-case{margin:0 16px 64px;padding:28px 20px}.ex-dog{margin:0 16px 64px}.ex-dog span.q{font-size:21px}.zl-giant{font-size:150px}}
</style>
'''

CAT_BODY = r'''
<div class="kb">
<section class="kb-pad" style="padding-top:64px;padding-bottom:28px;display:flex;justify-content:space-between;align-items:flex-end;gap:32px;flex-wrap:wrap">
  <div style="display:flex;flex-direction:column;gap:16px"><span class="kb-k" style="color:#FF4F36">Коллекция</span><h1 style="margin:0;font:300 clamp(56px,7vw,104px)/.9 'Geist';letter-spacing:-.055em">Экспонаты</h1></div>
  <div style="display:flex;flex-direction:column;gap:18px;max-width:440px;width:100%">
    <p style="margin:0;font:400 17px/1.55 'Geist';color:#A399A8">Основная экспозиция по&nbsp;залам. У&nbsp;каждого экспоната инвентарный номер&nbsp;— ищите по&nbsp;названию или номеру.</p>
    <label class="cx-search"><span aria-hidden="true">⌕</span><input id="cxQ" type="search" placeholder="«Восток» или Вс 882/1" aria-label="Поиск по экспонатам"></label>
  </div>
</section>
<section class="cx-bar" aria-label="Фильтры"><div class="cx-row">
  <div class="cx-seg" role="group" aria-label="Этаж" id="cxFloor"></div>
  <div class="cx-chips" role="group" aria-label="Зал" id="cxHalls"></div>
  <div style="flex:1"></div><span class="kb-k" id="cxCount"></span>
  <div class="cx-seg" role="group" aria-label="Вид"><button type="button" data-v="grid">Сетка</button><button type="button" data-v="list">Список</button></div>
</div></section>
<section id="cxOut" class="kb-pad" style="padding-top:8px;padding-bottom:100px" aria-live="polite"><p class="kb-load">Загружаем коллекцию…</p></section>
</div>
<script>
KBASE.load().then(db => {
  const { esc } = KBASE, $ = (id) => document.getElementById(id);
  const ORDER = Object.keys(db.halls).filter(k => db.halls[k].items.length);
  const S = { q: '', floor: 'all', hall: 'all', v: 'grid' };
  try { const p = new URLSearchParams(location.hash.slice(1)); ['floor', 'hall', 'v', 'q'].forEach(k => { if (p.get(k)) S[k] = p.get(k); }); } catch (e) {}
  const FLOORS = [['all', 'Все этажи'], ['Этаж 1', 'Этаж 1'], ['Этаж 0', 'Этаж 0']];
  const word = (n) => (n % 10 === 1 && n % 100 !== 11) ? 'экспонат' : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? 'экспоната' : 'экспонатов';
  const norm = (s) => s.toLowerCase().replace(/[«»"]/g, '').replace(/ё/g, 'е').replace(/ /g, ' ');
  const match = (e) => !S.q || norm(e.title + ' ' + e.short).includes(norm(S.q)) || norm(e.inv).includes(norm(S.q));
  const save = () => { const p = new URLSearchParams(); if (S.floor !== 'all') p.set('floor', S.floor); if (S.hall !== 'all') p.set('hall', S.hall); if (S.v !== 'grid') p.set('v', S.v); if (S.q) p.set('q', S.q); history.replaceState(null, '', p.toString() ? '#' + p : location.pathname); };
  const card = (e) => S.v === 'grid'
    ? `<a class="cx-card" href="${e.url}"><span class="cx-ph"><img src="${e.thumb}" alt="" loading="lazy" onerror="this.remove()"></span><span class="cx-meta"><span class="kb-k">Инв. № ${esc(e.inv)}</span><span class="t">${esc(e.title)}</span><span class="d">${esc(e.desc)}</span></span></a>`
    : `<a href="${e.url}"><img src="${e.thumb}" alt="" loading="lazy" onerror="this.style.visibility='hidden'"><span class="kb-k">Инв. № ${esc(e.inv)}</span><span class="t">${esc(e.title)}</span><span class="d">${esc(e.desc)}</span><span>→</span></a>`;
  const block = (k, list) => { const h = db.halls[k]; return `<div class="cx-hall"><span class="kb-k" style="color:#E6DFE4">Зал ${String(ORDER.indexOf(k) + 1).padStart(2, '0')}</span><div><h2>${esc(h.name)}</h2><p>${esc(h.desc)}</p></div><a href="zal.html?h=${k}">${esc(h.floor)} / о зале →</a></div>`
    + `<div class="${S.v === 'grid' ? 'cx-grid' : 'cx-list'}">${list.map(card).join('')}</div>`; };
  function render() {
    const inFloor = (k) => S.floor === 'all' || db.halls[k].floor === S.floor;
    if (S.hall !== 'all' && (!db.halls[S.hall] || !inFloor(S.hall))) S.hall = 'all';
    $('cxFloor').innerHTML = FLOORS.map(([k, l]) => `<button type="button" data-f="${k}" aria-pressed="${S.floor === k}">${l}</button>`).join('');
    const pool = db.ex.filter(match);
    $('cxHalls').innerHTML = [['all', 'Все залы']].concat(ORDER.filter(inFloor).map(k => [k, db.halls[k].name])).map(([k, l]) => {
      const n = pool.filter(e => (k === 'all' ? db.halls[e.hall] && inFloor(e.hall) : e.hall === k)).length;
      return `<button type="button" data-h="${k}" aria-pressed="${S.hall === k}" ${n || k === 'all' ? '' : 'disabled'}>${esc(l)}<sup>${n}</sup></button>`; }).join('');
    document.querySelectorAll('[data-v]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === S.v)));
    const items = pool.filter(e => db.halls[e.hall] && inFloor(e.hall) && (S.hall === 'all' || e.hall === S.hall));
    $('cxCount').textContent = items.length + ' ' + word(items.length);
    if (!items.length) { $('cxOut').innerHTML = `<div class="cx-empty"><span class="kb-k">Ничего не нашлось</span><b>Такого экспоната нет в&nbsp;выбранных залах</b><button type="button" id="cxReset">Сбросить фильтры</button></div>`;
      $('cxReset').onclick = () => { Object.assign(S, { q: '', floor: 'all', hall: 'all' }); $('cxQ').value = ''; render(); }; save(); return; }
    $('cxOut').innerHTML = ORDER.filter(k => items.some(e => e.hall === k)).map(k => block(k, items.filter(e => e.hall === k))).join('');
    save();
  }
  document.addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (!b || !b.closest('.cx-bar')) return;
    if (b.dataset.f) { S.floor = b.dataset.f; render(); } else if (b.dataset.h) { S.hall = b.dataset.h; render(); window.scrollTo({ top: $('cxOut').getBoundingClientRect().top + scrollY - 170, behavior: 'smooth' }); } else if (b.dataset.v) { S.v = b.dataset.v; render(); } });
  $('cxQ').value = S.q; $('cxQ').addEventListener('input', (ev) => { S.q = ev.target.value.trim(); render(); });
  render();
}).catch(() => { document.getElementById('cxOut').innerHTML = '<p class="kb-load">Не получилось загрузить коллекцию. Обновите страницу.</p>'; });
</script>
'''

EX_BODY = r'''
<div class="kb" id="exRoot"><p class="kb-load">Загружаем экспонат…</p></div>
<script>
KBASE.load().then(db => {
  const { esc } = KBASE, root = document.getElementById('exRoot');
  const id = new URLSearchParams(location.search).get('id'), e = db.byId[id];
  if (!e) { root.innerHTML = `<section class="kb-pad" style="padding-top:80px;padding-bottom:120px"><span class="kb-k">Дело не найдено</span><h1 class="ex-h1">Такого экспоната нет в&nbsp;базе</h1><div class="ex-acts"><a class="main" href="catalog.html">Все экспонаты</a></div></section>`; return; }
  document.title = e.title.replace(/ /g, ' ') + ' — Музей космонавтики';
  const h = db.halls[e.hall] || { name: e.hallName, floor: e.floor, items: [] };
  const nums = e.nums.length ? `<div class="ex-nums">${e.nums.slice(0, 3).map(([v, u, l]) => `<div><b>${esc(v)}${u ? `<small>${esc(u)}</small>` : ''}</b><span class="kb-k">${esc(l)}</span></div>`).join('')}</div>` : '';
  const near = (h.items || []).filter(x => x.id !== e.id).slice(0, 4);
  const X = (l, t) => `<span class="ex-x" style="left:${l};top:${t}"></span>`;
  root.innerHTML = `
  <nav class="kb-pad kb-crumbs kb-k" aria-label="Навигация"><a href="catalog.html">Экспонаты</a><span>/</span><a href="zal.html?h=${e.hall}">${esc(h.name)}</a></nav>
  <section class="kb-pad ex-top">
    <div><div class="ex-win"><img src="${e.stamp}" alt="${esc(e.title)}" onerror="this.src='${e.thumb}'">${X('0', '0')}${X('100%', '0')}${X('0', '100%')}${X('100%', '100%')}</div>
      <div class="ex-label"><span class="kb-k">Инв. №</span><span class="kb-k" style="color:#E6DFE4">${esc(e.inv)}</span><span class="kb-k">Зал</span><span class="kb-k" style="color:#E6DFE4">${esc(h.name)}${h.floor ? ' / ' + esc(h.floor) : ''}</span></div></div>
    <div><span class="kb-k" style="color:#FF4F36">Дело экспоната</span><h1 class="ex-h1">${esc(e.title)}</h1><p class="ex-lead">${esc(e.desc)}</p>${nums}
      ${e.sum ? `<p class="ex-sum">${esc(e.sum)}</p>` : ''}
      <div class="ex-acts"><a class="main" href="${e.guide}"><svg class="ex-ic" aria-hidden="true"><use href="assets/icons.svg#i-phone"/></svg>Открыть в гиде<span>↗</span></a>${e.long ? `<a href="${e.long}">Подробная история →</a>` : ''}<a href="map.html">Где в музее</a></div><p class="ex-gd">В гиде — рассказ и марка в альбом</p></div>
  </section>
  ${e.facts.length ? `<section class="ex-case"><div><h2>Дело №</h2><div class="no">${esc(e.inv)}</div><p class="kb-k" style="color:#2B2520;margin-top:18px">Музей космонавтики / фонды</p></div><div class="ex-sheet"><ul>${e.facts.slice(0, 6).map(f => `<li>${esc(f)}</li>`).join('')}</ul></div></section>` : ''}
  ${e.dog ? `<section class="ex-dog"><span class="kb-k" style="color:#FF4F36;white-space:nowrap">В гиде<br>рассказывает Белка</span><span class="q">«${esc(e.dog)}»</span></section>` : ''}
  ${near.length ? `<section class="kb-pad ex-near"><div class="ex-nh"><h2>Рядом в&nbsp;зале</h2><a href="zal.html?h=${e.hall}">Весь зал →</a></div>
    <div class="cx-grid">${near.map(x => `<a class="cx-card" href="${x.url}"><span class="cx-ph"><img src="${x.thumb}" alt="" loading="lazy" onerror="this.remove()"></span><span class="cx-meta"><span class="kb-k">Инв. № ${esc(x.inv)}</span><span class="t">${esc(x.title)}</span></span></a>`).join('')}</div></section>` : ''}`;
}).catch(() => { document.getElementById('exRoot').innerHTML = '<p class="kb-load">Не получилось загрузить экспонат. Обновите страницу.</p>'; });
</script>
'''

ZL_BODY = r'''
<div class="kb" id="zlRoot"><p class="kb-load">Загружаем зал…</p></div>
<script>
KBASE.load().then(db => {
  const { esc } = KBASE, root = document.getElementById('zlRoot');
  const keys = Object.keys(db.halls).filter(k => db.halls[k].items.length);
  let k = new URLSearchParams(location.search).get('h'); if (!db.halls[k]) k = keys[0];
  const h = db.halls[k], n = keys.indexOf(k) + 1;
  document.title = h.name.replace(/ /g, ' ') + ' — Музей космонавтики';
  root.innerHTML = `
  <section class="kb-pad zl-top"><span class="zl-giant" aria-hidden="true">${String(n).padStart(2, '0')}</span>
    <nav class="kb-crumbs kb-k" style="padding-top:0"><a href="catalog.html">Экспонаты</a><span>/</span><span>Залы</span></nav>
    <span class="kb-k" style="display:flex;gap:12px;align-items:center;margin-top:28px"><i style="width:10px;height:10px;border-radius:50%;background:${h.color}"></i>Зал ${String(n).padStart(2, '0')} / ${esc(h.floor)} / ${h.items.length} в&nbsp;каталоге</span>
    <h1>${esc(h.name)}</h1><p>${esc(h.desc)}</p>
    <div class="zl-nav">${keys.map(x => `<a href="zal.html?h=${x}" ${x === k ? 'aria-current="page"' : ''}>${esc(db.halls[x].name)}</a>`).join('')}</div>
    <div class="ex-acts" style="margin-top:22px"><a class="main" href="map.html">На карте музея</a><a href="audioguide.html">Аудиогид по залу</a></div>
  </section>
  <section class="kb-pad" style="padding-top:44px;padding-bottom:100px"><div class="cx-grid">${h.items.map(x => `<a class="cx-card" href="${x.url}"><span class="cx-ph"><img src="${x.thumb}" alt="" loading="lazy" onerror="this.remove()"></span><span class="cx-meta"><span class="kb-k">Инв. № ${esc(x.inv)}</span><span class="t">${esc(x.title)}</span><span class="d">${esc(x.desc)}</span></span></a>`).join('')}</div></section>`;
}).catch(() => { document.getElementById('zlRoot').innerHTML = '<p class="kb-load">Не получилось загрузить зал. Обновите страницу.</p>'; });
</script>
'''

def make(skel, out, title, body):
    s = BeautifulSoup(skel, 'lxml')
    for n in s.select('#kb-css, #kb-lib'): n.decompose()
    kh = s.select_one('.kh'); par = kh.parent
    kids = [c for c in par.children if getattr(c, 'name', None)]
    for c in kids:
        if c is kh or 'kh-full' in (c.get('class') or []): continue
        if 'Сведения об организации' in c.get_text(): continue
        c.decompose()
    anchor = s.select_one('.kh-full') or kh
    anchor.insert_after(BeautifulSoup(body, 'html.parser'))
    s.head.append(BeautifulSoup(CSS, 'html.parser'))
    s.head.append(BeautifulSoup('<script id="kb-lib" src="kbase.js"></script>', 'html.parser'))
    if s.title: s.title.string = title
    o = str(s); open(out, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)

if __name__ == '__main__':
    os.chdir(ROOT)
    skel = open('catalog.html').read()
    make(skel, 'catalog.html', 'Экспонаты — Музей космонавтики', CAT_BODY)
    make(skel, 'exhibit.html', 'Экспонат — Музей космонавтики', EX_BODY)
    make(skel, 'zal.html', 'Зал — Музей космонавтики', ZL_BODY)
    print('ok')
