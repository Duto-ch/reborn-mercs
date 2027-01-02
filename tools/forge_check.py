"""대장간 강화 연출: python3 tools/forge_check.py. 성공과 실패가 칸을 넘지 않는지, 다섯 단계째만 밖으로 나오는지, 연속 강화와 탭 바꾸기에서 찌꺼기가 남지 않는지 본다. 사진은 shots/forge_*.png"""
import asyncio, functools, http.server, io, os, threading
from playwright.async_api import async_playwright
from PIL import Image, ImageChops
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=R + '/site')); threading.Thread(target=sv.serve_forever, daemon=True).start()
SET = """(()=>{const s=G.st.s;s.top=s.best=45;s.stone=1e5;s.q=99;G.B.fx.drop=()=>0;s.day.d=new Date().toDateString();G.st.calc();G.ui.go('forge');
window.go=(ok,p)=>{const u=G.ui,k=u.gsel;u.ff?.end();u.ff=null;s.gear[k].p=p;s.gear[k].f=0;u.render();const R=Math.random;Math.random=()=>ok?0:.9999;u.hammer(0);Math.random=R;window.F=u.ff;u.ff=null};
window.left=()=>[document.querySelectorAll('#fitem canvas').length,document.querySelector('#fitem img').style.visibility,document.querySelector('.anv').style.cssText,document.querySelector('#fitem b').style.cssText].join('|')})()"""
bad = 0
def ok(v, m):
    global bad; bad += not v; print('OK ' if v else 'BAD', m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium'); g = await (await b.new_context(viewport=dict(width=390, height=844), device_scale_factor=2)).new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=30000); await g.wait_for_timeout(700); await g.evaluate(SET); await g.wait_for_timeout(600)
        q = await g.evaluate("(()=>{const r=document.querySelector('#fitem').getBoundingClientRect(),a=document.querySelector('.anv').getBoundingClientRect();return[r.x,r.y,r.right,r.bottom,a.x,a.y,a.right]})()")
        # 바늘이 흐르는 계기판은 숨기고, 수치 줄을 뺀 카드의 칸 둘레만 견준다
        await g.add_style_tag(content='.gauge{visibility:hidden}')
        clip = dict(x=0, y=q[5] + 2, width=q[2] + 16, height=q[3] - q[5] + 2); os.makedirs(R + '/shots', exist_ok=True)
        async def pic(): return Image.open(io.BytesIO(await g.screenshot(clip=clip))).convert('RGB')
        def spill(a, c):
            d = ImageChops.difference(a, c).convert('L').point(lambda v: 255 if v > 30 else 0); s = [round((q[i] - (clip['y'] if i % 2 else 0)) * 2) for i in range(4)]; d.paste(0, tuple(s)); return sum(d.histogram()[200:])
        for n, w, lv, ts in (('ok', 1, 3, (.1, .25, .38, .5, .7)), ('ng', 0, 6, (.1, .25, .4, .5, .7)), ('up', 1, 9, (.3, .65, .8, 1, 1.5))):
            await g.evaluate(f'go({w},{lv})'); base = None; m = 0; sheet = []
            for t in ts:
                await g.evaluate(f'F.draw({t})'); await g.wait_for_timeout(60); await g.evaluate(f'F.draw({t})'); i = await pic(); sheet.append(i)
                if t == ts[0]: base = i
                m = max(m, spill(base, i))
            o = Image.new('RGB', (sheet[0].width * len(ts), sheet[0].height)); [o.paste(i, (j * i.width, 0)) for j, i in enumerate(sheet)]; o.save(R + f'/shots/forge_{n}.png')
            ok(m > 3000 if n == 'up' else m == 0, f'{n}: 칸 밖에서 바뀐 점 {m}'); got = await g.evaluate("[G.st.s.gear[G.ui.gsel].p,document.querySelector('#fitem b').textContent]"); ok(got == [lv + w, f'+{lv + w}'], f'{n}: 단계 {got}')
            await g.evaluate('F.draw(9)'); ok(await g.evaluate('left()') == '0|||', f'{n}: 끝나면 그대로')
        # 단계 하락: 첫 난수는 실패, 둘째는 하락
        await g.evaluate("(()=>{const u=G.ui,g=G.st.s.gear[u.gsel],R=Math.random;g.p=13;g.f=0;u.render();let n=0;Math.random=()=>n++?0:.9999;u.hammer(0);Math.random=R;window.F=u.ff;u.ff=null;F.draw(.3)})()"); a = await g.evaluate("document.querySelector('#fitem b').textContent"); await g.evaluate('F.draw(.75);F.draw(.95)'); ok([a, await g.evaluate("document.querySelector('#fitem b').textContent")] == ['+13', '+12'] and await g.evaluate('left()') == '0|||', '하락: +13 → +12')
        # 인벤토리: 가진 것만 보이고, 누르면 그 장비 창이 뜨고 장착된다
        await g.evaluate("(()=>{const s=G.st.s;s.items={};s.eq={};[['weapon',5],['weapon',7],['ring',9],['boots',6]].forEach(([k,i])=>G.ui.gain(G.st.gain(k,i,20)));G.ui.render()})()"); ok(await g.locator('.bag button').count() == 4 and await g.locator('.bag .in').count() == 3, '인벤토리: 넷 중 셋 장착'); await g.evaluate("document.querySelector('#toasts').innerHTML='';document.querySelector('#panel').scrollTop=9999"); await g.wait_for_timeout(300); await g.screenshot(path=R + '/shots/forge_bag.png')
        await g.locator('.bag button[data-v=weapon][data-i="7"]').click(); await g.wait_for_timeout(300); await g.screenshot(path=R + '/shots/forge_item.png'); await g.locator('#modal [data-a=wear]').click(); await g.wait_for_timeout(200); ok(await g.evaluate('G.st.s.eq.weapon') == 7, '눌러서 장착'); await g.evaluate("G.ui.render()"); ok('장착' in await g.locator('.bag button[data-v=weapon][data-i="7"]').inner_text(), '인벤토리에 장착 표시'); await g.locator('#modal .x').click(); await g.wait_for_timeout(300)
        await g.evaluate("(()=>{const u=G.ui;G.st.s.gear[u.gsel].p=0;G.st.s.cnt.forge=0;u.fauto=1;u.fa=0;u.render();window.M=0;window.W=setInterval(()=>M=Math.max(M,document.querySelectorAll('#fitem canvas').length),30)})()"); await g.wait_for_timeout(5000)
        c = await g.evaluate("[G.st.s.cnt.forge,M]"); ok(c[0] >= 5 and c[1] == 2, f'연속 강화 5초: {c[0]}번, 캔버스 {c[1]}장')
        await g.evaluate("clearInterval(W);G.ui.fauto=0;G.ui.hammer(0);G.ui.go('train')"); await g.wait_for_timeout(300); ok(await g.evaluate("!G.ui.ff&&G.ui.tab==='train'&&!!document.querySelector('[data-hold=atk]')"), '도중에 탭을 바꾸면 끝남')
        await g.evaluate("G.ui.go('forge')"); await g.wait_for_timeout(200); await g.evaluate("G.ui.hammer(0);document.querySelectorAll('.gt')[2].click()"); await g.wait_for_timeout(200); ok(await g.evaluate('left()') == '0|||', '도중에 다른 장비를 고르면 끝남')
        ok(not er, f'오류 없음 {er[:2]}'); await b.close()
asyncio.run(main()); raise SystemExit(bad > 0)
