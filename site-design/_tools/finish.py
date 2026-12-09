"""Последние штрихи на всех страницах (перезапуск безопасен):
- кнопка «Купить билет» на первом экране главной — контурная (залитая остаётся одна, в шапке);
- на карте — кнопка «Живая 3D-карта», открывает карту из гида «Музей в кармане» прямо на странице;
- карточки ссылок для Telegram/ВК (og-теги), иконка вкладки, цвет темы;
- шрифты начертания 600 → 500 (правило системы).

    python3 _tools/finish.py
"""
import os, re, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = 'https://kosmo-museum.github.io/site-design/'
DESC = {
    'index.html': 'Музей космонавтики на ВДНХ: подлинные аппараты, которые летали, афиша, билеты и гид по залам.',
    'catalog.html': 'Экспонаты основной экспозиции по залам: «Восток» Гагарина, первый спутник, «Луна-9», станция «Мир» и другие.',
    'tickets.html': 'Билеты в Музей космонавтики: выберите день, программу и состав — оплата на «Мосбилете».',
    'map.html': 'Карта Музея космонавтики: залы двух этажей и экспонаты, живая 3D-карта из гида.',
}
FAV = ("data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23101214'/%3E"
       "%3Cellipse cx='32' cy='34' rx='22' ry='9' fill='none' stroke='%23E6DFE4' stroke-width='3' transform='rotate(-24 32 34)'/%3E%3Ccircle cx='45' cy='22' r='6' fill='%23FF4F36'/%3E%3C/svg%3E")

# Карта из гида прямо в странице: без рамки телефона, без нижних вкладок и выбора шрифта.
# Статичная картинка остаётся обложкой, пока 3D грузится, и запасным вариантом, если WebGL нет.
EMBED_CSS = ("body{display:block!important;overflow:hidden!important;background:#07080A!important}"
             ".dev{width:100vw!important;height:100vh!important;border-radius:0!important;padding:0!important;background:none!important;box-shadow:none!important;margin:0!important;transform:none!important}"
             ".fabs,.dev .btn,.island,.sb,.home,.fontsw,.notes,.note,.tabs,#tabs{display:none!important}"
             ".scr{border-radius:0!important;width:100%!important;height:100%!important}"
             "#vHall .hd{display:none!important}#vHall{padding:0!important;overflow:hidden!important}"
             "#m3wrap{bottom:0!important;top:0!important;height:auto!important}#mp{bottom:16px!important}#m3wrap .m3{height:100%!important;max-height:none!important;border-radius:0!important;margin:0!important}"
             "")
MAP_JS = (r"""(function(){var img=document.querySelector("img[alt^='3D-карта этажа']");if(!img)return;var box=img.parentElement,done=false;
function hasGL(){try{var c=document.createElement('canvas');return !!(c.getContext('webgl2')||c.getContext('webgl'));}catch(e){return false;}}
function load(){if(done||!hasGL())return;done=true;try{localStorage.setItem('kosmoHP','1');localStorage.setItem('kosmoOnboarded','1');}catch(e){}
var f=document.createElement('iframe');f.title='3D-карта музея';f.src='../app/?embed=map';f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:inherit;background:#07080A;opacity:0;transition:opacity .6s';
box.style.position=box.style.position||'relative';box.appendChild(f);
f.onload=function(){var t=0;(function go(){try{var w=f.contentWindow,d=w.document;if(w.showTab){var st=d.createElement('style');st.textContent=__CSS__;d.head.appendChild(st);w.showTab('map');
setTimeout(function(){w.dispatchEvent(new Event('resize'));f.style.opacity=1;},500);
document.querySelectorAll('[data-floor],button').forEach(function(b){var m=(b.textContent||'').trim().match(/^ЭТАЖ\s*(\d)$/i);if(m)b.addEventListener('click',function(){try{var x=[].slice.call(d.querySelectorAll('button,div,span')).filter(function(e){return e.children.length==0&&e.textContent.trim()=='Этаж '+m[1];})[0];x&&x.click();}catch(e){}});});
return;}}catch(e){}if(++t<60)setTimeout(go,250);})();};}
if('IntersectionObserver' in window){new IntersectionObserver(function(es,o){if(es.some(function(e){return e.isIntersecting;})){o.disconnect();load();}},{rootMargin:'200px'}).observe(box);}else load();})();""").replace('__CSS__', "'" + EMBED_CSS + "'")

# Переходы между страницами: шапка стоит на месте, страница уезжает вверх и гаснет,
# новая поднимается «шторкой» снизу. Chrome/Edge/Safari 18+ — View Transitions между документами,
# остальные — мягкое появление. Плюс предзагрузка страниц при наведении — переход почти мгновенный.
FIN_CSS = """@view-transition{navigation:auto}
.kh{view-transition-name:kh}
::view-transition-group(kh){animation:none}
::view-transition-old(kh),::view-transition-new(kh){animation:none}
::view-transition-old(root){animation:kxOut .32s cubic-bezier(.5,0,.75,0) both}
::view-transition-new(root){animation:kxIn .62s cubic-bezier(.16,1,.3,1) both}
@keyframes kxOut{to{opacity:0;transform:translateY(-28px) scale(.985);filter:blur(2px)}}
@keyframes kxIn{from{clip-path:inset(18% 0 0 0);transform:translateY(56px);opacity:.2}to{clip-path:inset(0 0 0 0);transform:none;opacity:1}}
@supports not (view-transition-name:a){body{animation:kxFade .45s ease both}}
@keyframes kxFade{from{opacity:0;transform:translateY(10px)}}
.kx-rv{opacity:0;transform:translateY(32px);transition:opacity .8s cubic-bezier(.16,1,.3,1),transform .8s cubic-bezier(.16,1,.3,1)}
.kx-rv.kx-in{opacity:1;transform:none}
.kx-rv img{transition:transform 1.2s cubic-bezier(.16,1,.3,1)}.kx-rv:not(.kx-in) img{transform:scale(1.04)}
@media (prefers-reduced-motion:reduce){::view-transition-old(root),::view-transition-new(root){animation:none}body{animation:none!important}.kx-rv,.kx-rv img{opacity:1!important;transform:none!important;transition:none!important}}"""
FIN_JS = r"""(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
function bands(){var e=document.body,g=0;while(e&&g++<10){var k=[].filter.call(e.children,function(c){return !/^(SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(c.tagName)&&!/(^|\s)(kh|kh-full|hv|a11y-bar)(\s|$)/.test(c.className||'')&&c.offsetHeight>40;});if(!k.length)return [];var t=k.reduce(function(a,c){return c.offsetHeight>a.offsetHeight?c:a;});if(k.length>=3&&t.offsetHeight<e.offsetHeight*.7)return k;e=t;}return [];}
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('kx-in');io.unobserve(x.target);}});},{rootMargin:'0px 0px -8% 0px'});
var H=innerHeight;bands().forEach(function(b){var r=b.getBoundingClientRect();if(r.top>H*.9&&!b.querySelector('iframe')){b.classList.add('kx-rv');io.observe(b);}});
setTimeout(function(){document.querySelectorAll('.kx-rv:not(.kx-in)').forEach(function(b){if(b.getBoundingClientRect().top<innerHeight)b.classList.add('kx-in');});},2500);})();"""
# Промежуточные ширины (761–1439): слепки свёрстаны под 1440, поэтому полосы страницы масштабируются целиком
# (zoom), а адаптивные части — шапка и первый экран «Афиша» — остаются как есть. Телефон держит #mob-css.
FIT_JS = r"""(function(){var R=document.documentElement;if(R.hasAttribute('data-resp'))return;
function bands(){var e=document.body,g=0;while(e&&g++<10){var k=[].filter.call(e.children,function(c){return !/^(SCRIPT|STYLE|LINK|NOSCRIPT)$/.test(c.tagName)&&!/(^|\s)(kh|kh-full|hv|a11y-bar|m-only)(\s|$)/.test(c.className||'')&&c.id!=='home-fs'&&!c.hasAttribute('data-fluid')&&c.offsetHeight>40;});if(!k.length)return [];var t=k.reduce(function(a,c){return c.offsetHeight>a.offsetHeight?c:a;});if(k.length>=3&&t.offsetHeight<e.offsetHeight*.7)return k;e=t;}return [];}
var B=null;function fit(){var w=R.clientWidth,z=(w>760&&w<1440)?w/1440:1;B=B||bands();B.forEach(function(b){b.style.zoom=z===1?'':z;});R.style.overflowX=z===1?'':'hidden';}
fit();addEventListener('resize',fit);})();"""
SPEC = '{"prerender":[{"where":{"and":[{"href_matches":"/site-design/*"},{"not":{"href_matches":"/app/*"}}]},"eagerness":"moderate"}]}'

RESP = {'deti.html', 'sobytie.html', 'catalog.html', 'exhibit.html', 'zal.html', 'first-screen.html', 'concepts/first-screens.html', 'soon.html'}

def run():
    os.chdir(ROOT)
    files = glob.glob('*.html') + glob.glob('concepts/*.html')
    for f in files:
        s = BeautifulSoup(open(f).read(), 'lxml')
        for n in s.select('meta[property^="og:"], meta[name="twitter:card"], meta[name="description"], link[rel="icon"], meta[name="theme-color"], #fin-css, #fin-js, #fin-fit, script[type=speculationrules], #map3d'): n.decompose()
        title = (s.title.string if s.title and s.title.string else 'Музей космонавтики').strip()
        if 'Музей космонавтики' not in title: title += ' — Музей космонавтики'
        if s.title: s.title.string = title
        desc = DESC.get(os.path.basename(f), 'Концепт нового сайта Музея космонавтики: экспонаты, афиша, билеты, залы и гид.')
        pre = '../' if f.startswith('concepts/') else ''
        head = ('<meta name="description" content="{d}"><meta property="og:type" content="website"><meta property="og:site_name" content="Музей космонавтики">'
                '<meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{site}og.png">'
                '<meta property="og:url" content="{site}{f}"><meta name="twitter:card" content="summary_large_image">'
                '<link rel="icon" href="{fav}"><meta name="theme-color" content="#101214">').format(d=desc, t=title, site=SITE, f=f, fav=FAV)
        s.head.insert(1, BeautifulSoup(head, 'html.parser'))
        s.head.append(BeautifulSoup('<style id="fin-css">' + FIN_CSS + '</style><script type="speculationrules">' + SPEC + '</script>', 'html.parser'))
        s.body.append(BeautifulSoup('<script id="fin-js">' + FIN_JS + '</script><script id="fin-fit">' + FIT_JS + '</script>', 'html.parser'))
        if f in RESP: s.html['data-resp'] = ''
        # 600 → 500
        for t in s.find_all(style=re.compile(r'font:\s*600 ')):
            t['style'] = re.sub(r'font:\s*600 ', 'font: 500 ', t['style'])
        if f == 'index.html':
            for a in s.find_all(['a', 'button']):
                if a.find_parent(class_='kh') or a.find_parent(class_='kh-full') or a.find_parent(class_='m-only'): continue
                st = a.get('style', '')
                if 'Купить билет' in a.get_text(' ', strip=True) and 'background: rgb(255, 79, 54)' in st:
                    sec = a.find_parent(attrs={'data-hero': True}); light = bool(sec) and sec['data-hero'].endswith('light')
                    ink = 'rgb(28, 26, 31)' if light else 'rgb(230, 223, 228)'
                    st = re.sub(r'background: rgb\(255, 79, 54\);', 'background: transparent;', st)
                    st = re.sub(r'color: rgb\([^)]*\);', 'color: %s;' % ink, st, count=1) if 'color:' in st else st + ' color: %s;' % ink
                    a['style'] = st + ' border: 1px solid %s;' % ink
                    for sp in a.find_all(['span', 'svg']):
                        if '11px' in sp.get('style', ''): sp['style'] = re.sub(r'color: rgb\([^)]*\);?', '', sp['style']) + ' color: rgb(255, 79, 54);'
                        elif sp.name == 'span' and 'color' in sp.get('style', ''): sp['style'] = re.sub(r'color: rgb\([^)]*\)', 'color: %s' % ink, sp['style'])
        if f == 'map.html':
            img = s.find('img', alt=re.compile('^3D-карта этажа'))
            if img:
                box = img.parent
                box.insert_after(BeautifulSoup(
                    '<div id="map3d" style="display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap">'
                    '<span id="m3note" style="font:400 12px \'Geist Mono\';letter-spacing:.05em;text-transform:uppercase;color:#8A8190">Живая 3D-карта / та же, что в&nbsp;гиде «Музей в&nbsp;кармане»</span>'
                    '<a href="../app/" target="_blank" rel="noopener" style="height:44px;display:inline-flex;align-items:center;padding:0 16px;border:1px solid #E6DFE4;border-radius:4px;color:#E6DFE4;font:500 14px Geist;text-decoration:none">Открыть в&nbsp;гиде →</a><script>' + MAP_JS + '</script></div>', 'html.parser'))
        o = str(s); open(f, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(len(files))

if __name__ == '__main__':
    run()
