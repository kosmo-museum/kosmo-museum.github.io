# Рендер короткой презентации: PNG каждого слайда + PDF 1920x1080.
# Нужны: pip install playwright && playwright install chromium (или свой Chrome в CHROME).
import asyncio, os, pathlib
from playwright.async_api import async_playwright
D = pathlib.Path(__file__).resolve().parent
CHROME = os.environ.get('CHROME')  # например /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
async def main():
  async with async_playwright() as p:
    b = await p.chromium.launch(**({'executable_path': CHROME} if CHROME else {}))
    pg = await b.new_page(viewport={'width':1920,'height':1080})
    await pg.goto((D/'index.html').as_uri()); await pg.wait_for_timeout(1500)
    await pg.evaluate('document.fonts.ready')
    (D/'png').mkdir(exist_ok=True)
    for i, s in enumerate(await pg.query_selector_all('section')): await s.screenshot(path=str(D/'png'/f'p{i+1}.png'))
    await pg.pdf(path=str(D/'out.pdf'), width='1920px', height='1080px', print_background=True, prefer_css_page_size=True)
    await b.close()
asyncio.run(main())
