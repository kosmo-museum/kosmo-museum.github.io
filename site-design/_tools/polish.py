"""Общая полировка всех страниц site-design перед показом (идемпотентно, запускать последним):
- светлая кнопка действия (.btn-p) — приём «корешок»: стрелка отделена пунктиром, как у «Купить билет»;
- живой статус дня вместо застывшего «Сегодня выходной» из слепков (часы — как в подвале: Вт, Ср, Пт, Вс 10–19, Чт, Сб 10–21, Пн выходной);
- подвал на телефоне: логотип на всю ширину, колонки не наезжают;
- переключатель вариантов первого экрана спрятан, показывается по ?variants=1 или ?hero=…
python3 _tools/polish.py"""
import glob, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)

CSS = r'''<style id="pl-css">
/* первый экран: белая карточка события, марка лежит на ней как на бумаге */
#home-fs .C4-card{background:#F4F4F3;border-color:#F4F4F3;color:#141216;--ink:#141216;--mut:#6B6270;--ln:#D3CDC6}
#home-fs .C4-card h1{color:#141216;font-weight:400}#home-fs .C4-card .hk{color:#5E5764}#home-fs .C4-card .C-txt p{color:#4A4350}
#home-fs .C4-card .btn-p{background:#141216;color:#F4F4F3}#home-fs .C4-card .btn-p>span:last-child{border-left-color:rgba(244,244,243,.35)}
#home-fs .C4-card .Cs.stmp{background:none;border:0}#home-fs .C4-card .Cs.stmp::before,#home-fs .C4-card .Cs.stmp::after{display:none}
#home-fs .C4-card .stp{background:#fff}#home-fs .C4-card .sl{filter:drop-shadow(0 1px 1px rgba(43,37,32,.28)) drop-shadow(0 14px 20px rgba(43,37,32,.24))}
#home-fs .C4-card .pm{opacity:.95;mix-blend-mode:multiply}
#home-fs .C4-card .C4-dots button::before{background:#C4BDB5}#home-fs .C4-card .C4-dots .mono{color:#4A4350}
#home-fs .C4 .C-c.today{background:#F4F4F3;border-color:#F4F4F3;color:#141216}#home-fs .C4 .C-c.today>b{font-weight:400}#home-fs .C4 .C-c.today .ck,#home-fs .C4 .C-c.today small{color:#4A4350}#home-fs .C4 .C-c.today .nx{border-top-color:#D3CDC6}
/* кнопка в левом нижнем углу карточки, сроки справа; не хватает места — сроки встают над кнопкой */
@media (min-width:761px){#home-fs .C4-card .hrow{flex-wrap:wrap-reverse;justify-content:flex-start;align-items:center;gap:16px 32px}#home-fs .C4-card .hrow .btn-p{order:-1;margin-left:0}#home-fs .C4-l{padding-bottom:18px}}
@media (max-width:760px){#home-fs .C4-card .hrow .btn-p{align-self:flex-start}}
/* «С экскурсоводом по залам»: предлог не висит на отдельной строке */
.h1-guide{font-size:clamp(40px,6vw,92px)!important;text-wrap:balance}@media (max-width:760px){.h1-guide{font-size:min(10.4vw,58px)!important}}
/* первый экран: узкие окна — кнопка не налезает на марку, «Когда» и «Возраст» не слипаются */
@media (min-width:761px){.C4 .hrow{flex-wrap:wrap;row-gap:16px}.C4 .hm{flex-wrap:wrap;row-gap:10px}.C4 .hm div{flex:none;max-width:100%}.C4 .hm dd{max-width:15ch}.C4 .hm div:first-child dd{white-space:nowrap}.C4 .hrow .btn-p{flex:none;white-space:nowrap;margin-left:auto}.C4 .Cs.stmp{container-type:size}.C4 .Cs.stmp .stp{height:auto;width:min(92cqw,calc((100cqh - 78px)*1.333));max-width:none}}
@media (min-width:761px) and (max-width:1180px){.kh-bar .kh-ico{margin-left:auto}.C4 .hrow .btn-p{margin-left:0}#home-fs .C4-card .pm{bottom:19%;width:24%}}
.btn-p{gap:0!important;padding:0 0 0 20px!important;border-radius:4px!important;justify-content:space-between}
.btn-p>span:last-child{display:grid;place-items:center;align-self:stretch;width:48px;margin-left:20px;border-left:1.5px dashed rgba(20,18,22,.3);transition:transform .25s}
.btn-p:hover>span:last-child{transform:translateX(3px)}
html:not(.pl-var) .hv{display:none!important}
.pl-today{display:flex;align-items:center;gap:8px;margin-top:10px;font:400 13px/1.2 Geist,system-ui,sans-serif!important;color:#E6DFE4;letter-spacing:0!important}
.pl-today i{width:7px;height:7px;border-radius:50%;background:#FF4F36;flex:none;animation:pl-ping 2s ease-in-out infinite}
.pl-today.tm{color:#A399A8}.pl-today.tm i{background:#8A8190;animation:none}
@keyframes pl-ping{50%{box-shadow:0 0 0 5px rgba(255,79,54,0)}0%{box-shadow:0 0 0 0 rgba(255,79,54,.5)}}
@media (prefers-reduced-motion:reduce){.pl-today i{animation:none}}
@media (max-width:760px){
  h1{font-size:min(12.5vw,58px)!important;line-height:.95!important;overflow-wrap:break-word}
  .kh .kh-bar{gap:6px;padding:10px 12px!important}.kh .kh-logo{padding:4px 6px 4px 0!important}.kh .kh-logo svg{height:30px!important}.kh .kh-ico{display:none!important}.kh .kh-menu{padding:0 12px!important;height:44px!important}.kh .kh-buy{height:44px!important;margin-left:auto!important}.kh .kh-buy b{padding:0 12px 0 14px!important;font-size:14px!important}.kh .kh-buy i{padding:0 10px!important;font-size:16px!important}
  #foot [style*="1.3fr"]>div:first-child{grid-column:1/-1;margin-bottom:12px}
  #foot [style*="1.3fr"]>div:first-child svg,#foot [style*="1.3fr"]>div:first-child img{max-width:160px;height:auto}
}
</style>'''
JS = r'''<script id="pl-js">(() => {
  const q = new URLSearchParams(location.search); if (q.has('variants') || q.has('hero')) document.documentElement.classList.add('pl-var');
  const H = { 0: null, 1: null, 2: [10, 19], 3: [10, 19], 4: [10, 21], 5: [10, 19], 6: [10, 21] }; // вс=0
  const now = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Moscow' })), d = now.getDay(), h = now.getHours() + now.getMinutes() / 60;
  const t = d === 0 ? [10, 19] : H[d];
  const open = t && h >= t[0] && h < t[1];
  const txt = !t ? 'Сегодня выходной' : open ? 'Открыто до ' + t[1] + ':00' : h < t[0] ? 'Сегодня с ' + t[0] + ':00 до ' + t[1] + ':00' : 'Сегодня уже закрыто';
  document.querySelectorAll('.sc-interp').forEach((s) => { if (s.closest('button') || !/^(Сегодня|Открыто)/.test(s.textContent.trim())) return; s.textContent = txt;
    const dot = s.previousElementSibling; if (dot && dot.style && dot.style.borderRadius === '50%') dot.style.background = open ? '#3DDC84' : '#8A8190'; });
  // ДНИ БИЛЕТОВ: полоса «ближайшие 7 дней» в билетах считается от сегодняшней даты (часы как в подвале)
  const WD = ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб'], MON = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
  const hrs = (wd) => wd === 1 ? null : (wd === 4 || wd === 6) ? '10–21' : '10–19';
  let pick = null;
  document.querySelectorAll('button').forEach((b) => { const f = b.querySelector('.sc-interp'); if (!f || f.textContent.trim() !== 'Сегодня' || b.dataset.plDay) return;
    const strip = [...b.parentElement.children].filter((x) => x.tagName === 'BUTTON'); if (strip.length < 5) return;
    const short = /вых/.test(b.textContent); let chosen = false;
    strip.forEach((btn, i) => { btn.dataset.plDay = 1; const dt = new Date(now); dt.setDate(now.getDate() + i); const wd = dt.getDay(), hh = hrs(wd);
      const open = !!hh && !(i === 0 && h >= +hh.split('–')[1]);
      const sp = btn.querySelectorAll('.sc-interp'); if (sp.length < 3) return;
      sp[0].textContent = i === 0 ? 'Сегодня' : i === 1 ? 'Завтра' : WD[wd]; sp[1].textContent = dt.getDate();
      sp[2].textContent = hh ? (i === 0 && !open ? 'закрыто' : hh) : (short ? 'вых.' : 'Выходной');
      const sel = open && !chosen; if (sel) { chosen = true; pick = pick || dt; }
      btn.style.background = sel ? '#FF4F36' : 'transparent'; btn.style.borderColor = sel ? '#FF4F36' : '#322D35';
      btn.style.color = sel ? '#101214' : open ? '#E6DFE4' : '#4A444E'; btn.style.cursor = open ? 'pointer' : 'not-allowed';
      btn.disabled = !open; btn.setAttribute('aria-pressed', sel ? 'true' : 'false'); }); });
  if (pick) document.querySelectorAll('.sc-interp').forEach((s) => { if (/^\d{1,2}\s(января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря)$/.test(s.textContent.trim())) s.textContent = pick.getDate() + '\u00a0' + MON[pick.getMonth()]; });
  // экскурсия дня: расписание с kosmo-museum.ru (то же, что GUIDES на главной)
  const G = [['Обзорная экскурсия', [2, 3, 4, 5]], ['Навстречу звёздам', [0]], ['Космос возможностей', [6]]], T0 = 17;
  const label = (days) => days.includes(d) && h < T0 ? ['Сегодня в 17:00', ''] : days.includes((d + 1) % 7) ? ['Завтра в 17:00', 'tm'] : null;
  const leaf = (root, key) => { let best = null; root.querySelectorAll('*').forEach((e) => { if (e.children.length === 0 && e.textContent.includes(key)) best = best || e; }); return best; };
  const rows = [...document.querySelectorAll('#home-exc > a, a[href="excursion.html"]')];
  G.forEach(([key, days]) => { const lb = label(days); if (!lb) return;
    const row = rows.find((a) => a.textContent.includes(key) && a.textContent.trim().length > 40); if (!row || row.querySelector('.pl-today')) return;
    const el = leaf(row, key); if (!el) return; const b = document.createElement('span'); b.className = 'pl-today ' + lb[1]; b.innerHTML = '<i></i>' + lb[0]; el.appendChild(b); });
})();</script>'''

# цены без источника: на витринах — «[цена уточняется]», в билетах — пометка о сверке
PRICE_RE = re.compile(r'от[\s ]*\d[\d\s ]* ?₽')
NOTE = '<span id="pl-price" style="display:inline-block;margin-left:16px;font:400 11px \'Geist Mono\',monospace;letter-spacing:.06em;text-transform:uppercase;color:#8A8190;vertical-align:middle">[цены для демо — сверить с kosmo-museum.ru]</span>'

def fix_heads(f, t):
    if f == 'excursions.html': t = re.sub(r'<h1(?: class="h1-guide")?([^>]*)>С[ \u00a0]экскурсоводом по[ \u00a0]залам</h1>', '<h1 class="h1-guide"\\1>С\u00a0экскурсоводом по\u00a0залам</h1>', t)
    if f == 'soon.html': t = re.sub(r'ещё не[ \u00a0]нарисован', 'ещё не\u00a0нарисован', t)
    return t
def fix_prices(f, t):
    parts = re.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', t, flags=re.S)
    t = ''.join(x if x.startswith('<') else PRICE_RE.sub('[цена уточняется]', x) for x in parts)
    if f == 'tickets.html' and 'pl-price' not in t:
        t = re.sub(r'(>Билеты)(</h1>)', r'\1' + NOTE + r'\2', t)
    return t

n = 0
for f in sorted(glob.glob('*.html')):  # concepts — поисковые доски, их не полируем
    t = open(f, encoding='utf-8').read()
    if '<head' not in t: continue
    t = re.sub(r'<style id="pl-css">.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<script id="pl-js">.*?</script>', '', t, flags=re.S)
    t = fix_prices(f, t); t = fix_heads(f, t)
    t = t.replace('</head>', CSS + '</head>', 1)
    t = t.replace('</body>', JS + '</body>', 1) if '</body>' in t else t + JS
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('страниц:', n)
