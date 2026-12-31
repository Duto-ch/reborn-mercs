"""필살기 시안을 진짜 게임에서 찍는다: python3 shoot.py [now a b c] → <용병>_<이름>.webp. STILL=1 이면 사진만, BOSS=1 보스전, AUTO=1 자동, TAG=이름 이면 게임에 넣은 것(now)을 볼 때"""
import os,sys,re,asyncio,io,base64
D=ME=os.path.dirname(os.path.abspath(__file__)); sys.argv,A=[sys.argv[0]],sys.argv[1:]
src=open(D+'/../보스/shoot.py').read().replace('asyncio.run(main())',''); __file__=D+'/../보스/shoot.py'; exec(src); D=ME; WHO=os.environ.get('WHO','richard'); SET=SET.replace("'verona'","'%s'"%WHO) if WHO not in ('arthur','ragnar') else SET
import json
PC=json.load(open(D+'/조각/meta.json')); PIECE=[PC,{k:'data:image/png;base64,'+base64.b64encode(open(f'{D}/조각/{k}.png','rb').read()).decode() for k in PC}]
async def go(b,k):
    c=await b.new_context(viewport=dict(width=390,height=760),device_scale_factor=1); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.clock.install(time=0); await g.goto(U); await g.clock.pause_at(3000)
    for _ in range(80):
        await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate(SET,int(os.environ.get('N',7))); await g.evaluate('G.ui.dayT=new Date().toDateString();G.ui.close()'); await g.evaluate("async(k)=>{window.CUT=k;const {loadImg}=await import('./js/view.js');window.ATL=await Promise.all([0,1,2].map(i=>loadImg('./art/a'+i+'.webp')));const o=G.B.mob.bind(G.B);G.B.mob=(...a)=>{const m=o(...a);m.hp=m.max=1e15;return m}}",k)
    await g.evaluate('([m,i])=>{window.META=m;window.IMGS=i}',PIECE); await g.add_script_tag(type='module',content=open(D+'/mod.js').read()); await g.evaluate('G.B.m=[];G.B.begin()'); await g.evaluate('(a)=>{window.AU=a}',bool(os.environ.get('AUTO')))
    if os.environ.get('BOSS'): await g.evaluate('G.B.m=[];G.B.wave=G.B.waves-1;G.B.phase="march";G.B.pt=.25'); await g.clock.run_for(2500)
    await g.clock.run_for(4200); box=await g.evaluate('(()=>{const r=document.querySelector("#field").getBoundingClientRect();return [r.width,r.height]})()'); F=[]
    for i in range(70):
        if i==4: await g.evaluate("(w)=>{const h=G.B.h.find(h=>h.id===w);h.cd=0;window.AU?G.B.cast(G.B.h.indexOf(h),false):G.B.use(G.B.h.indexOf(h))}",WHO)
        await g.clock.run_for(1000//FPS); await g.evaluate(f'ANI({1000//FPS})'); F.append(Image.open(io.BytesIO(await g.screenshot(clip=dict(x=0,y=0,width=box[0],height=int(box[1])),type='png'))).convert('RGB'))
    at=range(13,53,2 if k=='c' else 1) if k!='now' or os.environ.get('TAG') else range(0,40,2); at=list(at)[:25]; w,h=F[0].width//2,F[0].height//2; s=Image.new('RGB',(5*w,5*h)); [s.paste(F[j].resize((w,h)),(i%5*w,i//5*h)) for i,j in enumerate(at)]; s.save(f'{LAB}/ult_{k}_{WHO}{os.environ.get("TAG","")}.png')
    if not os.environ.get('STILL'): F[0].save(f'{D}/{WHO}_{k}.webp',save_all=True,append_images=F[1:],duration=1000//FPS,loop=0,quality=50,method=3)
    print(k,WHO,er[:3]); await c.close()
async def m2():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[go(b,k) for k in (A or ['now','a','b','c'])]); await b.close()
asyncio.run(m2())
