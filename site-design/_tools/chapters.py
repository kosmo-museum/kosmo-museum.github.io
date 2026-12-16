"""Главы на внутренних страницах — тот же ритм, что на главной (_tools/rhythm.py):
у каждого раздела с крупным заголовком сверху линия с красной засечкой и номер «02 / 04»,
заголовки на ступень плотнее (400), между разделами единый шаг. Идемпотентно.
python3 _tools/chapters.py   (запускать после finish.py, перед polish.py)"""
import os, re
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
PAGES = ['visit.html', 'events.html', 'excursions.html', 'deti.html', 'tickets.html', 'news.html', 'audioguide.html', 'map.html']
BIG = re.compile(r'font:\s*300\s+(?:clamp\((\d+)px|(\d+)px)')

def big_heading(el):
    for e in el.find_all(True):
        m = BIG.search(e.get('style') or '')
        if m and int(m.group(1) or m.group(2)) >= 40: return e
    for e in el.find_all(['h1', 'h2']):
        return e

CSS = r'''<style id="cx-css">
.cx-bar{grid-column:1/-1;width:100%;position:relative;display:flex;align-items:baseline;gap:10px;border-top:1px solid #4A4350;padding-top:14px;margin:0 0 28px;
  font:300 28px/1 Geist,system-ui,sans-serif;letter-spacing:-.03em;color:#E6DFE4}
.cx-bar::before{content:"";position:absolute;left:0;top:-2px;width:72px;height:3px;background:#FF4F36;transform-origin:0 50%;transition:transform 1s cubic-bezier(.16,1,.3,1) .15s}
.cx-bar.cx-wait::before{transform:scaleX(0)}
.cx-bar small{font:400 11px 'Geist Mono',monospace;letter-spacing:.06em;color:#8A8190}
.cx-light .cx-bar{border-top-color:#C9C3BC;color:#141216}.cx-light .cx-bar small{color:#6B6270}
.cx-ch .cx-h{font-weight:400!important}
@media (max-width:760px){.cx-bar{font-size:22px;margin-bottom:18px}.cx-bar::before{width:48px}}
@media (prefers-reduced-motion:reduce){.cx-bar::before{transition:none}}
</style>'''
JS = r'''<script id="cx-js">(() => { if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.remove('cx-wait'); io.unobserve(e.target); } }), { threshold: .6 });
  document.querySelectorAll('.cx-bar').forEach((b) => { b.classList.add('cx-wait'); io.observe(b); }); })();</script>'''

def light(sec):
    st = (sec.get('style') or '').replace(' ', '')
    m = re.search(r'background(?:-color)?:rgb\((\d+),(\d+),(\d+)\)', st)
    return bool(m and sum(map(int, m.groups())) > 500)

for f in PAGES:
    if not os.path.exists(f): continue
    s = BeautifulSoup(open(f, encoding='utf-8').read(), 'lxml')
    for n in s.select('.cx-bar, #cx-css, #cx-js'): n.decompose()
    first = big_heading(s.body)
    if not first: continue
    hero = first.find_parent('section')
    if not hero: continue
    board = hero.parent
    secs = []
    for c in board.find_all('section', recursive=False):
        if c is hero: continue
        h = big_heading(c)
        if h: secs.append((c, h))
    if not secs: continue
    T = len(secs) + 1
    for i, (c, h) in enumerate(secs, 2):
        c['class'] = [x for x in (c.get('class') or []) if not x.startswith('cx-')] + ['cx-ch'] + (['cx-light'] if light(c) else [])
        h['class'] = list(dict.fromkeys((h.get('class') or []) + ['cx-h']))
        bar = BeautifulSoup(f'<div class="cx-bar">{i:02d}<small>/ {T:02d}</small></div>', 'html.parser').div
        # линия — первой строкой раздела, на всю ширину его полей
        c.insert(0, bar)
    s.head.append(BeautifulSoup(CSS, 'html.parser'))
    s.body.append(BeautifulSoup(JS, 'html.parser'))
    o = str(s)
    open(f, 'w', encoding='utf-8').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(f, 'глав:', len(secs))
