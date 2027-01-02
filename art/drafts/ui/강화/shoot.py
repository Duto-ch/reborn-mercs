"""강화 연출 시안을 게임의 대장간에서 찍는다: python3 shoot.py [2|3|4|5|6|7] [now a b c] (숫자는 몇 차: mod2.js → 2차/) → {now,a,b,c}.webp(성공 → 실패 → 다섯 단계째 성공)와 확인용 film_*.png"""
import asyncio, functools, http.server, io, os, sys, threading
from urllib.parse import unquote
from playwright.async_api import async_playwright
from PIL import Image
O = os.path.dirname(os.path.abspath(__file__)) + '/'; G = os.path.abspath(O + '../../../..')
V = sys.argv[1] if sys.argv[1:] and sys.argv[1] in '234567' else ''; P = O + (V + '차/' if V else ''); os.makedirs(P, exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def translate_path(s, p): p = unquote(p.split('?')[0]); return O + f'mod{V}.js' if V and p == '/mod.js' else O + p[1:] if p == '/mod.js' or p.startswith('/조각/') else G + '/site' + p
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H)); threading.Thread(target=sv.serve_forever, daemon=True).start()
SC = [('ok', 3, 1), ('ng', 6, 0), ('up', 9, 1)]; FPS = 25; KS = sys.argv[1 + bool(V):] or ['now', 'a', 'b', 'c']
SET = """(p)=>{const {ui,st}=G,s=st.s;s.gear[ui.gsel].p=p;s.gear[ui.gsel].f=0;s.stone=9999;ui.render();ui.live0.call(ui);ui.dial(9)}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        async def one(k):
            g = await b.new_page(viewport=dict(width=390, height=844)); g.on('pageerror', lambda e: print('ERR', k, str(e)[:300])); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000)
            await g.evaluate("()=>{const {ui,st}=G,s=st.s;s.q=40;s.day.d=new Date().toDateString();s.stone=9999;let i=2;for(const k in s.gear)s.gear[k].p=i++;st.calc();ui.go('forge')}"); await g.wait_for_timeout(900)
            # 게임을 멈추고, 수치를 적는 live 만 손으로 부른다
            await g.evaluate("()=>{const ui=G.ui;ui.live0=ui.live;ui.frame=()=>0;ui.live=()=>0;G.B.step=()=>0;ui.toast=()=>0;ui.gp=.5;window.rn=Math.random}"); await g.evaluate("import('/mod.js').then(async m=>{await m.load();window.M=m})")
            F = []; L = []; r = await g.evaluate("()=>{const a=document.querySelector('.gtabs').getBoundingClientRect(),b=document.querySelector('#fbtn').getBoundingClientRect();return [a.top-6,b.bottom+6]}"); clip = dict(x=4, y=r[0], width=382, height=min(r[1], 760) - r[0])
            for kind, lv, ok in SC:
                await g.evaluate(SET, lv); await g.evaluate("()=>{for(const a of document.getAnimations())a.cancel()}")
                if k == 'now':   # 지금 게임의 것: 진짜로 두드리고 CSS 움직임의 시각만 옮긴다
                    d = .8; F.append(Image.open(io.BytesIO(await g.screenshot(clip=clip))).convert('RGB')); await g.evaluate("(ok)=>{const T=window.setTimeout;window.setTimeout=()=>0;let n=0;Math.random=()=>n++?rn():ok?0:.9999;G.ui.hammer(0);Math.random=rn;window.setTimeout=T;G.ui.live0.call(G.ui);G.ui.dial(9);window.AN=document.getAnimations();AN.forEach(a=>a.pause())}", ok)
                else: await g.evaluate("""([k,kind,ok])=>{const ui=G.ui,s=G.st.s,o=s.gear[ui.gsel],q=(x)=>document.querySelector(x),snap=()=>[q('#fitem b').textContent,q('#fitem').style.cssText,[...document.querySelectorAll('.anv .kv b')].map(e=>e.innerHTML),q('.gt.on b').textContent];const a=snap();ok?(o.p++,o.f=0):o.f++;ui.render();ui.live0.call(ui);ui.dial(9);const z=snap(),put=(v)=>{q('#fitem b').textContent=v[0];q('#fitem').style.cssText=v[1];document.querySelectorAll('.anv .kv b').forEach((e,i)=>e.innerHTML=v[2][i]);q('.gt.on b').textContent=v[3]};put(a);for(const x of document.getAnimations())x.cancel();return M.make(k,kind,()=>put(z)).then(e=>{window.E=e})}""", [k, kind, ok]); d = await g.evaluate('E.dur')
                for i in range(int((d + .3) * FPS)):
                    await g.evaluate("(t)=>AN.forEach(a=>a.currentTime=t*1000)" if k == 'now' else '(t)=>E.draw(t)', i / FPS); F.append(Image.open(io.BytesIO(await g.screenshot(clip=clip))).convert('RGB')); L.append((kind, i / FPS, F[-1]))
                if k != 'now': await g.evaluate('E.end()')
                F += [F[-1]] * 8
            F[0].save(P + k + '.webp', save_all=True, append_images=F[1:], duration=1000 // FPS, loop=0, quality=80, method=3); await g.close()
            if k != 'now':
                w, h = F[0].size; film = Image.new('RGB', (w * 6, h * 6))
                for r, (kind, *_) in enumerate(SC):
                    A = [f for q, _, f in L if q == kind]; n = len(A) - 8
                    for i in range(12): film.paste(A[min(len(A) - 1, int(i * n / 11) if kind == 'up' else i * 2)], (i % 6 * w, (r * 2 + i // 6) * h))
                film.resize((w * 4, h * 4), 1).save(P + f'film_{k}.png')
        await asyncio.gather(*[one(k) for k in KS]); await b.close()
asyncio.run(main())
