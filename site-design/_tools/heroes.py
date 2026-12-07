"""Варианты первого экрана на главной: три композиции × тёмная/светлая.
Берёт первые экраны из concepts/hero-*.html, кладёт их в index.html рядом с текущим и добавляет
переключатель (внизу справа, только на десктопе). Ссылка запоминает выбор: index.html?hero=label&tone=light.
Перезапуск безопасен.

    python3 _tools/heroes.py
"""
import os
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = [('trail', 'concepts/hero-trail.html'), ('label', 'concepts/hero-label.html'), ('mix', 'concepts/hero-mix.html')]

UI = r'''
<style id="hv-css">
[data-hero]{display:none}
[data-hero].hv-on{display:block}
.hv{position:fixed;right:16px;bottom:16px;z-index:80;display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:6px;background:rgba(16,18,20,.94);border:1px solid #3D3740;backdrop-filter:blur(12px);font:500 13px Geist,system-ui,sans-serif;color:#E6DFE4;box-shadow:0 20px 40px rgba(0,0,0,.4)}
.hv b{font:400 10px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;color:#8A8190;display:flex;justify-content:space-between;gap:16px}
.hv b button{background:none;border:0;color:#8A8190;cursor:pointer;font:inherit;padding:0}
.hv-row{display:flex;gap:4px}
.hv-row button{height:34px;padding:0 12px;border:1px solid #3D3740;border-radius:4px;background:none;color:#C8C2CF;font:inherit;cursor:pointer;white-space:nowrap}
.hv-row button[aria-pressed=true]{background:#E6DFE4;border-color:#E6DFE4;color:#101214}
.hv.min .hv-row{display:none}
/* светлый первый экран: шапка светлая, пока она над ним */
.kh.kh-light .kh-bar{background:linear-gradient(#ECE6EA 0,rgba(236,230,234,.85) 70%,rgba(236,230,234,0))}
.kh.kh-light .kh-logo,.kh.kh-light .kh-it>a{color:#1C1A1F}
.kh.kh-light .kh-nav,.kh.kh-light .kh-ico,.kh.kh-light .kh-menu{background:rgba(255,255,255,.55);border-color:rgba(0,0,0,.08);color:#1C1A1F}
.kh.kh-light .kh-sep{background:rgba(0,0,0,.14)}
@media (max-width:760px){.hv{display:none}}
</style>
'''
JS = r'''
<script id="hv-js">
(() => {
  const NAMES = { trail: 'Шлейф', label: 'Этикетка', mix: 'Шлейф + этикетка' };
  const p = new URLSearchParams(location.search);
  let S = { hero: p.get('hero') || 'mix', tone: p.get('tone') || 'dark' };
  const kh = document.querySelector('.kh'), first = document.querySelector('[data-hero]');
  const ui = document.createElement('div'); ui.className = 'hv'; ui.setAttribute('role', 'region'); ui.setAttribute('aria-label', 'Варианты первого экрана');
  ui.innerHTML = '<b><span>Вариант первого экрана</span><button type="button" data-min aria-label="Свернуть">— свернуть</button></b>'
    + '<div class="hv-row">' + Object.entries(NAMES).map(([k, n]) => `<button type="button" data-h="${k}">${n}</button>`).join('') + '</div>'
    + '<div class="hv-row"><button type="button" data-t="dark">Тёмный</button><button type="button" data-t="light">Светлый</button></div>';
  document.body.appendChild(ui);
  ui.classList.add('min'); ui.querySelector('[data-min]').textContent = '+ развернуть';
  const light = () => { if (!kh || !first) return; const on = S.tone === 'light' && scrollY < (document.querySelector('[data-hero].hv-on') || first).offsetHeight - 60; kh.classList.toggle('kh-light', on); };
  const set = () => {
    document.querySelectorAll('[data-hero]').forEach(s => s.classList.toggle('hv-on', s.dataset.hero === S.hero + '-' + S.tone));
    ui.querySelectorAll('[data-h]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.h === S.hero)));
    ui.querySelectorAll('[data-t]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.t === S.tone)));
    const q = new URLSearchParams(location.search); q.set('hero', S.hero); q.set('tone', S.tone);
    if (S.hero === 'mix' && S.tone === 'dark') { q.delete('hero'); q.delete('tone'); }
    history.replaceState(null, '', location.pathname + (q.toString() ? '?' + q : '') + location.hash);
    light();
  };
  ui.addEventListener('click', ev => { const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.h) S.hero = b.dataset.h; if (b.dataset.t) S.tone = b.dataset.t;
    if (b.hasAttribute('data-min')) { ui.classList.toggle('min'); b.textContent = ui.classList.contains('min') ? '+ развернуть' : '— свернуть'; return; }
    set(); });
  addEventListener('scroll', light, { passive: true });
  set();
})();
</script>
'''

def run():
    os.chdir(ROOT)
    s = BeautifulSoup(open('index.html').read(), 'lxml')
    for n in s.select('#hv-css, #hv-js, .hv'): n.decompose()
    for n in s.select('[data-hero]'):
        if n.get('data-hero') != 'mix-dark': n.decompose()
    cur = s.select_one('[data-hero="mix-dark"]')
    if cur is None:
        # текущий первый экран — первая секция высотой 900 вне мобильного блока
        cur = next(x for x in s.find_all('section') if '900px' in (x.get('style') or '') and not x.find_parent(class_='m-only'))
        cur['data-hero'] = 'mix-dark'
    cur['class'] = [c for c in (cur.get('class') or []) if c != 'hv-on'] + ['hv-on']
    after = cur
    for key, f in SRC:
        src = BeautifulSoup(open(f).read(), 'lxml')
        secs = [x for x in src.find_all('section') if '900px' in (x.get('style') or '')][:2]
        for tone, sec in zip(('dark', 'light'), secs):
            if key == 'mix' and tone == 'dark': continue
            for h in sec.find_all('header'): h.decompose()
            sec['data-hero'] = key + '-' + tone
            st = sec.get('style', '')
            if 'margin-top' not in st: sec['style'] = st + '; margin-top: -80px; padding-top: 0px;'
            html = str(sec).replace('src="../', 'src="').replace('href="../', 'href="').replace('url(../', 'url(').replace('url(&quot;../', 'url(&quot;')
            new = BeautifulSoup(html, 'html.parser')
            after.insert_after(new); after = s.select_one('[data-hero="%s-%s"]' % (key, tone))
    s.head.append(BeautifulSoup(UI, 'html.parser'))
    s.body.append(BeautifulSoup(JS, 'html.parser'))
    o = str(s); open('index.html', 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print('ok', len(s.select('[data-hero]')))

if __name__ == '__main__':
    run()
