"""Первый экран главной: 5 вариантов группировки (табло, пульт дня, афиша-полоса, неделя, передовица).
Собирает first-screen.html (сам экран, ?v=A..E&day=ГГГГ-ММ-ДД) из _tools/first_screen.tpl.html
и доску concepts/first-screens.html. После — header.py и finish.py.
    python3 _tools/first_screens.py && python3 _tools/header.py . && python3 _tools/finish.py"""
import os, re, glob
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
from bs4 import BeautifulSoup
logo = str(BeautifulSoup(open('index.html').read(), 'lxml').select_one('.kh').find('svg', attrs={'aria-label': 'Музей космонавтики'}))
t = open('_tools/first_screen.tpl.html').read()
def full(m):
    if os.path.exists(m.group(0)): return m.group(0)
    f = glob.glob('assets/' + (m.group(1) or m.group(2)) + '*')
    if not f: raise SystemExit('нет картинки ' + m.group(1))
    return f[0]
t = re.sub(r"assets/([0-9a-f]{8})[0-9a-f]{24}\.(?:webp|ttf)|assets/([0-9a-f]{8})(?=[')])", full, t)
t = t.replace('<!--KH-->', '<div class="kh">' + logo + '</div>')
open('first-screen.html', 'w').write(t)
open('sobytie.html', 'w').write(t.replace("const V = (Q.get('v') || 'A').toUpperCase();", "const V = 'EV';").replace('<title>Первый экран: варианты группировки</title>', '<title>Событие — Музей космонавтики</title>'))
open('concepts/first-screens.html', 'w').write(open('_tools/first_screens_board.tpl.html').read())
print('ok')
