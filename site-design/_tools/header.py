"""Шапка концепта сайта: акцентная кнопка «Купить билет» (перфорация билета), второй уровень меню
выпадающими панелями на десктопе и полноэкранное меню по кнопке «Меню». Чистый HTML + немного JS."""
import re, glob, os
from bs4 import BeautifulSoup

LOGO = None  # берём svg логотипа из текущей шапки страницы

MENU = [
    ('visit', 'Визит', 'visit.html', [
        ('Билеты и цены', 'tickets.html'), ('Как добраться', 'visit.html'), ('Доступная среда', 'visit.html'),
        ('Аудиогид', 'audioguide.html'), ('Пушкинская карта', 'pushkin.html'), ('Магазин и кафе', 'shop.html')],
     ('Сегодня', 'Купить билет онлайн и пройти без очереди', 'tickets.html')),
    ('afisha', 'Афиша', 'events.html', [
        ('Все события', 'events.html'), ('Выставки', 'events.html'), ('Планетарий', 'event.html'),
        ('Детям', 'deti.html'), ('Анонсы и новости', 'news.html')],
     ('Новая программа', 'Космическая ёлка: миссия «Новый год»', 'event.html')),
    ('excursions', 'Экскурсии', 'excursions.html', [
        ('Все программы', 'excursions.html'), ('Обзорная экскурсия', 'excursion.html'), ('Для групп', 'excursions.html'),
        ('Образование', 'education.html')],
     ('Аудиогид', 'Голосом космонавта — вместе с билетом', 'audioguide.html')),
    ('items', 'Коллекция', 'catalog.html', [
        ('Экспонаты', 'catalog.html'), ('Залы', 'zal.html'), ('Карта музея', 'map.html'),
        ('«Восток» Гагарина', 'exhibit-vostok.html'), ('Первый спутник', 'exhibit-sputnik.html')],
     ('Спецпроект', 'Луноход-1 — 301 день на Луне', 'lunokhod/')),
    ('about', 'Музей', 'history.html', [
        ('История музея', 'history.html'), ('Экипаж музея', 'team.html'), ('Бортжурнал', 'news.html'),
        ('Дом-музей Королёва', 'soon.html?s=Дом-музей Королёва'), ('Пресс-служба', 'soon.html?s=Пресс-служба'), ('Контакты', 'visit.html')],
     ('Музей', 'Проспект Мира, 111 / м. ВДНХ', 'visit.html')),
]

CSS = r'''
<style id="kh-css">
.kh{position:sticky;top:0;z-index:40;font-family:'Geist',system-ui,sans-serif;color:#E6DFE4}
.kh-bar{display:flex;align-items:center;gap:10px;padding:14px 32px;background:linear-gradient(#101214 0,rgba(16,18,20,.88) 70%,rgba(16,18,20,0));}
.kh-logo{color:#E6DFE4;padding:6px 40px 6px 0;display:block}
.kh-logo svg{height:38px;width:auto;display:block}
.kh-nav{margin-left:auto;display:flex;align-items:center;height:52px;padding:0 6px;border-radius:4px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.1);backdrop-filter:blur(15px)}
.kh-it{position:relative;height:100%;display:flex;align-items:center}
.kh-it>a{position:relative;height:100%;display:flex;align-items:center;gap:6px;padding:0 14px;font:500 14px 'Geist';letter-spacing:.01em;color:#E6DFE4}
.kh-it>a::after{content:'';position:absolute;left:14px;right:14px;bottom:9px;height:2px;background:#FF4F36;transform:scaleX(0);transform-origin:left;transition:transform .25s}
.kh-it>a:hover::after,.kh-it.open>a::after,.kh-it.on>a::after{transform:scaleX(1)}
.kh-it.on>a{color:#FF4F36}
.kh-it>a svg{opacity:.5;transition:transform .2s}
.kh-it.open>a svg{transform:rotate(180deg);opacity:1}
.kh-sep{width:1px;height:18px;background:rgba(255,255,255,.18);margin:0 6px}
.kh-map{padding:0 14px;font:500 14px 'Geist';color:#FF4F36;height:100%;display:flex;align-items:center}
.kh-ico,.kh-menu{height:52px;border-radius:4px;border:1px solid rgba(255,255,255,.1);background:rgba(255,255,255,.08);backdrop-filter:blur(15px);color:#E6DFE4;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:10px;font:500 14px 'Geist'}
.kh-ico{width:52px}.kh-menu{padding:0 18px}
.kh-ico:hover,.kh-menu:hover{border-color:rgba(255,255,255,.35)}
/* билет: перфорация по краям, отрывной корешок со статусом дня */
.kh-buy{position:relative;height:52px;display:flex;align-items:stretch;margin-left:4px;color:#101214;filter:drop-shadow(0 6px 22px rgba(255,79,54,.35));transition:transform .2s,filter .2s}
.kh-buy:hover{transform:translateY(-1px);filter:drop-shadow(0 10px 28px rgba(255,79,54,.5))}
.kh-buy b,.kh-buy i{display:flex;flex-direction:column;justify-content:center;background:#FF4F36;font-style:normal;
  -webkit-mask:radial-gradient(circle 6px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 6px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat;
          mask:radial-gradient(circle 6px at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 6px at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat}
.kh-buy b{padding:0 20px 0 22px;border-radius:4px 0 0 4px;font:500 16px/1 'Geist';letter-spacing:-.01em;gap:5px}
.kh-buy b small{font:500 10px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;opacity:.7}
.kh-buy i{padding:0 16px;border-radius:0 4px 4px 0;border-left:1.5px dashed rgba(16,18,20,.45);font:500 20px 'Geist'}
/* второй уровень: панель под шапкой */
.kh-drop{position:absolute;left:32px;right:32px;top:calc(100% - 4px);display:none;grid-template-columns:minmax(0,1fr) 340px;gap:40px;padding:28px 32px 32px;border-radius:4px;background:rgba(18,17,21,.97);border:1px solid #2A262C;backdrop-filter:blur(20px);box-shadow:0 30px 60px rgba(0,0,0,.5)}
.kh-drop.on{display:grid}
.kh-drop .k{font:400 11px 'Geist Mono';letter-spacing:.06em;text-transform:uppercase;color:#8A8190;margin-bottom:14px;display:flex;gap:10px}
.kh-drop .k em{font-style:normal;color:#FF4F36}
.kh-links{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:40px}
.kh-links a{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-top:1px solid #2A262C;font:300 24px/1.1 'Geist';letter-spacing:-.02em;color:#C8C2CF;transition:color .15s,padding .2s}
.kh-links a span{font:400 16px 'Geist';opacity:0;transition:opacity .15s}
.kh-links a:hover{color:#E6DFE4;padding-left:8px}.kh-links a:hover span{opacity:1;color:#FF4F36}
.kh-feat{display:flex;flex-direction:column;justify-content:space-between;gap:24px;padding:22px;border:1px solid #2A262C;border-radius:4px;background:#16151A;min-height:180px}
.kh-feat b{font:300 28px/1.05 'Geist';letter-spacing:-.03em}
.kh-feat span{font:500 14px 'Geist';color:#FF4F36}
.kh-feat:hover{border-color:#5A5260}
/* полноэкранное меню */
.kh-full{position:fixed;inset:0;z-index:60;display:none;flex-direction:column;background:rgba(16,18,20,.98);backdrop-filter:blur(20px);overflow:auto;padding:14px 32px 32px}
.kh-full.on{display:flex}
.kh-full-top{display:flex;align-items:center;gap:10px}
.kh-search{flex:1;display:flex;align-items:center;gap:12px;height:52px;padding:0 18px;border-radius:4px;background:#1E1C21;border:1px solid #322D35;margin-left:24px}
.kh-search input{flex:1;background:none;border:0;outline:0;color:#E6DFE4;font:400 17px 'Geist'}
.kh-cols{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:32px;margin-top:56px}
.kh-col h3{margin:0 0 10px;display:flex;align-items:baseline;gap:10px;font:300 40px/1 'Geist';letter-spacing:-.04em}
.kh-col h3 small{font:400 11px 'Geist Mono';color:#FF4F36;letter-spacing:.06em}
.kh-col h3 a:hover{color:#FF4F36}
.kh-col a.l{display:block;padding:10px 0;border-top:1px solid #2A262C;font:400 16px 'Geist';color:#A399A8}
.kh-col a.l:hover{color:#E6DFE4}
.kh-foot{margin-top:auto;padding-top:28px;border-top:1px solid #2A262C;display:flex;align-items:center;gap:20px;flex-wrap:wrap;font:400 13px 'Geist Mono';color:#8A8190}
.kh-dot{width:7px;height:7px;border-radius:50%;background:#5BD38A;display:inline-block;margin-right:8px}
@media (max-width:1340px){.kh-it>a{padding:0 10px}.kh-logo{padding-right:20px}.kh-menu span.t{display:none}}
.kh-buy b,.kh-map,.kh-it>a{white-space:nowrap}
@media (max-width:1180px){.kh-nav{display:none}.kh-cols{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.kh-bar{padding:10px 16px}.kh-menu span.t,.kh-buy b small{display:none}.kh-cols{grid-template-columns:1fr}.kh-logo{padding-right:0}}
@media (prefers-reduced-motion:reduce){.kh *{transition:none!important}}
</style>
'''

JS = r'''
<script id="kh-js">
(() => {
  const hd = document.querySelector('.kh'); if (!hd) return;
  const d = new Date().getDay(), till = d === 1 ? 'сегодня выходной' : 'сегодня до ' + ((d === 4 || d === 6) ? '21:00' : '19:00');
  hd.querySelectorAll('[data-today]').forEach(n => n.textContent = till);
  document.querySelectorAll('.kh-full [data-today]').forEach(n => n.textContent = till.charAt(0).toUpperCase() + till.slice(1));
  const drops = hd.querySelectorAll('.kh-drop'), items = hd.querySelectorAll('.kh-it[data-k]');
  let timer = null;
  const show = (k) => { clearTimeout(timer); items.forEach(i => i.classList.toggle('open', i.dataset.k === k)); drops.forEach(p => p.classList.toggle('on', p.dataset.k === k));
    items.forEach(i => { const a = i.querySelector('a'); a.setAttribute('aria-expanded', String(i.dataset.k === k)); }); };
  const hideSoon = () => { timer = setTimeout(() => show(null), 160); };
  items.forEach(i => { i.addEventListener('mouseenter', () => show(i.dataset.k)); i.addEventListener('mouseleave', hideSoon);
    i.querySelector('a').addEventListener('focus', () => show(i.dataset.k)); });
  drops.forEach(p => { p.addEventListener('mouseenter', () => clearTimeout(timer)); p.addEventListener('mouseleave', hideSoon); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape') { show(null); full(false); } });
  document.addEventListener('click', e => { if (!e.target.closest('.kh')) show(null); });
  const fm = document.querySelector('.kh-full');
  const full = (on) => { if (!fm) return; fm.classList.toggle('on', on); document.documentElement.style.overflow = on ? 'hidden' : ''; if (on) setTimeout(() => fm.querySelector('input').focus(), 30); };
  document.querySelectorAll('[data-kh-open]').forEach(b => b.addEventListener('click', () => full(true)));
  document.querySelectorAll('[data-kh-close]').forEach(b => b.addEventListener('click', () => full(false)));
  const inp = fm && fm.querySelector('input');
  if (inp) inp.addEventListener('keydown', e => { if (e.key === 'Enter' && inp.value.trim()) location.href = 'PFXcatalog.html#q=' + encodeURIComponent(inp.value.trim()); });
})();
</script>
'''

CHEV = '<svg width="10" height="10" viewBox="0 0 10 10" aria-hidden="true"><path d="M1.5 3.5 5 7l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>'
SEARCH = '<svg width="18" height="18" viewBox="0 0 18 18" fill="none" aria-hidden="true"><circle cx="8" cy="8" r="6" stroke="currentColor" stroke-width="1.5"/><path d="M12.5 12.5 17 17" stroke="currentColor" stroke-width="1.5"/></svg>'
BURGER = '<svg width="16" height="12" viewBox="0 0 16 12" aria-hidden="true"><path d="M0 1h16M0 6h16M0 11h16" stroke="currentColor" stroke-width="1.5"/></svg>'

def build(logo, active, pfx=''):
    P = lambda h: h if h.startswith(('http', '#')) else pfx + h
    nav = ''
    for k, t, h, _, _ in MENU:
        nav += '<div class="kh-it%s" data-k="%s"><a href="%s" aria-haspopup="true" aria-expanded="false">%s%s</a></div>' % (' on' if k == active else '', k, P(h), t, CHEV)
    nav += '<span class="kh-sep"></span><a class="kh-map" href="%s">Карта ↗</a>' % P('map.html')
    drops = ''
    for n, (k, t, h, links, feat) in enumerate(MENU, 1):
        ls = ''.join('<a href="%s">%s<span>→</span></a>' % (P(u), x) for x, u in links)
        drops += ('<div class="kh-drop" data-k="%s" role="menu"><div><div class="k"><em>0%d</em><span>%s</span></div><div class="kh-links">%s</div></div>'
                  '<a class="kh-feat" href="%s"><div class="k" style="margin:0">%s</div><b>%s</b><span>Подробнее →</span></a></div>') % (k, n, t, ls, P(feat[2]), feat[0], feat[1])
    cols = ''
    for n, (k, t, h, links, _) in enumerate(MENU, 1):
        cols += '<div class="kh-col"><h3><small>0%d</small><a href="%s">%s</a></h3>%s</div>' % (n, P(h), t, ''.join('<a class="l" href="%s">%s</a>' % (P(u), x) for x, u in links))
    buy = '<a class="kh-buy" href="%s"><b>Купить билет<small data-today>сегодня</small></b><i>→</i></a>' % P('tickets.html')
    return ('<div class="kh"><header class="kh-bar"><a class="kh-logo" href="%s" aria-label="На главную">%s</a><nav class="kh-nav" aria-label="Разделы">%s</nav>'
            '<button type="button" class="kh-ico" data-kh-open aria-label="Поиск по сайту">%s</button>'
            '<button type="button" class="kh-menu" data-kh-open>%s<span class="t">Меню</span></button>%s</header>%s</div>'
            '<div class="kh-full" role="dialog" aria-label="Меню сайта"><div class="kh-full-top"><a class="kh-logo" href="%s">%s</a>'
            '<label class="kh-search">%s<input type="search" placeholder="Экспонат, событие или инвентарный номер" aria-label="Поиск"></label>'
            '<button type="button" class="kh-menu" data-kh-close>Закрыть ✕</button>%s</div><div class="kh-cols">%s</div>'
            '<div class="kh-foot"><span><span class="kh-dot"></span><span data-today>Сегодня</span></span><span>Проспект Мира, 111 / м.&nbsp;ВДНХ</span><span>+7&nbsp;499&nbsp;750-23-00</span></div></div>') % (
            P('index.html'), logo, nav, SEARCH, BURGER, buy, drops, P('index.html'), logo, SEARCH, buy, cols)

ACTIVE = {'visit.html': 'visit', 'tickets.html': 'visit', 'audioguide.html': 'visit', 'pushkin.html': 'visit', 'shop.html': 'visit',
          'events.html': 'afisha', 'event.html': 'afisha', 'news.html': 'about', 'excursions.html': 'excursions', 'excursion.html': 'excursions',
          'education.html': 'excursions', 'deti.html': 'excursions', 'catalog.html': 'items', 'hall.html': 'items', 'map.html': 'items', 'exhibit-vostok.html': 'items',
          'exhibit-sputnik.html': 'items', 'history.html': 'about', 'team.html': 'about'}

def apply(root):
    os.chdir(root)
    files = [f for f in glob.glob('*.html') if not f.startswith('mobile-')] + ['concepts/main-v1.html']
    done = 0
    for f in files:
        html = open(f).read()
        s = BeautifulSoup(html, 'lxml')
        pfx = '../' if f.startswith('concepts/') else ''
        cur = s.select_one('.kh')
        if cur:   # шапка уже новая — пересобираем на месте (после правки MENU)
            logo = str(cur.find('svg', attrs={'aria-label': 'Музей космонавтики'}))
            for n in s.select('.kh-full, #kh-css, #kh-js'): n.decompose()
            cur.replace_with(BeautifulSoup(build(logo, ACTIVE.get(os.path.basename(f), ''), pfx), 'html.parser'))
            s.head.append(BeautifulSoup(CSS, 'html.parser')); s.body.append(BeautifulSoup(JS.replace('PFX', pfx), 'html.parser'))
            out = str(s); open(f, 'w').write(out if out.lower().startswith('<!doctype') else '<!doctype html>\n' + out); done += 1
            continue
        old = None
        for hd in s.find_all('header'):
            if hd.find('svg', attrs={'aria-label': 'Музей космонавтики'}) and hd.find(string=re.compile('Меню')):
                old = hd; break
        if old is None: continue
        logo = str(old.find('svg', attrs={'aria-label': 'Музей космонавтики'}))
        # снять старую обёртку sticky и старое меню
        wrap = old
        # поднимаемся только по обёрткам, где кроме шапки лежит лишь её же меню (role=dialog)
        while wrap.parent and wrap.parent.name == 'div' and 'sticky' not in (wrap.get('style') or ''):
            others = [c for c in wrap.parent.children if getattr(c, 'name', None) and c is not wrap]
            if any(c.get('role') != 'dialog' and not c.find(attrs={'role': 'dialog'}) for c in others): break
            wrap = wrap.parent
        pfx = '../' if f.startswith('concepts/') else ''
        for n in s.select('#kh-css, #kh-js'): n.decompose()
        new = BeautifulSoup(build(logo, ACTIVE.get(os.path.basename(f), ''), pfx), 'html.parser')
        wrap.replace_with(new)
        s.head.append(BeautifulSoup(CSS, 'html.parser'))
        s.body.append(BeautifulSoup(JS.replace('PFX', pfx), 'html.parser'))
        out = str(s)
        open(f, 'w').write(out if out.lower().startswith('<!doctype') else '<!doctype html>\n' + out)
        done += 1
    return done

if __name__ == '__main__':
    import sys
    print(apply(sys.argv[1]))
