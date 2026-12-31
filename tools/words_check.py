"""문구가 폭 360에서 잘리지 않는지. python3 tools/words_check.py (사진은 shots/words-*.png)"""
import asyncio,os,pathlib,functools,threading,http.server
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent;os.makedirs(R/'shots',exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R/'site')));threading.Thread(target=S.serve_forever,daemon=True).start();bad=[]
WIDE="[...document.querySelectorAll('#panel *,#modal *,#sky .foot *,#tip,#quest .q span')].filter(e=>/[가-힣]/.test(e.textContent)&&e.children.length<3&&!e.closest('.sl')&&(e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&getComputedStyle(e).display!=='inline'||e.getBoundingClientRect().right>innerWidth+1)).map(e=>e.textContent.slice(0,40))"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':360,'height':760});er=[];g.on('pageerror',lambda e:er.append(str(e)));E=g.evaluate
        await g.goto(f'http://127.0.0.1:{S.server_port}/');await g.wait_for_function('window.ok',timeout=90000)
        await E("()=>{const s=G.st.s,C=G.st.art.chars;G.st.save=()=>0;G.ui.hold=1;Object.assign(s,{top:46,best:20,runs:1,gem:99,ten:1});s.day.d=new Date().toDateString();for(const i in C)s.mercs[i]={s:1,c:0};G.st.calc()}")
        q=await E("()=>{const o=[],s=G.st.s;for(let i=0;i<G.D.QUESTS.length+G.D.QLOOP.length;i++){s.q=i;s.qb=0;G.ui.quest();const e=document.querySelector('#quest .q span');if(e.scrollWidth>e.clientWidth||e.offsetHeight>26)o.push([e.textContent,e.scrollWidth,e.clientWidth,e.offsetHeight]);}return o}")
        if q: bad.append(('임무',q))
        async def see(n,js):
            await E(js);await g.wait_for_timeout(350);x=await E(WIDE)
            if x: bad.append((n,x))
            await g.screenshot(path=str(R/f'shots/words-{n}.png'),timeout=60000)
        for n,js in [('gacha',"G.ui.go('gacha')"),('trip',"G.ui.go('trip')"),('noad',"G.ui.noad()"),('daily',"G.ui.daily()"),('merc',"G.ui.info('thorsten')"),('merc2',"G.ui.info('halvard')"),('rebirth',"G.ui.act('rebirth')"),('menu',"G.ui.act('menu')"),('wipe',"G.ui.act('wipe')"),('items',"G.ui.items('weapon',7)"),('tower',"G.ui.prep('tow',0)"),('jobs',"G.ui.jobs()"),('tip',"G.ui.close();document.querySelector('#tip').textContent='빛날 때 누르세요!'"),('star',"G.ui.sky('start')")]: await see(n,js)
        r=await E("()=>{const o=[];for(const i in G.st.art.chars){G.ui.info(i);const t=document.querySelector('#modal .soft p').textContent;if(!/\\.$/.test(t)||/undefined|NaN/.test(t))o.push(i+t);}return o}")
        if r: bad.append(('스킬 설명',r))
        if er: bad.append(('오류',er))
        await b.close()
asyncio.run(main())
for x in bad: print('NG',x)
print('실패',len(bad));raise SystemExit(bool(bad))
