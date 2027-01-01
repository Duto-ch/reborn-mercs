"""승급 연출 시안을 게임의 용병 정보 창에서 찍는다: python3 shoot.py → {now,a,b,c}.webp(움직임)와 확인용 film.png"""
import asyncio, functools, http.server, threading, io, os
from playwright.async_api import async_playwright
from PIL import Image
O = os.path.dirname(os.path.abspath(__file__)) + '/'; G = os.path.abspath(O + '../../../..')
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s, p): p = p.split('?')[0]; return O + 'mod.js' if p == '/mod.js' else G + '/site' + p
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H)); threading.Thread(target=sv.serve_forever, daemon=True).start()
WHO = dict(now='arthur', a='arthur', b='arthur', c='arthur')
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        async def one(k):
            g = await b.new_page(viewport=dict(width=390, height=760)); g.on('pageerror', lambda e: print('ERR', k, str(e)[:200])); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000)
            await g.evaluate("(who)=>{const {ui,st,B}=G,s=st.s,C=st.art.chars;s.q=40;s.day.d=new Date().toDateString();for(const i in C)s.mercs[i]={s:5,c:0};st.calc();ui.go('merc');ui.info(who)}", WHO[k]); await g.wait_for_timeout(900); await g.evaluate("()=>{G.ui.frame=()=>0;G.ui.live=()=>0;G.B.step=()=>0;for(const a of document.getAnimations())a.cancel()}")
            await g.evaluate(f"import('/mod.js').then(m=>{{window.M=m.make(document.querySelector('.hero'),'{k}',5)}})"); d = await g.evaluate('M.dur'); F = []
            for i in range(int((d + .35) * 20)): await g.evaluate(f'M.draw({i / 20})'); F.append(Image.open(io.BytesIO(await g.screenshot(clip=dict(x=4, y=200, width=382, height=222)))).convert('RGB'))
            F[0].save(O + k + '.webp', save_all=True, append_images=F[1:], duration=[50] * (len(F) - 1) + [900], loop=0, quality=82, method=4); await g.close(); return F
        R = await asyncio.gather(*[one(k) for k in WHO]); await b.close()
        n = 12; film = Image.new('RGB', (382 * 6, 222 * 2 * 3))
        for r, F in enumerate(R[1:]):
            for i in range(n): film.paste(F[min(len(F) - 1, int(i * (len(F) - 6) / (n - 1)) + 1)], (i % 6 * 382, (r * 2 + i // 6) * 222))
        film.save(O + 'film.png')
asyncio.run(main())
