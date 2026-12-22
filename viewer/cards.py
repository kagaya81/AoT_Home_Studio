# home page pictures: a cutaway of each unit from above, straight from the built viewer. Run after `npm run build`.
#   python cards.py            all units
#   python cards.py c1 d1      only these
import sys,io,os,asyncio,http.server,threading,functools
from PIL import Image
from playwright.async_api import async_playwright
PUB=os.path.join(os.path.dirname(os.path.abspath(__file__)),'pub')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=PUB)); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
async def main(units):
    async with async_playwright() as p:
        b=await p.chromium.launch(**({'executable_path':os.environ['CHROME']} if os.environ.get('CHROME') else {}))
        for u in units:
            pg=await b.new_page(viewport=dict(width=1200,height=800))
            await pg.goto(f'http://127.0.0.1:{port}/?still=1&dpr=1&webgl=1#{u}'); await pg.wait_for_function('window.__ready',timeout=240000)
            await pg.add_style_tag(content='body>*:not(#view){display:none!important}')
            await pg.evaluate("__t.setMode('doll');__t.doll.r*=1.1;__t.frame()"); await pg.wait_for_timeout(300)
            Image.open(io.BytesIO(await pg.screenshot())).convert('RGB').save(f'{PUB}/img/{u}.webp',quality=82,method=6); print(u,'done',flush=True); await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1:] or ['c1','c2p','c3s','c4s','d1','d2f','d3f','d4p','e1']))
