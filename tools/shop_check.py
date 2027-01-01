"""출석, 광고 보상, 광고 제거, 시너지 유물, 명부 보너스 검사. python3 tools/shop_check.py (사진은 shots/shop-*.png)"""
import asyncio,os,pathlib,functools,threading,http.server
from playwright.async_api import async_playwright
R=pathlib.Path(__file__).resolve().parent.parent;os.makedirs(R/'shots',exist_ok=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(R/'site')));threading.Thread(target=S.serve_forever,daemon=True).start()
bad=[]
def ok(n,c,x=''):
    print('OK ' if c else 'NG ',n,x)
    if not c: bad.append(n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or None,args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)))
        U=f'http://127.0.0.1:{S.server_port}/';E=g.evaluate
        async def snap(n):
            await g.wait_for_timeout(450);x=await E("[...document.querySelectorAll('*')].filter(e=>e.scrollLeft>0&&e.id!=='stg').map(e=>(e.id||e.tagName)+e.scrollLeft+'/'+e.scrollWidth)")
            if x: ok('옆으로 밀리지 않음 '+n,0,x)
            x=await E("[...document.querySelectorAll('.sh')].filter(e=>e.scrollWidth>e.clientWidth&&/auto|scroll/.test(getComputedStyle(e).overflowX)).length")
            if x: ok('창에 가로 막대 없음 '+n,0,x)
            await g.screenshot(path=str(R/f'shots/shop-{n}.png'),timeout=60000)
        await g.goto(U);await g.wait_for_function('window.ok',timeout=90000)
        # 한 시간 비운 저장으로 다시 켠다
        await E("()=>{const s=G.st.s;Object.assign(s,{top:20,best:16,cur:16,q:20,ten:1,pulls:30});s.gem=0;s.lv=20;for(const i of ['arthur','oberon','isolde'])s.mercs[i]={s:2,c:0};s.party=['arthur','oberon','isolde'];G.st.save=()=>0;s.last=Date.now()-36e5;localStorage.setItem('merc-idle-v1',JSON.stringify(s));}")
        await g.reload();await g.wait_for_function('window.ok',timeout=90000);await g.wait_for_selector('[data-a=dbl]')
        await snap('idle');a=await E('[G.st.s.gold,G.st.s.stone]');await g.click('[data-a=dbl]');await g.wait_for_selector('#adv');await snap('ad');ok('광고 중에는 전투가 멈춤',await E('!!G.ui.hold'))
        await g.wait_for_selector('#adv',state='detached',timeout=20000);c=await E('[G.st.s.gold,G.st.s.stone,G.st.adLeft("idle"),!!G.ui.hold]');ok('모닥불 보상 2배',c[0]>a[0] and c[1]>a[1] and c[2]==2 and not c[3],c)
        await g.wait_for_selector('.dly .now',timeout=20000);await snap('daily');n=await E('G.st.s.gem');await g.click('[data-a=daily2]');await snap('daily2')
        ok('출석 첫날 300',await E('G.st.s.gem')-n>=300);ok('같은 날 두 번 못 받음',await E('G.st.attend()')==0)
        r=await E("()=>{const o=[];for(let i=1;i<8;i++){G.st.s.day.d='어제';o.push(G.st.attend());}return o;}");ok('이레가 지나면 처음으로',r==[300,500,300,500,500,2700,300],r)
        await g.click('[data-a=close]');await E("G.ui.go('gacha')");await snap('gacha')
        n=await E('G.st.s.gem');await g.click('[data-a=noad]');await snap('noad');await g.click('[data-a=noad2]');await g.click('#modal .x')
        for _ in range(3): await g.click('[data-a=adgem]')
        ok('광고 제거면 바로, 하루 3번까지',await E('G.st.s.gem')-n>=300 and await E('G.st.adLeft("gem")')==0 and not await g.query_selector('#adv'));ok('다 받으면 꺼짐',await E("document.querySelector('[data-a=adgem]').matches('.off')"))
        n=await E("[G.st.s.gold,G.st.shopGold(0),(G.st.s.gem=300)]");await snap('gold');await g.click('[data-a=buygold][data-v="0"]');ok('다이아로 골드 사기',await E('G.st.s.gold')>=n[0]+n[1] and await E('G.st.s.gem')<300 and await E("document.querySelectorAll('[data-a=buygold].off').length")==3)
        await E("G.st.s.quick={d:new Date().toDateString(),n:1}");await g.click('#hud .sb');await snap('quick');await g.click('[data-a=quickad]');ok('빠른 전투 추가',await E('G.st.adLeft("quick")')==1 and await E('G.st.s.quick.n')==1)
        r=await E("""()=>{const {st,D}=G,s=st.s;s.relics={};st.calc();const q=st.traits().filter(t=>t.e).map(t=>t.k);const C=st.art.chars,W=Object.keys(C).filter(i=>C[i].cls==='warrior').slice(0,3);for(const i of W)s.mercs[i]??={s:1,c:0};const P=s.party;s.party=W;st.calc();const a=st.warr;s.relics={syn_warrior:1,syn_north:1};st.calc();const b=st.warr,t=st.synTxt('warrior','전사 공격력 +70%, 받는 피해 -15%');
          const m=st.m.atk;s.mercs[W[0]].s++;st.calc();const k=st.m.atk/m;return{a,b,t,k,ro:D.BAL.ro};}""")
        ok('문장은 그 시너지만 2배',abs(r['b']-r['a']*2)<1e-9 and r['t']=='전사 공격력 +140%, 받는 피해 -30%',r);ok('별 하나마다 명부 보너스',abs(r['k']-r['ro'])<1e-9)
        await E("G.ui.go('merc')");await snap('merc');await E("G.ui.act('syn','warrior')");await snap('syn');await E("G.ui.close();G.st.s.picks=[['syn_warrior','syn_guild','war_drum']];G.ui.picker()");await g.wait_for_timeout(1500);await snap('relic')
        await E("()=>{G.ui.close();G.st.s.picks=[];G.ui.got({gem:70,stone:5},document.querySelector('#quest'))}");a=await E("G.ui.pend.gem");await g.wait_for_timeout(5000);ok('보상이 다 꽂히면 숫자가 맞음',a>0 and await E("Object.values(G.ui.pend).every(v=>v===0)&&!document.querySelector('#loot')"),a)
        await E("()=>{const s=G.st.s;s.gold=1000;s.ad={};G.ui.pend.gold=0;s.gold+=500;G.ui.reward('모닥불 보상','1분',[['x/coin0',500],['x/stone',0],['i/r_estate_deed',9]],'받기',()=>{s.gold+=500})}");held=await E("G.ui.pend.gold");await g.wait_for_timeout(2500);await snap('box');await E("()=>{G.ui.dbl();G.ui.dbl=null;G.ui.take(2);G.ui.act('close')}");dbl=await E("G.ui.pend.gold");await g.wait_for_timeout(4000);ok('모닥불 보상은 받기 전까지 숫자에 안 보탬, 2배도 맞음',held==500 and abs(dbl-1000)<1e-6 and await E("G.ui.pend.gold===0&&!G.ui.rwd"),[held,dbl])
        q=await E('''()=>{const {st,D}=G,on=st.traits().filter(t=>t.e).map(t=>'syn_'+t.k),p=st.relicPool().filter(k=>k.startsWith('syn_'));const o=structuredClone(st.s);o.relics={warrior_banner:2,guild_ledger:1,war_drum:1};o.picks=[['warrior_banner','war_drum','aegis']];st.load(o);const r=st.s.relics;return{pool:p.length===on.length&&p.every(k=>on.includes(k)),sum:Object.values(r).reduce((a,b)=>a+b,0),known:[...Object.keys(r),...st.s.picks[0]].every(k=>D.RELICS[k]&&st.art.fr[D.relicImg(k)]),n:new Set(st.s.picks[0]).size,all:Object.keys(D.RELICS).every(k=>st.art.fr[D.relicImg(k)])}}''');ok('켜진 시너지의 문장만 나오고, 예전 저장의 깃발은 옮겨짐',q=={'pool':True,'sum':4,'known':True,'n':3,'all':True},q)
        ok('오류 없음',not er,er[:2]);await b.close()
asyncio.run(main());print('실패',len(bad));raise SystemExit(bool(bad))
