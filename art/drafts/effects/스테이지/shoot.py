"""스테이지 넘어가기 시안을 진짜 게임에서 찍는다: python3 shoot.py [now a b c] → st_<이름>.webp(일반 칸), ch_<이름>.webp(장), STILL=1 이면 사진만"""
import asyncio,functools,http.server,threading,io,sys,os
from playwright.async_api import async_playwright
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../../../../site'); FPS=20; N=int(os.environ.get('N',20)); LAB='/tmp/claude-0/s/732362400762/scratchpad/lab'
import json,base64
MOD=os.environ.get('MOD','mod.js'); V2=MOD!='mod.js'; META=json.load(open(D+'/조각/meta.json')); PIECE=[META,{k:'data:image/png;base64,'+base64.b64encode(open(f'{D}/조각/{k}.png','rb').read()).decode() for k in META}]   # MOD=mod2.js 면 2차
A=open(D+'/mod.js').read(); SRC=A.split('const ST = {')[0]+open(D+'/'+MOD).read()+A.split('// == 거는 곳 ==')[1] if V2 else A   # MOD=mod2.js 면 앞뒤는 mod.js 것을 쓴다
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/index.html'
SET=r"""(n)=>{const {st,B,ui}=G,s=st.s,P=['arthur','isolde','elias','verona','ragnar'];for(const i of P)s.mercs[i]={s:1,c:0};s.top=n;s.best=n;s.lv=40;s.q=99;s.party=P;s.train.hp=300;s.train.atk=40;s.gold=5e6;s.gem=3200;s.opt.auto=0;s.cnt.flip=9;s.cnt.all=9;st.calc();s.cur=n;s.farm=0;B.begin();
window.ANI=(ms)=>{for(const a of document.getAnimations()){if(a.playState!=='paused')a.pause();const e=a.effect.getComputedTiming().endTime,t=(a.currentTime||0)+ms;if(t>=e)a.finish();else a.currentTime=t}};const h=document.querySelector('#hand');if(h)h.remove()}"""
async def one(b,k):
    c0=await b.new_context(viewport=dict(width=390,height=760),device_scale_factor=1); g=await c0.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.clock.install(time=0); await g.goto(U); await g.clock.pause_at(3000)
    for _ in range(200):
        await asyncio.sleep(.03)
        await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate(SET,N); await g.evaluate(f'window.K="{k}"'); await g.evaluate('([m,i])=>{window.META=m;window.IMGS=i}',PIECE); await g.add_script_tag(type='module',content=SRC); [await g.clock.run_for(100) for _ in range(26)]
    box=await g.evaluate('(()=>{const r=document.querySelector("#field").getBoundingClientRect();return [r.width,r.height]})()')
    async def shot(n):
        F=[]
        for i in range(n):
            await g.clock.run_for(1000//FPS); await g.evaluate(f'ANI({1000//FPS})'); F.append(Image.open(io.BytesIO(await g.screenshot(clip=dict(x=0,y=0,width=box[0],height=int(box[1])),type='png'))).convert('RGB'))
        return F
    def save(n,F,at):
        n+=MOD[3:-3]
        s=Image.new('RGB',(10*F[0].width//2,2*F[0].height//2)); [s.paste(F[min(j,len(F)-1)].resize((F[0].width//2,F[0].height//2)),(i%10*F[0].width//2,i//10*F[0].height//2)) for i,j in enumerate(at)]; s.save(f'{LAB}/{n}_{k}.png')
        if not os.environ.get('STILL'): F[0].save(f'{D}/{n}_{k}.webp',save_all=True,append_images=F[1:],duration=1000//FPS,loop=0,quality=50,method=3); print(n,k,len(F),os.path.getsize(f'{D}/{n}_{k}.webp')//1024,'KB')
    for tag,n,c in [q for q in (('st',int(os.environ.get('S',7)),46),('ch',int(os.environ.get('C',5)),64)) if q[0] in os.environ.get('ONLY','st ch')]:
        await g.evaluate('(n)=>{const B=G.B,s=B.st.s;s.best=s.cur=n;s.farm=0;B.begin();const o=B.mob.bind(B);B.mob=(...a)=>{const m=o(...a);m.hp=m.max=1e15;return m}}',n); await g.clock.run_for(3800); await g.evaluate('G.B.m=[];G.B.boss=null;document.querySelector("#big").innerHTML="";G.B.clear()'); F=await shot(c); save(tag,F,[int(i*c/20) for i in range(20)])
    print(k,er[:3]); await c0.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[one(b,k) for k in (sys.argv[1:] or ['now','a','b','c'])]); await b.close()
asyncio.run(main())
