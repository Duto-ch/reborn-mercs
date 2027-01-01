"""길드 의뢰 창 [지금 · A · B · C]를 게임에서 찍는다: python3 shoot.py → now.webp, a.webp, b.webp, c.webp"""
import asyncio,sys,os,pathlib,functools,threading,http.server,io
from PIL import Image
from playwright.async_api import async_playwright
H0=pathlib.Path(__file__).resolve().parent;R=H0.parents[3]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        from urllib.parse import unquote
        p=unquote(p.split('?')[0]);return str(R/p[1:]) if p.startswith('/art/drafts') else str(R/'site'/p[1:])
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':360,'height':760},device_scale_factor=2);E=g.evaluate;g.on('pageerror',lambda e:print('오류',e))
        await g.goto(f'http://127.0.0.1:{S.server_port}/index.html');await g.wait_for_function('window.ok',timeout=90000)
        await E("()=>{const s=G.st.s,C=G.st.art.chars;G.st.save=()=>0;G.ui.hold=1;Object.assign(s,{top:46,best:3,runs:1,gem:99,ten:1});s.day.d=new Date().toDateString();for(const i in C)s.mercs[i]={s:1+C[i].g%4,c:1};s.mercs.thorsten={s:4,c:9};G.st.week();s.wk.tow[0]=10;G.st.calc()}")
        await E("""()=>{const g=G.st.s.guild,t=Date.now(),J=G.D.JOBS;g.lv=5;g.xp=8;g.d=new Date().toDateString();const c=Object.keys(G.st.art.chars),w=['warrior','ranger','assassin','gunner','hexer','warrior','ranger','ranger','assassin','gunner'],on=(l,i,n,o,p)=>({l,i,n:p.length,st:n,want:w[l],p,t:t-J[l][1]*36e5*o-500,b:0});
          g.l=[on(2,1,1,.3,['elias','verona']),on(6,0,2,.72,['leo','marit','helga']),on(4,0,1,1.1,['colin','stein']),{l:9,i:0,n:3,st:2,want:w[0],p:null,t:0}]}""")
        F=[]
        for k in ['now','a','b','c','a2','a3','a4']:
            await E("async k=>{document.querySelector('#modal').innerHTML='';G.ui.jobs();if(k!='now'){const m=await import('/art/drafts/ui/의뢰/mod.js');await m.dress(k,G.ui,G.D)}}",k)
            await g.wait_for_timeout(600);im=Image.open(io.BytesIO(await g.screenshot(timeout=60000))).convert('RGB');im.save(H0/f'{k}.webp',quality=92);F.append(im) if k in('now','a','b','c') else None
        if 'narrow' in sys.argv:   # 좁은 화면과 가장 긴 이름
            await g.set_viewport_size({'width':330,'height':760});await E("async()=>{const l=G.st.s.guild.l;l[1]={...l[3],n:4,want:'lake',l:10};l[0]={...l[0],n:4,p:['elias','verona','marit','leo']};l[3].want='knight';document.querySelector('#modal').innerHTML='';G.ui.jobs();const m=await import('/art/drafts/ui/의뢰/mod.js');await m.dress('a2',G.ui,G.D)}")
            await g.wait_for_timeout(700);await g.screenshot(path='/tmp/claude-0/s/732362400762/scratchpad/q_nar.png');await b.close();return
        # a2 는 움직이므로 CSS 시간을 손으로 돌려 GIF 로 뽑는다
        G2=[]
        for n in range(44):
            await E("t=>document.getAnimations().forEach(a=>{const e=a.effect?.target;if(e?.closest?.('.jd')){a.pause();a.currentTime=3000+t}})",n*90)
            G2.append(Image.open(io.BytesIO(await g.screenshot(timeout=60000,clip={'x':0,'y':130,'width':360,'height':630}))).convert('RGB').resize((540,945),Image.LANCZOS).quantize(256,method=1,dither=0))
        G2[0].save(H0/'a4.gif',save_all=True,append_images=G2[1:],duration=90,loop=0)
        o=Image.new('RGB',(4*736,1520),'#241a2b')
        for i,im in enumerate(F):o.paste(im,(i*736,0))
        o.save(H0/'비교.webp',quality=90)
        await b.close()
asyncio.run(main())
