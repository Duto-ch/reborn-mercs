"""피해 숫자 시안을 진짜 게임에서 찍는다: python3 shoot.py [a b c] → <이름>.webp. now 는 지금 게임(C가 들어감)이라 STILL=1 로만 찍는다. 난수를 고정해 넷이 같은 싸움이다. STILL=1 이면 사진만, LAB=사진 둘 곳"""
import os,sys,asyncio,io
D=ME=os.path.dirname(os.path.abspath(__file__)); A=sys.argv[1:]; sys.argv=sys.argv[:1]
__file__=D+'/../보스/shoot.py'; exec(open(__file__).read().replace('asyncio.run(main())','')); D=ME; LAB=os.environ.get('LAB','/tmp'); Z=2
SEED='window.SD=7;Math.random=()=>{let a=SD=SD+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}'
async def snap(g,box):
    for _ in range(4):
        try: return Image.open(io.BytesIO(await g.screenshot(clip=dict(x=0,y=0,width=box[0],height=int(box[1])),type='png',timeout=8000))).convert('RGB')
        except Exception as e: er=e   # 가끔 사진이 멈춘다. 시계가 서 있어 다시 찍어도 같은 장면
    raise er
async def go(b,k):
    c=await b.new_context(viewport=dict(width=390,height=760),device_scale_factor=Z); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.add_init_script(SEED); await g.clock.install(time=0); await g.goto(U); await g.clock.pause_at(3000)
    for _ in range(300):
        await asyncio.sleep(.05); await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate(SET,7); await g.evaluate("(k)=>{window.DN=k;const o=G.B.mob.bind(G.B);G.B.mob=(...a)=>{const m=o(...a);m.hp=m.max=1e15;return m}}",k)
    if k!='now': await g.add_script_tag(type='module',content=open(D+'/mod.js').read())
    await g.evaluate('SD=7;G.B.m=[];G.B.begin();for(const h of G.B.h){h.crit=.3;h.cd=h.cdm=20};G.st.m.sc=.25;0')
    await g.clock.run_for(5200); box=await g.evaluate('(()=>{const r=document.querySelector("#field").getBoundingClientRect();return [r.width,r.height]})()'); F=[]
    for i in range(84):
        if i in (24,48): await g.evaluate("(w)=>{const h=G.B.h.find(h=>h.id===w);h.cd=0;G.B.use(G.B.h.indexOf(h))}",'isolde' if i==24 else 'verona')
        await g.clock.run_for(1000//FPS); await g.evaluate(f'ANI({1000//FPS})'); F.append(await snap(g,box))
    at=list(range(30,42))+list(range(56,68)); w,h=F[0].size; q=(int(w*.3),int(h*.25),w,int(h*.85)); f=[F[j].crop(q) for j in at]; w,h=f[0].size; s=Image.new('RGB',(6*w,4*h)); [s.paste(x,(i%6*w,i//6*h)) for i,x in enumerate(f)]; s.save(f'{LAB}/dn_{k}.png')
    if not os.environ.get('STILL'): F[0].save(f'{D}/{k}.webp',save_all=True,append_images=F[1:],duration=1000//FPS,loop=0,quality=55,method=3)
    print(k,F[0].size,er[:3]); await c.close()
async def m2():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[go(b,k) for k in (A or ['now','a','b','c'])]); await b.close()
asyncio.run(m2())
