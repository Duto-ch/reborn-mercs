"""글꼴 시안 2차: 진짜 게임 화면에 글꼴을 입혀 찍는다. python3 game.py <@noonnu 꾸러미를 푼 폴더>. 숫자(갈무리11)는 그대로 두고 글자만 바꾼다"""
import asyncio, functools, glob, http.server, io, os, sys, threading
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../../site'); F = os.path.abspath(sys.argv[1])
L = dict(now='', a='maplestory-otf-bold', b='bazzi', c='yg-jalnan', d='cafe24-ssurround', e='one-mobile-pop', f='bitbit', g='cafe24-dangdanghae', h='nexon-football-gothic-ba1', i='gmarket-sans-medium')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=sv.serve_forever, daemon=True).start()
SET = """(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar','helga','colin','stein'])s.mercs[i]={s:2,c:1};s.top=45;s.best=42;s.q=12;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=128;s.train.atk=132;s.train.crit=30;s.gold=5e6;s.gem=3200;s.opt.auto=0;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=6;s.farm=1;B.begin();ui.go('train');document.querySelector('#hand')?.remove()})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); q = asyncio.Semaphore(4)
        async def one(k, d):
            async with q:
                c = await b.new_context(viewport=dict(width=376, height=780), device_scale_factor=1.5); g = await c.new_page()
                if d:
                    f = sorted(glob.glob(f'{F}/{d}/package/**/*.woff*', recursive=True))[0]; body = open(f, 'rb').read(); await g.route('**/sunflower-*', lambda r: r.fulfill(body=body, content_type='font/woff'))
                await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000); await g.evaluate(SET)
                if d: await g.evaluate("""async()=>{await document.fonts.load('40px Sun','가');const c=document.createElement('canvas').getContext('2d'),T='적 전체에 공격력 피해를 주고 용병 모집';c.font='40px Sun';const n=c.measureText(T).width,z=Math.min(112,Math.max(70,%s/n*100));for(const s of document.styleSheets)for(const r of s.cssRules)if(r instanceof CSSFontFaceRule&&/Sun/.test(r.style.fontFamily)&&/sunflower/.test(r.cssText))r.style.setProperty('size-adjust',z+'%%');return z}""" % W[0])
                else: W.append(await g.evaluate("async()=>{await document.fonts.load('40px Sun','가');const c=document.createElement('canvas').getContext('2d');c.font='40px Sun';return c.measureText('적 전체에 공격력 피해를 주고 용병 모집').width}"))
                P = []; await g.wait_for_timeout(1500); await g.evaluate("G.ui.cast(G.B.h[1],G.B.h[1].c.sk,0)"); await g.wait_for_timeout(420); P.append(await g.screenshot())
                await g.evaluate("G.ui.go('merc')"); await g.wait_for_timeout(300); await g.locator('#panel .mc[data-v=isolde]').last.click(); await g.wait_for_timeout(700); P.append(await g.screenshot())
                await g.evaluate("document.querySelectorAll('.mo').forEach(e=>e.remove());G.ui.go('trip')"); await g.wait_for_timeout(500); P.append(await g.screenshot())
                I = [Image.open(io.BytesIO(x)).convert('RGB') for x in P]; I[0].save(f'{D}/game_{k}.webp', save_all=True, append_images=I[1:], duration=2600, loop=0, quality=88, method=4); print(k, d, I[0].size, flush=True); await c.close()
        W.clear(); await one('now', ''); await asyncio.gather(*[one(k, d) for k, d in L.items() if d]); await b.close()
W = []
asyncio.run(main())
