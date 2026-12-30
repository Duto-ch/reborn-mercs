"""배경 확인 페이지 검사(약 30초). python3 tools/bgview.py <커밋> 으로 모은 build/bgview 를 연다. 사진은 shots/bgview_*.png"""
import asyncio, functools, http.server, json, os, threading, sys
from playwright.async_api import async_playwright
from paths import G
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(G / 'build/bgview'))); threading.Thread(target=sv.serve_forever, daemon=True).start(); U = f'http://127.0.0.1:{sv.server_port}/index.html'
STUB = """(()=>{const K='__db',rd=()=>JSON.parse(localStorage.getItem(K)||'{}');let L=[];const snap=()=>({metadata:{fromCache:false},docs:Object.entries(rd()).map(([id,v])=>({id,data:()=>Object.freeze(v)}))});window.SENT=[];window.FAIL=0;
window.claude={use:async(n)=>{await new Promise(r=>setTimeout(r,60));if(n==='db')return MODE==='none'?null:{doc:(p)=>({set:async(v)=>{if(FAIL)throw Error('x');const d=rd();d[p.split('/')[1]]=v;localStorage.setItem(K,JSON.stringify(d));L.forEach(f=>f(snap()))}}),collection:()=>({onSnapshot:(f)=>{L.push(f);setTimeout(()=>f(snap()),50)}})};if(n==='comments')return MODE==='none'?null:{canSendToClaude:async()=>'available',anchorFor:async()=>({path:'h1',x:0,y:0}),sendToClaude:async(t)=>{SENT.push(t.text);return{}}};return null}}})()"""
n = [0, 0]
def ok(c, m): n[not c] += 1; print('OK ' if c else 'BAD', m)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        errs = []
        async def page(w, h, mode='all', ctx=None, at='#ch2'):
            c = ctx or await b.new_context(viewport=dict(width=w, height=h), has_touch=w < 500)
            if not ctx: await c.add_init_script(f"window.MODE='{mode}';" + STUB)
            g = await c.new_page(); g.on('pageerror', lambda e: errs.append(str(e))); g.on('console', lambda m: errs.append(m.text) if m.type == 'error' and '404' not in m.text else None)
            await g.goto(U + at); await g.wait_for_function("window.S&&S.N&&!document.querySelector('#msg').textContent", timeout=20000); return g, c
        async def desk():
            g, c = await page(1100, 1000); J = g.evaluate; shot = lambda t: g.screenshot(path=str(G / f'shots/bgview_{t}.png'), full_page=True)
            lay0 = await J("(()=>{const f=q=>[q.n,q.x,q.dy,q.flip,q.bx,q.b];return JSON.stringify([S.N.far.P,S.N.near.P,S.N.far.list.map(f),S.N.near.list.map(f)])})()")
            real = await J("import('./js/scene.js').then(({lay})=>{const f=q=>[q.n,q.x,q.dy,q.flip,q.bx,q.b],P=S.N.art.props.desert,a=lay('desert','far',P,120),z=lay('desert','near',P,230);return JSON.stringify([a.P,z.P,a.list.map(f),z.list.map(f)])})"); ok(lay0 == real, '고치지 않으면 게임 배치와 똑같음')
            await g.click('#edit'); ok(await g.is_visible('#ed') and not await g.is_visible('#info') and not await g.is_visible('#bar'), '고치기 화면')
            await J("S.b.scroll=0;S.draw(0)")
            spot = lambda k: J("(k)=>{const {L,at}=S.E.peek(),q=L.find(q=>q.k===k),r=at(q,0),c=S.N.r.S/S.N.dpr,b=document.querySelector('#stage').getBoundingClientRect();return [b.left+(r.l+r.w/2)*c,b.top+(r.t+r.h*.6)*c,c,q.x,q.dy,q.row]}", k)
            async def drag(k, dx, dy):
                x, y, c, *_ = await spot(k); await g.mouse.move(x, y); await g.mouse.down(); await g.mouse.move(x + dx * c / 2, y + dy * c / 2); await g.mouse.move(x + dx * c, y + dy * c); await g.mouse.up()
            a = await spot('s_fallen'); await drag('s_fallen', 30, 0); z = await spot('s_fallen'); ok(z[3] - a[3] == 30 and z[4:] == a[4:], f'옆으로 30도트 {a[3:]} → {z[3:]}')
            ok(abs(z[0] - a[0] - 30 * a[2]) < 2 and await g.is_visible('#sel'), '화면에서도 손가락만큼 움직이고 테두리가 붙음')
            await shot('edit'); await drag('s_fallen', 0, 14); y = await spot('s_fallen'); ok(y[5] == 'near' and abs(y[0] - z[0]) < 2 and abs(y[1] - z[1] - 14 * a[2]) < 2, f'아래로 끌면 앞줄, 자리는 그대로 {y[3:]}')
            await g.click('#e-undo'); ok((await spot('s_fallen'))[3:] == z[3:], '되돌리기')
            num = lambda: J('S.E.peek().L.length'); m = await num(); await g.click('#pal button[aria-label^="소뼈"]'); ok(await num() == m + 1 and '소뼈' in await g.inner_text('#what'), '더하기'); await g.click('#e-less'); ok('75%' in await g.inner_text('#what'), '작게'); await g.click('#e-flip'); await g.click('#e-copy'); ok(await num() == m + 2, '복제'); await shot('add'); await g.click('#e-del'); ok(await num() == m + 1, '빼기')
            await g.focus('#stage'); await g.keyboard.press('Enter'); q = await J('(q=>[q.k,q.x,q.dy])(S.E.peek().sel.q)'); await g.keyboard.press('Shift+ArrowRight'); r = await J('S.E.peek().sel.q.x'); ok(r - q[1] in (8, 8 - await J('S.E.peek().P.far')), '방향키로 옮기기')
            await g.click('#e-undo'); await g.fill('#memo', '기둥 옆으로'); await g.wait_for_timeout(800); d = await J("JSON.parse(localStorage.__db).desert"); ok('~s_skull@75' in d['far'] + d['near'] and d['note'] == '기둥 옆으로', '저장됨')
            await g.click('#edit'); ok(await J("JSON.stringify([S.N.far.list.length+S.N.near.list.length])") == json.dumps([m]).replace(' ', '') and await g.is_visible('#info'), '끝내면 게임 배치로 보임')
            g2, _ = await page(1100, 1000, ctx=c); await g2.wait_for_timeout(300); await g2.click('#edit'); ok(await g2.evaluate('S.E.peek().L.length') == m + 1 and await g2.input_value('#memo') == '기둥 옆으로', '다시 열어도 남아 있음')
            ok('2장 노을 사막' in await g2.inner_text('#state'), '고친 장 표시'); await g2.evaluate('window.FAIL=1'); await g2.click('#e-reset'); await g2.wait_for_timeout(700); ok('저장하지 못' in await g2.inner_text('#state'), '저장 실패를 알림'); await g2.evaluate('window.FAIL=0'); await g2.click('#e-undo'); await g2.wait_for_timeout(700)
            await g2.click('#send'); await g2.wait_for_timeout(1000); t = (await g2.evaluate('SENT'))[0]; ok('layout/desert' in t and '고침 뒷줄 s_fallen' in t and '더함' in t and '메모: 기둥 옆으로' in t and len(t.encode()) < 4000, '보내기\n' + t); ok(await g2.inner_text('#state') == '보냈습니다' and await g2.is_disabled('#send'), '보낸 뒤 표시')
            await g2.click('#tabs button:nth-child(9)'); await g2.wait_for_timeout(1500); ok('소품이 없습니다' in await g2.inner_text('#what'), '소품 없는 장'); await g2.click('#tabs button:nth-child(7)'); await g2.wait_for_timeout(1500); ok(await g2.evaluate("S.N.far.list.some(q=>q.n.endsWith('s_balustrade'))&&!S.E.peek().L.some(q=>q.k==='s_balustrade')"), '7장 난간은 그대로'); await g2.screenshot(path=str(G / 'shots/bgview_sky.png'))
        async def phone():
            g, c = await page(390, 844, 'none', at='#ch1'); await g.click('#edit'); await g.wait_for_timeout(200); ok('저장되지 않습니다' in await g.inner_text('#state') and not await g.is_visible('#send'), '저장소가 없을 때'); ok(await g.evaluate('document.documentElement.scrollWidth') <= 390, '390 폭에서 넘치지 않음'); await g.screenshot(path=str(G / 'shots/bgview_phone.png'), full_page=True)
        await asyncio.gather(desk(), phone()); ok(not errs, f'오류 없음 {errs[:3]}'); await b.close()
    print(n[0], '통과', n[1], '실패'); sys.exit(bool(n[1]))
asyncio.run(main())
