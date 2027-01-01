"""배경 사진: 같은 전투를 배경만 흘려 네 번 찍는다. python3 tools/bgshot.py [사이트 폴더] 접두어 칸,칸 → shots/접두어_칸_[메뉴 0·1]_[0~3].png
칸 번호는 0부터라 8-3 = 38, 9-3 = 43. 시안은 site/ 를 복사해 고친 폴더를 앞에 적어 나란히 본다."""
import asyncio, sys, functools, http.server, threading, os
from playwright.async_api import async_playwright
from paths import G
D, P, N = (sys.argv[1:] if len(sys.argv) > 3 else [str(G / 'site')] + sys.argv[1:])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=D)); threading.Thread(target=s.serve_forever, daemon=True).start()
J = """(n)=>(async()=>{const {st,B,view,ui,D}=G,s=st.s;let a=7;Math.random=()=>{a=(a*16807)%2147483647;return a/2147483647};window.requestAnimationFrame=()=>0;
s.opt.auto=1;s.gem=99999;s.tut={};st.pull(10,true);st.pull(100);s.party=st.best5();s.top=90;s.q=20;s.day.d=new Date().toDateString();s.train.atk=Math.round(n*5);s.train.hp=100+n*12;s.cur=s.best=n;st.calc();B.begin();await view.biome(D.STG.bio(n),true);
window.R=(t)=>{let k=0;while(k<t){const d=1/60*view.ts;B.step(d);B.flush();view.frame(B,d,1/60);ui.frame(1/60);k+=1/60}};s.cur=s.best=n;R(1.5);ui.live()})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME'), args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        async def one(n):
            c = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2); pg = await c.new_page(); pg.on('pageerror', lambda e: print('ERR', n, str(e)[:200]))
            await pg.goto(f'http://127.0.0.1:{s.server_address[1]}/index.html'); await pg.wait_for_function('window.ok', timeout=60000); await pg.evaluate(J, n)
            for low in (0, 1):
                if low:   # 메뉴를 내려 전장을 넓힌다
                    await pg.evaluate('()=>document.querySelector(".tab.on").click()')
                    for _ in range(40): await pg.evaluate('R(.05)'); await pg.wait_for_timeout(15)
                for i in range(4):
                    await pg.evaluate('(i)=>{const {B,view}=G;B.scroll=i*260;view.nums=[];view.frame(B,0,0)}', i)
                    await pg.screenshot(path=str(G / f'shots/{P}_{n}_{low}_{i}.png'))
        (G / 'shots').mkdir(exist_ok=True)
        await asyncio.gather(*[one(int(n)) for n in N.split(',')])
asyncio.run(main())
