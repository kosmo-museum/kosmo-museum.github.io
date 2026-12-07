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

def run():
    os.chdir(ROOT)
    files = glob.glob('*.html') + glob.glob('concepts/*.html')
    for f in files:
        s = BeautifulSoup(open(f).read(), 'lxml')
        for n in s.select('meta[property^="og:"], meta[name="twitter:card"], meta[name="description"], link[rel="icon"], meta[name="theme-color"], #fin-css, #map3d'): n.decompose()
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
                    '<span style="font:400 12px \'Geist Mono\';letter-spacing:.05em;text-transform:uppercase;color:#8A8190">Та же карта, что в&nbsp;гиде «Музей в&nbsp;кармане»</span>'
                    '<button type="button" id="m3open" style="height:44px;padding:0 16px;border:1px solid #E6DFE4;border-radius:4px;background:none;color:#E6DFE4;font:500 14px Geist;cursor:pointer">Живая 3D-карта →</button></div>'
                    '<script>(function(){var b=document.getElementById("m3open");if(!b)return;b.onclick=function(){var box=document.querySelector("img[alt^=\'3D-карта этажа\']").parentElement;'
                    'try{localStorage.setItem("kosmoHP","1");localStorage.setItem("kosmoOnboarded","1");}catch(e){}'
                    'box.innerHTML=\'<iframe title="3D-карта музея из гида" src="../app/" style="position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:12px;background:#07080A" loading="lazy"></iframe>\';'
                    'var f=box.querySelector("iframe");f.onload=function(){var t=0;(function go(){try{if(f.contentWindow.showTab){f.contentWindow.showTab("map");return;}}catch(e){}if(++t<40)setTimeout(go,250);})();};'
                    'b.textContent="Карта из гида открыта";b.disabled=true;b.style.opacity=".5";};})();</script>', 'html.parser'))
        o = str(s); open(f, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(len(files))

if __name__ == '__main__':
    run()
