"""피버 시안을 진짜 게임에서 찍는다: python3 shoot.py [a b c] → <이름>.webp. 가상 시계라 느린 컴퓨터에서도 제 속도로 나온다"""
import base64,asyncio,functools,http.server,threading,io,sys,os
from playwright.async_api import async_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../../../../site'); FPS=14; SEC=float(os.environ.get('SEC',4.6))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/index.html'
SET=r"""(()=>{const {st,B,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar'])s.mercs[i]={s:1,c:0};s.top=45;s.best=42;s.q=99;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=250;s.train.atk=62;s.gold=5e6;s.gem=3200;s.opt.auto=0;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=16;s.farm=1;B.begin();
window.ANI=(ms)=>{for(const a of document.getAnimations()){if(a.playState!=='paused')a.pause();const e=a.effect.getComputedTiming().endTime,t=(a.currentTime||0)+ms;if(t>=e)a.finish();else a.currentTime=t}};const h=document.querySelector('#hand');if(h)h.remove()})()"""
LG=lambda k:base64.b64encode(open(f'{D}/logo_{k}.png','rb').read()).decode()
async def one(b,k):
    c=await b.new_context(viewport=dict(width=390,height=760),device_scale_factor=1); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.clock.install(time=0); await g.goto(U); await g.clock.pause_at(3000)
    for _ in range(80):
        await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate(SET); await g.evaluate(f'window.FV="{k}";window.LOGO="data:image/png;base64,{LG(k)}"'); await g.add_script_tag(type='module',content=open(D+'/mod.js').read()); await g.clock.run_for(3600); await g.evaluate('G.B.fev=.97'); F=[]; box=await g.evaluate('(()=>{const r=document.querySelector("#field").getBoundingClientRect();return [r.width,r.height]})()'); on=0
    for i in range(int((SEC+1)*FPS)):
        await g.clock.run_for(1000//FPS); await g.evaluate(f'ANI({1000//FPS})')
        if i==6: await g.evaluate('G.B.heat(1)')
        F.append(Image.open(io.BytesIO(await g.screenshot(clip=dict(x=0,y=0,width=box[0],height=int(box[1])),type='png'))).convert('RGB'))
    F[0].save(f'{D}/{k}.webp',save_all=True,append_images=F[1:],duration=1000//FPS,loop=0,quality=48,method=3); print(k,len(F),F[0].size,os.path.getsize(f'{D}/{k}.webp')//1024,'KB',er[:2])
    s=Image.new('RGB',(6*F[0].width//2,F[0].height//2)); [s.paste(F[j].resize((F[0].width//2,F[0].height//2)),(n*F[0].width//2,0)) for n,j in enumerate([7,10,16,24,40,80])]; s.save(f'/tmp/claude-0/s/732362400762/scratchpad/lab/f3_{k}.png'); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[one(b,k) for k in (sys.argv[1:] or ['a','b','c'])]); await b.close()
asyncio.run(main())
