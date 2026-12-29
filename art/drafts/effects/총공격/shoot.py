# 시안을 게임 위에서 찍는다: mkdir -p /tmp/allout; python3 shoot.py <now|a|b|c> 50 [play.js]
import sys,os,asyncio;sys.path.insert(0,'/home/user/merc-idle/tools');import types;K=types.ModuleType('K');K.__file__='/home/user/merc-idle/tools/check.py';exec(open(K.__file__).read().split('async def main')[0],K.__dict__)
from playwright.async_api import async_playwright
V=sys.argv[1];OUT=os.environ.get('OUT','/tmp/allout/');FPS=20;N=int(sys.argv[2]) if len(sys.argv)>2 else 44
INJ=open(sys.argv[3]).read() if len(sys.argv)>3 else ''
async def main():
    import http.server,threading,os
    url=K.serve()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await (await b.new_context(viewport={'width':int(os.environ.get('VW',390)),'height':844},device_scale_factor=1)).new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:300]))
        await g.route('**/art/draft.js',lambda r:r.fulfill(path='/home/user/merc-idle/art/drafts/effects/총공격/draft.js',content_type='text/javascript'))
        for f in ('fx.webp','fx.json','sky.json','sky_a.webp','sky_b.webp','sky_c.webp'): await g.route('**/art/'+f,lambda r,q,f=f:r.fulfill(path='/home/user/merc-idle/art/drafts/effects/총공격/'+f))
        await g.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.sk .up{display:none!important}';document.head.append(s)})")
        await g.goto(url);await g.wait_for_function('window.ok',timeout=60000);await g.wait_for_timeout(500)
        await g.evaluate(K.CHAIN);await g.evaluate("G.ui.lower&&0;document.querySelector('#modal').innerHTML=''")
        await g.evaluate(f"window.ALLV='{V}'")
        if INJ: await g.evaluate(INJ)
        if os.environ.get("PRE"): await g.evaluate(os.environ["PRE"]);await g.wait_for_timeout(700)  # 화면 크기가 바뀔 틈
        await g.evaluate("G.B.h.forEach(h=>h.cd=9);G.st.s.opt.auto=0;R(1.2);window.Q=(t)=>{R(t);document.getAnimations().forEach(a=>{a.pause();a.currentTime+=t*1000})};document.getAnimations().forEach(a=>a.pause());G.B.allAttack()")
        if V=='dbg':
            await g.evaluate('Q(.3)');print(await g.evaluate("[...document.querySelectorAll('#field *')].filter(e=>{const r=e.getBoundingClientRect();return r.height>150&&r.width>15&&r.width<120}).map(e=>e.className+'|'+e.parentNode.id+e.parentNode.className+'|'+getComputedStyle(e).backgroundImage.slice(0,60)+'|'+getComputedStyle(e).opacity)"));return
        for i in range(N):
            if i==0: print(await g.evaluate('[G.view.ly,G.view.vw,document.querySelector("#cut")?.width,document.querySelector("#cut")?.height].join()'))
            await g.evaluate(f"Q({1/FPS})");await g.screenshot(path=f"{OUT}{V}_{i:02}.png",clip={'x':0,'y':0,'width':int(os.environ.get('VW',390)),'height':int(os.environ.get('CH',404))},animations='allow')
        print(V,er);await b.close()
asyncio.run(main())
