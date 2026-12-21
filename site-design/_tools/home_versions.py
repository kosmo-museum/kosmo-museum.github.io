"""Альтернативные версии главной (поиск): concepts/home-v1..v4.html + доска concepts/home-versions.html.
Данные — те же, что у сайта: афиша SITE.long (first_screen.tpl.html), экспонаты и залы (site/data/exhibits.json),
кадры марок app/g/stamps/<id>.webp, расписание экскурсий как на kosmo-museum.ru. Ничего не выдумываем.
python3 _tools/home_versions.py"""
import json, os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
NB = '\u00a0'
D = json.load(open('../site/data/exhibits.json', encoding='utf-8'))
EX = {e['id']: e for e in D['exhibits']}
INFO = {int(k): v for k, v in D['info'].items()}
HALLS = D['halls']
LOGO = re.search(r'<svg[^>]*viewbox="0 -1 160 40".*?</svg>', open('deti.html', encoding='utf-8').read(), re.S).group(0)
LOGO = re.sub(r'style="[^"]*"', '', LOGO, count=1).replace('<svg', '<svg class="lg"', 1)

def nb(t):
    t = re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁё]{1,2}) ', lambda m: m.group(1) + NB, t)
    return t.replace(' — ', NB + '— ')
def e(t): return html.escape(nb(t), quote=False)
def st(i): return f'../../app/g/stamps/{i}.webp'
def nums(i): return INFO.get(i, {}).get('nums', [])[:3]
def hall(i): return EX[i]['hall'].replace('·', '/').replace('  ', ' ')

EVENTS = [  # из SITE.long
    ('Новая программа', 'Космическая ёлка: миссия «Новый год»', '14–30 декабря', '6+', '../assets/art-elka.webp', '../sobytie.html?e=elka'),
    ('Планетарий', '«Гайя Генезис»', 'до 31 декабря', '12+', '../assets/art-planetarium.webp', '../event.html'),
    ('Выставка', '«Звезда Гая Северина»', 'до 7 февраля', '', st(14), '../sobytie.html?e=severin'),
    ('Памятная дата', '120 лет со дня рождения Сергея Королёва', '12 января', '', st(12), '../sobytie.html?e=korolev-120'),
]
NEWS = [('01.12.2026', 'Визит', 'График работы на декабрь: 28 декабря — технический день'),
        ('04.11.2026', 'Хроника', 'Прошла ежегодная акция «Ночь искусств»'),
        ('01.11.2026', 'События', 'Открылась выставка «Дни Дальнего Востока в Москве»'),
        ('24.10.2026', 'Хроника', 'Музей — лучший музей Москвы по программе «Пушкинская карта»')]
TOP = [10, 12, 11, 13, 36, 21, 15, 35]

FONTS = ("@font-face{font-family:Geist;src:url(../assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}"
         "@font-face{font-family:'Geist Mono';src:url(../assets/48b37551829e74e3acf3937d85c061c8.ttf) format('truetype');font-weight:100 900}"
         "@font-face{font-family:Plex;src:url(../assets/1e89dc4cac31afab2ace3cdd911e2c84.ttf) format('truetype');font-weight:400}"
         )
BASE = FONTS + r'''
*{box-sizing:border-box;margin:0;padding:0}a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
body{font:400 16px/1.5 Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.mono{font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase}
.vtag{position:fixed;left:16px;bottom:16px;z-index:50;font:400 11px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;background:#141216;color:#E6DFE4;padding:9px 12px;border-radius:4px}
.vtag a{color:#FF4F36;margin-left:10px}
.buy{display:inline-flex;align-items:stretch;height:46px;background:#FF4F36;color:#fff;font:500 15px Geist;border-radius:5px;overflow:hidden;white-space:nowrap}
.buy b{display:flex;align-items:center;padding:0 16px;font-weight:500}.buy i{display:grid;place-items:center;width:44px;border-left:1.5px dashed rgba(16,18,20,.4);font-style:normal}
.lnk{border-bottom:1px solid currentColor;padding-bottom:2px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#3DDC84;margin-right:8px;vertical-align:1px}
.wrap{padding:0 32px}
@media (max-width:760px){.wrap{padding:0 16px}}
'''
JS = r'''<script>(() => {
  const now = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Moscow' })), d = now.getDay(), h = now.getHours() + now.getMinutes() / 60;
  const T = { 1: null, 4: 21, 6: 21 }, close = d in T ? T[d] : 19, open = close && h >= 10 && h < close;
  const txt = !close ? 'Сегодня выходной' : open ? 'Открыто до ' + close + ':00' : h < 10 ? 'Сегодня с 10:00 до ' + close + ':00' : 'Сегодня уже закрыто';
  document.querySelectorAll('[data-status]').forEach((x) => x.textContent = txt);
  document.querySelectorAll('.dot').forEach((x) => x.style.background = open ? '#3DDC84' : '#8A8190');
  const G = { 2: 'Обзорная экскурсия', 3: 'Обзорная экскурсия', 4: 'Обзорная экскурсия', 5: 'Обзорная экскурсия', 6: '«Космос возможностей»', 0: '«Навстречу звёздам»' };
  document.querySelectorAll('[data-guide]').forEach((x) => x.textContent = G[d] ? G[d] + (h < 17 ? ' — сегодня в 17:00' : ' — сегодня прошла') : 'Сегодня экскурсий нет');
  const M = ['января','февраля','марта','апреля','мая','июня','июля','августа','сентября','октября','ноября','декабря'], W = ['воскресенье','понедельник','вторник','среда','четверг','пятница','суббота'];
  document.querySelectorAll('[data-date]').forEach((x) => x.textContent = now.getDate() + '\u00a0' + M[now.getMonth()] + ' ' + now.getFullYear() + ', ' + W[d]);
  document.querySelectorAll('[data-route]').forEach((b) => b.addEventListener('click', () => { document.querySelectorAll('[data-route]').forEach((x) => x.classList.toggle('on', x === b));
    document.querySelectorAll('[data-plan]').forEach((p) => p.hidden = p.dataset.plan !== b.dataset.route); }));
})();</script>'''

def page(n, title, css, body, cls=''):
    t = (f'<!doctype html><html lang="ru" data-resp="1"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         f'<title>{title} — главная, версия {n}</title><meta name="robots" content="noindex"><style>{BASE}{css}</style></head>'
         f'<body class="{cls}">{body}<div class="vtag">Версия {n} / {title}<a href="home-versions.html">все версии</a><a href="../index.html">текущая</a></div>{JS}</body></html>')
    open(f'concepts/home-v{n}.html', 'w', encoding='utf-8').write(t)

NAV = '<nav class="nv"><a href="../visit.html">Визит</a><a href="../events.html">Афиша</a><a href="../excursions.html">Экскурсии</a><a href="../catalog.html">Коллекция</a><a href="../history.html">Музей</a></nav>'
BUY = '<a class="buy" href="../tickets.html"><b>Купить билет</b><i>→</i></a>'

# ───────── V1 · Белый зал ─────────
v1css = r'''
body{background:#F4F4F3;color:#141216}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px;border-bottom:1px solid #D9D4CE}
.hd .lg{height:34px;width:auto;color:#141216}.hd .lg *{fill:#141216}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}.nv a:hover{color:#FF4F36}
.hero{padding:28px 32px 0;position:relative}
.hero .top{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid #141216;padding-top:12px;color:#5E5764}
.hero h1{font:300 clamp(80px,15.8vw,230px)/.82 Geist;letter-spacing:-.07em;margin:36px 0 0 -6px}
.hero h1 em{font-style:normal;color:#FF4F36}
.today{display:grid;grid-template-columns:1.2fr 1fr 1fr auto;gap:0;margin-top:40px;border-top:1px solid #141216;border-bottom:1px solid #141216}
.today>div{padding:18px 20px 20px 0;border-right:1px solid #D9D4CE;margin-right:20px}.today>div:last-child{border:0;margin:0;display:flex;align-items:center}
.today small{display:block;color:#6B6270;margin-bottom:6px}.today b{font:400 22px/1.2 Geist;letter-spacing:-.02em}
.sec{padding:120px 32px 0}.sh{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid #141216;padding-top:14px;margin-bottom:32px}
.sh h2{font:400 56px/1 Geist;letter-spacing:-.04em}.sh .mono{color:#6B6270}
.ev{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.ev a{background:#E6E3DF;padding:14px;display:flex;flex-direction:column;gap:14px;transition:background .2s}.ev a:hover{background:#DDD8D2}
.ev .im{aspect-ratio:4/3;overflow:hidden;background:#141216}.ev .im img{width:100%;height:100%;object-fit:cover}
.ev b{font:400 21px/1.2 Geist;letter-spacing:-.02em}.ev .mono{color:#6B6270}
.cl{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:#D9D4CE;border:1px solid #D9D4CE}
.cl a{background:#F4F4F3;padding:16px;display:flex;flex-direction:column;gap:12px}.cl a:hover{background:#fff}
.cl .im{aspect-ratio:3/4;overflow:hidden;background:#141216}.cl img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.cl a:hover img{transform:scale(1.03)}
.cl b{font:400 19px/1.2 Geist}.cl .lb{display:flex;justify-content:space-between;color:#6B6270}
.hl{display:grid;grid-template-columns:1fr 1fr;gap:0 48px}
.hl a{display:grid;grid-template-columns:40px 1fr auto;gap:16px;align-items:baseline;padding:18px 0;border-top:1px solid #D9D4CE}
.hl a:hover b{color:#FF4F36}.hl b{font:400 24px/1.15 Geist;letter-spacing:-.02em}.hl p{font-size:14px;color:#5E5764;margin-top:4px}
.ft{margin-top:140px;background:#141216;color:#E6DFE4;padding:56px 32px 40px;display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:32px}
.ft .lg{height:40px;width:auto}.ft .lg *{fill:#E6DFE4}.ft p{color:#A399A8;font-size:14px;margin-top:8px}
@media (max-width:900px){.nv{display:none}.hero h1{font-size:12.6vw}.sh .mono{display:none}.sh h2{font-size:40px}.today,.ev,.cl{grid-template-columns:1fr 1fr}.hl{grid-template-columns:1fr}.ft{grid-template-columns:1fr 1fr}}
'''
ev = ''.join(f'<a href="{h}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><span class="mono">{e(k)} / {e(dt)}{" / " + a if a else ""}</span><b>{e(t)}</b></a>' for k, t, dt, a, img, h in EVENTS)
cl = ''.join(f'<a href="../exhibit.html?id={i}"><div class="im"><img src="{st(i)}" alt="" loading="lazy"></div><b>{e(EX[i]["title"])}</b><span class="lb mono"><span>Инв. № {e(EX[i]["inv"])}</span><span>{e(EX[i]["hall"].split("·")[0].strip())}</span></span></a>' for i in TOP)
hl = ''.join(f'<a href="../zal.html?h={k}"><span class="mono" style="color:#6B6270">{n:02d}</span><div><b>{e(v["name"])}</b><p>{e(v["desc"])}</p></div><span>→</span></a>' for n, (k, v) in enumerate([x for x in HALLS.items() if x[0] not in ("vest", "kino")][:8], 1))
page(1, 'Белый зал', v1css, f'''
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="hero"><div class="top mono"><span>Москва / Проспект Мира, 111 / м.{NB}ВДНХ</span><span data-date></span></div>
<h1>Музей<br>космонавтики<em>.</em></h1>
<div class="today"><div><small class="mono">Сегодня</small><b><i class="dot"></i><span data-status></span></b></div><div><small class="mono">С экскурсоводом</small><b data-guide></b></div><div><small class="mono">Идёт сейчас</small><b>{e("Космическая ёлка, до 30 декабря")}</b></div><div>{BUY}</div></div></section>
<section class="sec"><div class="sh"><h2>Афиша</h2><a class="lnk" href="../events.html">Вся афиша →</a></div><div class="ev">{ev}</div></section>
<section class="sec"><div class="sh"><h2>Подлинники</h2><span class="mono">32 экспоната в гиде / <a class="lnk" href="../catalog.html">вся коллекция</a></span></div><div class="cl">{cl}</div></section>
<section class="sec"><div class="sh"><h2>Залы</h2><a class="lnk" href="../map.html">Карта музея →</a></div><div class="hl">{hl}</div></section>
<footer class="ft"><div>{LOGO}<p>{e("Под монументом «Покорителям космоса»")}<br>Проспект Мира, 111</p></div><div><b>Часы</b><p>Вт, Ср, Пт, Вс 10–19<br>Чт, Сб 10–21<br>Пн — выходной</p></div><div><b>Гид в телефоне</b><p><a href="../../app/" class="lnk">Музей в кармане</a></p></div></footer>''')

# ───────── V2 · Экспонат дня ─────────
x = 12
v2css = r'''
body{background:#07080A;color:#E6DFE4}
.hd{position:absolute;inset:0 0 auto 0;z-index:5;background:linear-gradient(#07080Acc,#07080A00);padding-bottom:40px!important;display:flex;align-items:center;gap:32px;padding:18px 32px}
.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.hero{position:relative;height:100vh;min-height:720px;display:grid;grid-template-columns:minmax(420px,38%) 1fr}
.hero .pic{position:relative;overflow:hidden}.hero .pic img{width:100%;height:100%;object-fit:cover;object-position:50% 60%}
.hero .txt{padding:120px 40px 40px 32px;display:flex;flex-direction:column;background:#07080A}
.k{color:#FF4F36;display:flex;gap:10px;align-items:center}.k::before{content:"";width:8px;height:8px;border-radius:50%;background:#FF4F36}
.hero h1{font:300 clamp(54px,5.4vw,92px)/.92 Geist;letter-spacing:-.055em;margin-top:22px}
.lab{margin-top:auto;border-top:1px solid #4A4350}
.lab .row{display:grid;grid-template-columns:120px 1fr;padding:12px 0;border-bottom:1px solid #232027;font-size:15px}.lab .row span:first-child{color:#8A8190}
.nm{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:28px 0}.nm b{display:block;font:300 56px/1 Geist;letter-spacing:-.05em}.nm small{font-size:15px;color:#A399A8;margin-left:4px}.nm span{display:block;color:#8A8190;margin-top:8px}
.acts{display:flex;gap:12px;align-items:center}.gd{display:inline-flex;height:46px;align-items:center;padding:0 18px;background:#E6DFE4;color:#101214;font:500 15px Geist;border-radius:5px}
.now{position:absolute;right:24px;bottom:24px;z-index:4;width:340px;background:rgba(7,8,10,.82);backdrop-filter:blur(12px);border:1px solid #2A262C;padding:18px}
.now .r{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid #2A262C;font-size:14px}.now .r:first-of-type{border:0}.now .r span:first-child{color:#8A8190}
.rail{padding:96px 0 0}.rail .sh{display:flex;justify-content:space-between;align-items:baseline;padding:0 32px;margin-bottom:24px}
.rail h2{font:400 48px/1 Geist;letter-spacing:-.04em}
.strip{display:flex;gap:10px;overflow-x:auto;padding:0 32px 12px;scroll-snap-type:x mandatory}
.strip a{flex:0 0 220px;scroll-snap-align:start;display:flex;flex-direction:column;gap:10px}.strip .im{aspect-ratio:3/4;overflow:hidden;outline:1px solid #2A262C}.strip img{width:100%;height:100%;object-fit:cover}
.strip b{font:400 16px/1.25 Geist}.strip .mono{color:#8A8190}
.evs{padding:120px 32px 0;display:grid;grid-template-columns:1fr 1fr;gap:48px}
.evs h2{font:400 48px/1 Geist;letter-spacing:-.04em;margin-bottom:20px}
.evs a{display:grid;grid-template-columns:96px 1fr;gap:18px;padding:16px 0;border-top:1px solid #2A262C}.evs .im{aspect-ratio:1;overflow:hidden}.evs img{width:100%;height:100%;object-fit:cover}
.evs b{font:400 22px/1.2 Geist;letter-spacing:-.02em}.evs .mono{color:#8A8190;display:block;margin-bottom:6px}
.ft{margin-top:140px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190;display:flex;justify-content:space-between}
@media (max-width:900px){.hero{grid-template-columns:1fr;height:auto}.hero .pic{height:60vh;order:-1}.now{position:static;width:auto;margin:16px}.nv{display:none}.evs{grid-template-columns:1fr}}
'''
inf = INFO[x]
strip = ''.join(f'<a href="../exhibit.html?id={i}"><div class="im"><img src="{st(i)}" alt="" loading="lazy"></div><span class="mono">{e(EX[i]["inv"])}</span><b>{e(EX[i]["title"])}</b></a>' for i in [e_["id"] for e_ in D['exhibits'] if e_["id"] != x][:16])
evs = ''.join(f'<a href="{h}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><div><span class="mono">{e(k)} / {e(dt)}</span><b>{e(t)}</b></div></a>' for k, t, dt, a, img, h in EVENTS)
newsl = ''.join(f'<a href="../news.html" style="grid-template-columns:110px 1fr"><span class="mono" style="padding-top:5px">{dd}</span><div><span class="mono">{k}</span><b>{e(t)}</b></div></a>' for dd, k, t in NEWS)
page(2, 'Экспонат дня', v2css, f'''
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="hero"><div class="txt"><span class="k mono">Экспонат дня</span><h1>{e(EX[x]["title"])}</h1>
<p style="margin-top:22px;color:#B3A9B8;font-size:17px;max-width:44ch">{e(EX[x]["desc"])}</p>
<div class="nm">{''.join(f'<div><b>{e(a)}<small>{e(b)}</small></b><span class="mono">{e(c)}</span></div>' for a, b, c in nums(x))}</div>
<div class="lab"><div class="row"><span class="mono">Инв. №</span><span>{e(EX[x]["inv"])}</span></div><div class="row"><span class="mono">Где</span><span>{e(hall(x))}</span></div></div>
<div class="acts" style="margin-top:22px"><a class="gd" href="../../app/?ex={x}">Открыть в гиде ↗</a><a class="lnk" href="../exhibit.html?id={x}">История экспоната</a></div></div>
<div class="pic"><img src="{st(x)}" alt=""></div>
<aside class="now"><span class="mono" style="color:#8A8190">Сегодня в музее</span><div class="r" style="margin-top:8px"><span>Статус</span><span><i class="dot"></i><span data-status></span></span></div>
<div class="r"><span>Экскурсия</span><span data-guide style="text-align:right"></span></div><div class="r"><span>Идёт</span><span>Космическая ёлка</span></div><div style="margin-top:12px">{BUY}</div></aside></section>
<section class="rail"><div class="sh"><h2>Ещё 31 подлинник</h2><a class="lnk" href="../catalog.html">Вся коллекция →</a></div><div class="strip">{strip}</div></section>
<section class="evs"><div><h2>Афиша</h2>{evs}</div><div><h2>Бортжурнал</h2>{newsl}</div></section>
<footer class="ft mono"><span>Музей космонавтики / Проспект Мира, 111</span><span>Экспонат дня меняется каждый день</span></footer>''')

# ───────── V3 · План визита ─────────
PLANS0 = {'1': ('1 час', [10, 11, 12, 13, 36]), '2': ('2 часа', [10, 11, 12, 13, 14, 24, 36, 21, 15, 26]), '4': ('Весь день', [10, 11, 12, 13, 14, 24, 16, 36, 45, 21, 15, 23, 26, 29, 31, 35, 900])}
PLANS = {k:(n,[i for i in ids if i in EX]) for k,(n,ids) in PLANS0.items()}
TOP=[i for i in TOP if i in EX]
v3css = r'''
body{background:#101214;color:#E6DFE4}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px;border-bottom:1px solid #2A262C}.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.hero{display:grid;grid-template-columns:520px 1fr;min-height:calc(100vh - 71px)}
.pl{padding:40px 32px;border-right:1px solid #2A262C;display:flex;flex-direction:column}
.pl h1{font:300 64px/.95 Geist;letter-spacing:-.05em}.pl .q{margin-top:28px;display:flex;gap:6px}
.pl button{flex:1;height:52px;background:transparent;border:1px solid #4A4350;color:#E6DFE4;font:500 15px Geist;border-radius:5px;cursor:pointer}.pl button.on{background:#E6DFE4;color:#101214;border-color:#E6DFE4}
.rt{list-style:none;margin-top:24px;counter-reset:r;overflow:auto;flex:1}
.rt li{display:grid;grid-template-columns:34px 48px 1fr;gap:14px;align-items:center;padding:10px 0;border-top:1px solid #232027;counter-increment:r}
.rt li::before{content:counter(r,decimal-leading-zero);font:400 11px 'Geist Mono';color:#8A8190}
.rt img{width:48px;height:60px;object-fit:cover}.rt b{font:400 16px/1.25 Geist;display:block}.rt .mono{color:#8A8190}
.st{margin-top:18px;padding-top:16px;border-top:1px solid #4A4350;display:flex;justify-content:space-between;align-items:center;gap:12px}
.map{position:relative;background:#07080A}.map iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.map .lg2{position:absolute;left:24px;top:24px;z-index:2;background:rgba(7,8,10,.8);padding:12px 14px;border:1px solid #2A262C;font-size:14px}
.row3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;padding:96px 32px 0}
.row3>div{background:#16151A;padding:24px;min-height:220px;display:flex;flex-direction:column;gap:10px}.row3 h3{font:400 28px/1.1 Geist;letter-spacing:-.03em}.row3 p{color:#A399A8;font-size:15px}.row3 a{margin-top:auto}
.ev{padding:96px 32px 0}.ev h2{font:400 48px/1 Geist;letter-spacing:-.04em;margin-bottom:24px}.ev .g{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.ev .g a{display:flex;flex-direction:column;gap:10px}.ev .im{aspect-ratio:16/10;overflow:hidden}.ev img{width:100%;height:100%;object-fit:cover}.ev b{font:400 19px/1.2 Geist}.ev .mono{color:#8A8190}
.ft{margin-top:140px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190}
@media (max-width:900px){.hero{grid-template-columns:1fr}.map{height:70vh}.row3,.ev .g{grid-template-columns:1fr}.nv{display:none}}
'''
def plan(k, ids):
    mins = len(ids) * {'1': 12, '2': 12, '4': 15}[k]
    return (f'<div data-plan="{k}"{"" if k == "2" else " hidden"}><ol class="rt">' + ''.join(
        f'<li><img src="{st(i)}" alt="" loading="lazy"><a href="../exhibit.html?id={i}"><b>{e(EX[i]["title"])}</b><span class="mono">{e(EX[i]["hall"].split("·")[0].strip())} / {e(EX[i]["inv"])}</span></a></li>' for i in ids)
        + f'</ol><p class="mono" style="color:#8A8190;margin-top:10px">{len(ids)} экспонатов / маршрут — черновик, сверить с методистами</p></div>')
plans = ''.join(plan(k, ids) for k, (_, ids) in PLANS.items())
ev3 = ''.join(f'<a href="{h}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><span class="mono">{e(k)} / {e(dt)}</span><b>{e(t)}</b></a>' for k, t, dt, a, img, h in EVENTS)
page(3, 'План визита', v3css, f'''
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="hero"><div class="pl"><span class="mono" style="color:#FF4F36"><i class="dot"></i><span data-status></span></span>
<h1 style="margin-top:20px">{e("Сколько у вас времени?")}</h1><div class="q"><button data-route="1">1 час</button><button data-route="2" class="on">2 часа</button><button data-route="4">Весь день</button></div>
{plans}<div class="st"><span style="font-size:14px;color:#A399A8">{e("Маршрут откроется в гиде — с картой и аудио")}</span><a class="buy" href="../../app/" style="background:#E6DFE4;color:#101214"><b>В гид</b><i style="border-color:rgba(16,18,20,.3)">↗</i></a></div></div>
<div class="map"><img src="../assets/6d178f57cc9582727b94a1f9e8bbd9cb.webp" alt="3D-карта этажа" style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;mix-blend-mode:screen"><div class="lg2">{e("3D-карта этажа — живая версия в гиде")}</div><a class="lnk" href="../map.html" style="position:absolute;right:24px;bottom:24px">Карта музея →</a></div></section>
<section class="row3"><div><span class="mono" style="color:#8A8190">Билеты</span><h3>{e("Основная экспозиция и выставки")}</h3><p>{e("Электронный билет на выбранный день.")}</p><a href="../tickets.html">{BUY}</a></div>
<div><span class="mono" style="color:#8A8190">С экскурсоводом</span><h3 data-guide></h3><p>{e("Обзорная — вт–пт в 17:00, «Космос возможностей» — сб, «Навстречу звёздам» — вс.")}</p><a class="lnk" href="../excursions.html">Все экскурсии →</a></div>
<div><span class="mono" style="color:#8A8190">Как добраться</span><h3>{e("м. ВДНХ, у монумента «Покорителям космоса»")}</h3><p>Проспект Мира, 111</p><a class="lnk" href="../visit.html">Визит →</a></div></section>
<section class="ev"><h2>Что ещё идёт</h2><div class="g">{ev3}</div></section>
<footer class="ft mono">Музей космонавтики / главная как план визита</footer>''')

# ───────── V4 · Бортжурнал ─────────
DAY = INFO.get(15, {})
v4css = r'''
body{background:#F2EDE3;color:#2B2520}
.mast{padding:22px 32px 0}.mast .t{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #2B2520;padding-bottom:10px;font:400 12px Plex}
.mast .lg{height:34px;width:auto;color:#2B2520}.mast .lg *{fill:#2B2520}
.mast h1{font:300 clamp(70px,11.6vw,170px)/.86 Geist;letter-spacing:-.065em;text-align:center;padding:18px 0 14px;border-bottom:3px double #2B2520}
.mast .sub{display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #2B2520;font:400 12px Plex;text-transform:uppercase;letter-spacing:.04em}
.paper{display:grid;grid-template-columns:1fr 2fr 1fr;gap:0;padding:0 32px}
.paper>*{padding:22px 22px 0;border-right:1px solid #CFC6B6}.paper>*:first-child{padding-left:0}.paper>*:last-child{border:0;padding-right:0}
.kick{font:400 11px Plex;text-transform:uppercase;letter-spacing:.06em;color:#C2412D;display:block;margin-bottom:10px}
.lead img{width:100%;aspect-ratio:16/10;object-fit:cover;filter:grayscale(.15) contrast(1.05)}.lead h2{font:400 46px/1 Geist;letter-spacing:-.04em;margin:16px 0 12px}
.lead p{font:400 17px/1.6 Plex}.lead p::first-letter{font:400 58px/0.8 Geist;float:left;margin:6px 8px 0 0;color:#C2412D}
.col h3{font:400 24px/1.15 Geist;letter-spacing:-.02em;margin-bottom:8px}.col p,.col li{font:400 14px/1.6 Plex}
.col .box{border:1px solid #2B2520;padding:16px;margin-bottom:22px}.col ul{list-style:none}.col li{padding:7px 0;border-bottom:1px dashed #CFC6B6;display:flex;justify-content:space-between;gap:10px}
.st{display:inline-block;padding:6px;background:#fff;box-shadow:0 2px 6px rgba(43,37,32,.2);transform:rotate(-3deg);margin:6px 0 10px}.st img{width:120px;height:160px;object-fit:cover}
.pm{position:relative}.pm::after{content:"МУЗЕЙ КОСМОНАВТИКИ";position:absolute;right:-10px;top:40px;width:96px;height:96px;border:2px solid #C2412D;border-radius:50%;color:#C2412D;font:400 8px Plex;display:grid;place-items:center;text-align:center;transform:rotate(14deg);opacity:.8;padding:10px}
.news{padding:40px 32px 0}.news .g{display:grid;grid-template-columns:repeat(4,1fr);border-top:3px double #2B2520}
.news .g a{padding:16px 16px 0 0;border-right:1px solid #CFC6B6;margin-right:16px}.news .g a:last-child{border:0}
.news b{font:400 20px/1.2 Geist;display:block;margin-top:6px}
.cta{margin:48px 32px 0;background:#2B2520;color:#F2EDE3;padding:28px 32px;display:flex;justify-content:space-between;align-items:center;gap:20px}
.cta h3{font:400 36px/1 Geist;letter-spacing:-.03em}
.ft{padding:40px 32px;font:400 12px Plex;color:#8A7A6A}
@media (max-width:900px){.paper,.news .g{grid-template-columns:1fr}.paper>*{border:0;padding:22px 0 0}}
'''
newsc = ''.join(f'<a href="../news.html"><span class="kick" style="margin:0">{dd} / {k}</span><b>{e(t)}</b></a>' for dd, k, t in NEWS)
page(4, 'Бортжурнал', v4css, f'''
<header class="mast"><div class="t"><a href="../index.html">{LOGO}</a><span>Москва / Проспект Мира, 111</span>{BUY}</div>
<h1>Бортжурнал</h1><div class="sub"><span data-date></span><span><i class="dot"></i><span data-status></span></span><span>Музей космонавтики</span></div></header>
<section class="paper"><div class="col"><span class="kick">Экспонат номера</span><div class="st"><img src="{st(15)}" alt=""></div>
<h3>{e(EX[15]["title"])}</h3><p>{e(EX[15]["desc"])}</p><p style="margin-top:8px"><a class="lnk" href="../exhibit.html?id=15">{e("Где в музее →")}</a></p>
<p class="mono" style="margin-top:18px;color:#8A7A6A">[в боевой версии — «этот день в истории» по дате]</p></div>
<article class="lead pm"><span class="kick">Новая программа / 14–30 декабря / 6+</span><img src="../assets/art-elka.webp" alt="">
<h2>{e("Космическая ёлка: миссия «Новый год»")}</h2><p>{e("Новогодняя программа по экспозиции музея для детей от 6 лет.")} <span class="mono" style="color:#8A7A6A">[текст анонса — с kosmo-museum.ru]</span></p>
<p style="margin-top:16px"><a class="lnk" href="../sobytie.html?e=elka">Подробнее и запись →</a></p></article>
<div class="col"><div class="box"><span class="kick">Расписание</span><ul><li><span>Вт, Ср, Пт, Вс</span><span>10–19</span></li><li><span>Чт, Сб</span><span>10–21</span></li><li><span>Пн</span><span>выходной</span></li></ul></div>
<div class="box"><span class="kick">С экскурсоводом</span><h3 data-guide style="font-size:19px"></h3><p><a class="lnk" href="../excursions.html">Все экскурсии →</a></p></div>
<span class="kick">Также в номере</span><ul>{''.join(f'<li><a href="{h}">{e(t)}</a><span>{e(dt)}</span></li>' for k, t, dt, a, img, h in EVENTS[1:])}</ul></div></section>
<section class="news"><div class="g">{newsc}</div></section>
<section class="cta"><h3>{e("Гид в телефоне: марка за каждый экспонат")}</h3><a class="buy" href="../../app/" style="background:#F2EDE3;color:#2B2520"><b>Открыть гид</b><i style="border-color:rgba(43,37,32,.35)">↗</i></a></section>
<footer class="ft">Музей космонавтики / главная как газета: каждый день — новый выпуск</footer>''', '')

# ───────── V5 · Табло ─────────
def hkey(i):
    h = EX[i]['hall']
    for k, v in HALLS.items():
        if v['name'].split()[0] in h or (k == 'luna' and 'Луна' in h): return k
    return 'park'
v5css = r"""
body{background:#0B0B0D;color:#E6DFE4}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px}.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.top{display:flex;justify-content:space-between;align-items:flex-end;padding:40px 32px 20px}
.top h1{font:300 clamp(56px,7vw,112px)/.9 Geist;letter-spacing:-.055em}
.clk{font:300 clamp(56px,7vw,112px)/.9 'Geist Mono';letter-spacing:-.04em;color:#E6DFE4}
.brd{margin:0 32px;border-top:1px solid #4A4350}
.brd .r{display:grid;grid-template-columns:200px 1fr 300px 220px;gap:20px;align-items:center;padding:16px 0;border-bottom:1px solid #232027}
.brd .r.h{color:#8A8190;padding:10px 0}
.fl{display:inline-flex;gap:3px}.fl i{font:400 30px/1 'Geist Mono';font-style:normal;background:#1A181E;padding:8px 6px;border-radius:3px;min-width:28px;text-align:center;box-shadow:inset 0 -1px 0 #000, inset 0 1px 0 #2A262C;position:relative}
.fl i::after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:#0B0B0D}
.brd b{font:400 24px/1.2 Geist;letter-spacing:-.02em}.brd .w{color:#A399A8;font-size:15px}
.ss{font:400 12px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;display:inline-flex;align-items:center;gap:8px}
.ss.on::before{content:"";width:8px;height:8px;border-radius:50%;background:#3DDC84;animation:pl 1.6s infinite}@keyframes pl{50%{opacity:.3}}
.ss.off{color:#8A8190}
.bot{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;padding:64px 32px 0}
.bot a{background:#16151A;padding:22px;display:flex;flex-direction:column;gap:10px;min-height:180px}.bot h3{font:400 26px/1.15 Geist;letter-spacing:-.03em}.bot p{color:#A399A8;font-size:15px}
.ft{margin-top:120px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190}
@media (max-width:900px){.nv{display:none}.top{flex-direction:column;align-items:flex-start;gap:16px}.brd .r{grid-template-columns:1fr;gap:6px}.brd .r.h{display:none}.bot{grid-template-columns:1fr}}
"""
def flap(t): return '<span class="fl">' + ''.join(f'<i>{c}</i>' for c in t) + '</span>'
ROWS = [('10:00', 'Музей открывается', 'Вестибюль / кассы', '<span class="ss" data-open></span>'),
        ('17:00', '<span data-guide></span>', 'Сбор у касс [уточнить]', '<span class="ss" data-gst></span>'),
        ('ВЕСЬ ДЕНЬ', e('Космическая ёлка: миссия «Новый год»'), '14–30 декабря / 6+', '<span class="ss on">Идёт</span>'),
        ('ВЕСЬ ДЕНЬ', e('«Звезда Гая Северина»'), 'Выставка / до 7 февраля', '<span class="ss on">Идёт</span>'),
        ('СЕАНСЫ', e('«Гайя Генезис»'), 'Планетарий / до 31 декабря / 12+', '<span class="ss off">Расписание на странице</span>'),
        ('12.01', e('120 лет Сергею Королёву'), 'Памятная дата', '<span class="ss off">Скоро</span>')]
rows = ''.join(f'<div class="r"><span>{flap(t) if len(t) <= 5 else f"<span class=mono>{t}</span>"}</span><b>{w}</b><span class="w">{g}</span><span>{s_}</span></div>' for t, w, g, s_ in ROWS)
page(5, 'Табло', v5css, f"""
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="top"><div><span class="mono" style="color:#8A8190" data-date></span><h1 style="margin-top:14px">Сегодня<br>в музее</h1></div><div class="clk" data-clock>--:--</div></section>
<div class="brd"><div class="r h mono"><span>Время</span><span>Что</span><span>Где</span><span>Статус</span></div>{rows}</div>
<section class="bot"><a href="../tickets.html"><span class="mono" style="color:#8A8190">Билеты</span><h3>{e("Купить на сегодня или другой день")}</h3><p>{e("Электронный билет на выбранный день.")}</p></a>
<a href="../map.html"><span class="mono" style="color:#8A8190">Карта</span><h3>{e("Два этажа и космический парк")}</h3><p>{e("Где какой зал и что в нём.")}</p></a>
<a href="../../app/"><span class="mono" style="color:#8A8190">Гид</span><h3>{e("Музей в кармане")}</h3><p>{e("Аудиорассказы и марка за каждый экспонат.")}</p></a></section>
<footer class="ft mono">Главная как табло: всё, что происходит сегодня, одним списком</footer>
<script>(()=>{{const t=()=>{{const n=new Date(new Date().toLocaleString('en-US',{{timeZone:'Europe/Moscow'}}));document.querySelector('[data-clock]').textContent=String(n.getHours()).padStart(2,'0')+':'+String(n.getMinutes()).padStart(2,'0');
const d=n.getDay(),h=n.getHours()+n.getMinutes()/60,c={{1:0,4:21,6:21}}[d]??19;const o=document.querySelector('[data-open]'),g=document.querySelector('[data-gst]');
if(!c){{o.textContent='Сегодня выходной';o.className='ss off'}}else if(h<10){{o.textContent='Откроется';o.className='ss off'}}else if(h<c){{o.textContent='Открыто до '+c+':00';o.className='ss on'}}else{{o.textContent='Закрыто';o.className='ss off'}}
if(!c||d===1){{g.textContent='—';g.className='ss off'}}else if(h<16.75){{g.textContent='По расписанию';g.className='ss off'}}else if(h<17){{g.textContent='Посадка';g.className='ss on'}}else{{g.textContent='Ушла';g.className='ss off'}}}};t();setInterval(t,20000)}})()</script>""")

# ───────── V6 · Разрез здания ─────────
by = {}
for x_ in D['exhibits']: by.setdefault(hkey(x_['id']), []).append(x_['id'])
v6css = r"""
body{background:#101214;color:#E6DFE4}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px}.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.hero{display:grid;grid-template-columns:400px 1fr;gap:32px;padding:32px 32px 0}
.hero h1{font:300 76px/.92 Geist;letter-spacing:-.055em}.hero .l p{color:#A399A8;margin-top:18px;max-width:32ch}
.sect{display:flex;flex-direction:column;gap:10px}
.fl6{display:flex;gap:6px;height:230px}.fl6 .lab{writing-mode:vertical-rl;transform:rotate(180deg);color:#8A8190;width:20px}
.fl6 a{position:relative;flex:var(--w,1);background:var(--c);color:#141216;padding:14px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;transition:flex .4s}
.fl6 a:hover{flex:calc(var(--w,1) * 1.8)}
.fl6 a b{font:400 21px/1.1 Geist;letter-spacing:-.02em;max-width:14ch;position:relative;z-index:2}
.fl6 a .n{font:400 11px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;position:relative;z-index:2}
.fl6 .th{position:absolute;right:10px;bottom:10px;display:flex;gap:4px;opacity:0;transform:translateY(8px);transition:.3s}.fl6 a:hover .th{opacity:1;transform:none}
.fl6 .th img{width:46px;height:60px;object-fit:cover;outline:2px solid rgba(255,255,255,.6)}
.gr{height:2px;background:#4A4350;margin:2px 0 2px 26px}
.st6{margin-top:28px;display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.ev{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:96px 32px 0}.ev a{display:flex;flex-direction:column;gap:10px}.ev .im{aspect-ratio:16/10;overflow:hidden}.ev img{width:100%;height:100%;object-fit:cover}.ev b{font:400 19px/1.2 Geist}.ev .mono{color:#8A8190}
.ft{margin-top:120px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190}
@media (max-width:900px){.nv{display:none}.hero{grid-template-columns:1fr}.hero h1{font-size:52px}.fl6{flex-direction:column;height:auto}.fl6 a{min-height:90px}.fl6 .lab{writing-mode:initial;transform:none}.ev{grid-template-columns:1fr}}
"""
def floor(f, title):
    out = f'<div class="fl6"><span class="lab mono">{title}</span>'
    for k, v in HALLS.items():
        if v['floor'] != f: continue
        ids = by.get(k, [])
        w = max(1.6, len(ids) ** .5)
        out += (f'<a href="../zal.html?h={k}" style="--c:{v["color"]};--w:{w:.2f}"><span class="n">{len(ids) and str(len(ids)) + " в гиде" or e(v["desc"].split(",")[0])}</span><b>{e(v["name"])}</b>'
                f'<span class="th">{"".join(f"<img src={chr(34)}{st(i)}{chr(34)} alt=>" for i in ids[:3])}</span></a>')
    return out + '</div>'
ev6 = ''.join(f'<a href="{h}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><span class="mono">{e(k)} / {e(dt)}</span><b>{e(t)}</b></a>' for k, t, dt, a, img, h in EVENTS)
page(6, 'Разрез здания', v6css, f"""
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="hero"><div class="l"><span class="mono" style="color:#8A8190">Под монументом «Покорителям космоса»</span><h1 style="margin-top:18px">{e("Два этажа космоса")}</h1>
<p>{e("Девять пространств — от первого спутника до космического парка. Наведите на зал, чтобы увидеть, что в нём.")}</p>
<div class="st6"><span><i class="dot"></i><span data-status></span></span>{BUY}</div></div>
<div class="sect">{floor("upper", "Верхний этаж")}<div class="gr"></div>{floor("lower", "Нижний этаж")}</div></section>
<section class="ev">{ev6}</section>
<footer class="ft mono">Главная как разрез здания: залы в цветах карты из гида</footer>""")

# ───────── V7 · Вопрос ─────────
idx = json.dumps([{'id': x_['id'], 't': x_['title'], 's': x_['short'], 'h': x_['hall'].replace(' · ', ' / ')} for x_ in D['exhibits']], ensure_ascii=False)
v7css = r"""
body{background:#101214;color:#E6DFE4}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px}.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.q{padding:10vh 32px 0;max-width:1200px}
.q label{color:#8A8190}
.q input{display:block;width:100%;margin-top:18px;background:none;border:0;border-bottom:2px solid #E6DFE4;color:#E6DFE4;font:300 clamp(44px,6vw,96px)/1.1 Geist;letter-spacing:-.05em;padding:0 0 14px;outline:none}
.q input::placeholder{color:#4A4350}
.res{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-top:22px;min-height:20px}
.res a{display:flex;flex-direction:column;gap:6px}.res img{aspect-ratio:3/4;width:100%;object-fit:cover}.res b{font:400 14px/1.25 Geist}.res .mono{color:#8A8190;font-size:10px}
.ans{margin:48px 32px 0;border-top:1px solid #4A4350}
.ans a{display:grid;grid-template-columns:1fr 1fr 40px;gap:24px;padding:22px 0;border-bottom:1px solid #232027;align-items:baseline}
.ans a:hover .qq{color:#E6DFE4}.ans .qq{font:400 30px/1.15 Geist;letter-spacing:-.03em;color:#A399A8;transition:color .2s}.ans .aa{font-size:18px}
.ft{margin-top:120px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190}
@media (max-width:900px){.nv{display:none}.ans a{grid-template-columns:1fr}.ans .qq{font-size:24px}}
"""
QA = [('Открыто сегодня?', '<i class="dot"></i><span data-status></span>', '../visit.html'),
      ('Сколько стоят билеты?', e('Взрослые, льготные и семейные — на странице билетов') + ' <span class="mono" style="color:#8A8190">[цены сверить]</span>', '../tickets.html'),
      ('Как добраться?', e('м. ВДНХ, проспект Мира, 111 — под монументом «Покорителям космоса»'), '../visit.html'),
      ('Есть экскурсия сегодня?', '<span data-guide></span>', '../excursions.html'),
      ('Куда с детьми?', e('Космическая ёлка до 30 декабря и программы для детей'), '../deti.html'),
      ('Где «Восток» Гагарина?', e('Зал 1 / Утро космической эры, верхний этаж'), '../exhibit.html?id=12')]
ans = ''.join(f'<a href="{h}"><span class="qq">{e(q)}</span><span class="aa">{a}</span><span>→</span></a>' for q, a, h in QA)
page(7, 'Вопрос', v7css, f"""
<header class="hd">{LOGO}{NAV}{BUY}</header>
<section class="q"><label class="mono" for="qi">Музей космонавтики / спросите или найдите экспонат</label>
<input id="qi" placeholder="Что хотите увидеть?" autocomplete="off"><div class="res" id="rs"></div></section>
<section class="ans">{ans}</section>
<footer class="ft mono">Главная как вопрос: частые вопросы посетителя и поиск по 32 подлинникам</footer>
<script>(()=>{{const X={idx},rs=document.getElementById('rs'),q=document.getElementById('qi');
const P=['Что хотите увидеть?','Например: Луноход','Например: Белка и Стрелка','Например: Мир'];let k=0;setInterval(()=>{{if(!q.value&&document.activeElement!==q)q.placeholder=P[++k%P.length]}},2600);
q.addEventListener('input',()=>{{const v=q.value.trim().toLowerCase();rs.innerHTML=!v?'':X.filter(x=>(x.t+' '+x.s+' '+x.h).toLowerCase().includes(v)).slice(0,8).map(x=>`<a href="../exhibit.html?id=${{x.id}}"><img src="../../app/g/stamps/${{x.id}}.webp" alt=""><b>${{x.t}}</b><span class="mono">${{x.h}}</span></a>`).join('')||'<span class="mono" style="color:#8A8190">Не нашли — посмотрите всю коллекцию</span>'}})}})()</script>""")

# ───────── V8 · Стена подлинников ─────────
wall_ids = [x_['id'] for x_ in D['exhibits']]
v8css = r"""
body{background:#07080A;color:#E6DFE4}
.hd{position:absolute;inset:0 0 auto 0;z-index:5;display:flex;align-items:center;gap:32px;padding:18px 32px;background:linear-gradient(#07080Aee,#07080A00);padding-bottom:40px}
.hd .lg{height:34px;width:auto}.hd .lg *{fill:#E6DFE4}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}
.wall{position:relative;height:100vh;min-height:700px;display:grid;grid-template-columns:repeat(8,1fr);grid-auto-rows:25vh;gap:2px;overflow:hidden}
.wall a{position:relative;overflow:hidden}.wall img{width:100%;height:100%;object-fit:cover;filter:grayscale(.85) brightness(.55);transition:filter .4s,transform .6s}
.wall a:hover img{filter:none;transform:scale(1.04)}.wall a span{position:absolute;left:8px;bottom:8px;font:400 11px 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;opacity:0;transition:.3s;background:#07080Acc;padding:4px 6px}.wall a:hover span{opacity:1}
.band{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);z-index:4;background:#07080A;padding:28px 32px;display:grid;grid-template-columns:1fr auto;gap:24px;align-items:end;pointer-events:none}
.band *{pointer-events:auto}.band h1{font:300 clamp(48px,6.4vw,104px)/.92 Geist;letter-spacing:-.055em}.band p{color:#A399A8;margin-top:12px}
.band .r{display:flex;flex-direction:column;align-items:flex-end;gap:12px}
.ev{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;padding:96px 32px 0}.ev a{display:flex;flex-direction:column;gap:10px}.ev .im{aspect-ratio:16/10;overflow:hidden}.ev img{width:100%;height:100%;object-fit:cover}.ev b{font:400 19px/1.2 Geist}.ev .mono{color:#8A8190}
.ft{margin-top:120px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190}
@media (max-width:900px){.nv{display:none}.wall{grid-template-columns:repeat(4,1fr);grid-auto-rows:16vh}.band{grid-template-columns:1fr}.band .r{align-items:flex-start}.ev{grid-template-columns:1fr}}
"""
wall = ''.join(f'<a href="../exhibit.html?id={i}"><img src="../../app/thumbs/gen/{i}.webp" alt="" loading="lazy"><span>{e(EX[i]["short"])}</span></a>' for i in wall_ids)
page(8, 'Стена экспонатов', v8css, f"""
<header class="hd">{LOGO}{NAV}</header>
<section class="wall">{wall}<div class="band"><div><span class="mono" style="color:#8A8190">Музей космонавтики / Москва, ВДНХ</span><h1 style="margin-top:12px">{e("32 экспоната, о которых расскажет гид")}</h1><p>{e("Наведите на любой, чтобы увидеть его в цвете, нажмите — чтобы узнать историю.")}</p></div>
<div class="r"><span><i class="dot"></i><span data-status></span></span>{BUY}</div></div></section>
<section class="ev">{ev6}</section>
<footer class="ft mono">Главная как стена: вся коллекция гида на первом экране</footer>""")

# ───────── доска ─────────
V = [(1, 'Белый зал', 'Светлая основа, гигантское имя музея, строка «сегодня», афиша и подлинники на серых плашках. Тёмное только в подвале.'),
     (2, 'Экспонат дня', 'Первый экран отдан одному подлиннику: кадр во всю высоту, этикетка, цифры, «Открыть в гиде». Статус дня — плашкой поверх.'),
     (3, 'План визита', '«Сколько у вас времени?» — маршрут на 1 час, 2 часа или весь день, рядом 3D-карта этажа. Главная как планировщик.'),
     (4, 'Бортжурнал', 'Главная как газета: шапка с датой выпуска, «этот день в истории», передовица-событие, расписание колонкой.'),
     (5, 'Табло', 'Сегодня в музее как табло вокзала: живые часы, перекидные цифры, строки «время / что / где / статус».'),
     (6, 'Разрез здания', 'Два этажа как цветные полосы залов в цветах карты гида. Наведение раскрывает зал и показывает его экспонаты.'),
     (7, 'Вопрос', 'Огромное поле «Что хотите увидеть?» с поиском по 32 экспонатам и готовые ответы на частые вопросы.'),
     (10, '108 минут', 'Первый экран — 3D-полёт «Востока-1»: листаешь, и ракета уходит с Байконура, облетает Землю и возвращается шаром в первый зал. Дальше обычная главная.'),
     (9, 'Пуск', 'Главная на айдентике «Пуск»: свой шрифт, телеметрия, отсчёт до закрытия, штемпель с сегодняшней датой, табло дня, разрез здания. Лучшее из 5 и 6.'),
     (8, 'Стена экспонатов', 'Весь первый экран — стена из 32 экспонатов в сером, наведение оживляет кадр. Поверх — одна полоса с именем и билетом.')]
board = ''.join(f'<a href="home-v{n}.html"><img src="../assets/system/home-v{n}.webp" alt="" loading="lazy"><span class="mono">Версия {n}</span><b>{t}</b><p>{e(d)}</p></a>' for n, t, d in V)
open('concepts/home-versions.html', 'w', encoding='utf-8').write(f'''<!doctype html><html lang="ru" data-resp="1"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Главная — другие версии</title><meta name="robots" content="noindex">
<style>{BASE}body{{background:#101214;color:#E6DFE4}}.w{{padding:56px 32px}}h1{{font:300 72px/.95 Geist;letter-spacing:-.05em}}.lead{{color:#A399A8;max-width:60ch;margin-top:18px;font-size:18px}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:48px}}.g a{{display:flex;flex-direction:column;gap:10px}}.g img{{width:100%;aspect-ratio:16/10;object-fit:cover;object-position:0 0;border:1px solid #2A262C}}
.g b{{font:400 30px Geist;letter-spacing:-.03em}}.g p{{color:#A399A8}}.g .mono{{color:#FF4F36}}@media(max-width:800px){{.g{{grid-template-columns:1fr}}}}</style></head>
<body><div class="w"><a class="mono" href="../index.html">← текущая главная</a><h1 style="margin-top:28px">Главная — десять идей</h1>
<p class="lead"><a class="lnk" style="color:#E6DFE4" href="identity.html">Айдентика «Пуск» — шрифт и приёмы →</a><br><br>{e("Те же данные и та же система, другой ответ на вопрос «что главное на первом экране». Текущая версия — афиша марками и главы по задачам — остаётся основной.")}</p>
<div class="g">{board}</div></div></body></html>''')
print('ok')
