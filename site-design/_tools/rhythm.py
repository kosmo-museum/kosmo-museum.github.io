"""Ритм главной (по мотивам wrk-timepieces.com): каждая глава начинается одинаковой шапкой-индексом
(номер, точка и имя главы, звёздочка, описание, широкая кнопка), между главами один шаг, подложки светлее фона,
блоки чередуются: тёмный → лента на подложке → тёмный → бумага. Подвал с партнёрами — красный во всю ширину.
На телефоне снизу закреплены две кнопки: «Купить билет» и приложение «Музей в кармане».
Сравнить со старым видом: index.html?r=0.  Запускать последним, после finish.py:  python3 _tools/rhythm.py"""
import os
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
NB = ' '

s = BeautifulSoup(open('index.html').read(), 'lxml')
for n in s.select('.rx-h, #home-brk, #rx-css, #rx-js, .rx-bar'): n.decompose()
board = s.select_one('#home-fs').parent

def by_text(key):
    for c in board.find_all('section', recursive=False):
        if 'dup-afisha' in (c.get('class') or []) or c.get('data-hero'): continue
        if key in c.get_text(' ', strip=True).replace(NB, ' ')[:200]: return c

def nb(t):  # неразрывные пробелы после коротких слов
    import re
    return re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁёA-Za-z]{1,2}|—) ', lambda m: m.group(1) + NB, t)

# id, как найти, имя главы, описание, кнопка, ссылка, вид (dark | band | paper)
CH = [
    ('home-visit', None, 'Визит', 'Адрес, часы работы, билеты и как добраться', 'Как добраться', 'visit.html', 'dark'),
    ('home-week', None, 'Неделя в музее', 'Экскурсии и события по дням недели', 'Вся афиша', 'events.html', 'band'),
    ('home-coll', None, 'Коллекция', 'Аппараты, которые летали, и скафандры, в которых работали', 'Вся коллекция', 'catalog.html', 'dark'),
    ('home-halls', None, 'Экспозиция', 'Шесть залов на двух этажах. Каждый — своя эпоха', 'Карта музея', 'map.html', 'band'),
    ('home-exc', 'С экскурсоводом', 'Экскурсии', 'Три экскурсии по расписанию и аудиогид голосом космонавта', 'Все программы', 'excursions.html', 'dark'),
    ('home-day', 'ЭТОТ ДЕНЬ', 'Каждый день', 'Событие из истории космонавтики и маршрут по музею под ваше время', 'Подробнее', 'concepts/features.html', 'dark'),
    ('home-journal', None, 'Бортжурнал', 'Новости и хроника музея', 'Все записи', 'news.html', 'paper'),
    ('home-crew', 'Экипаж музея', 'Экипаж', 'Экскурсоводы, хранители, реставраторы и методисты', 'Весь экипаж', 'team.html', 'band'),
    ('partners', None, 'Партнёры', 'Партнёры и проекты музея', 'Контакты', 'visit.html', 'foot'),
]
for i, (cid, key, name, desc, btn, href, kind) in enumerate(CH, 1):
    sec = s.find(id=cid) or (by_text(key) if key else None)
    if not sec: raise SystemExit('нет главы ' + name)
    sec['id'] = cid
    sec['class'] = list(dict.fromkeys((sec.get('class') or []) + ['rx-ch', 'rx-' + kind]))
    h = BeautifulSoup(
        f'<div class="rx-h fsx"><span class="rx-n mono">{i:02d}</span><span class="rx-t"><i></i>{nb(name)}</span>'
        f'<span class="rx-x mono">*</span><p class="rx-d mono">{nb(desc)}</p>'
        f'<a class="rx-b" href="{href}"><span>+</span>{nb(btn)}</a></div>', 'html.parser').div
    sec.insert(0, h)
    if cid == 'home-exc':  # аудиогид — часть главы «Экскурсии»
        aud = sec.find_next_sibling('section')
        if aud and 'Аудиогид' in aud.get_text(): aud['id'] = 'home-aud'

# крупная фраза между главами, как у WRK
brk = BeautifulSoup('<section id="home-brk" class="d-only rx-brk"><p class="mono">Музей космонавтики</p>'
                    f'<h3>{nb("Здесь хранится то, что было в космосе: аппараты, которые летали, и скафандры, в которых работали.")}</h3></section>',
                    'html.parser').section
s.find(id='home-coll').insert_before(brk)

# закреплённые кнопки на телефоне
bar = BeautifulSoup('<nav class="rx-bar" aria-label="Быстрые действия"><a class="rx-buy" href="tickets.html"><b>Купить билет</b><small>онлайн, без очереди</small></a>'
                    '<a class="rx-app" href="../app/"><b>Приложение</b><small>«Музей в кармане»</small></a></nav>', 'html.parser').nav
s.body.append(bar)

CSS = r'''
html.rx-on{--rx-gap:200px;--rx-bg:#101214;--rx-band:#18161B;--rx-plate:#211E24;--rx-ln:#322D35}
html.rx-on .fsx{--p1:#1C1A1F;--p2:#26232A;--ln:#322D35}
/* шапка-индекс */
.rx-h{display:none}
html.rx-on .rx-h{background:none!important;min-height:0!important;grid-column:1/-1;display:grid;grid-template-columns:64px minmax(0,1fr) 28px minmax(0,1.25fr) minmax(0,1fr);gap:24px;align-items:start;
  padding:14px 0 0;border-top:1px solid var(--rx-ln);margin:0 0 64px;color:#E6DFE4;font:400 15px/1.3 Geist,system-ui,sans-serif}
html.rx-on .rx-n,html.rx-on .rx-x{color:#5E5764;padding-top:3px}
html.rx-on .rx-t{display:flex;align-items:center;gap:10px;font-size:15px}
html.rx-on .rx-t i{width:7px;height:7px;border-radius:50%;background:#FF4F36;flex:none}
html.rx-on .rx-d{margin:0;color:#8A8190;line-height:1.55;max-width:34ch;padding-top:3px}
html.rx-on .rx-b{display:flex;align-items:center;justify-content:space-between;height:44px;padding:0 16px;background:#ECE7E0;color:#141216;
  text-decoration:none;font-size:15px;border-radius:2px;transition:background .2s}
html.rx-on .rx-b span{font-size:20px;font-weight:300;transition:transform .3s}
html.rx-on .rx-b:hover{background:#fff}html.rx-on .rx-b:hover span{transform:rotate(90deg)}
/* главы: один шаг, без своих отступов и линий */
html.rx-on .rx-ch{padding:0 32px!important;margin:var(--rx-gap) 0 0!important;border:0!important}
html.rx-on #home-visit{margin-top:120px!important}
html.rx-on .rx-ch .hv4,html.rx-on .rx-ch .wk4{padding:0!important}
html.rx-on .rx-ch .hv4-h .mono,html.rx-on .rx-ch .hv4-h .lnk,html.rx-on .rx-ch .hv4-h .hb-l{display:none!important}
html.rx-on .rx-ch .hv4-h{margin-bottom:32px}
html.rx-on .rx-ch h2,html.rx-on .rx-ch .hv4-h h2{font:300 48px/1 Geist,system-ui,sans-serif!important;letter-spacing:-.04em!important;margin:0!important}
html.rx-on #home-exc>div:first-of-type{margin-bottom:32px!important}
html.rx-on #home-exc>div:first-of-type>a,html.rx-on #home-crew>div:first-child>a,html.rx-on #home-crew>div:first-child>p{display:none!important}
html.rx-on #home-aud{padding:0 32px!important;margin-top:24px!important}
/* лента на подложке во всю ширину */
html.rx-on .rx-band{background:var(--rx-band)!important;padding:28px 32px 120px!important}
html.rx-on .rx-band .rx-h{border-top-color:transparent}
html.rx-on .rx-band+.rx-ch,html.rx-on .rx-band+.rx-brk{margin-top:var(--rx-gap)!important}
/* подложки заметнее: витрина экспоната, строки, карточки */
html.rx-on #home-coll .co-m{background:var(--rx-plate)!important;border-color:transparent!important}
html.rx-on #home-coll .co-r a{background:var(--rx-band);border:0!important;padding-left:14px;padding-right:14px;margin-bottom:6px}
html.rx-on #home-halls .hl a{background:var(--rx-plate);border:0!important;padding-left:14px!important;padding-right:14px!important;margin-bottom:6px}
html.rx-on #home-exc>a{background:var(--rx-band);border:0!important;padding-left:20px!important;padding-right:20px!important;margin-bottom:6px}
html.rx-on #home-week .D-d{background:var(--rx-plate)}
/* крупная фраза */
.rx-brk{display:none}
html.rx-on .rx-brk{display:block;padding:0 32px;margin-top:var(--rx-gap);text-align:center;color:#E6DFE4}
html.rx-on .rx-brk p{margin:0 0 24px;color:#5E5764;font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase}
html.rx-on .rx-brk h3{margin:0 auto;max-width:22ch;font:300 clamp(36px,3.6vw,56px)/1.08 Geist,system-ui,sans-serif;letter-spacing:-.035em}
/* красный подвал */
html.rx-on #partners.rx-foot{background:#FF4F36!important;color:#1A1416!important;padding:28px 32px 96px!important;margin-top:var(--rx-gap)!important}
html.rx-on #partners .rx-h{border-top-color:rgba(26,20,22,.25);color:#1A1416}
html.rx-on #partners .rx-n,html.rx-on #partners .rx-x,html.rx-on #partners .rx-d{color:rgba(26,20,22,.7)}
html.rx-on #partners .rx-t i{background:#1A1416}
html.rx-on #partners .rx-b{background:#1A1416;color:#FF4F36}
html.rx-on #partners>.rx-h+div{display:none}
html.rx-on #partners>.rx-h+div+div{background:rgba(26,20,22,.22)!important;border-color:rgba(26,20,22,.22)!important}
html.rx-on #partners .pt-tile{background:#FF4F36!important;border-color:rgba(26,20,22,.2)!important;color:#1A1416!important}
html.rx-on #partners .pt-tile img{filter:brightness(0)!important;opacity:.85}
html.rx-on #partners .pt-tile.ban img{filter:grayscale(1) contrast(1.2)!important;mix-blend-mode:multiply;opacity:.9}
html.rx-on #partners .pt-tile small{color:rgba(26,20,22,.7)!important}
/* телефон: две кнопки снизу */
.rx-bar{display:none}
@media (max-width:760px){
  html.rx-on .rx-bar{display:grid;grid-template-columns:1fr 1fr;gap:6px;position:fixed;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom));z-index:900;
    padding:6px;background:rgba(16,18,20,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-radius:10px;border:1px solid #2A262C}
  html.rx-on .rx-bar a{display:flex;flex-direction:column;justify-content:center;height:54px;padding:0 14px;border-radius:6px;text-decoration:none;font-family:Geist,system-ui,sans-serif}
  html.rx-on .rx-bar b{font-weight:500;font-size:15px;line-height:1.2}
  html.rx-on .rx-bar small{font:400 10px/1.3 'Geist Mono',monospace;letter-spacing:.06em;text-transform:uppercase;opacity:.75}
  html.rx-on .rx-buy{background:#FF4F36;color:#fff}
  html.rx-on .rx-app{background:#ECE7E0;color:#141216}
  html.rx-on body{padding-bottom:84px}
  html.rx-on .kh-buy{display:none!important}
}
@media (prefers-reduced-motion:reduce){html.rx-on .rx-b span{transition:none}}
'''
JS = r'''(() => { const q = new URLSearchParams(location.search);
  const on = () => q.get('r') !== '0' && document.querySelector('#home-fs.hv-on');
  const set = () => document.documentElement.classList.toggle('rx-on', !!on());
  set(); new MutationObserver(set).observe(document.getElementById('home-fs'), { attributes: true, attributeFilter: ['class'] }); })();'''
s.head.append(BeautifulSoup('<style id="rx-css">' + CSS + '</style>', 'html.parser'))
s.body.append(BeautifulSoup('<script id="rx-js">' + JS + '</script>', 'html.parser'))
o = str(s)
open('index.html', 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
print('ok, глав:', len(CH))
