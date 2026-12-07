"""Фирменные иконки Музея космонавтики.
Правила: сетка 24, линия 1.5, концы и углы прямые (инженерный чертёж), без заливок.
Фирменная деталь — «спутник»: одна красная точка Ø3 в каждой иконке, на орбите или на главной точке предмета.
Собирает: assets/icons.svg (спрайт <symbol id="i-…">), concepts/icons.html (доска), иконки в мобильных плитках главной.
    python3 _tools/icons.py"""
import os, re, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
D = lambda x, y: f'<circle class="sp" cx="{x}" cy="{y}" r="1.6"/>'   # спутник
I = {
  # визит
  'ticket':   ('Билеты', '<path d="M3 7h18v3.2a1.8 1.8 0 0 0 0 3.6V17H3v-3.2a1.8 1.8 0 0 0 0-3.6z"/><path d="M15 8.5v1.5M15 11.25v1.5M15 14v1.5"/>' + D(8.5, 12)),
  'clock':    ('Часы работы', '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>' + D(19.6, 9.4)),
  'route':    ('Как добраться', '<path d="M3 20h18"/><path d="M6 20c1.5-6 5-11 11-15"/><path d="M9 20v-2.5h4V20"/>' + D(17.6, 4.6)),
  'access':   ('Доступная среда', '<circle cx="12" cy="4.8" r="1.5"/><path d="M12 7.5v6h5l2 5"/><path d="M9.5 10.5a5 5 0 1 0 6.5 7"/>' + D(19, 18.5)),
  'card':     ('Пушкинская карта', '<rect x="3" y="6" width="18" height="12"/><path d="M3 10h18"/><path d="M6 14.5h5"/>' + D(17.5, 14.5)),
  'cafe':     ('Кафе', '<path d="M5 9h11v5a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5z"/><path d="M16 10.5h1.5a2.5 2.5 0 0 1 0 5H16"/><path d="M9 3.5v2.5M12 3.5v2.5"/>' + D(10.5, 13)),
  'shop':     ('Магазин', '<path d="M5 8h14l-1.2 12H6.2z"/><path d="M9 10V6.5a3 3 0 0 1 6 0V10"/>' + D(12, 15)),
  # программы
  'excursion':('Экскурсия с гидом', '<circle cx="9" cy="7" r="2.8"/><path d="M3.5 20v-1.5a5.5 5.5 0 0 1 11 0V20"/><path d="M17 3.5v9M17 3.5h4l-1.2 2 1.2 2h-4"/>' + D(17, 14.5)),
  'group':    ('Группам и школам', '<circle cx="8" cy="8" r="2.5"/><circle cx="16" cy="8" r="2.5"/><path d="M3 19v-1a5 5 0 0 1 10 0v1"/><path d="M11 19v-1a5 5 0 0 1 10 0v1"/>' + D(12, 3.5)),
  'kids':     ('Детям', '<path d="M12 3c3 2.2 4 5.6 4 9.5V17H8v-4.5C8 8.6 9 5.2 12 3z"/><path d="M8 13.5l-2.5 2.5v3H8M16 13.5l2.5 2.5v3H16"/><path d="M10.5 20.5h3"/>' + D(12, 9.5)),
  'audio':    ('Аудиогид', '<path d="M5 14v-2a7 7 0 0 1 14 0v2"/><path d="M4 14h3v6H4zM17 14h3v6h-3z"/>' + D(12, 5)),
  'planet':   ('Планетарий', '<path d="M3 17a9 9 0 0 1 18 0"/><path d="M2 17h20M5 20.5h14"/><path d="M8 12l.01 0M15.5 10l.01 0M12 9l.01 0"/>' + D(17.5, 13)),
  'afisha':   ('Афиша', '<rect x="3.5" y="5" width="17" height="15"/><path d="M3.5 9.5h17M8 3v4M16 3v4"/><path d="M7 13h3M7 16.5h3M12 13h2"/>' + D(16.5, 16)),
  'news':     ('Бортжурнал', '<path d="M5 3h14v18H5z"/><path class="mr" d="M8.5 3v18"/><path d="M11 8h5.5M11 11.5h5.5M11 15h3.5"/>' + D(16, 15)),
  # коллекция
  'exhibit':  ('Экспонат', '<path d="M4 4h16v12H4z"/><path d="M8 20h8M12 16v4"/><path d="M7.5 8h6M7.5 11.5h4"/>' + D(16.5, 8)),
  'hall':     ('Залы', '<path d="M5 20V10a7 7 0 0 1 14 0v10"/><path d="M3 20h18"/><path d="M9.5 20v-6h5v6"/>' + D(12, 3)),
  'map':      ('Карта', '<path d="M12 4l9 4.5-9 4.5-9-4.5z"/><path d="M3 13l9 4.5 9-4.5"/>' + D(12, 8.5)),
  'sputnik':  ('Спутник', '<circle cx="15" cy="9" r="3.6"/><path d="M12.4 10.8L4 18M13.4 11.9L6.5 20.5M12 9.8L3 14M14 12.4L10 21"/>' + D(15, 9)),
  'stamp':    ('Марки гида', '<path d="M5 4h14v16H5z" stroke-dasharray="1.6 1.4"/><path d="M8 7h8v8H8z"/><path d="M8 18h5"/>' + D(16, 7)),
  'scan':     ('QR в зале', '<path d="M3 8V3h5M16 3h5v5M21 16v5h-5M8 21H3v-5"/><path d="M8 8h3v3H8zM13 13h3v3h-3zM13 8h3M8 13v3"/>' + D(15.5, 9.5)),
  'phone':    ('Гид в телефоне', '<rect x="7" y="3" width="10" height="18"/><path d="M10.5 18h3"/><path d="M9.5 7.5a3.5 3.5 0 0 1 5 0"/>' + D(12, 10)),
  # интерфейс
  'search':   ('Поиск', '<circle cx="10.5" cy="10.5" r="6.5"/><circle cx="10.5" cy="10.5" r="3.5"/><path d="M15.5 15.5L21 21"/>' + D(10.5, 4)),
  'menu':     ('Меню', '<path d="M3 6.5h18M3 12h18M3 17.5h12"/>' + D(19, 17.5)),
  'arrow':    ('Стрелка', '<path d="M4 12h15M14 7l5 5-5 5"/>'),
  'close':    ('Закрыть', '<path d="M5 5l14 14M19 5L5 19"/>'),
  'eye':      ('Для слабовидящих', '<path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>' + D(12, 12)),
}
GROUPS = [('Визит', ['ticket', 'clock', 'route', 'access', 'card', 'cafe', 'shop']),
          ('Программы', ['excursion', 'group', 'kids', 'audio', 'planet', 'afisha', 'news']),
          ('Коллекция и гид', ['exhibit', 'hall', 'map', 'sputnik', 'stamp', 'scan', 'phone']),
          ('Интерфейс', ['search', 'menu', 'arrow', 'close', 'eye'])]
ATTR = 'fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter"'
STYLE = '.sp{fill:#FF4F36;stroke:none}.mr{stroke:#FF4F36}'

def svg(k, size=24, cls=''):
    return f'<svg class="ki {cls}" width="{size}" height="{size}" viewBox="0 0 24 24" {ATTR} aria-hidden="true">{I[k][1]}</svg>'

# 1. спрайт
sprite = '<svg xmlns="http://www.w3.org/2000/svg"><style>' + STYLE + '</style>' + ''.join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24"><g {ATTR}>{v[1]}</g></symbol>' for k, v in I.items()) + '</svg>'
open('assets/icons.svg', 'w').write(sprite)

# 2. доска
cells = lambda ks, sz: ''.join(f'<figure><div class="ic">{svg(k, 48)}{svg(k, 24)}{svg(k, 16)}</div><figcaption>{I[k][0]}<i>{k}</i></figcaption></figure>' for k in ks)
board = f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Иконки Музея космонавтики</title><style>
@font-face{{font-family:'Geist';src:url(../assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}}
@font-face{{font-family:'Geist Mono';src:url(../assets/48b37551829e74e3acf3937d85c061c8.ttf) format('truetype');font-weight:100 900}}
*{{box-sizing:border-box}}body{{margin:0;background:#101214;color:#E6DFE4;font-family:Geist,system-ui,sans-serif;padding:40px 32px 80px}}
{STYLE}
h1{{font:300 56px/.95 Geist;letter-spacing:-.05em;margin:0 0 12px}}h2{{font:400 11px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#8A8190;margin:40px 0 12px}}
.lead{{color:#A399A8;max-width:780px;line-height:1.55;margin:0}}
.rules{{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #2A262C;margin-top:28px}}
.rules div{{padding:16px 18px 16px 0;border-right:1px solid #2A262C;margin-right:18px;font-size:14px;color:#A399A8;line-height:1.45}}.rules div:last-child{{border:0}}
.rules b{{display:block;color:#E6DFE4;font-weight:400;font-size:16px;margin-bottom:4px}}
.grid{{display:grid;grid-template-columns:repeat(7,1fr);gap:1px;background:#2A262C;border:1px solid #2A262C}}
figure{{margin:0;background:#101214;padding:22px 16px 14px;display:flex;flex-direction:column;gap:14px;transition:background .2s}}figure:hover{{background:#16151A}}
.ic{{height:56px;display:flex;align-items:flex-end;gap:16px}}
figcaption{{font-size:13px;color:#C8C2CF;display:flex;justify-content:space-between;gap:8px}}figcaption i{{font:400 10px 'Geist Mono';color:#5E5764;font-style:normal}}
.light{{background:#F2EDE3;color:#2B2520;margin:40px -32px 0;padding:8px 32px 40px}}.light h2{{color:#C2412D}}
.light .grid{{background:#DCD3C4;border-color:#DCD3C4}}.light figure{{background:#F2EDE3}}.light figcaption{{color:#2B2520}}
.use{{display:grid;grid-template-columns:390px 1fr;gap:40px;align-items:start}}
.ph{{border:1px solid #2A262C;padding:16px;border-radius:28px;background:#0B0C0E}}
.tiles{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.tiles a{{min-height:112px;padding:16px;background:#16151A;border:1px solid #24212A;display:flex;flex-direction:column;justify-content:space-between;color:#E6DFE4;text-decoration:none;font-size:15px}}
.ql{{display:grid;grid-template-columns:repeat(5,1fr);border-top:1px solid #2A262C;border-bottom:1px solid #2A262C}}
.ql a{{padding:16px 20px 16px 0;margin-right:20px;border-right:1px solid #2A262C;color:#E6DFE4;text-decoration:none;display:flex;gap:12px;align-items:flex-start;font-size:15px}}.ql a:last-child{{border:0}}
.ql span{{display:block;font-size:12.5px;color:#8A8190;margin-top:3px}}
.btns{{display:flex;gap:10px;margin-top:24px}}.btns span{{display:inline-flex;align-items:center;gap:10px;height:46px;padding:0 18px;font:500 14px Geist}}
</style></head><body>
<h1>Иконки</h1>
<p class="lead">Свои иконки вместо набора из интернета. Чертёжная линия 1.5 с прямыми концами, как на схемах ОКБ, и одна красная точка — спутник. Он стоит на орбите или в главной точке предмета: на билете — место отрыва, на часах — на круге орбиты, на маршруте — в конце шлейфа монумента. Узнаётся даже в 16 px.</p>
<div class="rules"><div><b>Сетка 24</b>поле 2 px, линия 1.5, без заливок</div><div><b>Прямые концы</b>square / miter — чертёж, а не мультяшка</div><div><b>Одна красная точка</b>Ø3.2, фирменный красный #FF4F36; на светлом — штемпельный #C2412D допустим</div><div><b>Где не нужна</b>стрелка и крестик остаются без точки: это интерфейс, а не предмет</div></div>
{''.join(f'<h2>{g}</h2><div class="grid">{cells(ks, 32)}</div>' for g, ks in GROUPS)}
<h2>В деле</h2>
<div class="use">
 <div class="ph"><div class="tiles">{''.join(f'<a href="#">{svg(k, 26)}{t}</a>' for k, t in [('ticket','Билеты и цены'),('excursion','Экскурсии с гидом'),('map','Залы и карта'),('exhibit','Главные экспонаты'),('group','Детям и школам'),('cafe','Кафе и магазин')])}</div></div>
 <div><div class="ql">{''.join(f'<a href="#">{svg(k, 22)}<div>{t} →<span>{d}</span></div></a>' for k, t, d in [('card','Пушкинская карта','для 14–22 лет'),('afisha','Музейная неделя','бесплатный вход'),('group','Заказать экскурсию','для групп'),('access','Доступная среда','«Единство непохожих»'),('kids','Образование','программы музея')])}</div>
  <div class="btns"><span style="background:#FF4F36;color:#101214">{svg('ticket', 20)} Купить билет</span><span style="border:1px solid #3D3740">{svg('search', 20)} Поиск</span><span style="border:1px solid #3D3740">{svg('audio', 20)} Аудиогид</span><span style="border:1px solid #3D3740">{svg('scan', 20)} Сканировать QR</span></div>
  <p class="lead" style="margin-top:18px;font-size:13px">На красной кнопке точка-спутник не видна — на ней иконка без точки или с тёмной точкой.</p></div>
</div>
<div class="light"><h2>На светлом</h2><div class="grid">{cells([k for _, ks in GROUPS for k in ks][:14], 32)}</div></div>
</body></html>'''
open('concepts/icons.html', 'w').write(board)

# 3. мобильные плитки главной
MAP = {'tickets.html': 'ticket', 'map.html': 'map', '#items': 'exhibit', 'shop.html': 'cafe'}
for f in ['index.html', 'index-light.html', 'mobile-main.html']:
    if not os.path.exists(f): continue
    s = BeautifulSoup(open(f).read(), 'lxml'); n = 0
    for a in s.find_all('a'):
        sv = a.find('svg', recursive=False)
        if not sv or sv.get('width') != '24': continue
        t = a.get_text(' ', strip=True)
        k = MAP.get(a.get('href')) or ('group' if 'Детям' in t else 'excursion' if 'Экскурси' in t else None)
        if not k: continue
        new = BeautifulSoup(svg(k, 24, 'kt'), 'html.parser').svg
        new['style'] = 'color:#E6DFE4' if 'light' not in f else 'color:#2B2520'
        sv.replace_with(new); n += 1
    for x in s.select('#ki-css'): x.decompose()
    s.head.append(BeautifulSoup('<style id="ki-css">' + STYLE + '</style>', 'html.parser'))
    o = str(s); open(f, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(f, n)
print('icons', len(I))
