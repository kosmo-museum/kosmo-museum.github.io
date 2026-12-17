"""Магазин: вместо пустых плашек [Фото товара] — предметная заглушка в системе (книга с названием, вещь с датой,
открытка с маркой, туба). Подпись «[фото товара]» остаётся: настоящие фото присылает музей. Идемпотентно.
python3 _tools/shop_art.py   (после header.py, перед polish.py)"""
import os, re, html
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
NB = '\u00a0'
F = 'shop.html'
s = BeautifulSoup(open(F, encoding='utf-8').read(), 'lxml')
for n in s.select('.sa-art, #sa-css'): n.decompose()

def nb(t): return re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁё]{1,2}) ', lambda m: m.group(1) + NB, t)

def art(cat, title):
    t = html.escape(nb(title.strip('«»')))
    if 'Книг' in cat or 'Детям' in cat:
        return f'<div class="sa-art sa-book"><div><span>Музей космонавтики</span><b>{t}</b><i></i></div></div>'
    if 'Первый' in cat and 'Шоппер' in title:
        return '<div class="sa-art sa-bag"><div><b>12.04.1961</b><span>Первый полёт человека</span><i></i></div></div>'
    if 'Первый' in cat:
        return '<div class="sa-art sa-wear"><div><b>12.04.1961</b><span>Первый полёт человека</span><i></i></div></div>'
    if 'еда' in cat.lower():
        return '<div class="sa-art sa-tube"><div><b>KOSMOPIT</b><span>питание космонавтов</span></div></div>'
    if 'Открытк' in cat:
        return '<div class="sa-art sa-card"><div><img src="../app/g/stamps/10.webp" alt=""><span>Музей космонавтики / из фондов</span></div></div>'
    return ''

n = 0
for c in s.find_all(string=re.compile(r'\[Фото товара\]')):
    box = c.parent.parent
    card = box
    while card and '[Цена]' not in card.get_text(): card = card.parent
    txt = [x for x in card.get_text('\n', strip=True).split('\n') if x and x != '[Фото товара]' and x not in ('Хит', 'Новинка')]
    cat, title = (txt + ['', ''])[:2]
    a = art(cat, title)
    if a:
        box.insert(0, BeautifulSoup(a, 'html.parser').div); n += 1

CSS = r'''<style id="sa-css">
.sa-art{position:absolute;inset:0;display:grid;place-items:center;pointer-events:none}
.sa-book>div{position:relative;width:58%;aspect-ratio:3/4.2;background:#F2EDE3;color:#2B2520;padding:12% 10%;display:flex;flex-direction:column;justify-content:space-between;
  box-shadow:-10px 14px 30px rgba(0,0,0,.45),inset 6px 0 0 #DCD3C3;border-radius:1px 3px 3px 1px;transform:rotate(-3deg)}
.sa-book span{font:400 8px 'Geist Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A7A6A}
.sa-book b{font:400 clamp(13px,1.25vw,19px)/1.12 Geist,sans-serif;letter-spacing:-.02em}
.sa-book i{width:7px;height:7px;border-radius:50%;background:#C2412D}
.sa-wear>div{width:62%;aspect-ratio:1;background:#E6DFE4;color:#141216;border-radius:6px 6px 2px 2px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;position:relative;
  box-shadow:0 18px 34px rgba(0,0,0,.45);clip-path:polygon(22% 0,78% 0,100% 18%,88% 30%,82% 26%,82% 100%,18% 100%,18% 26%,12% 30%,0 18%)}
.sa-wear b{font:400 clamp(14px,1.3vw,20px) 'Geist Mono',monospace;letter-spacing:.02em}
.sa-wear span{font:400 7px 'Geist Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#5E5764}
.sa-wear i{position:absolute;left:30%;top:30%;width:6px;height:6px;border-radius:50%;background:#FF4F36}
.sa-bag>div{position:relative;width:54%;aspect-ratio:1/1.1;margin-top:14%;background:#E6DFE4;color:#141216;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;box-shadow:0 18px 34px rgba(0,0,0,.45)}
.sa-bag>div::before{content:"";position:absolute;left:28%;right:28%;top:-34%;height:40%;border:5px solid #E6DFE4;border-bottom:0;border-radius:40% 40% 0 0}
.sa-bag b{font:400 clamp(14px,1.3vw,20px) 'Geist Mono',monospace}.sa-bag span{font:400 7px 'Geist Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#5E5764}
.sa-bag i{position:absolute;left:12%;top:12%;width:6px;height:6px;border-radius:50%;background:#FF4F36}
.sa-tube>div{width:30%;aspect-ratio:1/2.6;background:linear-gradient(90deg,#8F949C,#E3E6EA 40%,#A8ADB4);border-radius:40% 40% 6px 6px/12% 12% 6px 6px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;
  box-shadow:0 18px 30px rgba(0,0,0,.45);transform:rotate(8deg);color:#141216}
.sa-tube b{font:500 10px 'Geist Mono',monospace;letter-spacing:.06em;writing-mode:vertical-rl;transform:rotate(180deg)}
.sa-tube span{display:none}
.sa-card>div{width:64%;aspect-ratio:3/2;background:#F2EDE3;padding:7%;display:flex;flex-direction:column;justify-content:space-between;align-items:flex-end;transform:rotate(2deg);
  box-shadow:0 16px 30px rgba(0,0,0,.45),-14px -10px 0 -2px #DCD3C3}
.sa-card img{width:34%;aspect-ratio:3/4;object-fit:cover;outline:3px dotted #F2EDE3;outline-offset:-2px;border:3px solid #F2EDE3;box-shadow:0 0 0 1px #DCD3C3}
.sa-card span{align-self:flex-start;font:400 7px 'Geist Mono',monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A7A6A}
</style>'''
s.head.append(BeautifulSoup(CSS, 'html.parser'))
o = str(s)
open(F, 'w', encoding='utf-8').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
print('заглушек:', n)
