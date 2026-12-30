"""숫자 시안 3차: 후보 숫자를 진짜 게임에 끼워 [필드 · 위쪽 재화 · 스킬 카드 · 훈련 · 피해 기록 · 대장간]을 찍는다. python3 shoot.py <@fontsource 를 푼 폴더>"""
import asyncio, base64, functools, http.server, importlib.util, io, os, sys, threading
import numpy as np
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(D + '/../../../..'); S = R + '/site'; sys.argv = [sys.argv[0], sys.argv[1]]
sp = importlib.util.spec_from_file_location('s2', D + '/../숫자2/sheet.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); L = m.L
b64 = lambda f: base64.b64encode(open(f, 'rb').read()).decode()
def ttf(T, gap):                                          # 직접 찍은 숫자를 글꼴로: 한 도트 100, 한 칸 12도트
    ch = [c for c in T]; nm = {c: f'g{ord(c)}' for c in ch}; fb = FontBuilder(1200, isTTF=True); fb.setupGlyphOrder(['.notdef', *nm.values()]); fb.setupCharacterMap({ord(c): n for c, n in nm.items()}); G = {'.notdef': TTGlyphPen(None).glyph()}; W = {'.notdef': (600, 0)}
    for c in ch:
        p = TTGlyphPen(None)
        for y, r in enumerate(T[c]):
            for x, v in enumerate(r):
                if v == '#': X, Y = x * 100, (8 - y) * 100; p.moveTo((X, Y)); p.lineTo((X, Y + 100)); p.lineTo((X + 100, Y + 100)); p.lineTo((X + 100, Y)); p.closePath()
        G[nm[c]] = p.glyph(); W[nm[c]] = ((len(T[c][0]) + gap) * 100, 0)
    fb.setupGlyf(G); fb.setupHorizontalMetrics(W); fb.setupHorizontalHeader(ascent=1000, descent=-200); fb.setupNameTable(dict(familyName='N', styleName='R')); fb.setupOS2(sTypoAscender=1000, sTypoDescender=-200, usWinAscent=1000, usWinDescent=200); fb.setupPost(); b = io.BytesIO(); fb.save(b); return base64.b64encode(b.getvalue()).decode()
fs = lambda n: b64(f'{sys.argv[1]}/{n}/package/files/{n}-latin-400-normal.woff2')
WEB = dict(a=(ttf(m.A, 1), 100), b=(ttf(m.B, 0), 100), d=(fs('press-start-2p'), 70), e=(fs('jersey-10'), 156), f=(fs('jersey-15'), 146))
CH = '0123456789.,!+'
SET = "(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar'])s.mercs[i]={s:2,c:1};s.top=45;s.best=42;s.q=40;s.runs=2;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=250;s.train.atk=90;s.gold=1284500;s.gem=3570;s.stone=860;s.opt.auto=1;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=16;s.farm=1;B.begin();ui.refresh?.()})()"
JS = """([K,two])=>{const v=G.view,cv=document.querySelector('#cv'),o=document.createElement('canvas');o.style.cssText='position:absolute;pointer-events:none;z-index:1;image-rendering:pixelated';cv.after(o);
v.numbers=function(){const r=v.r,S=r.S,b=cv.getBoundingClientRect(),p=cv.offsetParent.getBoundingClientRect();o.width=cv.width;o.height=cv.height;o.style.left=b.left-p.left+'px';o.style.top=b.top-p.top+'px';o.style.width=b.width+'px';o.style.height=b.height+'px';const g=o.getContext('2d');
for(const [t,c,m,x,y] of [['1,284','#ffffff',3,.42,.42],['9,602!','#ffb27a',4,.62,.5],['24,680!','#ffd23a',5,.5,.6],['+1,357','#8ef0a0',3,.12,.5],['130','#ff8a7a',3,.28,.6],['913,500!','#f07aff',7,.42,.3]]){let w=0;const C=[...t].map(k=>{const q=K[k],e=[w,q];w+=q[0].length;return e}),H=K[0].length,on=(X,Y)=>{for(const [a,q] of C)if(X>=a&&X<a+q[0].length)return Y>=0&&q[Y]?.[X-a]};const ox=Math.round(o.width*x-w*m/2),oy=Math.round(o.height*y);const n=parseInt(c.slice(1),16),rgb=[n>>16,n>>8&255,n&255],col=a=>`rgb(${a.map(Math.round)})`;
let y0=99,y1=0;for(let Y=0;Y<H;Y++)for(let X=0;X<w;X++)if(on(X,Y)){y0=Math.min(y0,Y);y1=Math.max(y1,Y)}
g.fillStyle='#2b1d2f';for(let Y=-1;Y<H+3;Y++)for(let X=-1;X<=w;X++){let k=0;for(let i=-1;i<2;i++)for(let j=-2;j<2;j++)k|=on(X+i,Y+j)?1:0;if(k)g.fillRect(ox+X*m,oy+Y*m,m,m)}
const mid=(y0+Math.min(y1,y0+9))/2;for(let Y=0;Y<H;Y++)for(let X=0;X<w;X++)if(on(X,Y)){g.fillStyle=col(!two?rgb:Y>mid?[rgb[0]*.86,rgb[1]*.72,rgb[2]*.7]:!on(X,Y-1)?rgb.map(a=>a+(255-a)*.6):rgb);g.fillRect(ox+X*m,oy+Y*m,m,m)}}}}"""
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=S)); threading.Thread(target=sv.serve_forever, daemon=True).start()
def bitmap(f):                                            # 글자마다 여백 없이 잘라 자리만 맞춘다
    B = {}
    for c in CH: a = f(c); B[c] = a
    H = [np.where(a.any(1))[0] for a in B.values()]; y0, y1 = min(h[0] for h in H), max(h[-1] for h in H) + 1; O = {}
    for c, a in B.items(): x = np.where(a.any(0))[0]; q = a[y0:y1, x[0]:x[-1] + 1]; O[c] = [[int(v) for v in r] + [0] for r in q]
    return O
async def one(b, k):
    f, two = L[k]; g = await b.new_page(viewport=dict(width=390, height=760), device_scale_factor=2); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok', timeout=60000)
    if k in WEB: w, z = WEB[k]; await g.add_style_tag(content=f"@font-face{{font-family:Gal;src:url(data:font/ttf;base64,{w});unicode-range:U+21,U+2B-2C,U+2E,U+30-39;size-adjust:{z}%}}")
    await g.evaluate(SET); await g.evaluate(JS, [bitmap(f), two]); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(6000); sh = lambda: g.screenshot(); P = [await sh()]
    await g.evaluate("document.querySelector('#dps').click()"); await g.wait_for_timeout(500); P.append(await sh()); await g.keyboard.press('Escape'); await g.evaluate("document.querySelector('#modal').innerHTML='';G.ui.go('forge')"); await g.wait_for_timeout(500); P.append(await sh())
    P = [Image.open(io.BytesIO(p)).convert('RGB') for p in P]; [p.save(f'/tmp/num_{k}{i}.png') for i, p in enumerate(P)] if os.environ.get('RAW') else 0
    cut = [P[0].crop((0, 0, 780, 1230)), P[1].crop((30, 440, 750, 1010)), P[2].crop((0, 880, 780, 1390))]; o = Image.new('RGB', (780 * 2 + 12, 1230), '#2b1d2f'); o.paste(cut[0], (0, 0)); o.paste(cut[1], (822, 0)); o.paste(cut[2], (792, 640)); o.save(f'{D}/{k}.png'); await g.close()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); K = os.environ.get('K', 'now,a,b,c,d,e,f').split(',')
        for i in range(0, len(K), 3): await asyncio.gather(*[one(b, k) for k in K[i:i + 3]])
        await b.close()
asyncio.run(main())
