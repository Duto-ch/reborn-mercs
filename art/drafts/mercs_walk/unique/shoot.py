"""유니크 걷기 비교를 게임 화면에서 찍는다: python3 shoot.py 지금사이트 새사이트 → now.webp, a.webp 와 확인용 film.png"""
import asyncio, sys, io, functools, http.server, threading, os
from playwright.async_api import async_playwright
from PIL import Image
O = os.path.dirname(os.path.abspath(__file__)) + '/'; N = 16
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
J = """async()=>{const {st,B,view,ui}=G,s=st.s;window.requestAnimationFrame=()=>0;document.head.insertAdjacentHTML('beforeend','<style>.mo,#skills,#fev,#ram,#stg,#where{display:none!important}</style>');
const W=['ragnar','arthur','ivar','richard','freydis','william'];s.q=40;s.day.d=new Date().toDateString();for(const i of W)s.mercs[i]={s:1,c:0};s.top=s.best=s.cur=43;s.party=W;s.slot=6;st.calc();B.begin();await view.biome(D0.STG.bio(8),true);for(let i=0;i<40;i++){B.step(1/60);B.flush();view.frame(B,1/60,1/60)}
B.phase='march';B.sv=84;B.m=[];B.boss=null;B.h.forEach((h,i)=>{h.ph=0;h.an=0});view.fx=[];view.nums=[];
window.T=(d)=>{B.h.forEach((h,i)=>{h.x=view.vw*(.2+.3*(i%3));h.y=i<3?8:58;h.an=0;h.mv=0;h.hop=0;h.kb=0;h.hp=h.max||h.hp});B.scroll+=84*d;B.phase='march';B.sv=84;view.frame(B,d,d)};return [B.h.length,view.vw]}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        async def one(d):
            s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=d)); threading.Thread(target=s.serve_forever, daemon=True).start(); F = []
            g = await b.new_page(viewport=dict(width=390, height=760), device_scale_factor=2); g.on('pageerror', lambda e: print('ERR', str(e)[:200])); await g.goto(f'http://127.0.0.1:{s.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000)
            await g.evaluate("import('./js/data.js').then(m=>{window.D0=m})"); print(await g.evaluate(J))
            for i in range(N + 1):
                u = await g.evaluate("()=>{T(.04);return document.querySelector('#cv').toDataURL()}"); import base64; F.append(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB'))
            return F[1:]
        A, B = await asyncio.gather(*[one(d) for d in sys.argv[1:3]]); await b.close(); print(A[0].size); w, h = A[0].size
        R = []
        for a, c in zip(A, B):
            box = (0, int(h * .40), w, int(h * .92)); x, y = a.crop(box), c.crop(box); o = Image.new('RGB', (w, y.height * 2 + 6), '#2b1d2f'); o.paste(x, (0, 0)); o.paste(y, (0, x.height + 6)); R.append(o)
        for n, Z in (('now', A), ('a', B)): Z = [z.crop(box) for z in Z]; Z[0].save(O + n + '.webp', save_all=True, append_images=Z[1:], duration=40, loop=0, quality=84, method=4)
        f = Image.new('RGB', (w * 3, R[0].height * 2)); [f.paste(R[k * 2 + 1], (k % 3 * w, k // 3 * R[0].height)) for k in range(6)]; f.save(O + 'film.png')
asyncio.run(main())
