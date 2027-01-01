"""스킬 버튼 시안을 0.05초마다 찍어 한 줄로 잇는다: python3 shoot.py [붙일 폴더] → sk_{now,a,b,c,d}.png 와 확인용 film.png. 시안 코드는 board/play/skbtn.js"""
import asyncio, functools, http.server, threading, io, os
from playwright.async_api import async_playwright
from PIL import Image
G = os.path.abspath(os.path.dirname(__file__) + '/../../../..'); O = os.path.dirname(os.path.abspath(__file__)) + '/'
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s, p): p = p.split('?')[0]; return G + ('/board' if p.startswith('/play') else '/site') + p
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H)); threading.Thread(target=sv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{sv.server_port}/'
T = [40, 100, 160, 220, 300, 380, 440, 520]; KEY = dict(now=100, a=100, b=300, c=220, d=220)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME')); film = Image.new('RGB', (188 * len(T), 160 * 5))
        async def one(n, k):
            g = await b.new_page(viewport=dict(width=188, height=160), device_scale_factor=2); g.on('pageerror', lambda e: print('ERR', k, e)); await g.clock.install(time=0); await g.goto(U + 'ui/'); await g.clock.pause_at(1000)
            await g.set_content(f'<base href="{U}"><style>*{{box-sizing:border-box}}body{{margin:0}}button{{font:inherit;background:none;margin:0}}</style><div id="x"></div>'); await g.evaluate(f"import('{U}play/skbtn.js').then(m=>m.default()).then(f=>f(x,'{k}'))"); await g.wait_for_timeout(1) if 0 else None
            await g.evaluate("for(const a of document.getAnimations())a.pause();x.children[1].onpointerdown({type:'pointerdown'});"); t0 = 0
            for i, t in enumerate(T):
                await g.clock.run_for(t - t0); await g.evaluate(f"for(const a of document.getAnimations()){{if(a.playState!=='paused')a.pause();const e=a.effect.getComputedTiming().endTime,t=(a.currentTime||0)+{t - t0};a.currentTime=Math.min(t,e);if(t>=e)a.finish()}}"); t0 = t
                im = Image.open(io.BytesIO(await g.screenshot())).convert('RGB'); film.paste(im.resize((188, 160)), (i * 188, n * 160))
                if t == KEY[k]: im.save(O + f'sk_{k}.png')
        await asyncio.gather(*[one(n, k) for n, k in enumerate(('now', 'a', 'b', 'c', 'd'))]); film.save('/tmp/film.png' if 0 else O + 'film.png')
asyncio.run(main())
