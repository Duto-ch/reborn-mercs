# 스킬 연출 보기(skills/index.html)를 가짜 저장소로 연다: 용병 전원의 스킬이 나오는지, 의견 저장과 보내기, 목록 거르기. 게임 파일은 site/ 것을 그대로 쓴다
import asyncio,re,http.server,threading,functools,os
from playwright.async_api import async_playwright
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'shots/skills'; os.makedirs(R,exist_ok=True)
for a,b in (('skills/index.html','index.html'),('skills/cand.json','cand.json'),('skills/cand','cand'),*[('site/'+d,d) for d in ('js','art','bg','font','ui')]):
    if not os.path.islink(R+'/'+b): os.symlink(B+a,R+'/'+b)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/index.html'
STUB=re.search(r'STUB="""(.*?)"""',open(B+'tools/board_check.py').read(),re.S)[1]; n=[0,0]
def ok(c,m): n[not c]+=1; print('OK ' if c else 'BAD',m)
GL=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=GL); err=[]
        async def page(w,h,mode='all'):
            c=await b.new_context(viewport=dict(width=w,height=h),has_touch=w<500); await c.add_init_script(f"window.MODE='{mode}';"+STUB); g=await c.new_page(); g.on('pageerror',lambda e:err.append(str(e))); g.on('response',lambda r:err.append(r.url) if r.status>=400 and 'favicon' not in r.url else 0)
            await g.goto(U); await g.wait_for_function('window.S&&!document.querySelector("#ok").disabled' if mode=='all' else 'window.S',timeout=60000); return g
        g=await page(390,844)
        lost=await g.evaluate("""async()=>{const A=S.view.art,snap=()=>JSON.stringify([Object.entries(A.fx).sort((a,b)=>a[0]<b[0]?-1:1),Object.keys(A.fr).length,Object.values(A.chars).map(c=>c.sk.sig)]),a=snap(),out=[],I=Object.keys(A.chars);document.querySelector('#stop').click();S.show('fx');
          const run=async(i,k)=>{if(S.cur!==i)S.go(i);await S.wear(k);S.setup();const id=A.chars[i].sk.id;let own=0;for(let t=0;t<30&&!own;t++){S.tick(.05);own=S.view.fxs.some(f=>f.key===id&&S.K.fr[k].every((q,n)=>A.fr['f/'+id+'/'+n]===q))}if(!own)out.push(i+' '+k)};
          for(const i of I)for(const k of S.of(i))await run(i,k);let n=0;for(const k of Object.keys(S.K.fx))await run(I[n++%70],k);S.show('merc');S.go('solveig');await S.wear('');document.querySelector('#stop').click();return [out,a===snap(),n]}"""); ok(not lost[0] and lost[1] and lost[2]==698,f'추천과 698종이 모두 나오고 돌아오면 원래대로 {lost}')
        await g.evaluate("S.go('bjorn')"); ok(await g.is_hidden('#take'),'지금 것을 볼 때는 바꾸기 단추 없음'); await g.click('#t-fx'); await g.click('#fams button:nth-child(2)'); ok(await g.locator('#lib button').count()==14,'얼음 14종'); await g.click('#t-px'); x=await g.evaluate("[...document.querySelectorAll('#fams button')].reduce((a,b)=>a+ +b.textContent.split(' ').pop(),0)"); ok(x==245,f'pixelfx {x}종'); await g.click('#t-fx'); await g.click('#lib button:nth-child(3)'); await g.click('#take'); await g.wait_for_timeout(300); ok(await g.locator('#opts button').count()==5 and await g.inner_text('#take')=='바꾸기로 함','목록에서 고르면 위 칸에 더해짐')
        await g.click('#send'); await g.wait_for_timeout(400); t=(await g.evaluate('SENT'))[0]; k=await g.get_attribute('#lib button:nth-child(3)','aria-pressed'); ok('[bjorn]: 바꾸기 → ' in t and '(ice/' in t and k=='true',t.split('\n')[1]); await g.reload(); await g.wait_for_function('window.S&&!document.querySelector("#ok").disabled',timeout=60000); await g.evaluate("S.go('bjorn')"); ok(await g.locator('#opts .got').count()==1 and await g.locator('#opts button').count()==5 and await g.is_visible('#take'),'새로 열어도 고른 것이 남음'); await g.click('#take'); await g.wait_for_timeout(200); ok(await g.locator('#opts .got').count()==0 and await g.locator('#opts button').count()==4,'고르기 취소'); await g.evaluate("SENT.length=0")
        ok(await g.evaluate('document.documentElement.scrollWidth')<=390,'가로 넘침 없음')
        r=await g.evaluate('''()=>{document.querySelector('#stop').click();const out=[],ids=Object.keys(S.B.st.art.chars),V=S.view,P=V.play.bind(V);let k=[];V.play=(q,...a)=>{if(!V.art.fx[q])k.push('없음:'+q);else k.push(q);return P(q,...a)};let cast=0;const C=S.B.cast.bind(S.B);S.B.cast=(...a)=>{const r=C(...a);if(r)cast++;return r};
          for(const boss of [0,1]){for(const i of ids){k=[];cast=0;S.go(i);for(let t=0;t<66;t++){S.tick(.05);if(t%6===0)V.frame(S.B,.05,.05)}const lost=k.filter(q=>q.startsWith('없음'));if(!cast||!k.length||lost.length||S.B.m.some(m=>m.hp<=0)||S.B.phase!=='fight')out.push([boss,i,cast,k.length,lost,S.B.phase])}if(!boss)document.querySelector('#boss').click()}return [ids.length,out]}''')
        ok(r[0]==70 and not r[1],f'용병 {r[0]}명의 스킬이 무리와 보스에게 나옴 {r[1][:4]}'); await g.click('#boss'); await g.click('#stop')
        await g.click('#grid button:nth-child(3)'); who=await g.evaluate('S.cur'); await g.fill('#note','너무 큼'); await g.click('#fix'); await g.click('#next'); ok(await g.evaluate('S.cur')!=who and await g.input_value('#note')=='','다음 용병으로 가면 메모 칸이 빔')
        await g.click('#ok'); await g.wait_for_timeout(900); ok('보낼 의견 2개' in await g.inner_text('#sum'),'의견 둘이 모임'); await g.click('#send'); await g.wait_for_timeout(500); s=(await g.evaluate('SENT'))[-1]; print(s); ok(f'[{who}]: 고치기 / 너무 큼' in s and '그대로: ' in s and await g.is_hidden('#send') and '2명 확인' in await g.inner_text('#sum'),'보내기')
        await g.click('#chips button:nth-child(3)'); ok(await g.locator('#grid button').count()==1,'고칠 것만 보기'); await g.click('#chips button:nth-child(1)')
        N=lambda: g.locator('#grid button').count(); T=lambda: g.locator('#grid b.at').all_inner_texts(); await g.click('#ats button:nth-child(1)'); a=set(await T()); r=await N(); await g.fill('#find','라크노'); x=await N(); await g.click('#ats button:nth-child(2)'); y=await N(); await g.click('#ats button:nth-child(2)'); await g.fill('#find','잿속의손'); z=await g.locator('#grid span').all_inner_texts(); await g.fill('#find',''); ok(a=={'붉은'} and 0<r<70 and x==1 and y==0 and z==['그레치아'] and await N()==70,f'속성으로 고르기, 이름과 스킬 검색 {r,x,y,z}')
        await g.reload(); await g.wait_for_function('window.S&&!document.querySelector("#ok").disabled',timeout=60000); await g.click('#grid button:nth-child(3)'); ok(await g.input_value('#note')=='너무 큼','새로고침해도 남음')
        await g.evaluate("i=>{S.go('thorsten')}",0); await g.wait_for_timeout(200); await g.evaluate("()=>{document.querySelector('#stop').click();S.setup();for(let i=0;i<24;i++){S.tick(.05);S.view.frame(S.B,.05,.05)}scrollTo(0,0)}"); await g.screenshot(path=R+'/390.png')
        w=await page(1280,860,'nocom'); await w.wait_for_timeout(1500); ok(await w.evaluate('document.documentElement.scrollWidth')<=1280,'넓은 화면 넘침 없음'); await w.screenshot(path=R+'/1280.png')
        bad=[]
        for q in (1280,1000,900,765,640,620,600,480,390):   # 폭을 줄여도 전장이 납작해지거나 넘치지 않는다
            await w.set_viewport_size(dict(width=q,height=990)); await w.wait_for_timeout(250); z=await w.evaluate("(()=>{const r=document.querySelector('#cv').getBoundingClientRect();return [r.width/r.height,document.documentElement.scrollWidth]})()")
            if z[0]>1.5 or z[1]>q: bad.append((q,z))
            if q in (765,600): await w.screenshot(path=R+f'/{q}.png')
        ok(not bad,f'좁혀도 전장이 다 보임 {bad}')
        v=await page(390,844,'nodb'); await v.wait_for_timeout(300); ok('볼 수만' in await v.inner_text('#sum') and await v.is_disabled('#ok'),'저장소가 없으면 보기만')
        ok(not err,f'오류 없음 {err[:3]}'); await b.close(); print(n[0],'통과',n[1],'실패')
asyncio.run(main())
