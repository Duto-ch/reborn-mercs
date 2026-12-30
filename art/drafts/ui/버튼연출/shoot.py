import asyncio,functools,http.server,threading,io
from playwright.async_api import async_playwright
from PIL import Image
R='/home/user/reborn-mercs/shots/board'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); c=await b.new_context(viewport=dict(width=800,height=300),device_scale_factor=2); er=[]
        async def pg(m,ks):
            g=await c.new_page(); g.on('pageerror',lambda e:er.append(m+str(e))); await g.clock.install(time=0); await g.goto(U+'topics.js' if 0 else U+'ui/'); await g.clock.pause_at(1000)
            await g.set_content(f'<base href="{U}"><style>@font-face{{font-family:Sun;src:url(font/sunflower-kr.woff2)}}*{{box-sizing:border-box}}button{{font:inherit;background:none;margin:0}}body{{margin:0;display:grid;grid-template-columns:repeat(4,190px);gap:6px;font:16px Sun}}</style>'+''.join(f'<div id={k}></div>' for k in ks)); await g.evaluate(f"(async()=>{{await document.fonts.load('17px Sun','가');const M=await (await import('{U}play/{m}.js')).default();for(const k of {list(ks)})M(document.getElementById(k),k)}})()"); return g
        async def adv(g,ms):
            await g.clock.run_for(ms); await g.evaluate(f"for(const a of document.getAnimations()){{if(a.playState!=='paused')a.pause();const e=a.effect.getComputedTiming().endTime,t=(a.currentTime||0)+{ms};a.currentTime=t;if(t>=e&&a.effect.getTiming().fill==='none')a.finish()}}")
        async def ram():
            g=await pg('ram',['now','a','b','c']); F=[]
            for i in range(66):
                await adv(g,100); 
                if i in (16,35,40,52,56,60): F.append(await g.screenshot(clip=dict(x=0,y=0,width=778,height=212)))
                if i==60:
                    for k in 'abc': await g.evaluate(f"document.getElementById('{k}').onclick()")
                    await adv(g,120); F.append(await g.screenshot(clip=dict(x=0,y=0,width=778,height=212))); break
            return F
        async def press():
            g=await pg('press',['now','a','b','c']); F=[]
            ev="for(const x of document.querySelectorAll('.p.h,.p.r,.p.g')){const q=x.getBoundingClientRect(),e={clientX:q.left+q.width*.6,clientY:q.top+q.height*.5};x.%s(e)}"
            await g.evaluate('window.setTimeout=(f,ms)=>{if(ms<230)f()}'); await g.evaluate(ev%'onpointerdown'); await adv(g,70); F.append(await g.screenshot(clip=dict(x=0,y=0,width=778,height=212))); await g.evaluate(ev%'onpointerup'+';for(const a of document.getAnimations()){a.pause();a.currentTime=0}')
            for i in range(5): await adv(g,45); F.append(await g.screenshot(clip=dict(x=0,y=0,width=778,height=212)))
            return F
        A,B=await asyncio.gather(ram(),press()); print(er,len(A),len(B))
        for n,F in (('ram',A),('press',B)):
            I=[Image.open(io.BytesIO(f)).convert('RGB').resize((1167,318)) for f in F]; o=Image.new('RGB',(1167,318*len(I))); [o.paste(x,(0,n2*318)) for n2,x in enumerate(I)]; o.save(n+'.png')
asyncio.run(main())
