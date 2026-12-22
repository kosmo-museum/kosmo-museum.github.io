"""Упрощённый первый экран главной: concepts/first-simple.html, ?v=a («Кадр») и ?v=b («Белый лист»).
Одна картинка, один крупный заголовок, одна светлая плоскость, один красный. Данные — SITE.long из first_screen.tpl.html.
python3 _tools/first_simple.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); os.chdir(ROOT)
LOGO = re.search(r'<svg[^>]*viewbox="0 -1 160 40".*?</svg>', open('deti.html', encoding='utf-8').read(), re.S).group(0)
LOGO = re.sub(r'style="[^"]*"', '', LOGO, count=1).replace('<svg', '<svg class="lg"', 1)
N = '\u00a0'
CSS = r'''
@font-face{font-family:Geist;src:url(../assets/3c8deaf1f66bde6cd1bf48240be508ff.ttf) format('truetype');font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}a{color:inherit;text-decoration:none}img{display:block}
:root{--k:#0B0C0E;--w:#F4F4F3;--a:#FF4F36;--g:32px}
body{background:var(--k);color:#fff;font:400 17px/1.45 Geist,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a:focus-visible,button:focus-visible{outline:2px solid currentColor;outline-offset:4px}
.hd{display:flex;align-items:center;gap:30px;height:76px;padding:0 var(--g)}.lg{height:36px;width:auto;display:block}.lg *{fill:currentColor}
.hd nav{display:flex;gap:30px;margin-left:auto;font-weight:500;font-size:16px}.hd nav a:hover,.lk:hover{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1.5px}
.buy{display:inline-flex;align-items:center;height:48px;padding:0 22px;background:var(--a);color:#0B0C0E;font-weight:500;font-size:17px;border-radius:4px;white-space:nowrap}
.mn{display:none;background:none;border:0;color:inherit;font:500 16px Geist;height:48px}
.hero{position:relative;overflow:hidden}
.tx{display:flex;flex-direction:column}.tx h1{font-weight:400;letter-spacing:-.05em;line-height:.93;text-wrap:balance}
.wn{font-size:20px;font-weight:500}.go{display:inline-flex;align-items:center;height:56px;padding:0 26px;border-radius:4px;font-weight:500;font-size:18px}
.ft{display:flex;align-items:center;gap:26px;margin-top:auto;padding-top:28px}
.ar{display:flex;align-items:center;gap:4px;margin-left:auto;font-variant-numeric:tabular-nums;font-weight:500}.ar button{width:48px;height:48px;background:none;border:0;color:inherit;font:400 24px Geist;cursor:pointer}
.day{display:grid;grid-template-columns:1.95fr 1fr 1fr 1fr}.day>*{padding:26px 24px 30px 0}.day [hidden]{display:none}.day small{display:block;font-size:16px;margin-bottom:10px}
.day .st{font-size:clamp(34px,4.1vw,64px);line-height:1;letter-spacing:-.045em;display:block;white-space:nowrap}.day b{display:block;font-weight:400;font-size:clamp(20px,1.75vw,27px);line-height:1.15;letter-spacing:-.025em;text-wrap:balance}.day a.e:hover b{text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:5px}
.al{display:inline-block;margin:16px 22px 0 0;font-size:16px;text-decoration:underline;text-underline-offset:5px}.lk{font-weight:500}
.sw{position:fixed;left:50%;bottom:14px;transform:translateX(-50%);display:flex;z-index:9;background:#0B0C0E;border:1px solid #6b6b6b;border-radius:4px;font-size:14px}.sw a{padding:9px 14px;color:#fff;white-space:nowrap}.sw a.on{background:#fff;color:#0B0C0E}
/* a: кадр во весь правый край, снизу белая плоскость дня */
.va .hero{display:grid;grid-template-columns:44% 56%;height:clamp(440px,calc(100vh - 76px - 188px),720px)}
.va .tx{padding:34px 40px 34px var(--g)}.va h1{font-size:clamp(48px,6.6vw,112px);margin-top:16px}.va .pic{position:relative;overflow:hidden}.va .pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.va .go{background:#fff;color:#0B0C0E}
.va .day{background:var(--w);color:#0B0C0E;padding:0 var(--g)}
/* b: белый лист слева, монумент справа */
.vb .hero{display:grid;grid-template-columns:1fr 31%;height:clamp(440px,calc(100vh - 76px - 188px),720px)}
.vb .sheet{background:var(--w);color:#0B0C0E;display:grid;grid-template-columns:1.12fr 1fr;min-width:0}.vb .tx{padding:34px 0 34px var(--g);min-width:0}.vb h1{font-size:clamp(42px,4.9vw,84px);margin-top:16px}.vb .go{background:#0B0C0E;color:#fff}
.vb .pic{display:grid;place-items:center;padding:30px;min-width:0}.stp{width:100%;max-width:470px;padding:14px;background:#fff;transform:rotate(-2deg);filter:drop-shadow(0 14px 24px rgba(11,12,14,.28));--r:5px;-webkit-mask:radial-gradient(circle at 50% 0,#0000 98%,#000) ;-webkit-mask:none}
.stp{background:radial-gradient(circle,#0000 4.6px,#fff 5px) -8px -8px/16px 16px;padding:12px}.stp img{width:100%;aspect-ratio:4/3;object-fit:cover}
.vb .mon{position:relative;background:#0B0C0E}.vb .mon canvas{position:absolute;inset:auto 0 0 0;width:100%!important;height:80%!important}.vb .mon span{position:absolute;left:28px;top:34px;font-size:17px;line-height:1.35;z-index:2}.vb .mon b{display:block;font-weight:400;font-size:clamp(22px,1.95vw,32px);line-height:1;letter-spacing:-.04em;margin-bottom:12px}
.vb .day{padding:0 var(--g)}.vb .mon{display:block}.va .mon{display:none}
@media (max-width:1080px){.hd nav{display:none}.mn{display:block;margin-left:auto}.hd{gap:18px}.vb .hero{grid-template-columns:1fr 27%}.vb .sheet{grid-template-columns:1.25fr 1fr}.vb .pic{padding:18px 26px 18px 10px}.ar{display:none}}
@media (max-width:1080px){.hd.op{height:auto;flex-wrap:wrap;padding-top:14px;padding-bottom:14px}.hd.op nav{display:flex;flex-basis:100%;order:9;flex-wrap:wrap;gap:16px 28px;margin:0;font-size:20px}}
@media (max-width:760px){.sw{position:static;transform:none;justify-content:center}:root{--g:16px}.hd{height:64px}.lg{height:30px}.hd .buy{height:42px;padding:0 14px;font-size:16px}.mn{font-size:0;width:28px;height:42px;background:linear-gradient(currentColor 0 0) center 14px/22px 2px no-repeat,linear-gradient(currentColor 0 0) center 26px/22px 2px no-repeat}
.va .hero,.vb .hero{display:flex;flex-direction:column;height:auto}.va .pic{order:-1;height:42vh}.va .tx{padding:22px 16px 26px}.va h1,.vb h1{font-size:12.6vw;margin-top:8px}.ft{padding-top:22px}
.vb .sheet{display:flex;flex-direction:column}.vb .pic{order:-1;padding:26px 34px 10px}.vb .tx{padding:14px 16px 26px}.vb .mon{height:340px}.vb .mon canvas{height:66%!important}
.day{grid-template-columns:1fr}.day>*{padding:18px 0;border-top:1px solid currentColor}.day>*:first-child{border-top:0;padding-top:24px}.day small{margin-bottom:5px}.day .st{font-size:46px}}
@media (prefers-reduced-motion:no-preference){.in h1,.in .wn{animation:u .5s cubic-bezier(.2,.7,.2,1)}@keyframes u{from{opacity:0;transform:translateY(14px)}}}
'''
JS = r'''
const v = new URLSearchParams(location.search).get('v') === 'b' ? 'b' : 'a'; document.body.className = 'v' + v; document.querySelectorAll('.sw a').forEach((x) => x.classList.toggle('on', x.dataset.v === v));
const M = ['января','февраля','марта','апреля','мая','июня','июля','августа','сентября','октября','ноября','декабря'], n = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Moscow' }));
const q = new URLSearchParams(location.search).get('at'); if (q) n.setTime(new Date(q).getTime());
const iso = (d) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'), CL = ['2026-12-28'], W = [19, 0, 19, 19, 21, 19, 21], till = (d) => CL.includes(iso(d)) ? 0 : W[d.getDay()], $ = (s) => document.querySelector(s);
const EV = [
  { t: 'Космическая ёлка', w: '14–30 декабря, 6+', to: '2026-12-30', i: 'art-elka.webp', p: '30% 50%', b: 'Записаться', h: '../sobytie.html?e=elka' },
  { t: '«Гайя Генезис»', w: 'Планетарий, до 31 декабря, 12+', to: '2026-12-31', i: 'art-planetarium.webp', b: 'Сеансы и билеты', h: '../event.html' },
  { t: 'Звезда Гая Северина', w: 'Выставка до 7 февраля', to: '2027-02-07', i: 'cover-cosmonaut.webp', p: '78% 50%', b: 'О выставке', h: '../sobytie.html?e=severin' },
  { t: '120 лет Королёву', w: '12 января', to: '2027-01-12', i: 'cover-vostok.webp', p: '80% 50%', b: 'Подробнее', h: '../sobytie.html?e=korolev-120' },
].filter((e) => e.to >= iso(n));
let k = 0; const show = () => { const e = EV[k]; if (!e) return; $('.wn').textContent = e.w; $('h1').textContent = e.t; $('.pic img').src = '../assets/' + e.i; $('.pic img').style.objectPosition = e.p || '50% 50%'; $('.go').textContent = e.b; $('.go').href = e.h; $('.ar span').textContent = (k + 1) + ' / ' + EV.length; const x = $('.tx'); x.classList.remove('in'); void x.offsetWidth; x.classList.add('in');
  document.querySelectorAll('.day a.e').forEach((a, i) => { const o = EV[(k + 1 + i) % EV.length]; a.hidden = i + 1 >= EV.length; a.href = o.h; a.children[0].textContent = o.w; a.children[1].textContent = o.t; }); };
document.querySelectorAll('.ar button').forEach((b, i) => b.addEventListener('click', () => { k = (k + (i ? 1 : -1) + EV.length) % EV.length; show(); })); show();
const h = n.getHours() + n.getMinutes() / 60, c = till(n), open = c && h >= 10 && h < c; let nx = new Date(n); if (!c || h >= 10) do nx.setDate(nx.getDate() + 1); while (!till(nx));
const WD = ['в воскресенье','в понедельник','во вторник','в среду','в четверг','в пятницу','в субботу'], dd = Math.round((new Date(iso(nx)) - new Date(iso(n))) / 864e5);
$('.st').textContent = open ? 'Открыто до\u00a0' + c + ':00' : dd === 0 ? 'Откроемся в 10:00' : 'Закрыто'; $('.day small').textContent = open || dd === 0 ? 'Сегодня, ' + n.getDate() + '\u00a0' + M[n.getMonth()] : 'Ждём вас ' + (dd === 1 ? 'завтра' : WD[nx.getDay()]) + ' с\u00a010:00';
const soon = iso(n) >= '2026-12-01' && iso(n) < '2026-12-28'; const G = { 2: 'Обзорная экскурсия', 3: 'Обзорная экскурсия', 4: 'Обзорная экскурсия', 5: 'Обзорная экскурсия', 6: 'Экскурсия «Космос возможностей»', 0: 'Экскурсия «Навстречу звёздам»' }[n.getDay()]; $('.ex').textContent = c && h < 17 ? G + ' в\u00a017:00' : 'Экскурсии'; $('.cl').textContent = '28\u00a0декабря закрыто'; $('.cl').hidden = !soon;
$('.mn').addEventListener('click', () => $('.hd').classList.toggle('op'));
if (v === 'b') import('../assets/monument3d.js').then((m) => m.mountMonument($('.mon'), { base: '../../app/' })).catch(() => {});
'''
html = f'''<!doctype html><html lang="ru" data-resp="1"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Музей космонавтики — упрощённый первый экран</title>
<script type="importmap">{{"imports":{{"three":"../../app/vendor/three/build/three.module.js","three/addons/":"../../app/vendor/three/examples/jsm/"}}}}</script><style>{CSS}</style></head><body class="va">
<header class="hd"><a href="../index.html" aria-label="Музей космонавтики">{LOGO}</a><nav><a href="../visit.html">Визит</a><a href="../events.html">Афиша</a><a href="../excursions.html">Экскурсии</a><a href="../catalog.html">Коллекция</a><a href="../history.html">Музей</a></nav><button class="mn" type="button" aria-label="Меню">Меню</button><a class="buy" href="../tickets.html">Купить билет</a></header>
<section class="hero"><div class="sheet" style="display:contents"><div class="tx in"><span class="wn"></span><h1></h1><div class="ft"><a class="go" href="#"></a><div class="ar"><button type="button" aria-label="Предыдущее событие">←</button><span></span><button type="button" aria-label="Следующее событие">→</button></div></div></div><div class="pic"><div class="fr"><img alt=""></div></div></div><a class="mon" href="../visit.html"><span><b>Под монументом<br>«Покорителям космоса»</b>Проспект Мира, 111, м.{N}ВДНХ</span></a></section>
<section class="day"><div><small></small><span class="st"></span><a class="al ex" href="../excursions.html"></a><a class="al cl" href="../news.html"></a></div><a class="e"><small></small><b></b></a><a class="e"><small></small><b></b></a><a class="e"><small></small><b></b></a></section>
<div class="sw"><a data-v="a" href="?v=a">Кадр</a><a data-v="b" href="?v=b">Белый лист</a><a href="../index.html">Как сейчас</a></div>
<script type="module">{JS}</script></body></html>'''
html = html.replace('<div class="sheet" style="display:contents">', '<div class="sheet">').replace("document.body.className = 'v' + v;", "document.body.className = 'v' + v; if (v === 'b') document.querySelector('.fr').className = 'stp';").replace('</style>', '.va .sheet{display:contents}</style>')
open('concepts/first-simple.html', 'w', encoding='utf-8').write(html); print('ok')
