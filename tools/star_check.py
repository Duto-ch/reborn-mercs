"""별자리 열 갈래, 꾹 누르기, 피해 기록: python3 tools/star_check.py. 사진은 shots/star_*.png, shots/dps_*.png"""
import asyncio, functools, http.server, os, threading
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bad = 0
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=R + '/site')); threading.Thread(target=sv.serve_forever, daemon=True).start()
def ok(v, n, x=''):
    global bad; bad += not v; print('OK ' if v else 'BAD', n, x)
SET = """(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar'])s.mercs[i]={s:2,c:1};s.top=45;s.best=42;s.q=13;s.runs=2;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=250;s.train.atk=90;s.fame=300;s.opt.auto=1;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=16;s.farm=1;B.begin();ui.render();document.querySelector('#hand')?.remove()})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); er = []
        for w, h in ((390, 760), (360, 640)):
            g = await b.new_page(viewport=dict(width=w, height=h)); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000); await g.evaluate(SET); shot = lambda n: g.screenshot(path=f'{R}/shots/{n}_{w}.png')
            await g.wait_for_timeout(9000); q = await g.evaluate("[...document.querySelectorAll('.ds em')].map(e=>parseInt(e.textContent))"); ok(len(q) == 5 and 97 <= sum(q) <= 103, '카드 다섯의 합이 100%', q); await shot('dps_small')
            await g.click('#dps'); await g.wait_for_timeout(700); ok(await g.locator('#dpl section').count() == 5, '자세히 다섯 줄'); await shot('dps_big'); await g.click('#dpw'); ok(not await g.locator('.ds').first.is_visible(), '숨기기'); await g.click('#dpw'); await g.evaluate('G.ui.close()')
            await g.evaluate("G.ui.sky()"); await g.wait_for_timeout(200); ok(await g.locator('.trs button').count() == 10, '열 갈래'); await g.wait_for_timeout(400); ok(await g.evaluate("G.ui.hand.isConnected && !G.ui.hand.hidden && G.ui.ge?.dataset.a") == 'ndup', '첫 별을 손가락이 가리킴'); await shot('star_hand'); await g.click('.trs [data-v="1"]'); ok('60' in await g.locator('#sky .foot').inner_text(), '둘째 갈래는 잠김'); await shot('star_lock'); await g.click('.trs [data-v="0"]')
            e = await g.locator('[data-a="ndup"]').bounding_box(); await g.mouse.move(e['x'] + 40, e['y'] + 20); await g.mouse.down(); await g.wait_for_timeout(2600); await g.mouse.up(); await g.wait_for_timeout(100)
            s = await g.evaluate("G.st.s.stars"); ok(s.get('atk', 0) >= 6, '꾹 누르면 이어서 밝힘', s); n = await g.evaluate("import('./js/data.js').then(D=>[D.treesOpen(G.st.s.stars),D.starSpent(G.st.s.stars),G.st.s.fame])"); ok(n[0] >= 2 and n[1] + n[2] == 300, '쓴 만큼 열리고 명성이 맞음', n); await g.wait_for_timeout(400); ok(await g.evaluate("G.ui.ge?.dataset.a + G.ui.ge?.dataset.v") == 'tree1', '열린 둘째 갈래를 손가락이 가리킴'); await shot('star_hand2')
            k = s['atk']; await g.wait_for_timeout(500); ok(await g.evaluate("G.st.s.stars.atk") == k, '손을 떼면 멈춤')
            await g.evaluate("G.st.s.fame=9e8"); a0 = await g.evaluate("G.st.m.crit"); await g.evaluate("G.ui.sky('1a')"); await g.click('[data-a="ndup"]'); ok(await g.evaluate("G.st.s.stars['1a']") == 1 and await g.evaluate("G.st.m.crit") > a0, '한 번 누르면 한 번, 효과가 붙음'); await g.wait_for_timeout(400); await shot('star_two')
            ov = await g.evaluate("""import('./js/data.js').then(D=>{const o=[];for(const n of D.STARS)if(n.t)G.st.s.stars[n.id]=1;Object.assign(G.st.s.stars,{atk:36});for(let t=0;t<10;t++){G.ui.sky(D.STARS.find(n=>n.t===t).id);const m=document.querySelector('.map').getBoundingClientRect(),L=[...document.querySelectorAll('.nd')].map(e=>[e.querySelector('b').textContent,e.getBoundingClientRect(),e.querySelector('b').getBoundingClientRect()]);L.forEach(([a,r,x],i)=>{if(x.left<m.left||x.right>m.right||r.top<m.top-8||r.bottom>m.bottom+8)o.push(t+a+'밖');for(const [c,q,y] of L.slice(i+1))if(r.left+17<q.right-17&&q.left+17<r.right-17&&r.top<q.bottom&&q.top<r.bottom)o.push(t+a+'×'+c)})}return o})"""); ok(not ov, '별이 겹치거나 밖으로 나가지 않음', ov)
            for t in ((4, 6, 9) if w == 390 else ()): await g.evaluate(f"import('./js/data.js').then(D=>G.ui.sky(D.STARS.find(n=>n.t==={t}).id))"); await g.wait_for_timeout(250); await shot(f'star_t{t}')
            await g.close()
        ok(not er, '오류', er); await b.close()
asyncio.run(main()); raise SystemExit(bad > 0)
