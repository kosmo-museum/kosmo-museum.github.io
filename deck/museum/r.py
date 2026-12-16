# Рендер презентации: PNG каждого слайда + PDF 1920x1080.
# Нужны: pip install playwright && playwright install chromium. Запуск из любого места: python3 deck/museum/r.py
import http.server, threading, pathlib, functools
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent; ROOT = D.parent.parent
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT)))
srv.RequestHandlerClass.log_message = lambda *a: None
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f'http://127.0.0.1:{srv.server_address[1]}/deck/museum/index.html'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto(url); pg.wait_for_timeout(2500); pg.evaluate('document.fonts.ready')
    (D / 'png').mkdir(exist_ok=True)
    for i, s in enumerate(pg.query_selector_all('section.s')): s.screenshot(path=str(D / 'png' / f'p{i+1:02d}.png'))
    pg.pdf(path=str(D / 'out.pdf'), width='1920px', height='1080px', print_background=True, prefer_css_page_size=True)
    b.close()
srv.shutdown(); print('готово:', D / 'out.pdf')
