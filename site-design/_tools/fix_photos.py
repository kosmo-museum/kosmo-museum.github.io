"""Заглушки «[рендер в работе]» в слепках → кадр экспоната из общей базы (../app/g/stamps/<id>.webp).
Номер экспоната находим по инвентарному номеру в карточке. Перезапуск безопасен.
    python3 _tools/fix_photos.py"""
import os, re, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
INV = {'Кп 411': 11, 'Кп 3700': 20}   # инв. № → id в site/data/exhibits.json
for f in glob.glob('*.html') + glob.glob('concepts/*.html'):
    h = open(f).read()
    if 'рендер в работе' not in h and 'font: 200 64px Geist' not in h: continue
    s = BeautifulSoup(h, 'lxml'); n = 0
    for t in s.find_all(string=re.compile('рендер в работе')):
        box = t.find_parent().parent; card = box.parent
        m = re.search(r'Кп \d+', card.get_text(' ', strip=True))
        ex = INV.get(m.group(0)) if m else None
        if not ex: continue
        pre = '../../app/' if f.startswith('concepts/') else '../app/'
        box.clear()
        box.append(BeautifulSoup('<img src="%sg/stamps/%d.webp" alt="" loading="lazy" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover">' % (pre, ex), 'html.parser'))
        box['style'] = re.sub(r'background:[^;]*;?', 'background:#07080A;', box.get('style', '')) + ';overflow:hidden'
        n += 1
    # залы без кадра: большая цифра-заглушка → кадр из общей базы
    HALLS = {'Творцы': '../app/g/arch/sputnik_asm.jpg', 'человечеству': '../app/g/stamps/56.webp'}
    for sp in s.find_all('span', style=re.compile(r'font: 200 64px Geist')):
        card = sp.find_parent('a') or sp.find_parent('div')
        txt = card.get_text(' ', strip=True) if card else ''
        src = next((v for k, v in HALLS.items() if k in txt), None)
        if not src: continue
        if f.startswith('concepts/'): src = '../' + src
        box = sp.parent; box.clear(); n += 1
        box.append(BeautifulSoup('<img src="%s" alt="" loading="lazy" style="width:100%%;height:100%%;object-fit:cover;display:block">' % src, 'html.parser'))
    o = str(s); open(f, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(f, n)
