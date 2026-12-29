# 페이지를 가짜 저장소로 열어 고르기, 메모, 보내기, 크게 보기(정해 둔 목록 FIX), 직접 해 보기(진짜 목록)를 확인한다
import asyncio,json,sys,http.server,threading,functools,os,shutil
from playwright.async_api import async_playwright
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; R=B+'shots/board'; os.makedirs(R,exist_ok=True)
for a,b in (('board/index.html','index.html'),('board/play','play'),('board/img','img'),('site/font','font'),('site/ui','ui')):
    if not os.path.islink(R+'/'+b): os.symlink(B+a,R+'/'+b)
REAL=open(B+'board/topics.js').read(); FIX=[dict(t,name=t['name'].replace(' 1차',''),open=1,game='now',rec='a') if t['id'] in ('gacha','tavern','forgebar') else t for t in json.loads(REAL[REAL.index('['):REAL.rindex(']')+1]) if t['id'] in ('gacha','tavern','forgebar') or not t.get('open')]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/index.html'
STUB="""(()=>{const K='__db',rd=()=>JSON.parse(localStorage.getItem(K)||'{}');let L=[];const snap=()=>({metadata:{fromCache:false},docs:Object.entries(rd()).map(([id,v])=>({id,data:()=>Object.freeze(v)}))});window.SENT=[];window.FAIL=0;
window.claude={use:async(n)=>{await new Promise(r=>setTimeout(r,60));if(n==='db')return MODE==='nodb'?null:{doc:(p)=>({set:async(v)=>{if(FAIL)throw Error('x');const d=rd();d[p.split('/')[1]]=v;localStorage.setItem(K,JSON.stringify(d));L.forEach(f=>f(snap()))}}),collection:()=>({onSnapshot:(f)=>{L.push(f);setTimeout(()=>f(snap()),50)}})};if(n==='comments')return MODE==='nocom'?null:{canSendToClaude:async()=>'available',anchorFor:async()=>({path:'h1',x:0,y:0}),sendToClaude:async(t)=>{SENT.push(t.text);return{}}};return null}}})()"""
n=[0,0]
def ok(c,m): n[not c]+=1; print('OK ' if c else 'BAD',m)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('chromium') or '/opt/pw-browsers/chromium')
        async def page(w,h,mode='all',dark=False,ctx=None,real=0,dpr=1):
            c=ctx or await b.new_context(viewport=dict(width=w,height=h),device_scale_factor=dpr,has_touch=w<500,color_scheme='dark' if dark else 'light'); await c.add_init_script(f"window.MODE='{mode}';"+STUB); g=await c.new_page(); await g.route('**/topics.js',lambda q:q.fulfill(content_type='text/javascript',body=REAL if real else 'export default '+json.dumps(FIX))); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e))); g.on('requestfailed',lambda r:g.errs.append(r.url)); g.on('response',lambda r:r.status>399 and g.errs.append(str(r.status)+r.url)); await g.goto(U); await g.wait_for_timeout(700); return g,c
        g,c=await page(390,844); T=lambda q:g.inner_text(q)
        ok(await g.locator('section').count()==3,'고를 것 셋'); ok(await g.evaluate('document.documentElement.scrollWidth')<=390,'가로 넘침 없음'); ok('남은 것' in await T('#sum'),'남은 것 표시'); await g.screenshot(path=R+'/../p1.png')
        await g.locator('#s-gacha figure .btn').nth(1).click(); await g.locator('#s-tavern figure .btn').nth(2).click(); await g.locator('#m-gacha').fill('인장 더 크게'); await g.locator('#m-forgebar').click(); await g.wait_for_timeout(150)
        ok('모집 연출 A' in await T('#sum') and '모집 탭 그림 B' in await T('#sum'),'고른 것 요약: '+await T('#sum'))
        await g.locator('#s-forgebar .memo .btn').click(); await g.screenshot(path=R+'/../p2.png'); await g.locator('#send').click(); await g.wait_for_timeout(300); print(await g.evaluate('SENT[0]')); ok('모두 보냈' in await T('#sum'),'보낸 뒤: '+await T('#sum')); ok(await g.locator('#send').is_hidden(),'보낼 것이 없으면 버튼 숨김')
        await g.reload(); await g.wait_for_timeout(700); ok(await g.locator('#s-gacha figure.on').count()==1 and await g.input_value('#m-gacha')=='인장 더 크게','새로 열어도 남아 있음'); ok(await g.locator('#send').is_hidden(),'새로 열어도 보낸 상태')
        await g.locator('#s-gacha figure .btn').nth(1).click(); await g.wait_for_timeout(100); ok('모집 연출' in await T('#sum') and await g.locator('#send').is_visible(),'보낸 뒤 취소하면 다시 보낼 수 있음: '+await T('#sum')); await g.locator('#s-gacha figure .btn').nth(3).click()
        await g.locator('#s-gacha .pic').nth(2).click(); await g.wait_for_timeout(500); ok('B 주점 문' in await T('#cap'),'크게 보기: '+await T('#cap')); await g.screenshot(path=R+'/../p3.png'); await g.locator('#next').click(); await g.wait_for_timeout(700); ok('C 도트' in await T('#cap') and '고름' in await T('#pk'),'다음: '+await T('#cap')); await g.keyboard.press('ArrowLeft'); await g.wait_for_timeout(700); await g.locator('#pk').click(); await g.locator('#shut').click(); ok('모집 연출 B' in await T('#sum'),'크게 보기에서 고르기')
        await g.evaluate('FAIL=1'); await g.locator('#s-tavern figure .btn').nth(1).click(); await g.wait_for_timeout(200); ok('저장하지 못' in await T('#sum') and await g.locator('#s-tavern figure.on .btn').count()==1 and 'on' in await g.locator('#s-tavern figure').nth(2).get_attribute('class'),'저장 실패하면 되돌림'); await g.evaluate('FAIL=0')
        await g.locator('#t-past').click(); await g.locator('#chips button',has_text='전투 이펙트').click(); await g.wait_for_timeout(500); ok(await g.locator('section').count()==sum(t['g']=='전투 이펙트' and not t.get('open') for t in FIX),'지난 전투 이펙트 '+str(await g.locator('section').count())); await g.screenshot(path=R+'/../p4.png'); await g.locator('#s-boom figure .btn').nth(3).click(); ok('폭발' not in await T('#sum'),'게임에 있는 것을 고르면 보낼 것이 아님'); await g.locator('#s-boom figure .btn').nth(2).click(); ok('폭발 B' in await T('#sum'),'지난 것도 바꿀 수 있음'); ok(not g.errs,'오류 없음 '+str(g.errs[:3]))
        for i,(w,h,d,sel) in enumerate([(1280,900,True,None),(720,900,False,None),(1280,900,False,'화면'),(1280,900,False,'몬스터'),(1280,900,False,'전투 이펙트')]):
            g,c=await page(w,h,dark=d)
            if sel: await g.locator('#t-past').click(); await g.locator('#chips button',has_text=sel).click(); await g.wait_for_timeout(300)
            await g.wait_for_timeout(600); ok(await g.evaluate('document.documentElement.scrollWidth')<=w and not g.errs,f'{w} {sel or ""}'); await g.screenshot(path=R+f'/../w{i}.png',full_page=i==1); await c.close()
        g,c=await page(390,844,'nocom'); await g.locator('#s-gacha figure .btn').nth(1).click(); ok('골랐어' in await g.inner_text('#sum'),'보내기가 안 될 때: '+await g.inner_text('#sum')); g,c=await page(390,844,'nodb'); ok('볼 수만' in await g.inner_text('#sum') and await g.locator('#s-gacha figure .btn').first.is_disabled(),'저장소가 없을 때'); 
        # 직접 해 보기: 손가락으로 끌어 찍기, 두드리기, 던지기. 누르고 있어도 옆 시안으로 넘어가지 않아야 한다
        g,c=await page(390,844,real=1,dpr=3); await g.screenshot(path=R+'/../t0.png'); cd=await c.new_cdp_session(g); PX=lambda i,x,y:g.evaluate('([i,x,y])=>{const c=document.querySelector("#rail").children[i].firstChild,k=c.width/188;return[...c.getContext("2d").getImageData(x*k,y*k,1,1).data].slice(0,3)}',[i,x,y])
        async def drag(i,x0,y0,x1,y1,n=12,wait=30,up=1):
            q=await g.locator('#rail canvas').nth(i-1).bounding_box(); f=q['width']/188; P=lambda x,y:[dict(x=q['x']+x*f,y=q['y']+y*f)]
            await cd.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=P(x0,y0)))
            for k in range(1,n+1): await cd.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=P(x0+(x1-x0)*k/n,y0+(y1-y0)*k/n))); await g.wait_for_timeout(wait)
            if up: await cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
        left=lambda:g.evaluate('document.querySelector("#rail").scrollLeft/innerWidth')
        await g.locator('#t-past').tap(); await g.wait_for_timeout(300); await g.locator('#chips button',has_text='화면').tap(); await g.wait_for_timeout(300); await g.locator('#s-gacha3 .pic').nth(1).tap(); await g.wait_for_timeout(1900); ok(await g.locator('#opt').is_visible(),'해 보기 단추'); await g.screenshot(path=R+'/../t1.png'); z=await PX(1,94,257); await drag(1,94,120,60,190,up=0); await g.wait_for_timeout(200); await g.screenshot(path=R+'/../t2.png'); ok(await left()==1,'끄는 동안 넘어가지 않음'); m=await PX(1,94,120); await cd.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[])); await g.wait_for_timeout(1500); ok(await PX(1,94,120)!=m,'놓으면 인장이 올라감'); await g.screenshot(path=R+'/../t3.png')
        await drag(1,94,120,94,389,wait=40); DK='(m)=>{const c=document.querySelector("#rail").children[1].firstChild,k=c.width/188,d=c.getContext("2d").getImageData(60*k,110*k,1,1).data;return d[0]+d[1]+d[2]<160}'
        try: await g.wait_for_function(DK,timeout=4000,polling=16); v=1
        except Exception: v=0
        ok(v,'유니크: 닿기 직전에 불이 꺼짐'); await g.wait_for_timeout(700); await g.screenshot(path=R+'/../t4.png'); await g.wait_for_timeout(3600); v=await PX(1,94,300); await g.screenshot(path=R+'/../t5.png')
        await g.locator('#u0').tap(); await g.wait_for_timeout(1500); await g.locator('#rail canvas').nth(0).focus(); await g.keyboard.press('Enter'); await g.wait_for_timeout(2600); await g.screenshot(path=R+'/../t6.png'); ok(sum(await PX(1,60,110))>160,'유니크 없음: 어두워지지 않고 찍힘')
        # 책상 셋: 끝까지 가고, 계약서가 닿는 순간(끝나기 2초 전) 촛불이 크게 눕는다
        for k,v in (await g.evaluate('''async()=>{const m=await(await import('./play/gacha3.js')).default(),c=document.createElement('canvas');c.width=188;c.height=390;const o=c.getContext('2d',{willReadFrequently:true}),O={};for(const[k,fx,fy]of[['a',41,29],['b',146,32],['c',33,31]]){const s=m.make(k,true);let t=0;const V=[];while(!s.over&&t<30){t+=1/60;s.step(1/60,{x:94,y:120,down:0,tap:t>1.5&&t<1.52});if(t<9||Math.round(t*60)%3)continue;s.draw(o,1);const d=o.getImageData(0,0,188,fy-4).data;let n=0,x=0;for(let j=0;j<d.length;j+=4)if(d[j]>250&&d[j+1]>240&&d[j+2]>200&&Math.abs(j/4%188-fx)<32){n++;x+=j/4%188}V.push(n?Math.abs(x/n-fx):0)}const M=(a)=>Math.round(Math.max(...a)*10)/10;O[k]=[s.over,M(V.slice(-6)),M(V.slice(-39,-20))]}return O}''')).items(): ok(v[0] and v[2]>4,f'책상 {k}: 끝까지, 촛불이 눕는 정도 평소 {v[1]} 닿을 때 {v[2]}')
        await g.locator('#shut').tap(); await g.locator('#s-gacha2 .pic').nth(2).tap(); await g.locator('#u0').tap(); await g.wait_for_timeout(1300); q=await PX(2,94,120)
        for _ in range(3): await g.locator('#rail canvas').nth(1).tap(); await g.wait_for_timeout(300)
        await g.wait_for_timeout(1200); await g.screenshot(path=R+'/../t7.png'); v=await PX(2,94,120); ok(v[2]>v[0] and v!=q,'세 번 두드리면 문이 열림 '+str(q)+str(v))
        await g.locator('#next').tap(); await g.wait_for_timeout(1700); q=await PX(3,94,335); await drag(3,94,330,94,230,n=6); await g.wait_for_timeout(700); await g.screenshot(path=R+'/../t8.png'); ok(await PX(3,94,335)!=q,'쓸어 올리면 금화가 날아감'); await g.locator('#u1').tap(); await g.locator('#shut').tap(); ok(not g.errs,'오류 없음 '+str(g.errs[:3])); await g.locator('#s-gacha2 .pic').nth(0).tap(); await g.wait_for_timeout(400); ok(await g.locator('#opt').is_hidden(),'지금 것은 그림만'); await b.close()
asyncio.run(main()); print(n[0],'통과',n[1],'실패'); sys.exit(n[1]>0)
