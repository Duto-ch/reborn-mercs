"""보상 받기 시안을 진짜 게임에서 찍는다: python3 shoot.py [q|m] [now a b c] → q_<이름>.webp(임무 보상), m_<이름>.webp(모닥불 보상). STILL=1 이면 사진만, LAB=사진 둘 곳"""
import os,sys,asyncio,io,json,base64
D=ME=os.path.dirname(os.path.abspath(__file__)); W=sys.argv[1] if len(sys.argv)>1 else 'q'; A=sys.argv[2:]; sys.argv=sys.argv[:1]
__file__=D+'/../보스/shoot.py'; exec(open(__file__).read().replace('asyncio.run(main())','')); D=ME; LAB=os.environ.get('LAB','/tmp')
SEED='window.SD=7;Math.random=()=>{let a=SD=SD+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}'
META=json.load(open(D+'/조각/meta.json')); IM={k:'data:image/png;base64,'+base64.b64encode(open(f'{D}/조각/{k}.png','rb').read()).decode() for k in META}
async def snap(g,h):
    for _ in range(4):
        try: return Image.open(io.BytesIO(await g.screenshot(clip=dict(x=0,y=0,width=390,height=h),type='png',timeout=8000))).convert('RGB')
        except Exception as e: er=e
    raise er
async def go(b,k):
    c=await b.new_context(viewport=dict(width=390,height=760),device_scale_factor=2); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e))); await g.add_init_script(SEED); await g.clock.install(time=0); await g.goto(U); await g.clock.pause_at(3000)
    for _ in range(300):
        await asyncio.sleep(.05); await g.clock.run_for(100)
        if await g.evaluate('!!(window.G&&G.B&&G.B.h&&G.B.h.length&&!document.querySelector("#cover"))'): break
    await g.evaluate(SET,7); await g.evaluate("()=>{const s=G.st.s;s.gold=52400;s.gem=1240;s.day.d=new Date().toDateString();s.party=['arthur','isolde','elias','verona','ragnar'];s.cnt.train=9;const o=G.B.mob.bind(G.B);G.B.mob=(...a)=>{const m=o(...a);m.hp=m.max=1e15;return m};const q=G.st.qProg.bind(G.st);let k=1;G.st.qProg=()=>{const r=q();return k?{...r,v:r.n,ok:true}:{...r,v:0,ok:false}};const n=G.st.qNext.bind(G.st);G.st.qNext=()=>{n();k=0};G.ui.quest()}")
    if k!='now': await g.evaluate('([m,i,k])=>{window.META=m;window.IMGS=i;window.RW=k}',[META,IM,k]); await g.add_script_tag(type='module',content=open(D+'/mod.js').read()+(open(D+'/mod2.js').read() if k in 'def' else ''))
    await g.clock.run_for(4200); await g.evaluate("SD=7;document.querySelector('#toasts').innerHTML='';0"); F=[]; q=W=='q'; n,h=(50,760) if q else (108,760)
    at=[6,7,8,9,10,12,14,16,18,20,22,24,26,28,30,34] if q else [6,10,16,22,28,34,40,46,50,54,60,70,74,79,83,90] if k in 'def' else [5,8,10,14,20,24,27,30,36,50,63,66,69,72,76,82]
    for i in range(n):
        if q and i==6: await g.evaluate("G.ui.act('quest')")
        if not q and i==4: await g.evaluate("(()=>{const s=G.st.s;s.gold+=83500;G.ui.reward('모닥불 보상','3시간 20분',[['x/coin0',83500],['x/stone',46],['i/r_estate_deed',1840]],'받기',()=>0)})()")
        if not q and i==(72 if k in 'def' else 62): await g.evaluate("G.ui.act('close')")
        await g.clock.run_for(1000//FPS); await g.evaluate(f'ANI({1000//FPS})'); F.append(await snap(g,h) if i in at or not os.environ.get('STILL') else None)
    f=[F[j].resize((390,760)) for j in at]; s=Image.new('RGB',(8*390,2*760)); [s.paste(x,(i%8*390,i//8*760)) for i,x in enumerate(f)]; s.save(f'{LAB}/rw_{W}_{k}.png')
    if not os.environ.get('STILL'): F[0].save(f'{D}/{W}_{k}.webp',save_all=True,append_images=F[1:],duration=1000//FPS,loop=0,quality=50,method=3); print(os.path.getsize(f'{D}/{W}_{k}.webp')//1024,'KB')
    print(W,k,er[:3]); await c.close()
async def m2():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); await asyncio.gather(*[go(b,k.strip()) for k in (A or ['now','a','b','c'])]); await b.close()
asyncio.run(m2())
