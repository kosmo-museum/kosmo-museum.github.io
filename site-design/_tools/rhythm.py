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
for n in s.select('.rx-h, #home-brk, #home-stela, #rx-css, #rx-js, .rx-bar, #rx-imap, #rx-m3d, #wl-tpl'): n.decompose()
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
    ('home-halls', None, 'Экспозиция', 'Залы музея: от первого спутника до станции «Мир»', 'Карта музея', 'map.html', 'band'),
    ('home-exc', 'С экскурсоводом', 'Экскурсии', 'Три экскурсии по расписанию и аудиогид голосом космонавта', 'Все программы', 'excursions.html', 'dark'),
    ('home-day', 'ЭТОТ ДЕНЬ', 'Каждый день', 'Событие из истории космонавтики и маршрут по музею под ваше время', 'Подробнее', 'concepts/features.html', 'dark'),
    ('home-journal', None, 'Бортжурнал', 'Новости и хроника музея', 'Все записи', 'news.html', 'paper'),
    ('home-crew', 'Экипаж музея', 'Экипаж', 'Экскурсоводы, хранители, реставраторы и методисты', 'Весь экипаж', 'team.html', 'band'),
    ('partners', None, 'Партнёры', 'Партнёры и проекты музея', 'Контакты', 'visit.html', 'foot'),
]
ICON = {'Визит': 'route', 'Неделя в музее': 'afisha', 'Коллекция': 'exhibit', 'Экспозиция': 'hall', 'Экскурсии': 'excursion', 'Каждый день': 'planet', 'Бортжурнал': 'news', 'Экипаж': 'group', 'Партнёры': 'sputnik'}
USE = lambda n: f'<svg class="rx-ic" aria-hidden="true"><use href="assets/icons.svg#i-{n}"/></svg>'
for i, (cid, key, name, desc, btn, href, kind) in enumerate(CH, 1):
    sec = s.find(id=cid) or (by_text(key) if key else None)
    if not sec: raise SystemExit('нет главы ' + name)
    sec['id'] = cid
    sec['class'] = list(dict.fromkeys((sec.get('class') or []) + ['rx-ch', 'rx-' + kind]))
    h = BeautifulSoup(
        f'<div class="rx-h fsx"><span class="rx-n">{i:02d}<small>/ {len(CH):02d}</small></span><span class="rx-t">{USE(ICON[name])}{nb(name)}</span>'
        f'<p class="rx-d">{nb(desc)}</p>'
        f'<a class="rx-b" href="{href}"><span class="rx-pl">+</span><span class="rx-l">{nb(btn)}</span><span class="rx-ar">→</span></a></div>', 'html.parser').div
    sec.insert(0, h)
    if cid == 'home-exc':  # аудиогид — часть главы «Экскурсии»
        aud = sec.find_next_sibling('section')
        if aud and 'Аудиогид' in aud.get_text(): aud['id'] = 'home-aud'

# крупная фраза между главами, как у WRK
brk = BeautifulSoup('<section id="home-brk" class="d-only rx-brk"><p class="mono">Музей космонавтики</p>'
                    f'<h3>{nb("Здесь хранится то, что было в космосе: аппараты, которые летали, и скафандры, в которых работали.")}</h3></section>',
                    'html.parser').section
s.find(id='home-coll').insert_before(brk)

# визитная карточка: монумент «Покорителям космоса» и гигантское имя музея, которое уходит за стелу
stela = BeautifulSoup('<section id="home-stela" class="d-only rx-stela" aria-label="Музей космонавтики">'
    '<img class="st-bg d" src="assets/stela-bg.webp" alt="Монумент «Покорителям космоса» зимним днём">'
    '<img class="st-bg n" src="assets/stela-night-bg.webp" alt="Монумент «Покорителям космоса» под звёздным небом" loading="lazy">'
    '<canvas class="st-sky n" aria-hidden="true"></canvas>'
    '<h2 class="st-w" aria-hidden="true"><span>Музей</span><span>космонавтики</span></h2>'
    '<img class="st-fg d" src="assets/stela-fg.webp" alt="">'
    '<img class="st-fg n" src="assets/stela-night-fg.webp" alt="" loading="lazy">'
    '<div class="st-top"><span>Москва / Проспект Мира, 111 / м.' + NB + 'ВДНХ</span><span>' + nb('Музей под монументом «Покорителям космоса»') + '</span>'
    '<span class="st-sw" role="group" aria-label="Время суток"><button type="button" data-m="day">День</button><button type="button" data-m="night">Ночь</button></span></div>'
    '<p class="st-cap">[кадры сгенерированы, на продакшене — фото музея]</p></section>', 'html.parser').section
STELA = False   # большая визитка со стелой — выключена: первый экран должен сразу показывать контент
if STELA: s.find(id='home-visit').insert_before(stela)

# MOBILE CHAPTERS: мобильная главная в том же ритме — шапки глав, светлая глава, бумажный бортжурнал, 3D-монумент
mo = s.select_one('.m-only')
for n in mo.select('.rxm-h-new, .wl-m'): n.decompose()
def m_sec(key):
    for c in mo.find_all('section', recursive=False):
        if c.get_text(' ', strip=True).replace(NB, ' ').startswith(key): return c
MCH = [('Билеты и цены', 'Визит', 'route', 'rxm-tiles'), ('Сейчас в музее', None, None, 'rxm-now'), ('Экскурсии', None, None, 'rxm-exc rxm-light'),
       ('Важно', 'Бортжурнал', 'news', 'rxm-news rxm-paper'), ('Гид в телефоне', None, None, 'rxm-app')]
found = {}
for i, (key, name, icon, cls) in enumerate(MCH, 1):
    sec_m = m_sec(key); found[key] = sec_m
    if not sec_m: raise SystemExit('нет мобильной главы ' + key)
    sec_m['class'] = [c for c in (sec_m.get('class') or []) if not c.startswith('rxm')] + ['rxm'] + cls.split()
    sec_m['data-n'] = f'{i:02d}'
    if name:  # своей шапки у раздела нет — добавляем
        sec_m.insert(0, BeautifulSoup(f'<div class="rxm-h rxm-h-new"><span class="rxm-t">{USE(icon)}{nb(name)}</span></div>', 'html.parser').div)
    else:
        hd = sec_m.find('div', recursive=False)
        if hd: hd['class'] = list(dict.fromkeys((hd.get('class') or []) + ['rxm-h']))
tiles = found['Билеты и цены']
tiles.insert_after(BeautifulSoup('<aside class="wl wl-m" aria-label="Музей космонавтики"><span class="wl-k">Добро пожаловать</span>'
    '<div class="wl-b"><b>Музей<br>космонавтики</b><span>' + nb('Под монументом «Покорителям космоса»') + '<br>Проспект Мира, 111 / м.' + NB + 'ВДНХ</span>'
    '<a href="visit.html">Как добраться →</a></div></aside>', 'html.parser').aside)

# закреплённые кнопки на телефоне
bar = BeautifulSoup('<nav class="rx-bar" aria-label="Быстрые действия">'
    '<a class="rx-buy" href="tickets.html"><span class="rx-tk">' + USE('ticket') + '<span><b>Купить билет</b><small data-rx-today>онлайн, без очереди</small></span></span><span class="rx-stub">→</span></a>'
    '<a class="rx-app" href="../app/"><span class="rx-st">' + USE('phone') + '<span><b>Гид музея</b><small>марки и аудиогид</small></span></span></a></nav>', 'html.parser').nav
s.body.append(bar)

CSS = r'''
html.rx-on{--rx-gap:160px;--rx-bg:#101214;--rx-band:#1A181E;--rx-plate:#25222A;--rx-ln:#4A4350}
html.rx-on .fsx{--p1:#1E1C22;--p2:#2A272E;--ln:#3D3740;--mut:#A399A8;--dim:#7D7484}
/* шапка-индекс: номер, иконка и имя главы, описание, кнопка с иконкой */
.rx-h{display:none}
html.rx-on .rx-h{background:none!important;min-height:0!important;grid-column:1/-1;display:grid;grid-template-columns:96px minmax(0,1.1fr) minmax(0,1.2fr) minmax(240px,.9fr);gap:28px;align-items:center;
  position:relative;padding:22px 0 0;border-top:1px solid #4A4350;margin:0 0 56px;color:#E6DFE4;font:400 16px/1.4 Geist,system-ui,sans-serif}
html.rx-on .rx-h::before{content:"";position:absolute;left:0;top:-2px;width:96px;height:3px;background:#FF4F36;transform-origin:0 50%;transition:transform 1s cubic-bezier(.16,1,.3,1) .15s}
html.rx-on .rx-h.rx-wait::before{transform:scaleX(0)}
html.rx-on .rx-n{font:300 44px/1 Geist,system-ui,sans-serif;letter-spacing:-.04em;color:#E6DFE4;display:flex;align-items:baseline;gap:6px}
html.rx-on .rx-n small{font:400 11px 'Geist Mono',monospace;letter-spacing:.06em;color:#8A8190}
html.rx-on .rx-t{display:flex;align-items:center;gap:14px;font:300 32px/1.05 Geist,system-ui,sans-serif;letter-spacing:-.03em}
html.rx-on .rx-ic{width:30px;height:30px;flex:none;color:#E6DFE4}
html.rx-on .rx-ic .sp{fill:#FF4F36}
html.rx-on .rx-d{margin:0;color:#B3A9B8;font-size:16px;line-height:1.45;max-width:40ch}
html.rx-on .rx-b{display:grid;grid-template-columns:44px 1fr 44px;align-items:center;height:52px;background:#ECE7E0;color:#141216;text-decoration:none;
  font:500 15px Geist,system-ui,sans-serif;border-radius:4px;overflow:hidden;transition:background .2s}
html.rx-on .rx-b .rx-pl{display:grid;place-items:center;height:100%;font-size:22px;font-weight:300;border-right:1px solid rgba(20,18,22,.15);transition:transform .3s}
html.rx-on .rx-b .rx-l{padding:0 14px}
html.rx-on .rx-b .rx-ar{display:grid;place-items:center;height:100%;border-left:1.5px dashed rgba(20,18,22,.3);transition:transform .25s}
html.rx-on .rx-b:hover{background:#fff}html.rx-on .rx-b:hover .rx-pl{transform:rotate(90deg)}html.rx-on .rx-b:hover .rx-ar{transform:translateX(3px)}
/* главы: один шаг, без своих отступов и линий */
html.rx-on .rx-ch{padding:0 32px!important;margin:var(--rx-gap) 0 0!important;border:0!important}
html.rx-on #home-visit{margin-top:120px!important}
html.rx-on .rx-ch .hv4,html.rx-on .rx-ch .wk4{padding:0!important}
html.rx-on .rx-ch .hv4-h .mono,html.rx-on .rx-ch .hv4-h .lnk,html.rx-on .rx-ch .hv4-h .hb-l{display:none!important}
html.rx-on .rx-ch .hv4-h{margin-bottom:32px}
html.rx-on .rx-ch h2,html.rx-on .rx-ch .hv4-h h2{font:300 48px/1 Geist,system-ui,sans-serif!important;letter-spacing:-.04em!important;margin:0!important}
html.rx-on #home-exc>.rx-h+div{margin-bottom:32px!important}
html.rx-on #home-exc>.rx-h+div>a,html.rx-on #home-crew>.rx-h+div>a,html.rx-on #home-crew>.rx-h+div>p{display:none!important}
html.rx-on #home-aud{padding:0 32px!important;margin-top:24px!important}
/* лента на подложке во всю ширину */
html.rx-on .rx-band{background:var(--rx-band)!important;padding:28px 32px 120px!important}
html.rx-on .rx-band{border-top:1px solid #2A262C!important}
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
html.rx-on #partners .rx-n,html.rx-on #partners .rx-n small,html.rx-on #partners .rx-ic{color:#1A1416}html.rx-on #partners .rx-ic .sp{fill:#1A1416}html.rx-on #partners .rx-h{border-top-color:rgba(26,20,22,.35)}html.rx-on #partners .rx-h::before{background:#1A1416}html.rx-on #partners .rx-b .rx-pl{border-color:rgba(255,79,54,.3)}html.rx-on #partners .rx-b .rx-ar{border-color:rgba(255,79,54,.45)}
html.rx-on #partners .rx-b{background:#1A1416;color:#FF4F36}
html.rx-on #partners>.rx-h+div{display:none}
html.rx-on #partners>.rx-h+div+div{background:rgba(26,20,22,.22)!important;border-color:rgba(26,20,22,.22)!important}
html.rx-on #partners .pt-tile{background:#FF4F36!important;border-color:rgba(26,20,22,.2)!important;color:#1A1416!important}
html.rx-on #partners .pt-tile img{filter:brightness(0)!important;opacity:.85}
html.rx-on #partners .pt-tile.ban img{filter:grayscale(1) contrast(1.2)!important;mix-blend-mode:multiply;opacity:.9}
html.rx-on #partners .pt-tile small{color:rgba(26,20,22,.7)!important}
/* телефон: две кнопки снизу — билет с отрывным корешком и марка гида */
.rx-bar{display:none}
@media (max-width:760px){
  html.rx-on .rx-bar{display:grid;grid-template-columns:1.25fr 1fr;gap:8px;position:fixed;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom));z-index:900;
    padding:8px;background:rgba(16,18,20,.86);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-radius:12px;border:1px solid #3D3740}
  html.rx-on .rx-bar a{display:flex;height:58px;text-decoration:none;font-family:Geist,system-ui,sans-serif;min-width:0}
  html.rx-on .rx-bar b{display:block;font-weight:500;font-size:15px;line-height:1.15;white-space:nowrap}
  html.rx-on .rx-bar small{display:block;font:400 9px/1.3 'Geist Mono',monospace;letter-spacing:.05em;text-transform:uppercase;opacity:.78;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  html.rx-on .rx-bar .rx-ic{width:22px;height:22px;flex:none}
  /* билет: основная часть и корешок, между ними пунктир, по краям вырубки */
  html.rx-on .rx-buy{color:#fff;filter:drop-shadow(0 6px 18px rgba(255,79,54,.35))}
  html.rx-on .rx-tk{flex:1;min-width:0;display:flex;align-items:center;gap:10px;padding:0 8px 0 12px;background:#FF4F36;border-radius:6px 0 0 6px;
    -webkit-mask:radial-gradient(circle 6px at 100% 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 100% 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
    mask:radial-gradient(circle 6px at 100% 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 100% 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
  html.rx-on .rx-tk>span{min-width:0}
  html.rx-on .rx-buy .rx-ic .sp{fill:#101214}
  html.rx-on .rx-stub{display:grid;place-items:center;width:36px;flex:none;background:#FF4F36;border-radius:0 6px 6px 0;border-left:1.5px dashed rgba(16,18,20,.45);font-size:18px;
    -webkit-mask:radial-gradient(circle 6px at 0 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 0 100%,#0000 98%,#000) bottom/100% 51% no-repeat;
    mask:radial-gradient(circle 6px at 0 0,#0000 98%,#000) top/100% 51% no-repeat,radial-gradient(circle 6px at 0 100%,#0000 98%,#000) bottom/100% 51% no-repeat}
  /* марка: светлая, с зубцами по краю, внутри тонкая рамка */
  html.rx-on .rx-app{color:#141216}html.rx-on .rx-app .rx-ic{color:#141216}html.rx-on .rx-buy .rx-ic{color:#fff}
  html.rx-on .rx-st{flex:1;min-width:0;display:flex;align-items:center;gap:10px;padding:0 12px;background:#ECE7E0;position:relative;
    --m:linear-gradient(#000 0 0) center/calc(100% - 7px) calc(100% - 7px) no-repeat,radial-gradient(circle 3px,#0000 95%,#000) -4px -4px/8px 8px round;-webkit-mask:var(--m);mask:var(--m)}
  html.rx-on .rx-st::after{content:"";position:absolute;inset:8px;border:1px solid rgba(20,18,22,.22);pointer-events:none}
  html.rx-on .rx-st>span{min-width:0}
  html.rx-on body{padding-bottom:92px}
  html.rx-on .kh-buy{display:none!important}
}
/* типографика: заголовки на ступень плотнее (300 → 400), номера глав остаются лёгкими для контраста */
html.rx-on .rx-ch h2,html.rx-on .rx-ch .hv4-h h2{font-weight:400!important;letter-spacing:-.035em!important}
html.rx-on .rx-t{font-weight:400}
html.rx-on .rx-brk h3{font-weight:350}
html.rx-on #home-coll .co-t b{font-weight:400}
html.rx-on #home-exc>a>span:first-child,html.rx-on #home-aud span[style*="48px"],html.rx-on #home-day span[style*="48px"]{font-weight:400!important;letter-spacing:-.03em!important}
html.rx-on #home-crew h2{font-weight:400!important}
html.rx-on #home-halls .hl-t b{font-weight:500;font-size:18px}
html.rx-on #home-coll .co-r b{font-weight:500}
/* мелочь крупнее и светлее */
html.rx-on #home-halls .hl-c{font-size:13px;color:#A399A8}
html.rx-on #home-halls .hl-s img{width:36px;height:48px;border-color:var(--rx-plate)}
html.rx-on #home-coll .co-r i{font-size:11px;color:#A399A8}
html.rx-on #home-week .D-d{font-size:13px}
/* визитная карточка: светлая, во всю ширину, имя музея за стелой */
.rx-stela{display:none}
html.rx-on .rx-stela{display:block;position:relative;overflow:hidden;background:#F4F4F3;aspect-ratio:1344/752;max-height:100vh;width:100%;margin-top:120px}
html.rx-on .rx-stela img,html.rx-on .rx-stela canvas{transition:opacity 1.1s ease}
html.rx-on .rx-stela .n{opacity:0}html.rx-on .rx-stela.night .n{opacity:1}html.rx-on .rx-stela.night .d{opacity:0}
html.rx-on .rx-stela.night{background:#07080A}
html.rx-on .rx-stela canvas{position:absolute;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}
html.rx-on .rx-stela img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:70% 100%}
html.rx-on .rx-stela .st-fg{z-index:3;pointer-events:none}
html.rx-on .st-w{position:absolute;z-index:2;transition:color 1.1s ease;left:22px;top:12%;margin:0;color:#141216;font:300 15.6vw/.82 Geist,system-ui,sans-serif;letter-spacing:-.065em;display:flex;flex-direction:column}
html.rx-on .st-w span:last-child{margin-left:-.04em}
html.rx-on .st-top{position:absolute;z-index:4;align-items:baseline;transition:color 1.1s,border-color 1.1s;left:32px;right:32px;top:24px;display:flex;justify-content:space-between;gap:24px;
  font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase;color:#4A4350;border-top:1px solid rgba(20,18,22,.25);padding-top:12px}
html.rx-on .st-cap{position:absolute;z-index:4;transition:color 1.1s;right:32px;top:52px;margin:0;font:400 10px 'Geist Mono',monospace;letter-spacing:.06em;text-transform:uppercase;color:#6B6270}
html.rx-on .rx-stela.night .st-w{color:#ECE7E0}
html.rx-on .rx-stela.night .st-top{color:#A399A8;border-top-color:rgba(230,223,228,.22)}
html.rx-on .rx-stela.night .st-cap{color:#6B6270}
html.rx-on .st-sw{display:flex;gap:2px;margin-left:auto}
html.rx-on .st-sw button{font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit;background:none;border:1px solid currentColor;opacity:.55;padding:5px 10px;cursor:pointer;border-radius:2px}
html.rx-on .st-sw button.on{opacity:1;background:#141216;color:#F4F4F3;border-color:#141216}
html.rx-on .rx-stela.night .st-sw button.on{background:#ECE7E0;color:#141216;border-color:#ECE7E0}
html.rx-on .rx-stela+.rx-ch{margin-top:120px!important}
html.rx-on #home-visit{margin-top:120px!important}
@media (prefers-reduced-motion:no-preference){
  html.rx-on .st-w span{display:block;transform:translateY(18%);opacity:0;transition:transform 1.4s cubic-bezier(.16,1,.3,1),opacity 1s}
  html.rx-on .st-w span:last-child{transition-delay:.12s}
  html.rx-on .rx-stela.in .st-w span{transform:none;opacity:1}
}
/* светлая глава: коллекция на белом, как у WRK — чёрное и белое чередуются */
html.rx-on #home-brk,html.rx-on #home-coll{background:#F4F4F3!important;color:#141216}
html.rx-on #home-brk{margin-top:var(--rx-gap)!important;padding:120px 32px 40px!important}
html.rx-on #home-brk h3{color:#141216}html.rx-on #home-brk p{color:#6B6270}
html.rx-on #home-coll{margin-top:0!important;padding:96px 32px 140px!important}
html.rx-on #home-coll .rx-h{color:#141216;border-top-color:#C9C3BC}
html.rx-on #home-coll .rx-n,html.rx-on #home-coll .rx-ic{color:#141216}
html.rx-on #home-coll .rx-n small,html.rx-on #home-coll .rx-d{color:#5E5764}
html.rx-on #home-coll .rx-b{background:#141216;color:#F4F4F3}
html.rx-on #home-coll .rx-b .rx-pl{border-color:rgba(244,244,243,.18)}html.rx-on #home-coll .rx-b .rx-ar{border-color:rgba(244,244,243,.35)}
html.rx-on #home-coll .rx-b:hover{background:#000}
html.rx-on #home-coll h2{color:#141216}
html.rx-on #home-coll .co-m{background:#E6E3DF!important;color:#141216}
html.rx-on #home-coll .co-t b,html.rx-on #home-coll .co-r b{color:#141216}
html.rx-on #home-coll .co-t p,html.rx-on #home-coll .hk,html.rx-on #home-coll .co-r i,html.rx-on #home-coll .co-r em,html.rx-on #home-coll dt{color:#5E5764!important}
html.rx-on #home-coll dd{color:#141216}
html.rx-on #home-coll .co-n{border-top-color:#C9C3BC}html.rx-on #home-coll .co-n strong{color:#141216}html.rx-on #home-coll .co-n small,html.rx-on #home-coll .co-n span{color:#5E5764!important}
html.rx-on #home-coll .co-t .hm{border-top-color:#C9C3BC}
html.rx-on #home-coll .co-r{border-top:0}
html.rx-on #home-coll .co-r a{background:#ECEAE6!important}
html.rx-on #home-coll+.rx-ch{margin-top:var(--rx-gap)!important}
/* приветствие: живой 3D-монумент из приложения справа от карточки афиши */
html.rx-on .wl-row{display:grid;grid-template-columns:minmax(0,1fr) clamp(280px,23vw,340px);gap:12px}
html.rx-on .wl{position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:22px 22px 22px;
  background:radial-gradient(120% 70% at 70% 100%,#1B1416 0,#07080A 60%);border:1px solid #232027;color:#E6DFE4;font-family:Geist,system-ui,sans-serif}
html.rx-on .wl .m3d{position:absolute;inset:0;width:100%!important;height:100%!important;opacity:0;transform:scaleX(-1);transition:opacity 1.6s ease}
html.rx-on .wl.m3d-on .m3d{opacity:1}
html.rx-on .wl-k,html.rx-on .wl-b{position:relative;z-index:1}
html.rx-on .wl-k{font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase;color:#A399A8;display:flex;align-items:center;gap:8px}
html.rx-on .wl-k::before{content:"";width:6px;height:6px;border-radius:50%;background:#FF4F36}
html.rx-on .wl-b{display:flex;flex-direction:column;gap:10px;padding-top:40px;background:linear-gradient(0deg,rgba(7,8,10,.85) 30%,transparent);margin:0 -22px -22px;padding:60px 22px 22px}
html.rx-on .wl-b b{font:400 34px/.98 Geist,system-ui,sans-serif;letter-spacing:-.045em}
html.rx-on .wl-b span{font-size:13px;line-height:1.45;color:#A399A8}
html.rx-on .wl-b a{font-size:14px;color:#E6DFE4;text-decoration:none;margin-top:4px}html.rx-on .wl-b a:hover{text-decoration:underline;text-underline-offset:4px}
@media (max-width:760px){html.rx-on .wl-row{display:block}html.rx-on .wl-row .wl{display:none}}
.wl-m{display:none}
/* мобильная главная: главы */
@media (max-width:760px){
  html.rx-on .m-only{counter-reset:rxm}
  html.rx-on .rxm{padding-top:56px!important}
  html.rx-on .rxm-h{position:relative;display:flex!important;justify-content:space-between;align-items:center!important;border-top:1px solid #4A4350;padding-top:14px!important;margin-bottom:22px!important}
  html.rx-on .rxm-h::before{content:"";position:absolute;left:0;top:-2px;width:56px;height:3px;background:#FF4F36}
  html.rx-on .rxm-h>span:first-child,html.rx-on .rxm-t{display:flex;align-items:center;gap:10px;font:400 28px/1.05 Geist!important;letter-spacing:-.035em!important;color:#E6DFE4}
  html.rx-on .rxm-h>span:first-child::before,html.rx-on .rxm-t::before{content:attr(data-n);}
  html.rx-on .rxm[data-n] .rxm-h::after{content:attr(data-x)}
  html.rx-on .rxm-h a{color:#E6DFE4!important;font:500 14px Geist!important;border-bottom:1px solid #4A4350;padding-bottom:2px}
  html.rx-on .rxm-h a::after{content:" →"}
  html.rx-on .rxm-t .rx-ic{width:24px;height:24px}
  html.rx-on .rxm-now{padding-right:0!important}html.rx-on .rxm-now .rxm-h{margin-right:16px!important}
  /* номер главы перед именем */
  html.rx-on .rxm-h>span:first-child{counter-increment:rxm}
  html.rx-on .rxm-h>span:first-child::before{content:counter(rxm,decimal-leading-zero);font:300 28px Geist;color:#8A8190;letter-spacing:-.03em;margin-right:4px}
  /* светлая глава */
  html.rx-on .rxm-light{background:#F4F4F3;margin-top:56px;padding:28px 16px 32px!important}
  html.rx-on .rxm-light .rxm-h{border-top-color:#C9C3BC}html.rx-on .rxm-light .rxm-h>span:first-child{color:#141216!important}
  html.rx-on .rxm-light .rxm-h>span:first-child::before{color:#6B6270}
  html.rx-on .rxm-light .rxm-h a{color:#141216!important;border-color:#C9C3BC}
  html.rx-on .rxm-light>a{color:#141216!important;border-color:#DDD8D2!important;background:#ECEAE6!important;padding:16px!important;margin-bottom:6px;border-radius:4px}
  html.rx-on .rxm-light>a span{color:#141216!important}html.rx-on .rxm-light>a>span:first-child{color:#6B6270!important}
  html.rx-on .rxm-light>a span span:last-child{color:#5E5764!important}
  /* бумажный бортжурнал */
  html.rx-on .rxm-paper{background:#F2EDE3;margin-top:56px;padding:28px 16px 24px 28px!important;position:relative;border-left:0}
  html.rx-on .rxm-paper::before{content:"";position:absolute;left:14px;top:0;bottom:0;width:1px;background:#C2412D;opacity:.5}
  html.rx-on .rxm-paper .rxm-h{border-top-color:#CFC6B6}html.rx-on .rxm-paper .rxm-t,html.rx-on .rxm-paper .rxm-h>span:first-child{color:#2B2520!important}html.rx-on .rxm-paper .rxm-h>span:first-child::before{color:#8A7A6A}
  html.rx-on .rxm-paper .rxm-t .rx-ic{color:#2B2520}
  html.rx-on .rxm-paper>a{background:transparent!important;border-color:#DCD3C3!important;color:#2B2520!important}
  html.rx-on .rxm-paper>a span{color:#2B2520!important;font-family:Plex,monospace!important;letter-spacing:0!important}
  html.rx-on .rxm-paper>a span:first-child{color:#C2412D!important;font-size:12px!important;text-transform:uppercase}
  /* 3D-приветствие на телефоне */
  html.rx-on .wl-m{display:flex;margin:40px 16px 0;height:420px;position:relative;overflow:hidden;flex-direction:column;justify-content:space-between;padding:20px;
    background:radial-gradient(120% 70% at 70% 100%,#1B1416 0,#07080A 60%);border:1px solid #232027;color:#E6DFE4}
}
@media (max-width:760px){html.rx-on .wl-m .wl-b{margin:0 -20px -20px;padding:60px 20px 20px}html.rx-on .wl-m .wl-b b{font-size:30px}}
/* «Подробнее» у аудиогида — та же кнопка с корешком */
html.rx-on #home-aud a>span:last-child{padding:0 0 0 20px!important;gap:0;justify-content:space-between;font-size:0!important}
html.rx-on #home-aud a>span:last-child::before{content:"Подробнее";font:500 15px Geist,system-ui,sans-serif}
html.rx-on #home-aud a>span:last-child::after{content:"→";font:500 15px Geist,system-ui,sans-serif;display:grid;place-items:center;align-self:stretch;width:48px;margin-left:20px;border-left:1.5px dashed rgba(20,18,22,.3)}
@media (prefers-reduced-motion:reduce){html.rx-on .rx-b span{transition:none}}
'''
JS = r'''(() => { const q = new URLSearchParams(location.search);
  const on = () => q.get('r') !== '0' && document.querySelector('#home-fs.hv-on');
  const set = () => document.documentElement.classList.toggle('rx-on', !!on());
  setTimeout(() => { const t = document.querySelector('.kh-buy [data-today]'); const d = document.querySelector('[data-rx-today]'); if (t && d && t.textContent.trim() && t.textContent.trim() !== 'сегодня') d.textContent = t.textContent.trim(); }, 400);
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.remove('rx-wait'); io.unobserve(e.target); } }), { threshold: .6 });
    document.querySelectorAll('.rx-h').forEach((h) => { h.classList.add('rx-wait'); io.observe(h); }); }
  const st = document.getElementById('home-stela');
  if (st) { if ('IntersectionObserver' in window) { const o2 = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { st.classList.add('in'); o2.disconnect(); } }), { threshold: .25 }); o2.observe(st); } else st.classList.add('in'); }
  if (st) { const sw = st.querySelectorAll('.st-sw button'), cv = st.querySelector('.st-sky'), ctx = cv.getContext('2d');
    const h = +new Intl.DateTimeFormat('ru-RU', { hour: 'numeric', hour12: false, timeZone: 'Europe/Moscow' }).format(new Date());
    let night = h >= 17 || h < 7, stars = [], sat = null, raf = 0, t0 = 0;
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const size = () => { const r = st.getBoundingClientRect(), d = Math.min(devicePixelRatio || 1, 2); cv.width = r.width * d; cv.height = r.height * d;
      stars = Array.from({ length: Math.round(r.width * r.height / 5200) }, () => ({ x: Math.random(), y: Math.random() * .8, r: Math.random() * .9 + .3, p: Math.random() * 6.3, s: Math.random() * 1.6 + .4 })); };
    const draw = (ts) => { const W = cv.width, H = cv.height, d = W / st.clientWidth; ctx.clearRect(0, 0, W, H);
      for (const s of stars) { const a = .25 + .75 * Math.abs(Math.sin(ts / 1000 * s.s + s.p)); ctx.globalAlpha = a * .8; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(s.x * W, s.y * H, s.r * d, 0, 7); ctx.fill(); }
      if (!sat && ts - t0 > 6000) { sat = { x: -.02, y: .12 + Math.random() * .25, v: .00006 + Math.random() * .00003, dy: .00001 }; t0 = ts; }
      if (sat) { sat.x += sat.v * 16; sat.y += sat.dy * 16; const blink = (ts / 420 | 0) % 2 ? 1 : .45; ctx.globalAlpha = blink; ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(sat.x * W, sat.y * H, 1.6 * d, 0, 7); ctx.fill();
        ctx.globalAlpha = .9; ctx.fillStyle = '#FF4F36'; ctx.beginPath(); ctx.arc(sat.x * W, sat.y * H, .9 * d, 0, 7); ctx.fill(); if (sat.x > 1.02) { sat = null; t0 = ts; } }
      ctx.globalAlpha = 1; if (night && !calm) raf = requestAnimationFrame(draw); };
    const mode = (n) => { night = n; st.classList.toggle('night', n); sw.forEach((b) => b.classList.toggle('on', (b.dataset.m === 'night') === n));
      cancelAnimationFrame(raf); if (n) { size(); calm ? draw(0) : (raf = requestAnimationFrame(draw)); } };
    sw.forEach((b) => b.addEventListener('click', () => mode(b.dataset.m === 'night')));
    addEventListener('resize', () => night && size());
    new IntersectionObserver((es) => es.forEach((e) => { cancelAnimationFrame(raf); if (e.isIntersecting && night && !calm) raf = requestAnimationFrame(draw); })).observe(st);
    mode(q.get('stela') ? q.get('stela') === 'night' : night); }
  const WLH = (document.getElementById('wl-tpl') || {}).innerHTML || '';
  let wl = null; const wrap = () => { if (!document.documentElement.classList.contains('rx-on')) return; const card = document.querySelector('#fs .C4-card'); if (!card || card.parentNode.classList.contains('wl-row')) return;
    if (!wl) { const d = document.createElement('div'); d.innerHTML = WLH; wl = d.firstChild; } const row = document.createElement('div'); row.className = 'wl-row'; card.before(row); row.append(card, wl); };
  const fsEl = document.getElementById('fs'); if (fsEl) { new MutationObserver(wrap).observe(fsEl, { childList: true, subtree: true }); wrap(); }
  set(); new MutationObserver(set).observe(document.getElementById('home-fs'), { attributes: true, attributeFilter: ['class'] }); })();'''
s.head.insert(0, BeautifulSoup('<script type="importmap" id="rx-imap">{"imports":{"three":"../app/vendor/three/build/three.module.js","three/addons/":"../app/vendor/three/examples/jsm/"}}</script>', 'html.parser'))
WL = ('<aside class="wl" aria-label="Музей космонавтики"><span class="wl-k">Добро пожаловать</span>'
      '<div class="wl-b"><b>Музей<br>космонавтики</b><span>' + nb('Под монументом «Покорителям космоса»') + '<br>Проспект Мира, 111 / м.' + NB + 'ВДНХ</span>'
      '<a href="visit.html">Как добраться →</a></div></aside>')
s.body.append(BeautifulSoup('<template id="wl-tpl">' + WL + '</template>', 'html.parser'))
s.body.append(BeautifulSoup('<script type="module" id="rx-m3d">import { mountMonument } from "./assets/monument3d.js";'
  'const still = /[?&]still=1/.test(location.search);'
  'const mount = (el) => { if (!el || el.dataset.m) return; el.dataset.m = 1; mountMonument(el, { base: "../app/", still, shift: el.closest(".wl-row") ? [.02, -.25, .74] : null }); };'
  'const go = () => { if (!document.documentElement.classList.contains("rx-on")) return setTimeout(go, 400);'
  ' if (innerWidth > 760) { const el = document.querySelector(".wl-row .wl"); if (!el) return setTimeout(go, 300); setTimeout(() => mount(el), 500); return; }'
  ' const m = document.querySelector(".wl-m"); if (!m) return; new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { mount(m); o.disconnect(); } }, { rootMargin: "300px" }).observe(m); };'
  'go();</script>', 'html.parser'))
s.head.append(BeautifulSoup('<style id="rx-css">' + CSS + '</style>', 'html.parser'))
s.body.append(BeautifulSoup('<script id="rx-js">' + JS + '</script>', 'html.parser'))
o = str(s)
open('index.html', 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
print('ok, глав:', len(CH))
