"""Первый экран главной — «Афиша»: одна карточка (текст слева, кадр справа) и лента «Афиша и новости».
Берёт вёрстку и логику из _tools/first_screen.tpl.html (вариант C4), CSS ограничивает рамкой #fs,
ставит экран первым на index.html (и на телефоне — вместо мобильного первого экрана),
в переключатель вариантов добавляет «Афишу» и делает её вариантом по умолчанию.
Запускать после heroes.py:  python3 _tools/heroes.py && python3 _tools/home_fs.py && python3 _tools/finish.py"""
import os, re
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
import glob
tpl = open('_tools/first_screen.tpl.html').read()
def full(m):  # те же короткие имена картинок, что и в first_screens.py
    if os.path.exists(m.group(0)): return m.group(0)
    f = glob.glob('assets/' + (m.group(1) or m.group(2)) + '*')
    if not f: raise SystemExit('нет картинки ' + m.group(0))
    return f[0]
tpl = re.sub(r"assets/([0-9a-f]{8})[0-9a-f]{24}\.(?:webp|ttf)|assets/([0-9a-f]{8})(?=[')])", full, tpl)
css = re.search(r'<style>(.*?)</style>', tpl, re.S).group(1)
js = re.search(r'<script>\s*(/\* Первый экран.*?)</script>', tpl, re.S).group(1)

def scope(css):
    out, i = [], 0
    def sel(s):
        parts = []
        for x in s.split(','):
            x = x.strip()
            if not x: continue
            if x in (':root', 'html', 'body', 'html,body', '*'): parts.append('.fsx' if x != '*' else '.fsx *'); continue
            if x.startswith('.fs'): parts.append('#fs' + x[3:]); continue
            if x.startswith('.in>') or x.startswith('.in '): parts.append('#fs.in' + x[3:]); continue
            if x.startswith('.kh'): parts.append(x); continue
            parts.append('.fsx ' + x)
        return ','.join(parts)
    def block(t):
        res, k = '', 0
        while k < len(t):
            j = t.find('{', k)
            if j < 0: res += t[k:]; break
            head = t[k:j].strip()
            depth, m = 1, j + 1
            while depth and m < len(t):
                depth += {'{': 1, '}': -1}.get(t[m], 0); m += 1
            body = t[j + 1:m - 1]
            if head.startswith('@font-face') or head.startswith('@keyframes'): res += head + '{' + body + '}\n'
            elif head.startswith('@media') or head.startswith('@supports'): res += head + '{' + block(body) + '}\n'
            elif head: res += sel(head) + '{' + body + '}\n'
            k = m
        return res
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    return block(css)

scss = scope(css)
scss += '\n.fsx{font-family:Geist,system-ui,sans-serif;color:#E6DFE4;--hh:84px;--bg:#101214;--p1:#141216;--p2:#1C1A1F;--ln:#2A262C;--ln2:#3D3740;--ink:#E6DFE4;--mut:#8A8190;--dim:#5E5764;--acc:#FF4F36}\n#home-fs.hv-on~.dup-afisha{display:none!important}\n@media (max-width:760px){#home-fs{display:block!important}.fs-hide-m{display:none!important}}\n'
js = js.replace("const V = (Q.get('v') || 'A').toUpperCase();", "const V = 'C4';").replace("el.className = 'fs in';", "el.className = 'fs fsx in';")
js = '(() => {\n' + js + '\n})();'

s = BeautifulSoup(open('index.html').read(), 'lxml')
for n in s.select('#home-fs, #home-visit, #home-week, #home-coll, #home-halls, #home-journal, #home-fs-css, #home-fs-js'): n.decompose()
for n in s.select('.dup-afisha'): n['class'] = [c for c in n['class'] if c != 'dup-afisha']
for n in s.select('.hv-on'): n['class'] = [c for c in n['class'] if c != 'hv-on']
sec = BeautifulSoup('<section id="home-fs" data-hero="afisha-dark" class="hv-on"><main id="fs" class="fs fsx" aria-live="polite"></main></section>', 'html.parser')
mob = s.select_one('.m-only')
mob.insert_before(sec)
for i, c in enumerate([c for c in mob.children if getattr(c, 'name', None) == 'section'][:2]):
    c['class'] = list(set((c.get('class') or []) + ['fs-hide-m']))
# Под первым экраном — по задачам посетителя: визит → неделя → подлинники → залы → экскурсии и аудиогид →
# этот день → бортжурнал → экипаж → партнёры. Повторы первого экрана («Важно», «Сейчас в музее») скрыты, пока выбрана «Афиша».
board = sec.find('section').parent if sec.find('section') else s.select_one('#home-fs').parent
board = s.select_one('#home-fs').parent
def band(key):
    for c in board.find_all('section', recursive=False):
        if 'd-only' in (c.get('class') or []) and not c.get('data-hero') and c.get_text(' ', strip=True).replace('\xa0', ' ').startswith(key): return c
ORDER = ['Коллекция Здесь', 'Залы', 'С экскурсоводом', 'НА СВЯЗИ', 'ЭТОТ ДЕНЬ', 'Бортжурнал', 'Экипаж', 'Партнёры']
for k in ('Важно для визита', 'Сейчас в музее'):
    b = band(k)
    if b: b['class'] = list(dict.fromkeys((b.get('class') or []) + ['dup-afisha']))
last = board.find_all('section', attrs={'data-hero': True}, recursive=False)[-1]
new = BeautifulSoup('<section id="home-visit" class="d-only fsx" data-fluid><div id="fsv"></div></section><section id="home-week" class="d-only fsx" data-fluid><div id="fsw"></div></section>', 'html.parser')
anchor = band('Важно для визита') or last
anchor.insert_after(new)
cur = s.select_one('#home-week')
NEW = {'Коллекция Здесь': 'home-coll" ><div id="fsc', 'Залы': 'home-halls" ><div id="fsh', 'Бортжурнал': 'home-journal" ><div id="fsj'}
for k in ORDER:
    b = band(k)
    if not b: continue
    if k in NEW:   # новый блок на месте старого; старый остаётся для других вариантов первого экрана
        nb_ = BeautifulSoup('<section id="' + NEW[k] + '"></div></section>', 'html.parser').section
        nb_['class'] = ['d-only', 'fsx']; nb_['data-fluid'] = ''
        cur.insert_after(nb_); cur = nb_
        b['class'] = list(dict.fromkeys((b.get('class') or []) + ['dup-afisha']))
    cur.insert_after(b.extract()); cur = b
s.head.append(BeautifulSoup('<style id="home-fs-css">' + scss + '</style>', 'html.parser'))
if not s.find('script', src='kbase.js'): s.body.append(BeautifulSoup('<script src="kbase.js"></script>', 'html.parser'))
s.body.append(BeautifulSoup('<script id="home-fs-js">' + js + '</script>', 'html.parser'))
o = str(s)
# переключатель вариантов: «Афиша» первой и по умолчанию
o = o.replace("const NAMES = { trail: 'Шлейф', label: 'Этикетка', mix: 'Шлейф + этикетка' };", "const NAMES = { afisha: 'Афиша', trail: 'Шлейф', label: 'Этикетка', mix: 'Шлейф + этикетка' };")
o = o.replace("hero: p.get('hero') || 'mix'", "hero: p.get('hero') || 'afisha'")
o = o.replace("s.dataset.hero === S.hero + '-' + S.tone", "s.dataset.hero === (S.hero === 'afisha' ? 'afisha-dark' : S.hero + '-' + S.tone)")
o = o.replace("if (S.hero === 'mix' && S.tone === 'dark')", "if (S.hero === 'afisha')")
o = o.replace("const on = S.tone === 'light' &&", "const on = S.tone === 'light' && S.hero !== 'afisha' &&")
open('index.html', 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
print('ok', o.count('id="home-fs"'), "afisha: 'Афиша'" in o)
