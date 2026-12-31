"""게임에 넣은 새로운 장 연출을 보스를 진짜로 잡아 찍는다: python3 ingame.py 5 10 35 40 → lab/ig_<스테이지>.png. 유물 창이 뒤에 뜨는지도 본다. W=, H= 화면 크기"""
import asyncio,functools,http.server,threading,io,sys,os
from playwright.async_api import async_playwright
from PIL import Image
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../../site'); LAB='/tmp/claude-0/s/732362400762/scratchpad/lab'; VW,VH=int(os.environ.get('W',390)),int(os.environ.get('H',760))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start()
async def one(b,n):
    c=await b.new_context(viewport=dict(width=VW,height=VH)); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.clock.install(time=0); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.clock.pause_at(3000)
    for _ in range(200):
        await asyncio.sleep(.03); await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate("""(n)=>{const {st,B}=G,s=st.s,P=['arthur','isolde','elias','verona','ragnar'];for(const i of P)s.mercs[i]={s:1,c:0};s.top=n;s.best=s.cur=n;s.lv=40;s.q=99;s.party=P;s.train.hp=300;s.opt.auto=0;s.cnt.flip=9;s.cnt.all=9;s.farm=0;st.calc();B.begin()}""",n)
    await g.clock.run_for(2500); await g.evaluate('G.B.m=[];G.B.wave=G.B.waves-1;G.B.phase="march";G.B.pt=.25;0'); await g.clock.run_for(4500); await g.evaluate('for(const h of G.B.h){h.hp=h.max;h.dead=0};G.B.boss.hp=1;0'); r=await g.evaluate('(()=>{const f=document.querySelector("#field").getBoundingClientRect();return [f.x,f.y,f.width,f.height]})()'); F=[]; st=None; pick=None
    for i in range(140):
        if st is None: await g.evaluate('G.B.boss&&G.B.boss.hp>1&&(G.B.boss.hp=1);0') # 나무 보스는 스스로 회복한다
        await g.clock.run_for(50); on=await g.evaluate('!!G.view.mv?.on'); st=i if on and st is None else st; m=await g.evaluate('!!document.querySelector("#modal").firstChild'); pick=i if m and pick is None else pick
        if st is not None and i<st+40 and (i-st)%2==0: F.append(Image.open(io.BytesIO(await g.screenshot(clip=dict(x=r[0],y=r[1],width=r[2],height=r[3])))).convert('RGB'))
        if pick is not None and i>(st or 0)+40: break
    if not F: print(n,'시작 안 함',await g.evaluate('({n:G.B.n,ph:G.B.phase,boss:G.B.boss&&[G.B.boss.k,G.B.boss.hp],bio:G.view.bio.id,want:G.view.want.id,mv:!!G.view.mv,dead:G.B.h.map(h=>h.dead),dy:!!G.view.dy})'),er[:2]); return
    w,h=F[0].size[0]//2,F[0].size[1]//2; s=Image.new('RGB',(10*w,2*h)); [s.paste(f.resize((w,h)),(i%10*w,i//10*h)) for i,f in enumerate(F[:20])]; s.save(f'{LAB}/ig_{n}.png'); print(n,'시작',st,'유물 창',pick,await g.evaluate('[G.view.bio.id,G.B.n,!!G.view.mv]'),er[:2]); await c.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[one(b,int(n)) for n in sys.argv[1:]]); await b.close()
asyncio.run(main())
