"""글꼴 시안 3차: [스킬 이름 · 버튼 · 설명 · 메뉴]를 크게 적고 맨 아래에 진짜 게임 한 줄을 붙인다(움직이지 않음). python3 sheet.py <글꼴 폴더> [<글꼴 폴더2>]. 숫자(갈무리11)는 그대로"""
import asyncio, functools, glob, http.server, io, os, re, sys, threading
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../../site')
L = dict(now='', a='one-mobile-pop', b='nexon-football-gothic-ba1', c='cafe24-dangdanghae', d='black-han-sans', e='do-hyeon', f='cafe24-ohsquare', g='tmon-monsori', h='tenada', i='sb-aggro-b', j='one-mobile-title')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=S)); threading.Thread(target=sv.serve_forever, daemon=True).start()
SET = """(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar','helga','colin','stein'])s.mercs[i]={s:2,c:1};s.top=45;s.best=42;s.q=12;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=128;s.train.atk=132;s.train.crit=30;s.gold=5e6;s.gem=3200;s.opt.auto=0;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=6;s.farm=1;B.begin();ui.go('train');document.querySelector('#hand')?.remove()})()"""
FIT = """async(n)=>{const T='적 전체에 공격력 피해를 주고 용병 모집';await document.fonts.load('40px Sun',T);const c=document.createElement('canvas').getContext('2d');c.font='40px Sun';const w=c.measureText(T).width;if(!n)return w;const z=Math.min(114,Math.max(70,n/w*100));for(const s of document.styleSheets)for(const r of s.cssRules)if(r instanceof CSSFontFaceRule&&/Sun/.test(r.style.fontFamily))r.style.setProperty('size-adjust',z+'%');await document.fonts.load('40px Sun',T);return z}"""
def find(n):
    return next(f'{f}/{n}/package' for f in sys.argv[1:] if os.path.isdir(f'{f}/{n}/package'))
SPEC = """<style>#spec{position:fixed;left:0;top:0;width:376px;z-index:9999;background:#fbf0d8;color:#33243a;font-family:Sun}#spec *{box-sizing:border-box}#spec .t{background:linear-gradient(90deg,#a3152e,#d8283a);color:#fff;padding:12px 16px 14px;font-size:62px;line-height:1.05;text-shadow:3px 0 #2b1d2f,-3px 0 #2b1d2f,0 3px #2b1d2f,0 -3px #2b1d2f,0 5px #2b1d2f}#spec .t small{display:block;font-size:25px;margin-bottom:4px;color:#ffe9b0}#spec .b{display:flex;gap:10px;padding:14px 14px 0}#spec .b span{flex:1;text-align:center;font-size:32px;line-height:58px;color:#fff;background:#d8574a;border:3px solid #2b1d2f;box-shadow:inset 0 -5px #a83a34}#spec .b span+span{background:#f0b83a;color:#33243a;box-shadow:inset 0 -5px #c98a1f}#spec p{margin:0;padding:14px 16px;font-size:26px;line-height:1.35}#spec .n{display:flex;justify-content:space-between;background:#3d2c47;color:#fff;padding:12px 16px;font-size:27px;line-height:1.1}</style><div class="t"><small>작열의 마도사 이솔렌</small>백열 붕괴</div><div class="b"><span>출전 해제</span><span>10회 모집</span></div><p>적 최대 15명에게 공격력 756% 피해를 주고 4초 동안 불태움</p><div class="n"><span>훈련</span><span>용병</span><span>대장간</span><span>모집</span><span>원정</span></div>"""
async def main():
    W = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); q = asyncio.Semaphore(4)
        async def one(k, d):
            async with q:
                c = await b.new_context(viewport=dict(width=376, height=780), device_scale_factor=2); g = await c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)))
                await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000)
                if d:                                                  # 게임의 Sun 을 떼고 이 글꼴을 Sun 으로 단다
                    Q = find(d); css = os.path.exists(f'{Q}/400.css')
                    async def serve(r):
                        with open(Q + '/' + r.request.url.split('/zz/')[1].split('?')[0], 'rb') as f: await r.fulfill(body=f.read(), content_type='font/woff2')
                    await g.route('**/zz/**', serve)
                    if css: t = re.sub(r"font-family:\s*'[^']+'", "font-family:'Sun'", open(f'{Q}/400.css').read()); t = re.sub(r'url\(\./', 'url(/zz/', t)
                    else: t = "@font-face{font-family:Sun;src:url('/zz/%s')}" % os.path.relpath(sorted(glob.glob(Q + '/**/*.woff*', recursive=True))[0], Q)
                    await g.evaluate("t=>{for(const s of document.styleSheets)for(let i=s.cssRules.length;i--;)if(s.cssRules[i] instanceof CSSFontFaceRule&&/Sun/.test(s.cssRules[i].style.fontFamily))s.deleteRule(i);const e=document.createElement('style');e.textContent=t;document.head.append(e)}", t)
                await g.evaluate(SET); z = await g.evaluate(FIT, W[0] if W else 0)
                if not W: W.append(z)
                async def cut(x, y, w, h): return Image.open(io.BytesIO(await g.screenshot(clip=dict(x=x, y=y, width=w, height=h)))).convert('RGB')
                async def box(js): return await g.evaluate(f"(()=>{{const r=({js}).getBoundingClientRect();return [r.x,r.y,r.width,r.height]}})()")
                await g.evaluate("G.ui.go('trip')"); await g.wait_for_timeout(500); real = await cut(0, 458, 376, 92)
                await g.evaluate("h=>{const e=document.createElement('div');e.id='spec';e.innerHTML=h;document.body.append(e)}", SPEC); await g.wait_for_timeout(150); h = (await box("document.querySelector('#spec')"))[3]
                top = await cut(0, 0, 376, h); o = Image.new('RGB', (752, top.height + real.height), '#2b1d2f'); o.paste(top, (0, 0)); o.paste(real, (0, top.height))
                o.save(f'{D}/{k}.png'); print(k, d, round(z), o.size, er[:1], flush=True); await c.close()
        await one('now', ''); await asyncio.gather(*[one(k, d) for k, d in L.items() if d]); await b.close()
asyncio.run(main())
