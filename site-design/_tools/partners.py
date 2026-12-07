"""Логотипы партнёров вместо «[логотип]» — файлы с kosmo-museum.ru (assets/partners/).
Логотипы — одним цветом под тему страницы (на тёмном белые, на светлом чёрные), при наведении — свой цвет.
Баннеры проектов («Гранты России», «Лица Победы», «Кадровый центр») — картинкой, приглушённо. Перезапуск безопасен.
    python3 _tools/partners.py"""
import os, re, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)
P = [  # подпись на странице → файл, ссылка, баннер ли
    ('Департамент культуры', 'dk.webp', 'https://www.mos.ru/kultura/', 0),
    ('Культура Москвы', 'mosculture.svg', 'https://kultura.mos.ru/', 0),
    ('Мосбилет', 'mosbilet.webp', 'https://bilet.mos.ru/', 0),
    ('Роскосмос', 'roscosmos.svg', 'https://www.roscosmos.ru/', 0),
    ('ТАСС', 'tass.svg', 'https://tass.ru/', 1),
    ('Гранты России', 'grants.webp', 'https://grants.culture.ru/', 1),
    ('Лица Победы', 'pobedy.webp', 'https://historydepositarium.ru/', 1),
    ('Кадровый центр', 'hr.webp', 'http://hrculturemos.ru/bank/', 1),
]
CSS = """<style id="partners-css">
.pt-tile{display:flex!important;flex-direction:column;gap:12px;text-decoration:none;transition:background .25s}
.pt-tile img{max-height:46px;max-width:78%;object-fit:contain;transition:filter .25s,opacity .25s}
.pt-tile.ban img{max-height:64px;max-width:84px;filter:grayscale(1);opacity:.7}
.pt-tile small{font:400 11px Geist;color:#6B6270;line-height:1.3}
.pt-tile:not(.ban) small{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.pt-tile img[src$='dk.webp']{max-height:56px;max-width:86%}
.pt-dark img{filter:brightness(0) invert(1);opacity:.72}.pt-dark.ban img{filter:grayscale(1);opacity:.7}
.pt-light img{filter:brightness(0);opacity:.75}.pt-light.ban img{filter:grayscale(1);opacity:.8}
.pt-tile:hover img{filter:none;opacity:1}
.pt-dark:hover{background:#1A181D!important}
</style>"""
for f in glob.glob('*.html') + glob.glob('concepts/*.html'):
    h = open(f).read()
    if '[логотип]' not in h and 'pt-tile' not in h: continue
    s = BeautifulSoup(h, 'lxml'); n = 0
    pre = '../assets/partners/' if f.startswith('concepts/') else 'assets/partners/'
    for t in s.find_all(string=re.compile(r'\[логотип\]')):
        tile = t.find_parent().find_parent()
        name = tile.get_text(' ', strip=True).replace('[логотип]', '').strip()
        hit = next((x for x in P if x[0] in name), None)
        if not hit: continue
        st = tile.get('style', '')
        dark = re.search(r'background:\s*rgb\((\d+)', st)
        dark = (int(dark.group(1)) < 90) if dark else True
        a = s.new_tag('a', href=hit[2], target='_blank', rel='noopener')
        a['style'] = st; a['class'] = ['pt-tile', 'pt-dark' if dark else 'pt-light'] + (['ban'] if hit[3] else [])
        a['aria-label'] = name
        img = s.new_tag('img', src=pre + hit[1], alt=name, loading='lazy'); a.append(img)
        sm = s.new_tag('small'); sm.string = name; a.append(sm)
        tile.replace_with(a); n += 1
    for x in s.select('#partners-css'): x.decompose()
    if s.select('.pt-tile'): s.head.append(BeautifulSoup(CSS, 'html.parser'))
    o = str(s); open(f, 'w').write(o if o.lower().startswith('<!doctype') else '<!doctype html>\n' + o)
    print(f, n)
