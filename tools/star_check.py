"""용병 별자리, 꾹 누르기, 피해 기록: python3 tools/star_check.py. 사진은 shots/star_*.png, shots/dps_*.png"""
import asyncio, functools, http.server, os, threading
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); bad = 0
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=R + '/site')); threading.Thread(target=sv.serve_forever, daemon=True).start()
def ok(v, n, x=''):
    global bad; bad += not v; print('OK ' if v else 'BAD', n, x)
SET = """(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar'])s.mercs[i]={s:2,c:1};s.top=45;s.best=42;s.q=13;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=250;s.train.atk=90;s.mercs.arthur={s:2,c:60};s.opt.auto=1;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=16;s.farm=1;B.begin();ui.render();document.querySelector('#hand')?.remove()})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or None, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); er = []
        for w, h in ((390, 760), (360, 640)):
            g = await b.new_page(viewport=dict(width=w, height=h)); g.on('pageerror', lambda e: er.append(str(e))); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000); await g.evaluate(SET); shot = lambda n: g.screenshot(path=f'{R}/shots/{n}_{w}.png')
            await g.wait_for_timeout(9000); q = await g.evaluate("[...document.querySelectorAll('.ds em')].map(e=>parseInt(e.textContent))"); ok(len(q) == 5 and 97 <= sum(q) <= 103, '카드 다섯의 합이 100%', q); await shot('dps_small')
            await g.click('#dps'); await g.wait_for_timeout(700); ok(await g.locator('#dpl section').count() == 5, '자세히 다섯 줄'); await shot('dps_big'); await g.click('#dpw'); ok(not await g.locator('.ds').first.is_visible(), '숨기기'); await g.click('#dpw'); await g.evaluate('G.ui.close()')
            await g.evaluate("G.ui.close();G.ui.info('arthur')"); await g.click('.skb'); await g.wait_for_timeout(300); ok(await g.locator('.nd').count() == 10 and await g.locator('.nd.on').count() == 2, '별 열 개, 둘이 켜짐'); ok(await g.locator('.nd.key b').count() == 4, '고유 효과 넷')
            g0 = await g.evaluate("G.B.h.find(h=>h.id==='arthur').own.guard||0"); await g.click('[data-a=ndup]'); ok(await g.evaluate("G.st.s.mercs.arthur.s") == 3 and await g.evaluate("G.B.h.find(h=>h.id==='arthur').own.guard") > g0, '3성에서 고유 효과가 전투에 붙음'); await g.wait_for_timeout(300); await shot('star_up')
            e = await g.locator('[data-a="ndup"]').bounding_box(); await g.mouse.move(e['x'] + 40, e['y'] + 20); await g.mouse.down(); await g.wait_for_timeout(2200); await g.mouse.up(); await g.wait_for_timeout(100); k = await g.evaluate("G.st.s.mercs.arthur"); ok(k['s'] == 7 and k['c'] == 60 - 2 - 4 - 7 - 12 - 20 and await g.locator('[data-a=ndup].off').count() == 1, '꾹 누르면 카드가 되는 데까지', k)
            ov = await g.evaluate("""(()=>{const o=[],C=G.st.art.chars,X=(a,b)=>a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1;for(const i in C){G.ui.sky(i);const m=document.querySelector('.map').getBoundingClientRect(),L=[...document.querySelectorAll('.nd.key b')].map(e=>[e.textContent,e.getBoundingClientRect()]);L.forEach(([a,r],j)=>{if(r.left<m.left||r.right>m.right||r.bottom>m.bottom)o.push(i+a+'밖');for(const [c,q] of L.slice(j+1))if(X(r,q))o.push(i+a+'×'+c)})}return o})()"""); ok(not ov, '효과 이름이 겹치거나 밖으로 나가지 않음', ov[:6])
            await g.close()
        ok(not er, '오류', er); await b.close()
asyncio.run(main()); raise SystemExit(bad > 0)
