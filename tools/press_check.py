"""버튼을 눌렀을 때의 반응: python3 tools/press_check.py. 눌림이 풀리는지, 사는 줄에 +n 이 뜨는지, 모든 탭에서 눌린 채 남는 버튼이 없는지 본다"""
import asyncio, functools, http.server, os, sys, threading
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=R + '/site')); threading.Thread(target=sv.serve_forever, daemon=True).start()
SET = """(()=>{const s=G.st.s;s.top=s.best=45;s.gold=1e9;s.gem=1e4;s.stone=1e4;s.q=99;s.day.d=new Date().toDateString();for(const i of ['arthur','isolde'])s.mercs[i]={s:1,c:0};G.st.calc();G.ui.go('train');
window.SP=()=>document.getAnimations().filter(a=>a.effect.getKeyframes().some(k=>k.scale)).map(a=>a.effect.target.className+'|'+a.effect.getTiming().duration+'|'+getComputedStyle(a.effect.target).scale)})()"""
bad = 0
def ok(v, m):
    global bad; bad += not v; print('OK ' if v else 'BAD', m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium'); c = await b.new_context(viewport=dict(width=390, height=844), device_scale_factor=2); g = await c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=30000); await g.wait_for_timeout(700); await g.evaluate(SET)
        async def down(q, n=0):
            r = await g.locator(q).nth(n).bounding_box(); await g.mouse.move(r['x'] + r['width'] / 2, r['y'] + r['height'] / 2); await g.mouse.down()
        scale = lambda q: g.evaluate(f"getComputedStyle(document.querySelector('{q}')).scale")
        await down('[data-hold=atk]'); await g.wait_for_timeout(220); a = await g.evaluate('SP()'); ok(any('0.94 0.84' in x for x in a), '누르면 납작해짐 ' + str(a)[:90]); await g.mouse.up(); await g.wait_for_timeout(60)
        ok(await g.locator('.gn').count() > 0, '+n 이 뜸'); await g.screenshot(path=R + '/shots/press_2.png'); await g.wait_for_timeout(1000)
        ok(await scale('[data-hold=atk]') == 'none' and not await g.locator('.gn').count(), '끝나면 제자리')
        await down('.seg button', 1); await g.wait_for_timeout(60); await g.mouse.up(); await g.wait_for_timeout(50); a = await g.evaluate('SP()'); ok(any('|300|' in x for x in a), '목록을 새로 그려도 튄다 ' + str(a)[:80])
        await down('[data-hold=hp]'); await g.wait_for_timeout(60); await g.mouse.move(195, 300); await g.mouse.up(); await g.wait_for_timeout(60); ok(await scale('[data-hold=hp]') == 'none', '밖에서 떼면 풀림')
        for t in ('train', 'merc', 'forge', 'gacha', 'trip'):
            await g.locator(f'[data-tab={t}]').click(); await g.wait_for_timeout(420); await g.screenshot(path=f'{R}/shots/press_{t}.png')
            ok(not await g.evaluate("[...document.querySelectorAll('button:not(#ram)')].some(b=>getComputedStyle(b).scale!=='none')"), t + ': 눌린 채 남은 버튼 없음')
        V=await g.evaluate("(()=>{const u=G.ui,p=document.querySelector('#panel'),b=p.querySelector('[data-hold]'),g=u.guide;u.go('train');u.guide=()=>{};u.guide_=g;g.call(u);const h=u.hand||(u.hand=Object.assign(document.createElement('div'),{id:'hand'}));if(!h.isConnected)document.body.append(h);h.hidden=false;u.ge=p.querySelector('[data-hold]');p.scrollTop=0;u.point();const a=h.style.visibility;p.scrollTop=400;u.point();const c=h.style.visibility;p.scrollTop=0;u.guide=g;return[a,c]})()"); ok(V == ['', 'hidden'], f'목록을 넘기면 손가락이 숨음 {V}')
        await g.evaluate("G.ui.lower(false)"); await g.locator('[data-tab=merc]').click(); await g.wait_for_timeout(500)   # 켜진 탭은 메뉴와 한 판이라 눌리는 동안 위가 벌어지면 안 된다
        TG = "window.TG=[];(function f(){const r=(q)=>document.querySelector(q).getBoundingClientRect();TG.push(r('.tab.on').top-r('#panel').bottom);TG.length<40&&requestAnimationFrame(f)})()"
        x, y = await g.evaluate("(()=>{const r=document.querySelector('[data-tab=forge]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()"); await g.mouse.move(x, y); await g.mouse.down(); await g.wait_for_timeout(80); await g.evaluate(TG); await g.mouse.up(); await g.wait_for_timeout(900); m = await g.evaluate('Math.max(...TG)'); ok(m < .5, f'탭 누를 때 위 틈 {m:.1f}')
        for d in ('ok', ''):
            await g.evaluate("(d)=>{const s=G.st.s;s.q=4;s.top=d?9:1;s.best=s.top;G.ui.hold=1;G.ui.qd=0;G.ui.quest()}", d); w = await g.evaluate("(()=>{const W=window.QW=[],q=document.querySelector('#quest'),p=document.querySelector('#app'),f=()=>{const a=q.getBoundingClientRect();W.push([a.width,a.height]);if(W.length<60)requestAnimationFrame(f)};f();const r=q.getBoundingClientRect();return [r.left+60,r.top+20,r.width,r.height]})()")
            await g.mouse.move(*w[:2]); await g.mouse.down(); await g.wait_for_timeout(120); z = await g.evaluate("getComputedStyle(document.querySelector('#quest .btn')||document.querySelector('#quest .rw')).scale"); await g.mouse.up(); await g.wait_for_timeout(500); m = await g.evaluate('Math.max(...QW.map(a=>Math.abs(a[0]-%f)+Math.abs(a[1]-%f)))' % (w[2], w[3])); ok(m < .5 and z != 'none', f'임무 줄({d or "진행 중"})은 눌러도 안 줄고 안의 것만 튐 {m:.1f} {z}')
        for q in ('#grip', '#quest'):   # 눌러서 끄는 동안 손잡이와 임무 줄 사이가 벌어지면 땅이 비친다
            x, y = await g.evaluate("(q)=>{G.ui.lower(false);const r=document.querySelector(q).getBoundingClientRect();return [r.left+r.width*.4,r.top+r.height/2]}", q); await g.mouse.move(x, y); await g.mouse.down(); L = []
            for i in range(1, 9): await g.mouse.move(x, y + i * 22); L.append(await g.evaluate("(()=>{const r=(q)=>document.querySelector(q).getBoundingClientRect();return Math.abs(r('#quest').top-r('#grip').bottom)})()"))
            await g.mouse.up(); await g.wait_for_timeout(900); ok(max(L) < 1, f'{q} 끌 때 메뉴 틈 {max(L):.1f}')
        ok(not er, '오류 ' + str(er)[:200]); await b.close()
asyncio.run(main()); sys.exit(bool(bad))
