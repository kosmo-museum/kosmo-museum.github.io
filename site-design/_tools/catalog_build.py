import re, json, os
from bs4 import BeautifulSoup
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
src = open('source-claude-design/Catalog.dc.html').read()
EX = json.loads(re.search(r'const EX = (\[.*?\]);\n', src).group(1))
HALLS = json.loads(re.search(r'const HALLS = (\{.*?\});\n', src).group(1))
ORDER = json.loads(re.search(r'const ORDER = (\[.*?\]);\n', src).group(1))
amap = {f.split('.')[0]: 'assets/' + f for f in os.listdir('assets')}
LINK = {'Vostok.dc.html': 'exhibit-vostok.html', 'Sputnik.dc.html': 'exhibit-sputnik.html'}
for e in EX:
    if e.get('img'): e['img'] = amap.get(e['img'].split('/')[-1], '')
    e['href'] = LINK.get(e.get('href') or '', 'hall.html')
    for k in ('x', 'y'): e.pop(k, None)
H = {k: {'name': HALLS[k]['name'], 'floor': 'Этаж 1' if HALLS[k]['floor'] == 'upper' else 'Этаж 0', 'desc': HALLS[k]['desc']} for k in ORDER}

MID = r'''
<section style="padding:64px 32px 28px;display:flex;justify-content:space-between;align-items:flex-end;gap:48px;flex-wrap:wrap">
  <div style="display:flex;flex-direction:column;gap:16px"><span class="cx-k" style="color:#FF4F36">Коллекция</span><h1 style="margin:0;font:300 104px/.9 'Geist';letter-spacing:-.055em">Экспонаты</h1></div>
  <div style="display:flex;flex-direction:column;gap:18px;max-width:440px">
    <p style="margin:0;font:400 17px/1.55 'Geist';color:#A399A8">Основная экспозиция по&nbsp;залам. У&nbsp;каждого экспоната инвентарный номер&nbsp;— ищите по&nbsp;названию или номеру.</p>
    <label class="cx-search"><span aria-hidden="true">⌕</span><input id="cxQ" type="search" placeholder="«Восток» или Вс 882/1" aria-label="Поиск по экспонатам"></label>
  </div>
</section>
<section class="cx-bar" aria-label="Фильтры">
  <div class="cx-row">
    <div class="cx-seg" role="group" aria-label="Этаж" id="cxFloor"></div>
    <div class="cx-chips" role="group" aria-label="Зал" id="cxHalls"></div>
    <div style="flex:1"></div>
    <span class="cx-k" id="cxCount"></span>
    <div class="cx-seg" role="group" aria-label="Вид"><button type="button" data-v="grid">Сетка</button><button type="button" data-v="list">Список</button></div>
  </div>
</section>
<section id="cxOut" style="padding:8px 32px 100px" aria-live="polite"></section>
<style>
.cx-k{font:400 11px 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;color:#8A8190}
.cx-search{display:flex;align-items:center;gap:10px;height:48px;padding:0 14px;border:1px solid #3D3740;border-radius:4px;color:#8A8190}
.cx-search:focus-within{border-color:#E6DFE4}
.cx-search input{flex:1;background:none;border:0;outline:0;color:#E6DFE4;font:400 15px 'Geist'}
.cx-bar{position:sticky;top:80px;z-index:10;background:rgba(16,18,20,.94);backdrop-filter:blur(8px);border-top:1px solid #2A262C;border-bottom:1px solid #2A262C;padding:14px 32px}
.cx-row{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
.cx-seg{display:flex;border:1px solid #3D3740;border-radius:4px;overflow:hidden}
.cx-seg button{height:36px;padding:0 14px;background:none;border:0;color:#8A8190;font:500 13px 'Geist';cursor:pointer}
.cx-seg button+button{border-left:1px solid #3D3740}
.cx-seg button[aria-pressed=true]{background:#E6DFE4;color:#101214}
.cx-chips{display:flex;gap:18px;flex-wrap:wrap}
.cx-chips button{padding:6px 0;background:none;border:0;border-bottom:1px solid transparent;color:#8A8190;font:400 14px 'Geist';cursor:pointer}
.cx-chips button[aria-pressed=true]{color:#E6DFE4;border-bottom-color:#E6DFE4}
.cx-chips button:disabled{opacity:.35;cursor:default}
.cx-chips sup{font:400 10px 'Geist Mono';color:#6B6270;margin-left:4px}
.cx-hall{display:grid;grid-template-columns:72px minmax(0,1fr) auto;gap:20px;align-items:baseline;padding:44px 0 18px;border-bottom:1px solid #2A262C;margin-bottom:22px}
.cx-hall h2{margin:0;font:300 44px/1 'Geist';letter-spacing:-.035em}
.cx-hall p{margin:8px 0 0;font:400 15px/1.5 'Geist';color:#A399A8;max-width:620px}
.cx-hall a{font:500 14px 'Geist';color:#FF4F36;white-space:nowrap}
.cx-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.cx-card{display:flex;flex-direction:column;border:1px solid #2A262C;border-radius:2px;background:#121115;transition:border-color .2s}
.cx-card:hover{border-color:#5A5260}
.cx-ph{position:relative;display:block;aspect-ratio:4/3;background:#07080A;overflow:hidden}
.cx-ph img{width:100%;height:100%;object-fit:cover}
.cx-ph b{position:absolute;inset:0;display:grid;place-items:center;font:300 40px 'Geist';letter-spacing:-.04em;color:#26232A}
.cx-meta{padding:14px 16px 18px;display:flex;flex-direction:column;gap:8px;border-top:1px solid #2A262C}
.cx-meta .t{font:400 19px/1.15 'Geist';letter-spacing:-.01em}
.cx-meta .d{font:400 14px/1.45 'Geist';color:#A399A8;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.cx-list a{display:grid;grid-template-columns:170px minmax(0,1.2fr) minmax(0,1.4fr) 110px 24px;gap:22px;align-items:baseline;padding:18px 0;border-top:1px solid #2A262C}
.cx-list .t{font:300 24px/1.1 'Geist';letter-spacing:-.02em}
.cx-list .d{font:400 14px/1.5 'Geist';color:#A399A8}
.cx-empty{padding:80px 0;display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.cx-empty b{font:300 44px/1 'Geist';letter-spacing:-.035em}
.cx-empty button{height:44px;padding:0 16px;border:1px solid #3D3740;border-radius:4px;background:none;color:#E6DFE4;font:500 14px 'Geist';cursor:pointer}
@media (max-width:1100px){.cx-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.cx-list a{grid-template-columns:120px minmax(0,1fr) 24px}.cx-list .d,.cx-list .f{display:none}}
</style>
<script>
(() => {
  const EX = __EX__, H = __H__, ORDER = __ORDER__;
  const $ = (id) => document.getElementById(id);
  const nb = (s) => s.replace(/(^|[\s(«])([А-Яа-яЁёA-Za-z]{1,3}) /g, '$1$2 ').replace(/ —/g, ' —');
  const esc = (s) => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const norm = (s) => s.toLowerCase().replace(/[«»"ё]/g, m => m === 'ё' ? 'е' : '');
  const S = { q: '', floor: 'all', hall: 'all', v: 'grid' };
  try { const p = new URLSearchParams(location.hash.slice(1)); ['floor', 'hall', 'v'].forEach(k => { if (p.get(k)) S[k] = p.get(k); }); if (p.get('q')) S.q = p.get('q'); } catch (e) {}
  const FLOORS = [['all', 'Все этажи'], ['Этаж 1', 'Этаж 1'], ['Этаж 0', 'Этаж 0']];
  const word = (n) => (n % 10 === 1 && n % 100 !== 11) ? 'экспонат' : (n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 10 || n % 100 >= 20)) ? 'экспоната' : 'экспонатов';
  const match = (e) => !S.q || norm(e.name).includes(norm(S.q)) || e.inv.toLowerCase().includes(S.q.toLowerCase());
  const save = () => { const p = new URLSearchParams(); if (S.floor !== 'all') p.set('floor', S.floor); if (S.hall !== 'all') p.set('hall', S.hall); if (S.v !== 'grid') p.set('v', S.v); if (S.q) p.set('q', S.q); history.replaceState(null, '', p.toString() ? '#' + p : location.pathname); };
  const card = (e) => S.v === 'grid'
    ? `<a class="cx-card" href="${e.href}"><span class="cx-ph">${e.img ? `<img src="${e.img}" alt="" loading="lazy">` : `<b>${esc(e.inv)}</b>`}</span><span class="cx-meta"><span class="cx-k">Инв. № ${esc(e.inv)}</span><span class="t">${esc(nb(e.name))}</span><span class="d">${esc(nb(e.desc))}</span></span></a>`
    : `<a href="${e.href}"><span class="cx-k">Инв. № ${esc(e.inv)}</span><span class="t">${esc(nb(e.name))}</span><span class="d">${esc(nb(e.desc))}</span><span class="cx-k f">${esc(e.floor)}</span><span>→</span></a>`;
  const block = (k, list) => `<div class="cx-hall"><span class="cx-k" style="color:#E6DFE4">Зал ${String(ORDER.indexOf(k) + 1).padStart(2, '0')}</span><div><h2>${esc(nb(H[k].name))}</h2><p>${esc(nb(H[k].desc))}</p></div><a href="hall.html">${esc(H[k].floor)} / о зале →</a></div>`
    + (S.v === 'grid' ? `<div class="cx-grid">${list.map(card).join('')}</div>` : `<div class="cx-list">${list.map(card).join('')}</div>`);
  function render() {
    const inFloor = (k) => S.floor === 'all' || H[k].floor === S.floor;
    if (S.hall !== 'all' && !inFloor(S.hall)) S.hall = 'all';
    $('cxFloor').innerHTML = FLOORS.map(([k, l]) => `<button type="button" data-f="${k}" aria-pressed="${S.floor === k}">${l}</button>`).join('');
    const pool = EX.filter(match);
    $('cxHalls').innerHTML = [['all', 'Все залы']].concat(ORDER.filter(inFloor).map(k => [k, H[k].name])).map(([k, l]) => {
      const n = pool.filter(e => (k === 'all' ? inFloor(e.hall) : e.hall === k)).length;
      return `<button type="button" data-h="${k}" aria-pressed="${S.hall === k}" ${n || k === 'all' ? '' : 'disabled'}>${esc(l)}<sup>${n}</sup></button>`; }).join('');
    document.querySelectorAll('[data-v]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.v === S.v)));
    const items = pool.filter(e => inFloor(e.hall) && (S.hall === 'all' || e.hall === S.hall));
    $('cxCount').textContent = items.length + ' ' + word(items.length);
    if (!items.length) { $('cxOut').innerHTML = `<div class="cx-empty"><span class="cx-k">Ничего не нашлось</span><b>Такого экспоната нет в&nbsp;выбранных залах</b><button type="button" id="cxReset">Сбросить фильтры</button></div>`; $('cxReset').onclick = () => { Object.assign(S, { q: '', floor: 'all', hall: 'all' }); $('cxQ').value = ''; render(); }; save(); return; }
    $('cxOut').innerHTML = ORDER.filter(k => items.some(e => e.hall === k)).map(k => block(k, items.filter(e => e.hall === k))).join('');
    save();
  }
  document.addEventListener('click', (ev) => { const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.f) { S.floor = b.dataset.f; render(); } else if (b.dataset.h) { S.hall = b.dataset.h; render(); window.scrollTo({ top: $('cxOut').getBoundingClientRect().top + scrollY - 170, behavior: 'smooth' }); } else if (b.dataset.v) { S.v = b.dataset.v; render(); } });
  $('cxQ').value = S.q; $('cxQ').addEventListener('input', (ev) => { S.q = ev.target.value.trim(); render(); });
  render();
})();
</script>
'''
MID = MID.replace('__EX__', json.dumps(EX, ensure_ascii=False).replace('</', '<\\/')).replace('__H__', json.dumps(H, ensure_ascii=False)).replace('__ORDER__', json.dumps(ORDER))
html = open('catalog.html').read()
soup = BeautifulSoup(html, 'lxml')
h1 = soup.find('h1'); n = h1
while n.parent and len([c for c in n.parent.children if getattr(c, 'name', None)]) < 4: n = n.parent
root = n.parent; kids = [c for c in root.children if getattr(c, 'name', None)]
# kids: header, intro, bar, grid, footer
for k in kids[1:4]: k.decompose()
kids[0].insert_after(BeautifulSoup(MID, 'html.parser'))
out = str(soup)
out = out.replace('<title>Коллекция', '<title>Экспонаты')
open('catalog.html', 'w').write(out if out.startswith('<!') else '<!doctype html>\n' + out)
print('ok', len(EX))
