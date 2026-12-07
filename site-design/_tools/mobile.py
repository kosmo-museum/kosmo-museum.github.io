"""Мобильный слой для статичных слепков.

Страницы свёрстаны инлайн-стилями под 1440. Скрипт проходит по элементам со style,
решает, что им нужно на узком экране, ставит data-r="N" и собирает правила
в один <style id="mob-css"> c @media (max-width: 760px). Перезапуск безопасен:
старые data-r и mob-css удаляются.

    python3 _tools/mobile.py            # все десктопные страницы
"""
import re, glob, os, sys
from bs4 import BeautifulSoup

BP = 760
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def px(v):
    m = re.match(r'\s*(-?[\d.]+)px', v or '')
    return float(m.group(1)) if m else None

def parse(style):
    d = {}
    for part in style.split(';'):
        if ':' in part:
            k, v = part.split(':', 1); d[k.strip().lower()] = v.strip()
    return d

def is_deco(tag, st):
    if tag.get('aria-hidden') == 'true': return True
    if 'pointer-events' in st and 'none' in st['pointer-events']: return True
    if tag.name in ('svg', 'canvas') and st.get('position') == 'absolute': return True
    return False

def rules_for(tag, st, kids_n):
    r = {}
    pos = st.get('position', '')
    # ширины
    for k in ('width', 'min-width', 'flex-basis'):
        n = px(st.get(k))
        if n and n >= 300: r[k] = '100%' if k == 'width' else '0'
    if 'flex' in st:
        m = re.search(r'([\d.]+)px', st['flex'])
        if m and float(m.group(1)) >= 300: r['flex'] = '1 1 100%'
    mw = px(st.get('max-width'))
    # высоты композиций
    h = px(st.get('height'))
    hv = st.get('height', '')
    if tag.name not in ('img', 'video', 'canvas', 'svg') and ((h and h >= 300) or 'vh' in hv or hv == '100%'):
        r['height'] = 'auto'
    ov = st.get('overflow', '') + ' ' + st.get('overflow-x', '')
    if ('auto hidden' in ov or 'scroll hidden' in ov or 'auto' in st.get('overflow-x', '')) and 'flex' in st.get('display', ''):
        r.update({'flex-direction': 'column', 'overflow': 'visible'})
    fl = st.get('flex', '')
    if re.match(r'1 1 0(px|%)?$', fl) or fl in ('1', '1 1 0px'):
        r['flex'] = '1 1 100%'
    mt = px(st.get('margin-top'))
    if mt is not None and mt <= -40: r['margin-top'] = '0'
    mh = px(st.get('min-height'))
    if mh and mh >= 300: r['min-height'] = '0'
    # сетки
    g = st.get('grid-template-columns', '')
    if g and g not in ('1fr', 'none'):
        cols = re.findall(r'repeat\((\d+)', g)
        n = int(cols[0]) if cols else len(re.findall(r'minmax\([^)]*\)|\d+(?:\.\d+)?(?:px|fr|%)|auto', g))
        small_cards = n >= 3 and kids_n >= 4 and ('repeat' in g or len(set(re.findall(r'minmax\([^)]*\)|[\d.]+fr', g))) == 1)
        r['grid-template-columns'] = 'repeat(2,minmax(0,1fr))' if small_cards else 'minmax(0,1fr)'
        if n >= 2 and not small_cards: r['grid-template-columns'] = 'minmax(0,1fr)'
        gap = px(st.get('gap') or st.get('column-gap'))
        if gap and gap > 16: r['gap'] = '16px'
    # флекс-ряды
    if 'flex' in st.get('display', '') and 'column' not in st.get('flex-direction', '') and kids_n >= 2:
        r['flex-wrap'] = 'wrap'
        if 'flex-direction' in r: del r['flex-wrap']
        gap = px(st.get('gap'))
        if gap and gap > 24: r['gap'] = '16px'
    # поля
    pad = st.get('padding')
    if pad:
        p = [px(x) or 0 for x in pad.split()]
        if len(p) == 1: p = p * 4
        elif len(p) == 2: p = p * 2
        elif len(p) == 3: p = [p[0], p[1], p[2], p[1]]
        if len(p) == 4 and (p[1] >= 24 or p[3] >= 24 or p[0] >= 80 or p[2] >= 80):
            t, rr, b, l = p
            r['padding'] = '%dpx %dpx %dpx %dpx' % (min(t, 56) if t >= 80 else t, 16 if rr >= 24 else rr, min(b, 56) if b >= 80 else b, 16 if l >= 24 else l)
    for side in ('left', 'right'):
        v = px(st.get('padding-' + side))
        if v and v >= 24: r['padding-' + side] = '16px'
    for k in ('margin-left', 'margin-right'):
        v = px(st.get(k))
        if v and abs(v) >= 30: r[k] = '0'
    # шрифты
    fs = None
    m = re.search(r'(\d+(?:\.\d+)?)px\s*(?:/|\s)', st.get('font', '') + ' ')
    if m: fs = float(m.group(1))
    if px(st.get('font-size')): fs = px(st.get('font-size'))
    if fs and fs >= 34:
        r['font-size'] = '%dpx' % max(28, round(fs * (0.5 if fs >= 80 else 0.62)))
    if st.get('white-space') == 'nowrap' and fs and fs >= 24: r['white-space'] = 'normal'
    # абсолютное позиционирование внутри «плакатных» блоков — в поток
    if pos == 'absolute':
        par = tag.parent
        pst = parse(par.get('style', '')) if par is not None and par.has_attr('style') else {}
        ph = px(pst.get('height'))
        if ph and ph >= 300 and not is_deco(tag, st):
            r.update({'position': 'relative', 'left': 'auto', 'right': 'auto', 'top': 'auto', 'bottom': 'auto', 'transform': 'none', 'margin': '0 0 20px'})
            if px(st.get('width')) or 'width' in r: r['width'] = '100%'
            if px(st.get('height')) and px(st.get('height')) >= 200: r['height'] = 'auto'
        elif ph and ph >= 300 and is_deco(tag, st):
            r['display'] = 'none'
    return r

BASE = '''
html,body{overflow-x:hidden}
img,video{max-width:100%}
.kh-bar{gap:6px;padding:10px 12px!important}.kh-logo{padding:4px 6px 4px 0!important}.kh-logo svg{height:30px!important}
.kh-ico{display:none!important}.kh-menu{padding:0 12px!important;height:44px!important}.kh-buy{height:44px!important;margin-left:auto!important}
.kh-buy b{padding:0 12px 0 14px!important;font-size:14px!important}.kh-buy i{padding:0 10px!important;font-size:16px!important}
.cx-chips{flex-wrap:nowrap!important;overflow-x:auto;padding-bottom:4px;max-width:100%}.cx-chips button{white-space:nowrap}
.cx-hall{grid-template-columns:1fr!important;gap:6px!important;padding-top:32px!important}.cx-hall h2{font-size:32px!important}
.cx-bar{padding:10px 16px!important;top:64px!important}.cx-row{gap:12px!important}
.d-only{display:none!important}.m-only{display:block!important}
[data-m-hide]{display:none!important}
'''

def run(files):
    for f in files:
        html = open(f).read()
        s = BeautifulSoup(html, 'lxml')
        for n in s.select('#mob-css'): n.decompose()
        for t in s.select('[data-r]'): del t['data-r']
        if not s.find('meta', attrs={'name': 'viewport'}):
            s.head.insert(0, BeautifulSoup('<meta name="viewport" content="width=device-width,initial-scale=1">', 'html.parser'))
        css, n = [], 0
        for tag in s.body.find_all(style=True):
            if tag.find_parent(class_='m-only'): continue
            if tag.find_parent(class_='kh') or 'kh' in (tag.get('class') or []): continue
            if tag.find_parent(attrs={'data-m-keep': True}): continue
            st = parse(tag['style'])
            kids_n = len([c for c in tag.children if getattr(c, 'name', None)])
            r = rules_for(tag, st, kids_n)
            if not r: continue
            n += 1; tag['data-r'] = str(n)
            css.append('[data-r="%d"]{%s}' % (n, ';'.join('%s:%s!important' % kv for kv in r.items())))
        s.head.append(BeautifulSoup('<style id="mob-css">.m-only{display:none}@media (max-width:%dpx){%s%s}</style>' % (BP, BASE, ''.join(css)), 'html.parser'))
        out = str(s)
        open(f, 'w').write(out if out.lower().startswith('<!doctype') else '<!doctype html>\n' + out)
        print(f, n)

if __name__ == '__main__':
    os.chdir(ROOT)
    files = sys.argv[1:] or [f for f in glob.glob('*.html') if not f.startswith('mobile-') and f not in ('soon.html',)]
    run(files)
