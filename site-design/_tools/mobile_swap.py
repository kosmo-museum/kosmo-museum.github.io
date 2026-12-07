"""Для страниц, у которых есть отдельный мобильный макет, на телефоне показываем его вместо
сжатой десктопной вёрстки: десктопные блоки получают класс d-only, мобильный — m-only.
Шапка общая (.kh). Запускать ДО mobile.py.

    python3 _tools/mobile_swap.py
"""
import os
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PAIRS = {'index.html': 'mobile-main.html', 'tickets.html': 'mobile-tickets.html', 'exhibit-vostok.html': 'mobile-exhibit.html'}

def board_root(s):
    # корень доски — первый div с font-family Geist
    for d in s.body.find_all('div', style=True):
        if 'font-family' in d['style'] and 'Geist' in d['style']: return d
    return None

def run():
    os.chdir(ROOT)
    for desk, mob in PAIRS.items():
        D = BeautifulSoup(open(desk).read(), 'lxml'); M = BeautifulSoup(open(mob).read(), 'lxml')
        for n in D.select('.m-only'): n.decompose()
        for n in D.select('.d-only'): n['class'] = [c for c in n['class'] if c != 'd-only']
        kh = D.select_one('.kh'); parent = kh.parent
        mroot = board_root(M)
        # мобильная шапка макета не нужна — есть общая
        first = [c for c in mroot.children if getattr(c, 'name', None)]
        if first and (first[0].name == 'header' or first[0].find('header')) and len(first[0].get_text(strip=True)) < 80:
            first[0].decompose()
        for c in [c for c in parent.children if getattr(c, 'name', None)]:
            if c is kh or 'kh-full' in (c.get('class') or []): continue
            if 'Сведения об организации' in c.get_text(): continue   # подвал общий
            c['class'] = (c.get('class') or []) + ['d-only']
        box = D.new_tag('div'); box['class'] = ['m-only']; box['style'] = mroot.get('style', '')
        for c in list(mroot.children): box.append(c.extract() if hasattr(c, 'extract') else c)
        anchor = D.select_one('.kh-full') or kh
        anchor.insert_after(box)
        out = str(D); open(desk, 'w').write(out if out.lower().startswith('<!doctype') else '<!doctype html>\n' + out)
        print(desk, '<-', mob)

if __name__ == '__main__':
    run()
