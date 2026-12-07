"""Подключает kx.js ко всем страницам и кладёт данные, которые слепку не достались (window.KX):
ответы FAQ (пушкинская карта, аудиогид) и данные карты (этажи, залы, позиции экспонатов).
Ещё превращает пункты списка на первом экране главной в ссылки. Перезапуск безопасен.

    python3 _tools/interact.py
"""
import re, json, os, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = 'source-claude-design/'

def const(src, name):
    m = re.search(r'const %s = (.*?);\n' % name, src, re.S)
    return json.loads(m.group(1)) if m else None

def data_for(f):
    if f == 'pushkin.html': return {'faq': const(open(SRC + 'Pushkin.dc.html').read(), 'FAQ')}
    if f == 'audioguide.html': return {'faq': const(open(SRC + 'AudioGuide.dc.html').read(), 'FAQ')}
    if f == 'map.html':
        cat = open(SRC + 'Catalog.dc.html').read(); mp = open(SRC + 'Map.dc.html').read()
        EX = const(cat, 'EX'); H = const(cat, 'HALLS'); MAP = const(mp, 'MAP')
        amap = {x.split('.')[0]: 'assets/' + x for x in os.listdir('assets')}
        ex = [{'id': str(e['id']), 'name': e['name'], 'floor': 'lower' if e['lower'] else 'upper', 'img': amap.get((e.get('img') or '').split('/')[-1], '')} for e in EX]
        cnt = lambda k: sum(1 for e in EX if e['hall'] == k)
        halls = {fl: [[v['name'], str(cnt(k)) if cnt(k) else '—'] for k, v in H.items() if v['floor'] == fl] for fl in ('upper', 'lower')}
        return {'map': {'img': {'upper': amap['6d178f57cc9582727b94a1f9e8bbd9cb'], 'lower': amap['72ddcf759b05965be379379ccc61769b']},
                        'pos': MAP['pos'], 'ex': ex, 'halls': halls}}
    return None

HERO = {'Космическая ёлка': 'event.html', 'Музейная неделя': 'tickets.html', '«Гайя Генезис»': 'event.html', 'Экспонат дня': 'exhibit-sputnik.html'}

def run():
    os.chdir(ROOT)
    files = glob.glob('*.html') + glob.glob('concepts/*.html')
    for f in files:
        s = BeautifulSoup(open(f).read(), 'lxml')
        for n in s.select('#kx-data, script[src$="kx.js"]'): n.decompose()
        d = data_for(f)
        if d: s.body.append(BeautifulSoup('<script id="kx-data">window.KX=%s</script>' % json.dumps(d, ensure_ascii=False).replace('</', '<\\/'), 'html.parser'))
        s.body.append(BeautifulSoup('<script src="%skx.js" defer></script>' % ('../' if f.startswith('concepts/') else ''), 'html.parser'))
        if f in ('index.html', 'index-light.html', 'index-composition.html'):
            for b in s.find_all('button'):
                if b.find_parent(class_='kh') or b.find_parent(class_='kh-full'): continue
                t = re.sub(r'\s+', ' ', b.get_text(' ', strip=True))
                hit = next((u for k, u in HERO.items() if t.endswith(k)), None)
                if hit and re.match(r'^0\d ', t):
                    b.name = 'a'; b['href'] = hit
                    for a in ('type', 'onclick', 'aria-pressed'):
                        if a in b.attrs: del b[a]
        out = str(s); open(f, 'w').write(out if out.lower().startswith('<!doctype') else '<!doctype html>\n' + out)
    print(len(files))

if __name__ == '__main__':
    run()
