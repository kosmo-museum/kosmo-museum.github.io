"""Айдентика «Пуск»: concepts/identity.html (шрифт + приёмы + носители) и concepts/home-v9.html (главная на этих приёмах).
Данные — те же, что на сайте. python3 _tools/identity.py"""
import json, os, re, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
NB = '\u00a0'
D = json.load(open('../site/data/exhibits.json', encoding='utf-8'))
EX = {x['id']: x for x in D['exhibits']}
HALLS = D['halls']
LOGO = re.search(r'<svg[^>]*viewbox="0 -1 160 40".*?</svg>', open('deti.html', encoding='utf-8').read(), re.S).group(0)
LOGO = re.sub(r'style="[^"]*"', '', LOGO, count=1).replace('<svg', '<svg class="lg"', 1)
VOSTOK = next(i for i, x in EX.items() if 'Восток' in x['title'])

def nb(t):
    t = re.sub(r'(?<![\wА-Яа-яЁё])([А-Яа-яЁё]{1,2}) ', lambda m: m.group(1) + NB, t)
    return t.replace(' — ', NB + '— ')
def e(t): return html.escape(nb(t), quote=False)
def st(i): return f'../../app/g/stamps/{i}.webp'

def hkey(i):
    h = EX[i]['hall']
    if 'Луна' in h: return 'luna'
    for k, v in HALLS.items():
        if v['name'].split()[0] in h: return k
    return 'park'
BY = {}
for x in D['exhibits']: BY.setdefault(hkey(x['id']), []).append(x['id'])

EVENTS = [('Новая программа', 'Космическая ёлка: миссия «Новый год»', '2026-12-14', '2026-12-30', '6+', '../assets/art-elka.webp', '../sobytie.html?e=elka'),
          ('Планетарий', '«Гайя Генезис»', '', '2026-12-31', '12+', '../assets/art-planetarium.webp', '../event.html'),
          ('Выставка', '«Звезда Гая Северина»', '', '2027-02-07', '', st(14), '../sobytie.html?e=severin'),
          ('Памятная дата', '120 лет со дня рождения Сергея Королёва', '2027-01-12', '', '', st(VOSTOK), '../sobytie.html?e=korolev-120')]

BASE = r'''
@font-face{font-family:Pusk;src:url(../assets/fonts/pusk.woff2) format('woff2')}
@font-face{font-family:Geist;src:url(../assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}
@font-face{font-family:'Geist Mono';src:url(../assets/48b37551829e74e3acf3937d85c061c8.ttf) format('truetype');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
:root{--bg:#101214;--bd:#16151A;--ln:#4A4350;--tx:#E6DFE4;--t2:#A399A8;--ac:#FF4F36;--pm:#C2412D;--paper:#F2EDE3;--ink:#2B2520}
body{background:var(--bg);color:var(--tx);font:400 16px/1.5 Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
.p{font-family:Pusk,'Geist Mono',monospace;font-weight:400;letter-spacing:.02em;text-transform:uppercase}
.mono{font:400 11px 'Geist Mono',monospace;letter-spacing:.07em;text-transform:uppercase}
.buy{display:inline-flex;align-items:stretch;height:46px;background:var(--ac);color:#fff;font:500 15px Geist;border-radius:5px;overflow:hidden;white-space:nowrap}
.buy b{display:flex;align-items:center;padding:0 16px;font-weight:500}.buy i{display:grid;place-items:center;width:44px;border-left:1.5px dashed rgba(16,18,20,.4);font-style:normal}
.lnk{border-bottom:1px solid currentColor;padding-bottom:2px}
.dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#3DDC84;margin-right:8px;vertical-align:1px}
.hd{display:flex;align-items:center;gap:32px;padding:18px 32px}.hd .lg{height:34px;width:auto}.hd .lg *{fill:var(--tx)}.nv{display:flex;gap:26px;font-size:15px;margin-left:auto}.nv a:hover{color:#fff}
.vtag{position:fixed;left:16px;bottom:16px;z-index:50;font:400 11px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;background:#141216;color:var(--tx);padding:9px 12px;border-radius:4px;border:1px solid #2A262C}.vtag a{color:var(--ac);margin-left:10px}
/* телеметрия */
.tm{display:flex;border-top:1px solid var(--ln);border-bottom:1px solid var(--ln);overflow:hidden}
.tm>div{flex:1;padding:10px 16px;border-right:1px solid #232027;min-width:0}.tm>div:last-child{border:0}
.tm small{display:block;font:400 10px 'Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#8A8190}
.tm b{display:block;font:400 22px/1.2 Pusk;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-top:4px}
/* штемпель */
.pmk{position:absolute;width:190px;height:190px;color:var(--pm);mix-blend-mode:multiply;transform:rotate(-14deg);pointer-events:none}
.pmk text{font-family:Pusk;fill:currentColor}
.stampwrap{position:relative;display:inline-block;background:#fff;padding:12px 12px 34px;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.stampwrap::before{content:"";position:absolute;inset:-6px;background:radial-gradient(circle,transparent 4px,#fff 4.5px) -6px -6px/12px 12px;z-index:-1}
.stampwrap img{width:100%;aspect-ratio:3/4;object-fit:cover}
.stampwrap .cap{position:absolute;left:12px;right:12px;bottom:8px;display:flex;justify-content:space-between;color:var(--ink);font:400 13px Pusk;letter-spacing:.04em}
/* орбиты */
.orb{display:block;width:100%;height:80px;color:var(--ln)}
@media (max-width:900px){.nv{display:none}.tm b{font-size:18px}.tm{flex-wrap:wrap}.tm>div{flex:1 1 50%;border-bottom:1px solid #232027}}
'''
JS = r'''<script>(() => {
  const MSK = () => new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Moscow' }));
  const M = ['января','февраля','марта','апреля','мая','июня','июля','августа','сентября','октября','ноября','декабря'];
  const MS = ['ЯНВ','ФЕВ','МАР','АПР','МАЙ','ИЮН','ИЮЛ','АВГ','СЕН','ОКТ','НОЯ','ДЕК'];
  const p2 = (n) => String(n).padStart(2, '0');
  const CLOSE = { 0: 19, 1: 0, 2: 19, 3: 19, 4: 21, 5: 19, 6: 21 };
  const G = { 2: 'Обзорная', 3: 'Обзорная', 4: 'Обзорная', 5: 'Обзорная', 6: '«Космос возможностей»', 0: '«Навстречу звёздам»' };
  function nextOpen(n) { for (let k = 0; k < 8; k++) { const d = new Date(n); d.setDate(d.getDate() + k); d.setHours(10, 0, 0, 0); if (CLOSE[d.getDay()] && d > n) return d; } }
  function tick() {
    const n = MSK(), d = n.getDay(), h = n.getHours() + n.getMinutes() / 60, c = CLOSE[d], open = c && h >= 10 && h < c;
    let target, label;
    if (open) { target = new Date(n); target.setHours(c, 0, 0, 0); label = 'До закрытия'; } else { target = nextOpen(n); label = 'До открытия'; }
    const s = Math.max(0, Math.floor((target - n) / 1000));
    const T = p2(Math.floor(s / 3600)) + ':' + p2(Math.floor(s % 3600 / 60)) + ':' + p2(s % 60);
    document.querySelectorAll('[data-cd]').forEach((x) => x.textContent = 'Т−' + T);
    document.querySelectorAll('[data-cdl]').forEach((x) => x.textContent = label);
    document.querySelectorAll('[data-st]').forEach((x) => x.textContent = !c ? 'Выходной' : open ? 'Открыто' : 'Закрыто');
    document.querySelectorAll('[data-hours]').forEach((x) => x.textContent = c ? '10:00–' + c + ':00' : 'Завтра с 10:00');
    document.querySelectorAll('[data-guide]').forEach((x) => x.textContent = G[d] ? G[d] + (h < 17 ? ' / 17:00' : ' / прошла') : 'Сегодня нет');
    const WD = ['в воскресенье','в понедельник','во вторник','в среду','в четверг','в пятницу','в субботу'], no = nextOpen(n), tm = no && Math.round((new Date(no).setHours(0,0,0,0) - new Date(n).setHours(0,0,0,0)) / 864e5) === 1;
    document.querySelectorAll('[data-open]').forEach((x) => x.textContent = open ? 'Музей открыт до ' + c + ':00' : c && h < 10 ? 'Музей открывается' : 'Откроемся ' + (tm ? 'завтра' : WD[no.getDay()]));
    document.querySelectorAll('[data-gst]').forEach((x) => { x.textContent = h < 17 ? 'Сегодня' : 'Прошла'; x.closest('.r').hidden = !G[d]; });
    document.querySelectorAll('.dot').forEach((x) => x.style.background = open ? '#3DDC84' : '#8A8190');
    const days = Math.floor((Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()) - Date.UTC(1961, 3, 12)) / 864e5);
    document.querySelectorAll('[data-days]').forEach((x) => x.textContent = days.toLocaleString('ru-RU').replace(/\s/g, ' '));
    document.querySelectorAll('[data-today]').forEach((x) => x.textContent = p2(n.getDate()) + '.' + p2(n.getMonth() + 1) + '.' + n.getFullYear());
    document.querySelectorAll('[data-todayw]').forEach((x) => x.textContent = n.getDate() + '\u00a0' + M[n.getMonth()]);
    document.querySelectorAll('[data-pm]').forEach((x) => x.textContent = p2(n.getDate()) + ' ' + MS[n.getMonth()] + ' ' + String(n.getFullYear()).slice(2));
    document.querySelectorAll('[data-until]').forEach((x) => { const t = new Date(x.dataset.until + 'T23:59:59'); const dd = Math.ceil((t - n) / 864e5);
      x.textContent = dd < 0 ? 'Завершено' : dd === 0 ? 'Последний день' : 'Ещё ' + dd + ' ' + (dd % 10 === 1 && dd % 100 !== 11 ? 'день' : [2,3,4].includes(dd % 10) && ![12,13,14].includes(dd % 100) ? 'дня' : 'дней'); });
    document.querySelectorAll('[data-from]').forEach((x) => { const t = new Date(x.dataset.from + 'T00:00:00'); const dd = Math.ceil((t - n) / 864e5);
      x.textContent = dd > 0 ? 'Т−' + dd + ' ' + (dd % 10 === 1 && dd % 100 !== 11 ? 'день' : [2,3,4].includes(dd % 10) && ![12,13,14].includes(dd % 100) ? 'дня' : 'дней') : 'Идёт'; });
  }
  tick(); setInterval(tick, 1000);
})();</script>'''

def postmark(cls='pmk', style=''):
    return (f'<svg class="{cls}" style="{style}" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="pmc" d="M100,100 m-72,0 a72,72 0 1,1 144,0 a72,72 0 1,1 -144,0"/></defs>'
            '<circle cx="100" cy="100" r="92" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="100" cy="100" r="60" fill="none" stroke="currentColor" stroke-width="2"/>'
            '<text font-size="15" letter-spacing="3"><textPath href="#pmc">МУЗЕЙ КОСМОНАВТИКИ / МОСКВА / ВДНХ /</textPath></text>'
            '<text x="100" y="104" font-size="19" text-anchor="middle" data-pm>21 ДЕК 26</text><line x1="62" y1="116" x2="138" y2="116" stroke="currentColor" stroke-width="1.5"/><text x="100" y="134" font-size="10" text-anchor="middle" letter-spacing="2">ВДНХ</text>'
            '<g stroke="currentColor" stroke-width="3">' + ''.join(f'<line x1="200" y1="{70+i*15}" x2="320" y2="{70+i*15}"/>' for i in range(5)) + '</g></svg>')

def orbit(h=80):
    return (f'<svg class="orb" viewBox="0 0 1200 {h}" preserveAspectRatio="none" aria-hidden="true"><ellipse cx="600" cy="{h/2}" rx="598" ry="{h/2-4}" fill="none" stroke="currentColor" stroke-dasharray="2 8"/>'
            f'<circle cx="1050" cy="{h/2 - (h/2-4)*0.82:.1f}" r="4" fill="#E6DFE4"/></svg>')

NAV = '<nav class="nv"><a href="../visit.html">Визит</a><a href="../events.html">Афиша</a><a href="../excursions.html">Экскурсии</a><a href="../catalog.html">Коллекция</a><a href="../history.html">Музей</a></nav>'
BUY = '<a class="buy" href="../tickets.html"><b>Купить билет</b><i>→</i></a>'
TELEM = ('<div class="tm"><div><small>Статус</small><b><i class="dot"></i><span data-st></span></b></div><div><small>Сегодня</small><b data-hours></b></div>'
         '<div><small data-cdl>До закрытия</small><b data-cd>Т−00:00:00</b></div><div><small>Экскурсия</small><b data-guide></b></div>'
         '<div><small>Дней с полёта Гагарина</small><b data-days></b></div></div>')

def page(fn, title, css, body):
    open(fn, 'w', encoding='utf-8').write(
        f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title>'
        f'<meta name="robots" content="noindex"><style>{BASE}{css}</style></head><body>{body}{JS}</body></html>')

# ═════════ Страница айдентики ═════════
_hl=[(k,v) for k,v in HALLS.items() if k not in ('vest','kino')]
ORBDOTS=''
for n,(k,v) in enumerate(_hl):
    import math
    t=math.pi*(1+2*n/len(_hl))
    x=600+560*math.cos(t); y=110-80*math.sin(t)
    on=n==0
    ORBDOTS+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{9 if on else 6}" fill="{v['color'] if not on else '#E6DFE4'}"/>'
    ORBDOTS+=f'<text x="{x+(16 if on else 0):.0f}" y="{y-18:.0f}" text-anchor="{'start' if on else 'middle'}" font-family="Pusk" font-size="16" fill="{'#E6DFE4' if on else '#8A8190'}">{'ВЫ ЗДЕСЬ / ' if on else ''}{n+1}</text>'

ALPHA = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
idcss = r'''
.w{padding:0 32px}.sec{padding:110px 32px 0}
.sh{display:grid;grid-template-columns:80px 1fr 1.1fr;gap:24px;border-top:1px solid var(--ln);padding-top:14px;margin-bottom:36px}
.sh .n{font:400 28px Pusk;color:#8A8190}.sh h2{font:300 46px/1 Geist;letter-spacing:-.04em}.sh p{color:var(--t2);max-width:52ch}
.cover{padding:48px 32px 0}.cover h1{font:400 clamp(70px,11vw,170px)/.9 Pusk;letter-spacing:.01em;margin:20px 0 26px}
.cover .lead{display:grid;grid-template-columns:1fr 1fr;gap:32px;margin-top:28px;color:var(--t2);font-size:18px}
.al{font:400 64px/1.18 Pusk;letter-spacing:.04em;word-break:break-all}
.gl{display:grid;grid-template-columns:repeat(6,1fr);gap:1px;background:#2A262C;border:1px solid #2A262C;margin-top:28px}
.gl div{background:var(--bg);aspect-ratio:1;display:grid;place-items:center;font:400 96px/1 Pusk;position:relative;
  background-image:linear-gradient(#1d1b21 1px,transparent 1px),linear-gradient(90deg,#1d1b21 1px,transparent 1px);background-size:12.5% 12.5%;background-position:center}
.gl div small{position:absolute;left:8px;top:6px;font:400 10px 'Geist Mono';color:#6B6270}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.card{background:var(--bd);padding:26px;position:relative;overflow:hidden}
.card .k{color:#8A8190;margin-bottom:14px;display:block}
.big-cd{font:400 clamp(64px,9vw,140px)/1 Pusk;letter-spacing:.01em}
.rule{color:var(--t2);font-size:15px;margin-top:14px;max-width:48ch}
.use{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:12px}
/* билет */
.tkt{display:grid;grid-template-columns:1fr 120px;background:var(--paper);color:var(--ink);min-height:300px}
.tkt .m{padding:22px;display:flex;flex-direction:column;gap:6px;border-right:2px dashed #CFC6B6;position:relative}
.tkt .m h4{font:400 34px/1 Pusk;letter-spacing:.02em}.tkt .r{padding:18px 14px;display:flex;flex-direction:column;justify-content:space-between;align-items:center}
.tkt .bars{width:100%;height:110px;background:repeating-linear-gradient(90deg,var(--ink) 0 2px,transparent 2px 4px,var(--ink) 4px 5px,transparent 5px 9px)}
.tkt .f{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:auto;border-top:1px solid #CFC6B6;padding-top:10px}
.tkt .f small{display:block;font:400 9px 'Geist Mono';letter-spacing:.08em;color:#8A7A6A}.tkt .f b{font:400 20px Pusk}
/* табличка */
.lab{background:#F4F4F3;color:#141216;padding:22px;display:flex;flex-direction:column;gap:10px;min-height:300px}
.lab .inv{font:400 15px Pusk;letter-spacing:.06em;display:flex;justify-content:space-between;border-bottom:1px solid #141216;padding-bottom:8px}
.lab h4{font:300 30px/1.05 Geist;letter-spacing:-.03em}.lab p{font-size:14px;color:#4A4350}
.lab .num{display:flex;gap:18px;margin-top:auto}.lab .num b{display:block;font:400 34px/1 Pusk}.lab .num span{font:400 10px 'Geist Mono';text-transform:uppercase;color:#6B6270}
/* указатель */
.sign{background:#1C1A20;padding:22px;display:flex;flex-direction:column;gap:0;min-height:300px}
.sign a{display:grid;grid-template-columns:56px 1fr 40px;align-items:center;gap:10px;padding:14px 0;border-bottom:1px solid #2A262C}
.sign .no{font:400 40px/1 Pusk}.sign b{font:400 18px/1.15 Geist}.sign .ar{font:400 34px Pusk;text-align:right}
.sign .sw{width:100%;height:6px;margin-top:4px}
/* пост */
.post{aspect-ratio:4/5;background:#07080A;position:relative;overflow:hidden;display:flex;flex-direction:column;justify-content:space-between;padding:22px}
.post img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55}.post>*{position:relative}
.post .t{font:400 64px/.9 Pusk}.post .s{font:400 18px/1.2 Pusk;color:var(--tx)}
/* мерч */
.tee{aspect-ratio:4/5;background:#E9E5DF;display:grid;place-items:center;position:relative}
.tee svg{width:78%}
.do{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}.do div{padding:18px;border:1px solid #2A262C;font-size:15px;color:var(--t2)}.do b{display:block;color:var(--tx);font-weight:500;margin-bottom:6px}
.ft{margin-top:140px;padding:40px 32px;border-top:1px solid #2A262C;color:#8A8190;display:flex;justify-content:space-between;gap:20px}
@media (max-width:900px){.sh{grid-template-columns:1fr}.pair,.use,.do,.cover .lead{grid-template-columns:1fr}.gl{grid-template-columns:repeat(3,1fr)}.al{font-size:40px}.gl div{font-size:64px}}
'''
gl = ''.join(f'<div><small>{c}</small>{c}</div>' for c in 'ЖКЗ0Я7')
e1 = EX[VOSTOK]
lab_nums = ''.join(f'<div><b>{html.escape(a)}<small style="font-size:.5em">{html.escape(b)}</small></b><span>{html.escape(c)}</span></div>' for a, b, c in D['info'].get(str(VOSTOK), D['info'].get(VOSTOK, {})).get('nums', [])[:3])
signs = ''.join(f'<a href="../zal.html?h={k}"><span class="no">{n}</span><div><b>{e(HALLS[k]["name"])}</b><div class="sw" style="background:{HALLS[k]["color"]}"></div></div><span class="ar">{a}</span></a>'
                for n, k, a in [('1', 'utro', '↑'), ('2', 'tvortsy', '→'), ('3', 'dom', '→'), ('Н', 'luna', '↓')])
TEE = ('<svg viewBox="0 0 400 420"><path d="M120 20 L80 30 L10 90 L50 150 L90 120 L90 410 L310 410 L310 120 L350 150 L390 90 L320 30 L280 20 Q200 70 120 20Z" fill="#16151A"/>'
       '<text x="200" y="190" text-anchor="middle" font-family="Pusk" font-size="46" fill="#E6DFE4">ПОЕХАЛИ!</text>'
       '<text x="200" y="236" text-anchor="middle" font-family="Pusk" font-size="26" fill="#A399A8">12.04.1961 09:07</text>'
       '<ellipse cx="200" cy="300" rx="80" ry="22" fill="none" stroke="#A399A8" stroke-dasharray="2 6"/><circle cx="268" cy="289" r="4" fill="#E6DFE4"/></svg>')
page('concepts/identity.html', 'Музей космонавтики — айдентика «Пуск»', idcss, f'''
<header class="hd">{LOGO}{NAV}{BUY}</header>
<div class="w">{TELEM}</div>
<section class="cover"><span class="mono" style="color:#8A8190">Предложение студии / черновик для обсуждения с музеем</span>
<h1>Пуск</h1>
<div class="lead"><p>{e("Айдентика, которая ведёт себя как подготовка к старту: отсчёт, телеметрия, штемпель и орбита. Всё живое — время, статус и даты считаются по-настоящему.")}</p>
<p>{e("В основе — свой шрифт «Пуск» для заголовков и цифр: ровная обводка с фасками, как надписи на пультах и бортах. Текст остаётся на Geist.")}</p></div></section>

<section class="sec"><div class="sh"><span class="n">01</span><h2>Шрифт «Пуск»</h2><p>{e("Скелеты букв на сетке 4×8 с фасками вместо скруглений. Черновая версия 0.1: прописные кириллица и латиница, цифры с перечёркнутым нулём, знаки для табло и билетов. Строчные пока набираются прописными.")}</p></div>
<div class="al">{ALPHA}<br>0123456789 №°«»—/:+</div><div class="gl">{gl}</div>
<div class="do"><div><b>Где работает</b>{e("Заголовки, цифры, табло, билеты, таблички, навигация, мерч. Всё, что должно читаться как «борт».")}</div>
<div><b>Где нет</b>{e("Абзацы, описания экспонатов, интерфейс форм — там Geist. Шрифт не набирается мельче 18 пикселей.")}</div></div></section>

<section class="sec"><div class="sh"><span class="n">02</span><h2>Отсчёт</h2><p>{e("Любое ожидание на сайте — обратный отсчёт: до закрытия, до открытия, до события. Это и полезная информация, и главная метафора музея.")}</p></div>
<div class="pair"><div class="card"><span class="k mono" data-cdl>До закрытия</span><div class="big-cd" data-cd>Т−00:00:00</div><p class="rule">{e("Живой счётчик по московскому времени и часам работы. В выходной считает до ближайшего открытия.")}</p></div>
<div class="card"><span class="k mono">{e("120 лет со дня рождения Королёва / 12 января")}</span><div class="big-cd" data-from="2027-01-12">Т−0</div><p class="rule">{e("Отсчёт до памятной даты — готовая механика для постов и рассылок: каждый день новая цифра.")}</p></div></div></section>

<section class="sec"><div class="sh"><span class="n">03</span><h2>Телеметрия</h2><p>{e("Служебная полоса данных вместо декоративной шапки: статус, часы, отсчёт, экскурсия дня и счётчик дней с полёта Гагарина. Её же можно вывести на экраны в вестибюле.")}</p></div>
{TELEM}<p class="rule">{e("Правило: в полосе только настоящие данные. Если цифры нет — ячейки нет.")}</p></section>

<section class="sec"><div class="sh"><span class="n">04</span><h2>Штемпель</h2><p>{e("Каждый экспонат в гиде — марка, а визит гасится штемпелем с датой. Один знак связывает сайт, приложение и билет: дата на штемпеле — всегда сегодняшняя.")}</p></div>
<div class="pair"><div class="card" style="background:var(--paper);display:flex;gap:36px;align-items:center;justify-content:center;padding:48px">
<div class="stampwrap" style="width:220px">{postmark('pmk', 'right:-70px;top:-40px')}<img src="{st(VOSTOK)}" alt=""><div class="cap"><span>{e(e1["inv"])}</span><span>ЗАЛ 1</span></div></div>
<div class="stampwrap" style="width:180px;transform:rotate(4deg)"><img src="{st(14)}" alt=""><div class="cap"><span>{e(EX[14]["inv"])}</span><span>ГИД</span></div></div></div>
<div class="card"><span class="k mono">Цвет</span><p style="font-size:18px">{e("Штемпель — единственный тёплый красный кроме кнопки действия, и он никогда не бывает кнопкой. Красный акцент остаётся только за действием.")}</p>
<div style="display:flex;gap:10px;margin-top:22px">{''.join(f'<div style="flex:1"><div style="height:70px;background:{c}"></div><span class="mono" style="color:#8A8190;display:block;margin-top:6px">{n}<br>{c}</span></div>' for n, c in [('Действие', '#FF4F36'), ('Штемпель', '#C2412D'), ('Бумага', '#F2EDE3'), ('Борт', '#16151A')])}</div></div></div></section>

<section class="sec"><div class="sh"><span class="n">05</span><h2>Орбита</h2><p>{e("Пунктирная орбита с точкой — разделитель разделов и знак «вы здесь». На карте и в навигации точка показывает текущий зал, на сайте — где вы на странице.")}</p></div>
<div class="card" style="padding:30px"><svg viewBox="0 0 1200 220" style="width:100%;display:block" aria-hidden="true"><ellipse cx="600" cy="110" rx="560" ry="80" fill="none" stroke="#4A4350" stroke-dasharray="2 8"/>{ORBDOTS}</svg></div><p class="rule">{e("Пример: залы музея на одной орбите, точка — где вы сейчас. Тот же знак — прогресс маршрута в гиде и разделитель глав на сайте.")}</p>{orbit(50)}</section>

<section class="sec"><div class="sh"><span class="n">06</span><h2>Носители</h2><p>{e("Как приёмы собираются на реальных вещах. Цифры и названия — из коллекции и расписания музея; номер билета и штрихкод условные.")}</p></div>
<div class="use"><div class="tkt"><div class="m"><span class="mono" style="color:#8A7A6A">Входной билет / основная экспозиция</span><h4>Музей<br>космонавтики</h4>
<span style="font-size:14px">{e("Билет действует в выбранный день")}</span>{postmark('pmk', 'right:-30px;top:40px;width:150px;height:150px')}
<div class="f"><div><small>ДАТА</small><b data-today>21.12.2026</b></div><div><small>ВХОД С</small><b>10:00</b></div><div><small>БИЛЕТ №</small><b>[000000]</b></div></div></div>
<div class="r"><span class="p" style="font-size:13px;writing-mode:vertical-rl;transform:rotate(180deg)">КОНТРОЛЬ</span><div class="bars"></div></div></div>
<div class="lab"><div class="inv"><span>ИНВ. № {e(e1["inv"])}</span><span>ЗАЛ 1</span></div><h4>{e(e1["title"])}</h4><p>{e(e1["desc"])}</p><div class="num">{lab_nums}</div></div>
<div class="sign"><span class="mono" style="color:#8A8190;margin-bottom:6px">Навигация / верхний этаж</span>{signs}</div></div>
<div class="use" style="margin-top:12px;grid-template-columns:1fr 1fr 1fr"><div class="post"><img src="{st(VOSTOK)}" alt=""><span class="mono">ВКонтакте / пост-отсчёт</span><div><div class="t" data-from="2027-01-12">Т−0</div><div class="s" style="margin-top:12px">{e("До 120-летия Сергея Королёва")}</div></div></div>
<div class="tee">{TEE}</div>
<div class="post" style="background:var(--paper);color:var(--ink)"><span class="mono" style="color:#8A7A6A">Афиша / формат А2</span><div class="t" style="font-size:54px">Космическая<br>ёлка</div><div class="s" style="color:var(--ink)" >14–30 декабря / 6+</div>{postmark('pmk', 'right:20px;top:30px')}</div></div></section>

<footer class="ft mono"><span>Айдентика «Пуск» / черновик студии</span><span>Шрифт — версия 0.1, строчные и кернинг в работе</span></footer>
<div class="vtag">Айдентика<a href="home-v9.html">главная на ней</a><a href="home-versions.html">все версии</a></div>''')

# ═════════ Главная v9 «Пуск» ═════════
v9css = r'''
.top{padding:0 32px}
.hero{display:grid;grid-template-columns:1.35fr 1fr;gap:40px;padding:40px 32px 0;min-height:calc(100vh - 140px);align-items:stretch}
.hero h1{font:400 clamp(64px,8.6vw,150px)/.88 Pusk;letter-spacing:.005em}
.hero .l{display:flex;flex-direction:column}
.cdw{margin-top:auto;border-top:1px solid var(--ln);padding-top:16px;display:grid;grid-template-columns:auto 1fr;gap:28px;align-items:end}
.cdw .big{font:400 clamp(54px,6.4vw,104px)/1 Pusk}
.cdw p{color:var(--t2);max-width:34ch}
.acts{display:flex;gap:14px;align-items:center;margin-top:22px;padding-bottom:28px}
.gd{display:inline-flex;height:46px;align-items:center;padding:0 18px;border:1px solid var(--ln);border-radius:5px;font:500 15px Geist}
.hero .r{position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;background:radial-gradient(ellipse at 50% 60%,#1d1b22,transparent 70%)}
.hero .r .stampwrap{width:min(340px,80%);transform:rotate(-3deg)}
.hero .r .orbs{position:absolute;inset:0;width:100%;height:100%;color:var(--ln)}
.sec{padding:120px 32px 0}
.sh{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--ln);padding-top:14px;margin-bottom:28px}
.sh h2{font:400 52px/1 Pusk}.sh .mono{color:#8A8190}
.brd .r{display:grid;grid-template-columns:170px 1fr 280px 190px;gap:20px;align-items:center;padding:16px 0;border-bottom:1px solid #232027}
.brd .r[hidden]{display:none}.brd .t{font:400 34px/1 Pusk}.brd b{font:400 22px/1.2 Geist;letter-spacing:-.02em}.brd .w{color:var(--t2);font-size:15px}
.brd .s{font:400 16px Pusk;letter-spacing:.04em}.brd .s.on{color:#3DDC84}.brd .s.off{color:#8A8190}
.fl6{display:flex;gap:6px;height:210px}.fl6 .lab{writing-mode:vertical-rl;transform:rotate(180deg);color:#8A8190;width:20px}
.fl6 a{position:relative;flex:var(--w,1);background:var(--c);color:#141216;padding:14px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;transition:flex .4s}
.fl6 a:hover{flex:calc(var(--w,1) * 1.8)}
.fl6 a b{font:400 20px/1.1 Geist;letter-spacing:-.02em;max-width:14ch;position:relative;z-index:2}
.fl6 a .n{font:400 22px/1 Pusk;position:relative;z-index:2}
.fl6 .th{position:absolute;right:10px;bottom:10px;display:flex;gap:4px;opacity:0;transform:translateY(8px);transition:.3s}.fl6 a:hover .th{opacity:1;transform:none}
.fl6 .th img{width:46px;height:60px;object-fit:cover;outline:2px solid rgba(255,255,255,.6)}
.gr{height:1px;background:var(--ln);margin:6px 0 6px 26px}
.ev{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.ev a{background:var(--bd);display:flex;flex-direction:column}.ev .im{aspect-ratio:16/10;overflow:hidden}.ev img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.ev a:hover img{transform:scale(1.04)}
.ev .tx{padding:14px 16px 18px;display:flex;flex-direction:column;gap:8px;flex:1}.ev b{font:400 19px/1.2 Geist}.ev .mono{color:#8A8190}
.ev .c{margin-top:auto;font:400 20px Pusk;color:var(--tx)}
.ft{margin-top:140px;padding:48px 32px 40px;border-top:1px solid #2A262C;display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:32px;color:#8A8190}
.ft .p{font-size:46px;color:var(--tx);line-height:1}
@media (max-width:900px){.hero{grid-template-columns:1fr;min-height:0}.hero .r{min-height:420px}.cdw{grid-template-columns:1fr}.brd .r{grid-template-columns:1fr;gap:4px}.fl6{flex-direction:column;height:auto}.fl6 a{min-height:80px}.fl6 .lab{writing-mode:initial;transform:none}.ev,.ft{grid-template-columns:1fr}.sh h2{font-size:36px}}
'''
def floor(f, title):
    out = f'<div class="fl6"><span class="lab mono">{title}</span>'
    for k, v in HALLS.items():
        if v['floor'] != f: continue
        ids = BY.get(k, []); w = max(1.6, len(ids) ** .5)
        out += (f'<a href="../zal.html?h={k}" style="--c:{v["color"]};--w:{w:.2f}"><span class="n">{len(ids) or "—"}</span><b>{e(v["name"])}</b>'
                f'<span class="th">{"".join(chr(60) + "img src=" + chr(34) + st(i) + chr(34) + " alt=" + chr(34) + chr(34) + chr(62) for i in ids[:3])}</span></a>')
    return out + '</div>'
ROWS = [('10:00', '<span data-open>Музей открывается</span>', 'Вестибюль / кассы', '<span class="s" data-st></span>'),
        ('17:00', '<span data-guide></span>', 'Экскурсия дня / сбор [уточнить]', '<span class="s off" data-gst></span>'),
        ('ДО 30.12', e('Космическая ёлка: миссия «Новый год»'), 'Новая программа / 6+', '<span class="s on" data-until="2026-12-30"></span>'),
        ('ДО 31.12', e('«Гайя Генезис»'), 'Планетарий / 12+', '<span class="s on" data-until="2026-12-31"></span>'),
        ('ДО 07.02', e('«Звезда Гая Северина»'), 'Выставка', '<span class="s on" data-until="2027-02-07"></span>')]
rows = ''.join(f'<div class="r"><span class="t">{t}</span><b>{w}</b><span class="w">{g}</span>{s}</div>' for t, w, g, s in ROWS)
evs = ''.join(f'<a href="{h}"><div class="im"><img src="{img}" alt="" loading="lazy"></div><div class="tx"><span class="mono">{e(k)}{" / " + a if a else ""}</span><b>{e(t)}</b>'
              f'<span class="c" {"data-from=" + chr(34) + fr + chr(34) if fr and not to else "data-until=" + chr(34) + to + chr(34)}></span></div></a>' for k, t, fr, to, a, img, h in EVENTS)
ORBS = ('<svg class="orbs" viewBox="0 0 600 700" preserveAspectRatio="xMidYMid meet" aria-hidden="true">'
        '<ellipse cx="300" cy="380" rx="290" ry="110" fill="none" stroke="currentColor" stroke-dasharray="2 8" transform="rotate(-12 300 380)"/>'
        '<ellipse cx="300" cy="380" rx="220" ry="300" fill="none" stroke="currentColor" stroke-dasharray="2 8" transform="rotate(18 300 380)"/>'
        '<circle cx="548" cy="290" r="5" fill="#E6DFE4"/><circle cx="150" cy="120" r="3" fill="#A399A8"/></svg>')
page('concepts/home-v9.html', 'Главная, версия 9 — Пуск', v9css, f'''
<header class="hd">{LOGO}{NAV}{BUY}</header>
<div class="top">{TELEM}</div>
<section class="hero"><div class="l"><span class="mono" style="color:#8A8190;margin-bottom:22px">Москва / ВДНХ / под монументом «Покорителям космоса»</span>
<h1>Музей<br>космо&shy;навтики</h1>
<div class="cdw" style="margin-top:56px"><div><span class="mono" style="color:#8A8190" data-cdl>До закрытия</span><div class="big" data-cd>Т−00:00:00</div></div>
<p>{e("Подлинные корабли, скафандры и спутники — два этажа и космический парк. Гид в телефоне расскажет о каждом экспонате и выдаст марку.")}</p></div>
<div class="acts"><a class="gd" style="background:var(--tx);color:#101214;border-color:var(--tx)" href="../tickets.html">Выбрать день визита</a><a class="gd" href="../../app/">Гид «Музей в кармане» ↗</a></div></div>
<div class="r">{ORBS}<div class="stampwrap">{postmark('pmk', 'right:-80px;top:-50px;width:210px;height:210px')}<img src="{st(VOSTOK)}" alt=""><div class="cap"><span>{e(e1["inv"])}</span><span>ЗАЛ 1</span></div></div></div></section>
<section class="sec"><div class="sh"><h2>Сегодня в музее</h2><span class="mono" data-todayw></span></div><div class="brd">{rows}</div></section>
<section class="sec"><div class="sh"><h2>Два этажа</h2><a class="lnk" href="../map.html">Карта музея →</a></div>{floor("upper", "Верхний этаж")}<div class="gr"></div>{floor("lower", "Нижний этаж")}</section>
<section class="sec"><div class="sh"><h2>Афиша</h2><a class="lnk" href="../events.html">Вся афиша →</a></div><div class="ev">{evs}</div></section>
<section class="sec" style="padding-top:100px">{orbit(70)}</section>
<footer class="ft"><div><span class="mono">Прошло с полёта Гагарина</span><div class="p" style="margin-top:10px"><span data-days></span> дней</div></div>
<div><b style="color:var(--tx)">Часы</b><p>Вт, Ср, Пт, Вс 10–19<br>Чт, Сб 10–21<br>Пн — выходной</p></div><div><b style="color:var(--tx)">Адрес</b><p>Проспект Мира, 111<br>м.{NB}ВДНХ</p></div></footer>
<div class="vtag">Версия 9 / Пуск<a href="identity.html">айдентика</a><a href="home-versions.html">все версии</a></div>''')
print('ok', VOSTOK)
