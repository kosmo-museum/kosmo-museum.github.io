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
.btn-p{gap:0!important;padding:0 0 0 20px!important;border-radius:4px!important;justify-content:space-between}
.btn-p>span:last-child{display:grid;place-items:center;align-self:stretch;width:48px;margin-left:20px;border-left:1.5px dashed rgba(20,18,22,.3);transition:transform .25s}
.btn-p:hover>span:last-child{transform:translateX(3px)}
html:not(.pl-var) .hv{display:none!important}
@media (max-width:760px){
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
  document.querySelectorAll('.sc-interp').forEach((s) => { if (!/^(Сегодня|Открыто)/.test(s.textContent.trim())) return; s.textContent = txt;
    const dot = s.previousElementSibling; if (dot && dot.style && dot.style.borderRadius === '50%') dot.style.background = open ? '#3DDC84' : '#8A8190'; });
})();</script>'''

# цены без источника: на витринах — «[цена уточняется]», в билетах — пометка о сверке
PRICE_RE = re.compile(r'от[\s ]*\d[\d\s ]* ?₽')
NOTE = '<span id="pl-price" style="display:inline-block;margin-left:16px;font:400 11px \'Geist Mono\',monospace;letter-spacing:.06em;text-transform:uppercase;color:#8A8190;vertical-align:middle">[цены для демо — сверить с kosmo-museum.ru]</span>'

def fix_prices(f, t):
    parts = re.split(r'(<style.*?</style>|<script.*?</script>|<[^>]+>)', t, flags=re.S)
    t = ''.join(x if x.startswith('<') else PRICE_RE.sub('[цена уточняется]', x) for x in parts)
    if f == 'tickets.html' and 'pl-price' not in t:
        t = re.sub(r'(>Билеты)(</h1>)', r'\1' + NOTE + r'\2', t, count=1)
    return t

n = 0
for f in sorted(glob.glob('*.html')) + sorted(glob.glob('concepts/*.html')):
    t = open(f, encoding='utf-8').read()
    if '<head' not in t: continue
    t = re.sub(r'<style id="pl-css">.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<script id="pl-js">.*?</script>', '', t, flags=re.S)
    t = fix_prices(f, t)
    t = t.replace('</head>', CSS + '</head>', 1)
    t = t.replace('</body>', JS + '</body>', 1) if '</body>' in t else t + JS
    open(f, 'w', encoding='utf-8').write(t); n += 1
print('страниц:', n)
