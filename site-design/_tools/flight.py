"""Главная v10 «108 минут»: полёт «Востока-1» прокруткой + обычная главная под ним. Сцена — assets/flight/*.js.
Хронология — ESA и RussianSpaceWeb; то, что расходится в источниках, помечено [сверить]. python3 _tools/flight.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import identity as I
e, NB = I.e, I.NB
CAPS = [  # p0, p1, время, заголовок, текст
 (.078, .15, '09:07', 'Поехали!', 'Ракета отрывается от стартового стола Байконура. На борту один человек — Юрий Гагарин, позывной «Кедр».'),
 (.188, .25, '09:09', 'Минус четыре блока', 'Через две минуты отходят боковые ускорители. Ещё через минуту сбросят обтекатель, и в иллюминаторе появится Земля.'),
 (.275, .345, '09:18', 'На орбите', 'Корабль отделился от последней ступени. Дальше один виток вокруг Земли по инерции, без двигателя.'),
 (.385, .505, '09:37', 'Ночь через полчаса', 'Северо-западнее Гавайев корабль входит в тень Земли. Впереди весь Тихий океан, и лететь над ним в темноте.'),
 (.53, .59, '10:10', 'Второй рассвет за утро', 'Над Южной Атлантикой снова встаёт солнце. До торможения четверть часа.'),
 (.602, .655, '10:25', '42 секунды', 'У берегов Анголы включается тормозной двигатель. До места посадки около 8000' + NB + 'километров.'),
 (.668, .722, '10:26', 'Не разделились', 'Отсеки держит жгут проводов. Около десяти минут связка кувыркается, пока он не перегорает над Египтом.'),
 (.735, .783, '10:36', 'Огненный шар', 'Дальше шар летит один. Теплозащита горит, за иллюминатором пламя, перегрузка доходит до восьми' + NB + 'g.'),
 (.795, .872, '[10:55]', 'Дома', 'На семи километрах Гагарин катапультируется и садится на своём парашюте, шар — на своём. Саратовская область, пашня.'),
]
MARKS = [(0, 'Старт'), (11, 'Орбита'), (30, 'Ночь'), (63, 'Рассвет'), (79, 'Торможение'), (89, 'Разделение'), (108, 'Посадка')]
caps = ''.join(f'<article class="cap" data-a="{a}" data-b="{b}"><span class="tm0">{t}</span><h2>{e(h)}</h2><p>{e(x)}</p></article>' for a, b, t, h, x in CAPS)
ticks = ''.join(f'<i class="{"m" if any(m == k for m, _ in MARKS) else "t" if k % 10 == 0 else ""}" style="left:{k/108*100:.3f}%"></i>' for k in range(109))
marks = ''.join(f'<button type="button" data-min="{m}" style="left:{m/108*100:.3f}%"><span>{n}</span></button>' for m, n in MARKS)
CSS = r'''
html{scrollbar-width:none}::-webkit-scrollbar{display:none}
.hd.top0{position:fixed;inset:0 0 auto 0;z-index:20;background:linear-gradient(rgba(16,18,20,.72),rgba(16,18,20,0));padding-bottom:34px;transition:transform .35s}
.past .hd.top0{background:#101214;padding-bottom:18px}
.fly{height:1500vh;position:relative}.stage{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;background:#101214}
.stage canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.veil{position:absolute;inset:0;background:#101214;opacity:0;pointer-events:none}
.scr{position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(10,11,13,.62),rgba(10,11,13,0) 52%),linear-gradient(0deg,rgba(10,11,13,.66),rgba(10,11,13,0) 30%)}
.lay{position:absolute;left:32px;z-index:3;transition:opacity .45s,transform .6s cubic-bezier(.2,.7,.2,1),visibility .45s}
.lay:not(.on),.cap:not(.on){opacity:0;visibility:hidden}
.h0{top:16vh;max-width:760px}.h0 h1{font:400 clamp(60px,min(8.4vw,15vh),146px)/.9 Pusk;letter-spacing:.005em}
.h0 .st0{font:400 11px 'Geist Mono';letter-spacing:.07em;text-transform:uppercase;color:#C9C0CC;display:block;margin-bottom:22px}
.h0 p{margin-top:26px;font-size:18px;max-width:38ch;color:#DAD2DA}
.acts{display:flex;gap:12px;margin-top:26px;flex-wrap:wrap}
.b1,.b2{display:inline-flex;height:46px;align-items:center;gap:10px;padding:0 18px;border-radius:5px;font:500 15px Geist;border:1px solid #E6DFE4;cursor:pointer;color:inherit;background:none;pointer-events:auto}
.b1{background:#E6DFE4;color:#101214}.b2{border-color:rgba(230,223,228,.38)}.b2:hover{border-color:#E6DFE4}.b1:focus-visible,.b2:focus-visible,.rl button:focus-visible{outline:2px solid #fff;outline-offset:3px}
.cap{position:absolute;left:32px;bottom:168px;max-width:min(620px,44vw);z-index:3;transform:translateY(18px);transition:opacity .4s,transform .7s cubic-bezier(.2,.7,.2,1),visibility .4s}
.cap.on{transform:none}.cap .tm0{font:400 26px/1 Pusk;color:#C9C0CC}.cap h2{font:400 clamp(44px,5.6vw,92px)/.96 Pusk;margin:14px 0 18px;overflow-wrap:normal}.cap p{font-size:18px;line-height:1.5;max-width:42ch;color:#DAD2DA}
.clk{position:absolute;right:32px;top:104px;z-index:3;text-align:right;transition:opacity .4s}.clk small{display:block;font:400 10px 'Geist Mono';letter-spacing:.08em;text-transform:uppercase;color:#B4AAB8}
.clk b{display:block;font:400 clamp(34px,3.6vw,56px)/1.1 Pusk;font-variant-numeric:tabular-nums}.clk .pl{font:400 15px/1.3 Geist;color:#DAD2DA;margin-top:12px}
.dg{display:inline-block;width:.6em;text-align:center}.dg.c{width:.3em}
.rl{position:absolute;left:32px;right:32px;bottom:34px;height:64px;z-index:4;transition:opacity .4s}
.rl i{position:absolute;bottom:0;width:1px;height:9px;background:rgba(230,223,228,.38)}.rl i.t{height:15px}.rl i.m{height:22px;background:#E6DFE4}
.rl .hd0{position:absolute;bottom:-5px;width:2px;height:38px;background:#E6DFE4;margin-left:-1px;will-change:left}.rl .hd0::after{content:"";position:absolute;left:-4px;top:-5px;width:10px;height:10px;border-radius:50%;background:#E6DFE4}
.rl button{position:absolute;bottom:0;height:52px;padding:0 6px;margin-left:-6px;background:none;border:0;color:#B4AAB8;cursor:pointer;font:400 11px 'Geist Mono';letter-spacing:.05em;text-transform:uppercase;display:flex;align-items:flex-start;white-space:nowrap}.rl button:last-of-type{transform:translateX(-100%);margin-left:6px}.rl button:hover,.rl button.on{color:#fff}
.end{top:20vh;max-width:560px}.end h2{font:400 clamp(48px,6.4vw,104px)/.94 Pusk}.end p{margin-top:22px;font-size:18px;color:#C9C0CC;max-width:42ch}
.end .lb{display:grid;grid-template-columns:auto auto auto;justify-content:start;gap:0 34px;margin-top:30px;border-top:1px solid #4A4350;padding-top:16px}.end .lb b{display:block;font:400 40px/1 Pusk}.end .lb span{font:400 10.5px 'Geist Mono';text-transform:uppercase;letter-spacing:.05em;color:#8A8190}
.nogl canvas{display:none}.nogl .stage{background:#101214 url(../assets/cover-vostok.webp) 60% 50%/cover}
.src{padding:26px 32px 0;color:#8A8190;font-size:13px;line-height:1.6;max-width:92ch}.src a{border-bottom:1px solid #4A4350}
@media (max-width:760px){.hd{padding:14px 16px;gap:12px}.hd .buy{margin-left:auto}.hd.top0{padding-bottom:26px}.top,.sec{padding-left:16px!important;padding-right:16px!important}
.lay,.cap{left:16px;right:16px;max-width:none}.scr{background:linear-gradient(0deg,rgba(10,11,13,.86),rgba(10,11,13,.1) 46%,rgba(10,11,13,.34))}.h0{top:auto;bottom:34px}.h0 h1{font-size:15.6vw}.h0 p{font-size:16px;margin-top:14px;max-width:30ch}.h0 .st0{margin-bottom:14px}.h0 .acts{margin-top:18px}
.cap{bottom:118px}.cap h2{font-size:11.4vw;margin:10px 0 12px}.cap p{font-size:16px}.clk{right:16px;top:84px}.clk .pl{font-size:14px;margin-top:4px}.rl{left:16px;right:16px;bottom:26px}.rl button{display:none}.end{top:auto;bottom:70px}.end p{font-size:16px;margin-top:14px}.end .lb{gap:0 20px;margin-top:18px}.end .lb b{font-size:30px}
.sh{gap:16px}.ft{padding-left:16px;padding-right:16px}.src{padding-left:16px;padding-right:16px}}
@media (prefers-reduced-motion:reduce){.lay,.cap{transition:none}}
'''
nums = ''.join(f'<div><b>{a}{b and NB + b}</b><span>{c}</span></div>' for a, b, c in [('108', 'мин', 'полёт'), ('1', '', 'виток'), ('2,3', 'м', 'диаметр шара')])
JS = r'''<script type="importmap">{"imports":{"three":"../../app/vendor/three/build/three.module.js","three/addons/":"../../app/vendor/three/examples/jsm/"}}</script>
<script type="module">
const $ = (s) => document.querySelector(s), fly = $('.fly'), cv = $('.stage canvas'), caps = [...document.querySelectorAll('.cap')], calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const { place } = await import('../assets/flight/orbit.js');
let S = null, K = null;
try { K = await import('../assets/flight/scene.js'); S = K.createFlight(cv, '../../'); } catch (err) { console.warn(err); document.body.classList.add('nogl'); K ??= null; }
const p2 = (n) => String(n).padStart(2, '0'), dig = (s) => [...s].map((c) => `<span class="dg${c === ':' ? ' c' : ''}">${c}</span>`).join('');
const span = () => fly.offsetHeight - innerHeight, raw = () => Math.min(1, Math.max(0, (scrollY - fly.offsetTop) / span()));
let p = raw(), last = '', seen = true, auto = 0, prev = 0;
const go = (x, smooth = true) => scrollTo({ top: fly.offsetTop + x * span(), behavior: smooth && !calm ? 'smooth' : 'auto' });
new IntersectionObserver(([x]) => { seen = x.isIntersecting; if (seen) requestAnimationFrame(loop); }).observe(fly);
addEventListener('scroll', () => document.body.classList.toggle('past', scrollY > fly.offsetTop + fly.offsetHeight - 80), { passive: true });
addEventListener('resize', () => S?.size()); S?.size();
function hud(p, t) {
  $('.h0').classList.toggle('on', p < .052); $('.end').classList.toggle('on', p > .915); const fl = p > .052 && p < .888; $('.clk').style.opacity = fl ? 1 : 0; $('.rl').style.opacity = p > .07 && p < .888 ? 1 : 0; $('.rl').style.pointerEvents = p > .07 && p < .888 ? 'auto' : 'none';
  caps.forEach((c) => c.classList.toggle('on', p >= +c.dataset.a && p <= +c.dataset.b));
  const s = Math.floor(9 * 3600 + 420 + t), txt = p2(Math.floor(s / 3600)) + ':' + p2(Math.floor(s % 3600 / 60)) + ':' + p2(s % 60);
  if (txt !== last) { last = txt; $('[data-msk]').innerHTML = dig(txt); $('[data-pl]').textContent = place(t); }
  const m = Math.min(108, Math.max(0, t / 60)); $('.hd0').style.left = m / 108 * 100 + '%'; document.querySelectorAll('.rl button').forEach((b, i, a) => b.classList.toggle('on', m >= +b.dataset.min - .2 && (i === a.length - 1 || m < +a[i + 1].dataset.min - .2)));
  $('.veil').style.opacity = S ? Math.max(0, ...S.cuts.map((c) => 1 - Math.abs(p - c) / .009)) : 0;
}
function step(now, force) { const q = raw(); p = force || calm ? q : p + (q - p) * .14; if (Math.abs(q - p) < 1e-5) p = q; const t = S ? S.draw(p, calm ? 0 : now / 1000) : K ? K.timeAt(p) : 0; hud(p, t); }
let fr = 0, acc = 0;
function loop(now) { if (!seen || document.hidden) { fr = acc = 0; return; } const dt = now - prev; if (dt < 200) { acc += dt; if (++fr === 45) { if (acc / fr > 30) S?.slower(); fr = acc = 0; } } if (auto) { scrollBy(0, Math.min(50, now - prev) / 1000 * span() / 75); if (raw() > .985) stop(); } prev = now; step(now); if (!window.__hold) requestAnimationFrame(loop); }
document.addEventListener('visibilitychange', () => { if (!document.hidden && seen) requestAnimationFrame(loop); });
const stop = () => { auto = 0; $('[data-play]').textContent = 'Смотреть полёт'; }; ['wheel', 'touchstart', 'keydown'].forEach((n) => addEventListener(n, () => auto && stop(), { passive: true }));
$('[data-play]').addEventListener('click', () => { auto = 1; prev = performance.now(); });
document.querySelectorAll('.rl button').forEach((b) => b.addEventListener('click', () => go(K ? K.scrollAt(+b.dataset.min * 60) + .004 : 0)));
document.querySelectorAll('[data-skip]').forEach((b) => b.addEventListener('click', () => { stop(); $('#today').scrollIntoView({ behavior: 'auto' }); }));
window.__shot = (x) => { window.__hold = 1; go(x, false); step(4000 + x * 9000, true); step(4000 + x * 9000, true); };
window.__ready = 1; step(performance.now(), true);
</script>'''
body = f'''
<header class="hd top0">{I.LOGO}{I.NAV}{I.BUY}</header>
<section class="fly" aria-label="Полёт Юрия Гагарина 12 апреля 1961 года"><div class="stage"><canvas aria-hidden="true"></canvas><div class="veil"></div><div class="scr"></div>
<div class="lay h0 on"><span class="st0"><i class="dot"></i><span data-st></span> / <span data-cdl></span> <span data-cd></span></span><h1>Музей<br>космо&shy;навтики</h1><p>{e("Байконур, 12 апреля 1961 года, раннее утро. Листайте вниз — и через 108 минут вернётесь на Землю.")}</p>
<div class="acts"><button class="b1" type="button" data-play>Смотреть полёт</button><button class="b2" type="button" data-skip>Сразу к музею</button></div></div>
{caps}
<div class="clk" style="opacity:0"><small>Московское время</small><b data-msk></b><div class="pl" data-pl></div></div>
<div class="rl" style="opacity:0">{ticks}{marks}<span class="hd0"></span></div>
<div class="lay end"><h2>Он вернулся.<br>Приходите</h2><p>{e("Спускаемый аппарат «Восток» стоит в первом зале. Тёмная поверхность — теплозащита, обгоревшая при входе в атмосферу.")}</p><div class="lb">{nums}</div>
<div class="acts"><a class="b1" href="../tickets.html">Выбрать день визита</a><a class="b2" href="../../app/?ex=12">История в гиде ↗</a></div></div>
</div></section>
<div id="today" style="padding-top:96px"><div class="top">{I.TELEM}</div></div>
<section class="sec" style="padding-top:72px"><div class="sh"><h2>Сегодня в музее</h2><span class="mono" data-todayw></span></div><div class="brd">{I.rows}</div></section>
<section class="sec"><div class="sh"><h2>Два этажа</h2><a class="lnk" href="../map.html">Карта музея →</a></div>{I.floor("upper", "Верхний этаж")}<div class="gr"></div>{I.floor("lower", "Нижний этаж")}</section>
<section class="sec"><div class="sh"><h2>Афиша</h2><a class="lnk" href="../events.html">Вся афиша →</a></div><div class="ev">{I.evs}</div></section>
<footer class="ft"><div><span class="mono">Прошло с полёта Гагарина</span><div class="p" style="margin-top:10px"><span data-days></span> дней</div></div>
<div><b style="color:var(--tx)">Часы</b><p>Вт, Ср, Пт, Вс 10–19<br>Чт, Сб 10–21<br>Пн — выходной</p></div><div><b style="color:var(--tx)">Адрес</b><p>Проспект Мира, 111<br>м.{NB}ВДНХ</p></div></footer>
<p class="src">{e("Трасса и освещение Земли рассчитаны по наклонению 64,95° и периоду 89,1 минуты, масштаб корабля и высота условные. Хронология — ")}<a href="https://esa.int/About_Us/ESA_history/50_years_of_humans_in_space/The_flight_of_Vostok_1">ESA</a> {e("и")} <a href="https://russianspaceweb.com/vostok1_orbit.html">RussianSpaceWeb</a>. {e("[Время посадки в источниках расходится от 10:48 до 11:05 — сверить с музеем.] Корабль и ракета построены студией.")}</p>
<div style="height:80px"></div>{JS}'''
I.page('concepts/home-v10.html', 'Музей космонавтики — 108 минут', I.v9css + CSS, body)
print('v10 ok')
