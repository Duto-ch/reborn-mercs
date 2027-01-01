"""실제 브라우저로 하는 검사. python3 tools/check.py [opening|guide|regions|chain|ram|look|drag|deal|save|trip|dungeon] ...  (안 적으면 전부)

  opening  새로 시작해서 임무 길잡이만 따라간다. 임무가 막히면 실패
  regions  1~10장 보스와 차례로 싸운다. 오류가 나면 실패
  chain    1~5연계와 총공격을 shots/chain_*.png 로 찍는다
  ram      돌격과 피버를 shots/ram_*.png 로 찍는다. 돌격이 안 끝나거나 못 때리면 실패
  look     메뉴를 차례로 열어 shots/look_*.png 로 찍는다. 메뉴를 내렸다 올려도 전투 화면이 맞게 늘고 줄지 않으면 실패
  save     환생이 있던 저장을 열면 별이 다이아로 바뀌고 알림이 한 번 뜬다. shots/save_*.png
  deal     모집 버튼을 눌러 손가락으로 인장을 찍는다. 놓으면 올라가고, 끝까지 끌면 찍히고, 톡톡 넘겨 닫힌다. 그림을 못 받아도 결과는 나온다. shots/deal_*.png
  trip     원정 탭의 창(던전, 콜로세움, 탑, 의뢰)과 대장간 장비 창을 눌러서 쓴다. shots/trip_*.png
  dungeon  던전 다섯 곳, 콜로세움, 탑에서 싸우는 모습과 이긴 뒤, 나가기. shots/dungeon_*.png
사진은 눈으로 본다. 컴퓨터에 그래픽 장치가 없어도 돌지만 느리다.
"""
import asyncio, functools, http.server, json, os, re, shutil, sys, threading
from playwright.async_api import async_playwright
from paths import G

SHOTS = G / 'shots'
SHOTS.mkdir(exist_ok=True)

OPENING = r"""(async()=>{const {st,B,ui,view}=G,s=st.s,L=[];let q=-1,T=0;const wait=(m)=>new Promise(r=>setTimeout(r,m));
for(let i=0;i<420&&s.q<15;i++){for(let k=0;k<30;k++){B.step(1/30);B.flush();if(B.gob&&k%5===0)B.tap(B.gob.x,B.gob.y);}T++;if(T%20===0)await wait(0);for(let z=0;z<12;z++)view.frame(B,.08,.08);ui.frame(.03);ui.live();
if(s.q!==q){q=s.q;L.push([T,s.q,ui.st.qProg()?.t,s.best]);}
const pk=document.querySelector('.pk');if(pk){pk.click();while(pk.isConnected)await wait(50);continue;}const op=document.querySelector('#open');if(op){for(let w=0;op.isConnected&&w<600;w++){op.firstChild.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter'}));await wait(100);}continue;}
const mb=document.querySelector('#modal .btn.honey');if(mb){mb.click();continue;}ui.live();const e=ui.ge;if(e){if(e.dataset.hold){ui.buy('atk',e);ui.buy('hp',e);}else if(e.id==='ram'&&B.ram)B.flip();else e.click();}else{st.train('atk',1);st.train('hp',1);if(s.q>7){const r=B.h.filter(h=>h.cd<=0).length;if(r>=B.h.length)B.h.forEach((h,i)=>B.cast(i,true));}}}
return {q:s.q,best:s.best,sec:T,log:L}})()"""

# 손가락이 때에 맞는 곳을 가리키는지, 잠긴 탭이 열리는지, 출전 해제가 되는지
GUIDE = r"""(()=>{const {st,B,ui}=G,s=st.s,bad=[];const at=(n,f,w)=>{f();ui.go(ui.tab);ui.live();const e=ui.ge,g=e?e.id||e.dataset.hold||e.dataset.tab||e.dataset.a||e.classList[0]:'-';if(g!==w)bad.push(n+': '+g+', 기대 '+w);};B.step=()=>{};
at('처음',()=>{B.h.forEach(h=>h.cd=0);ui.frame(.03);},'sk');
if(!document.querySelector('[data-tab=trip]').matches('.lk')||!document.querySelector('#opt').hidden)bad.push('처음부터 열려 있음');document.querySelector('[data-tab=merc]').click();if(ui.tab!=='train')bad.push('잠긴 탭이 열림');
at('훈련',()=>{s.q=1;s.gold=12;},'atk');
const nr=B.near;at('되튕기기, 돌격이 참',()=>{s.q=3;s.gold=0;B.combo=30;},'ram');at('돌격 중, 아직 안 빛남',()=>{B.ram={};B.near=()=>[];},'-');at('돌격 중, 빛남',()=>{B.near=()=>[1];},'ram');B.ram=null;B.near=nr;B.combo=0;
at('다음 칸 앞에서 골드가 모임',()=>{s.q=4;s.gold=500;},'atk');at('골드 없음',()=>{s.gold=0;},'-');
at('총공격, 하나가 덜 참',()=>{s.q=7;s.top=s.best=s.cur=4;B.h[0].cd=5;ui.frame(.03);},'-');at('총공격, 다 참',()=>{B.h[0].cd=0;ui.frame(.03);},'sk');at('자동을 켬',()=>{s.opt.auto=1;},'auto');s.opt.auto=0;
at('짐, 상자를 안 씀',()=>{s.q=11;s.top=s.best=9;s.cur=8;s.farm=1;B.fails=1;},'quick');at('짐, 상자를 씀',()=>{s.quick.d='x';},'-');at('짐, 골드가 있음',()=>{s.gold=9e3;},'atk');at('짐, 훈련함',()=>{st.train('atk',1);s.gold=0;ui.frame(.03);},'chal');
at('막힘, 승급할 것',()=>{s.q=19;s.mercs[s.party[0]].c=9;s.day.d=new Date().toDateString();s.farm=0;s.top=s.best=s.cur=22;B.fails=3;},'merc');at('막힘, 용병 탭',()=>{ui.go('merc');},'upall');at('막힘, 다이아만',()=>{s.mercs[s.party[0]].c=0;s.ten=1;s.gem=2700;},'gacha');at('막히지 않음',()=>{B.fails=0;},'-');at('별 임무를 마침',()=>{s.q=14;s.cnt.star=1;},'quest');s.q=19;if(document.querySelector('.tab.lk'))bad.push('아직 잠김');
const n=s.party.length;ui.info(s.party[0]);document.querySelector('#modal [data-a=rest]').click();if(s.party.length!==n-1)bad.push('출전 해제가 안 됨');return bad;})()"""

REGIONS = r"""(async()=>{const {st,B,view,ui,D}=G;const s=st.s;const out=[];s.opt.auto=1;s.gem=99999;st.pull(10,true);st.pull(100);s.party=st.best5();s.train.atk=0;s.train.hp=100;s.top=60;st.calc();
for(const n of [5,10,15,20,25,30,35,40,45,50]){s.cur=s.best=n;s.farm=0;s.train.atk=Math.round(n*5);s.train.hp=100+n*12;st.calc();B.begin();await view.biome(D.STG.bio(n),true);let t=0;for(let i=0;i<60*40;i++){B.step(1/60);B.flush();if(i%6===0){view.frame(B,.1,.1);ui.frame(.1);}if(i%30===0)ui.live();if(s.cur!==n)break;t=i/60;}
out.push([D.STG.name(n),D.STG.name(s.cur),Math.round(t)+'초']);if(s.picks.length){s.relics.war_drum=1;s.picks=[];}document.querySelector('#modal').innerHTML='';}
return out})()"""

# 화면을 세워 두고 R(초) 만큼씩 진행한다. 보스는 죽지 않게 해 둔다.
CHAIN = r"""(()=>{const {st,B,view,ui}=G,s=st.s;for(const i of ['arthur','isolde','elias','verona','ragnar'])s.mercs[i]={s:1,c:0};s.top=30;s.party=['arthur','isolde','elias','verona','ragnar'];s.train.hp=250;st.calc();s.cur=s.best=5;B.begin();B.wave=2;window.requestAnimationFrame=()=>0;
window.R=(t)=>{let k=0;while(k<t){const d=1/60*view.ts;B.step(d);B.flush();view.frame(B,d,1/60);ui.frame(1/60);k+=1/60}};R(2);B.boss.hp=B.boss.max=1e9;R(3);B.boss.ch=99;B.h.forEach(h=>h.cd=0)})()"""


def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(G / 'site')))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{s.server_address[1]}/index.html'


async def main():
    want = sys.argv[1:] or ['opening', 'guide', 'regions', 'chain', 'ram', 'look', 'drag', 'deal', 'save', 'trip', 'dungeon']
    url, bad = serve(), []
    css = (G / 'site/style.css').read_text(); lost = set(re.findall(r'animation:([a-z][\w-]*)', css)) - set(re.findall(r'@keyframes ([\w-]+)', css)) - {'none'}
    kf = re.findall(r'@keyframes ([\w-]+)', css); twice = {k for k in kf if kf.count(k) > 1}
    if twice: bad.append(f'이름이 겹친 동작 {twice}'); print('FAIL', bad[-1])
    if lost: bad.append(f'없는 동작을 쓰는 스타일 {lost}'); print('FAIL', bad[-1])
    chrome = os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium')
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=chrome, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        for name in want:
            errs = []
            c = await b.new_context(viewport={'width': 390, 'height': 844}, device_scale_factor=2, has_touch=True, is_mobile=True)
            pg = await c.new_page()
            pg.on('pageerror', lambda e: errs.append(str(e)[:600]))
            pg.on('console', lambda m: errs.append(m.text[:300]) if m.type == 'error' and '404' not in m.text else None)
            await pg.goto(url)
            await pg.wait_for_function('window.ok', timeout=60000)
            await pg.wait_for_timeout(700)
            shot = lambda n: pg.screenshot(path=str(SHOTS / f'{name}_{n}.png'))
            if name == 'opening':
                r = await pg.evaluate(OPENING)
                for row in r['log']: print('  ', *row)
                if r['q'] < 15: errs.append(f"임무 {r['q']}에서 막힘")
            elif name == 'guide':
                errs += await pg.evaluate(GUIDE); await shot('end')
            elif name == 'drag':
                c2, party = await c.new_cdp_session(pg), lambda: pg.evaluate('G.st.s.party.join()')
                mid = lambda q: pg.evaluate("(q) => { const r = document.querySelector(q).getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }", q)
                async def drag(a, b, wait):
                    t = lambda k, *p: c2.send('Input.dispatchTouchEvent', {'type': k, 'touchPoints': [{'x': p[0], 'y': p[1]}] if p else []})
                    await t('touchStart', *a); await pg.wait_for_timeout(wait)
                    for i in range(1, 9): await t('touchMove', a[0] + (b[0] - a[0]) * i / 8, a[1] + (b[1] - a[1]) * i / 8); await pg.wait_for_timeout(16)
                    await t('touchEnd'); await pg.wait_for_timeout(150)
                await pg.evaluate("(() => { const s = G.st.s; for (const i of ['thorsten', 'serena', 'solveig', 'elva']) s.mercs[i] = { s: 1, c: 0 }; s.top = 5; s.party = ['thorsten', 'serena']; G.st.calc(); G.B.refresh(); document.querySelectorAll('#guide, #hand').forEach((e) => e.remove()); G.ui.go('merc'); document.querySelector('#panel').scrollTop = 90; })()")
                await pg.wait_for_timeout(300)
                spot = lambda k: mid(f'#panel .par > :nth-child({k})')
                top = (await mid('#panel'))[1] - await pg.evaluate("document.querySelector('#panel').clientHeight / 2") + 40
                for w, k, wait, want_p in [('solveig', 3, 300, 'thorsten,serena,solveig'), ('elva', 1, 300, 'elva,serena,solveig'), ('thorsten', 5, 300, 'elva,serena,solveig'), ('elva', 3, 0, 'solveig,serena,elva')]:
                    x = (await spot(k))[0]; a = await mid(f"#panel .grid5 [data-v='{w}']")
                    if not wait: await pg.evaluate("document.querySelector('#panel').scrollTop = 0"); a = await spot(1); x = (await spot(k))[0]
                    await drag(a, [x, top], wait); p = await party(); print('  ', w, k, p)
                    if p != want_p: errs.append(f'{w} -> {k}: {p}, 기대 {want_p}')
                await pg.evaluate("document.querySelector('#panel').scrollTop = 160"); a = await mid("#panel .grid5 [data-v='serena']"); await drag(a, [a[0], a[1] - 90], 0); await pg.wait_for_timeout(300)
                if await party() != 'solveig,serena,elva' or await pg.evaluate("document.querySelector('#panel').scrollTop") < 200: errs.append('위로 쓸었는데 스크롤이 안 됨')
            elif name == 'deal':
                c2 = await c.new_cdp_session(pg)
                async def swipe(y0, y1, n=14):
                    t = lambda k, y=None: c2.send('Input.dispatchTouchEvent', {'type': k, 'touchPoints': [{'x': 195, 'y': y}] if y else []})
                    await t('touchStart', y0)
                    for i in range(1, n + 1): await t('touchMove', y0 + (y1 - y0) * i / n); await pg.wait_for_timeout(35)
                    await t('touchEnd')
                label, there = lambda: pg.evaluate("document.querySelector('#open canvas')?.ariaLabel || ''"), lambda: pg.evaluate("!!document.querySelector('#open')")
                async def skim(tag):   # 끝날 때까지 톡톡 넘기고 닫는다
                    for i in range(60):
                        if '결과' in await label(): break
                        await pg.touchscreen.tap(195, 300); await pg.wait_for_timeout(350)
                    else: errs.append(f'{tag}: 끝나지 않음')
                    await shot(tag); res = await label(); await pg.touchscreen.tap(195, 300); await pg.wait_for_timeout(400)
                    if await there(): errs.append(f'{tag}: 닫히지 않음')
                    return res
                await pg.evaluate("(() => { const s = G.st.s; s.gem = 9999; s.pulls = 1; s.ten = 1; s.q = 14; G.ui.go('gacha'); })()"); await pg.wait_for_timeout(500)
                # 빨리 찍고 바로 넘겨도 한 번만 찍힌다
                await pg.evaluate("(() => { const f = G.audio.seal, p = G.st.pull; window.HITS = 0; G.audio.seal = (...a) => { HITS++; return f.apply(G.audio, a); }; G.st.pull = () => ['helga', 'bridget', 'karsten', 'siri', 'oscar', 'greta', 'leo', 'bern', 'claire', 'einar'].map((i) => ({ i, g: G.st.art.chars[i].g, nw: 0 })); G.ui.act('pull', '10'); G.st.pull = p; G.undo = () => { G.audio.seal = f; }; })()")
                await pg.wait_for_timeout(1700); await swipe(300, 760, 6); await skim('fast'); hits = await pg.evaluate('G.undo(), HITS')
                if hits != 1: errs.append(f'인장이 {hits}번 찍힘')
                seen = set()   # 주점의 용병 다섯이 저마다 움직이는지
                for _ in range(8): seen.add(tuple(await pg.evaluate("[0,1,2,3,4].map((i) => { const d = document.querySelector('.tav canvas').getContext('2d').getImageData(10 + i * 28, 0, 28, 56).data; return d.reduce((a, b, j) => (a * 31 + b * (j % 97)) % 1e9, 7); })"))); await pg.wait_for_timeout(180)
                still = [i for i in range(5) if len({q[i] for q in seen}) < 3]; await shot('tavern')
                if still: errs.append(f'주점의 용병이 멈춰 있음 {still}')
                n0 = await pg.evaluate("G.st.s.pulls"); await pg.locator("[data-a=pull][data-v='10']").click(force=True); await pg.wait_for_timeout(1700); await shot('0')
                await swipe(300, 420); await shot('1'); await pg.wait_for_timeout(2600)
                await shot('2'); await swipe(300, 800, 24); await pg.wait_for_timeout(300); await shot('3'); a = await skim('ten')
                if await pg.evaluate("G.st.s.pulls") != n0 + 10 or len(a.split(',')) != 10: errs.append('10회 결과가 다름 ' + a)
                await pg.evaluate("(() => { const C = G.st.art.chars, u = Object.keys(C).filter((i) => C[i].g === 4), k = Object.keys(C).filter((i) => C[i].g < 4); G.ui.opening([u[0], ...k.slice(0, 8), u[1]].map((i) => ({ i, g: C[i].g, nw: true }))); })()"); await pg.wait_for_timeout(1700); await skim('two')
                await pg.evaluate("G.ui.opening([{ i: 'arthur', g: G.st.art.chars.arthur.g, nw: true }])"); await pg.wait_for_timeout(1700); await skim('one')
                await pg.route('**/deed_*', lambda q: q.abort()); await pg.reload(); await pg.wait_for_function('window.ok', timeout=60000); await pg.evaluate("G.ui.opening([{ i: 'arthur', g: 4, nw: true }])"); await pg.wait_for_timeout(500)
                if await there() or '모집 완료' not in await pg.evaluate("document.querySelector('#toasts').textContent"): errs.append('그림이 없을 때 결과가 안 나옴')
                errs[:] = [e for e in errs if 'ERR_FAILED' not in e and '[object Event]' not in e and 'Event' != e]
            elif name == 'save':
                await pg.evaluate("(() => { const s = JSON.parse(JSON.stringify(G.st.s)); delete s.kv; Object.assign(s, { t: 9, runs: 2, fame: 200, stars: { atk: 10, '1a': 3 }, top: 41, best: 12, cur: 12, q: 21, gem: 0 }); G.st.save = () => 0; localStorage.setItem('merc-idle-v1', JSON.stringify(s)); })()")
                await pg.reload(); await pg.wait_for_function('window.ok', timeout=60000); await pg.wait_for_selector('#modal .rwi'); await shot('0'); r = await pg.evaluate('[G.st.s.gem, G.st.s.best, G.st.s.farm, G.st.s.back ?? 0]')
                if r != [1320, 41, 1, 0]: errs.append(f'예전 저장을 잘못 옮김 {r}')
                await pg.locator('#modal [data-a=close]').last.click(); await pg.wait_for_timeout(700)
                if await pg.locator('#modal .rwi').count(): errs.append('알림이 다시 뜸')
            elif name in ('trip', 'dungeon'):
                T = lambda q, i=0: pg.locator(q).nth(i).click(force=True)
                w = pg.wait_for_timeout
                await pg.evaluate("(() => { const s = G.st.s, C = G.st.art.chars; s.top = s.best = s.cur = 46; s.had = { col: 1, tow: 1, bnt: 1 }; s.q = 40; s.day.d = new Date().toDateString(); s.gem = 5000; Object.keys(C).forEach((i, k) => { if (k % 5) s.mercs[i] = { s: 1 + k % 4, c: 0 }; }); s.train.atk = s.train.hp = 300; s.train.crit = 40; s.train.sc = 30; s.mats = [90, 40, 12]; s.party = G.st.best5(); [0, 3, 8].forEach((i) => G.st.gain('weapon', i, 30)); G.st.gain('ring', 4, 30); s.items.weapon8.l = 7; s.eq.weapon = 8; G.st.calc(); G.B.begin(); G.ui.go('trip'); })()")
                await w(500)
                if name == 'trip':
                    await shot('0'); await T('[data-a=prep][data-v=tow]', 1); await w(400); await shot('1')
                    n = await pg.locator('#modal .par [data-a=pt]').count(); await T('#modal .par [data-a=pt]'); await w(200)
                    if await pg.locator('#modal .par [data-a=pt]').count() != n - 1: errs.append('탑 편성에서 용병이 안 빠짐')
                    if await pg.evaluate("G.ui.pp.team.some(i => G.st.art.chars[i].at === 'blue')"): errs.append('막힌 속성이 편성에 있음')
                    await T('[data-a=ptauto]'); await w(200); await T('#modal .x'); await T('[data-a=prep][data-v=col]'); await w(400); await shot('2'); await T('#modal .x'); await T('[data-a=prep][data-v=dun]'); await w(400); await shot('3'); await T('#modal .x')
                    await T('[data-a=jobs]'); await w(400); await shot('4'); await T('[data-a=job]'); await w(300); await shot('5')
                    if not await pg.evaluate('G.st.jobOk(G.st.s.guild.l[G.ui.jb.i], G.ui.jb.p)'): errs.append('의뢰 자동 배치가 조건에 안 맞음')
                    await T('[data-a=jobgo]'); await w(300); await shot('6')
                    if await pg.evaluate('G.st.s.guild.l.filter(j => j.t).length') != 1: errs.append('의뢰가 안 떠남')
                    await pg.evaluate('(G.st.s.guild.l.find(j => j.t).t -= G.D.JOBS[G.st.s.guild.l.find(j => j.t).l][1] * 9e5, G.st.s.gem = 500, G.ui.live())')
                    if abs(await pg.evaluate("parseFloat(document.querySelector('.jd.go .pg i').style.width)") - 25) > 1: errs.append('의뢰 진행 막대가 시간과 안 맞음')
                    await shot('7'); await T('[data-a=jobnow]'); await w(300)
                    print('   바로 완료 뒤', await pg.evaluate('[G.st.s.gem, G.st.s.guild.l.map(j => [j.t, j.l])]'))
                    if await pg.evaluate('G.st.s.guild.l.some(j => j.t)'): errs.append('다이아로 바로 완료가 안 됨')
                    await T('[data-a=job]'); await w(300); await T('[data-a=jobgo]'); await w(300)
                    g = await pg.evaluate('(G.st.s.guild.l.find(j => j.t).t -= 9e7, G.st.s.gem)'); await w(400); await T('[data-a=jobget]'); await w(300)
                    if await pg.evaluate('G.st.s.gem') <= g: errs.append('의뢰 보상이 안 들어옴')
                    await T('#modal .x'); await T('[data-tab=forge]'); await w(300); await shot('7'); await T('[data-a=items]'); await w(400); await shot('8'); l = 'G.st.s.items.weapon8.l'; k = await pg.evaluate(l); await T('[data-a=itup]'); await w(400); await shot('9')
                    if await pg.evaluate(l) != k + 1: errs.append('장비 강화가 안 됨')
                    await T('#modal .x'); await T('[data-tab=merc]'); await w(400); await shot('10'); await T('[data-tab=train]'); await w(400); await pg.evaluate("document.querySelector('#panel').scrollTop = 130"); await shot('11')
                else:
                    go = "(k, i, f) => { const { B, st } = G, s = st.s; s.had = { col: 1, tow: 1 }; if (B.md) B.leave(); s.dun.cur = s.dun.best = f; s.dun.farm = 0; s.wk.col = f; s.wk.tow[i] = f; if (!B.enter(k, i)) throw Error('입장 안 됨 ' + k); }"
                    step = "(t) => { const { B } = G; for (let k = 0; k < t; k += 1 / 30) { B.step(1 / 30); B.flush(); } }"
                    for tag, k, i, f in [('d1', 'dun', 0, 6), ('d2', 'dun', 0, 7), ('d3', 'dun', 0, 3), ('d4', 'dun', 0, 4), ('d5', 'dun', 0, 5), ('col', 'col', 0, 14), ('t0', 'tow', 0, 5), ('t1', 'tow', 1, 2), ('t2', 'tow', 2, 3)]:
                        await pg.evaluate('([a, b, c]) => (' + go + ')(a, b, c)', [k, i, f]); await w(900)
                        if tag in ('d2', 'col', 't0'): await pg.evaluate("G.B.wave = 2; G.B.m = []; G.B.phase = 'march'; G.B.pt = 0"); await pg.evaluate(step, 1.6)
                        else: await pg.evaluate(step, 2.6)
                        await w(500 if tag != 'col' else 2300); await shot(tag)
                    await pg.evaluate("(() => { const { B } = G; const o = B.fx.won; window.W = 0; B.fx.won = (...a) => { W++; o(...a); }; B.m = []; B.wave = 9; B.phase = 'fight'; })()"); await w(700); await shot('won')
                    if not await pg.evaluate('W'): errs.append('이긴 처리가 안 됨')
                    await T('#out'); await w(500); await shot('out')
                    if await pg.evaluate('!!G.B.md || G.B.n !== 46 || !!G.st.mp'): errs.append('나가기 뒤 본편이 아님')
            elif name == 'regions':
                for row in await pg.evaluate(REGIONS): print('  ', *row)
            elif name == 'chain':
                await pg.evaluate(CHAIN)
                for i in range(5):
                    await pg.evaluate(f'G.B.cast({i},true);R(.45)')
                    await shot(i + 1)
                await pg.evaluate('R(.5)')
                await shot('all')
            elif name == 'ram':
                await pg.evaluate(CHAIN)
                await pg.evaluate("G.B.boss.ch=99;G.st.s.cur=G.st.s.best=7;G.st.s.train.atk=5;G.st.calc();G.B.begin();R(3.2);G.B.combo=62;R(.05)")
                await shot('ready')
                await pg.evaluate("G.B.charge(true);R(.2)")
                await shot('wind')
                for i, t in enumerate([.45, .3, .3, .3]):
                    await pg.evaluate(f"(()=>{{let k=0;while(k<{t}||(k<{t}+.6&&!G.B.h.some(h=>h.ball&&!h.ball.r&&h.ball.vx<0&&h.x<40))){{R(1/60);k+=1/60}}}})()")
                    await shot(f'fly{i}')
                    n = await pg.evaluate("(()=>{const n=G.B.flip();R(.08);return n})()")
                    print('   되튕김', n)
                    await shot(f'flip{i}')
                n = await pg.evaluate("(()=>{const r=G.B.ram;let k=0;while((G.B.ram||G.B.h.some(h=>h.ball))&&k<9){R(.1);k+=.1}return [r?.n??1,k,Number.isFinite(G.B.fev)]})()")
                print('   타수, 끝날 때까지', *n)
                if n[1] >= 9 or not n[0] or not n[2]: errs.append(f'돌격이 끝나지 않거나 빗나감 {n}')
                await pg.evaluate("G.B.heat(2);R(.5)")
                await shot('fever0')
                await pg.evaluate("R(1.6);G.B.combo=100;G.B.charge(true);R(1.2)")
                await shot('fever1')
            elif name == 'look':
                await shot('battle')
                bad = await pg.evaluate("(()=>{const V=G.view,r=V.r,S=r.spr,b=[];r.spr=(B,n)=>{if(!V.art.fr[n])b.push(n)};for(const k of ['bubble','stun'])for(const t of [0,.7,9.99]){const w=V.t;V.t=t;V.loop(k,0,0);V.t=w}r.spr=S;return b})()")
                if bad: errs.append(f'없는 그림을 튼다: {bad[:3]}')
                size = "(()=>{const c=G.view.r.cv,q=c.getBoundingClientRect(),d=c.width/q.width;return [G.view.r.S,document.querySelector('#app').className,Math.round(q.height),Math.abs(c.height-q.height*d)<2&&Number.isInteger(G.view.r.S)&&!G.view.tw]})()"
                was = await pg.evaluate(size)
                for i, how in enumerate(["document.querySelector('.tab.on')", "document.querySelector('#grip')"]):
                    await pg.evaluate(how + '.click()')
                    await pg.wait_for_function("!document.querySelector('.mv')&&!G.view.tw", timeout=20000)
                    await pg.wait_for_timeout(300)
                    now = await pg.evaluate(size)
                    print('   메뉴 내림' if not i else '   메뉴 올림', now)
                    if not now[3] or (now[2] <= was[2] if not i else now != was): errs.append(f'메뉴를 여닫은 뒤 화면이 안 맞음 {was} {now}')
                for dy, want in [(120, ''), (2000, 'shut'), (-2000, '')]:   # 끌어서 멈추기, 바닥에 붙기, 다시 올리기
                    r = await pg.evaluate("(()=>{const r=document.querySelector('#grip').getBoundingClientRect();return [r.left+r.width/2,r.top+8]})()")
                    await pg.mouse.move(*r); await pg.mouse.down(); await pg.mouse.move(r[0], r[1] + dy / 2); await pg.mouse.move(r[0], r[1] + dy); await pg.mouse.up()
                    await pg.wait_for_function("!document.querySelector('.mv')&&!G.view.tw", timeout=20000); await pg.wait_for_timeout(300)
                    now = await pg.evaluate(size); print('   메뉴 끌기', dy, now)
                    if not now[3] or now[1] != want or (dy == 120 and not 60 < now[2] - was[2] < 180): errs.append(f'메뉴를 끈 뒤가 이상함 {dy} {now}')
                    if not i: await shot('low')
                n = await pg.locator('#tabs > *').count()
                for i in [*range(1, n), 0]:
                    await pg.locator('#tabs > *').nth(i).click(force=True)
                    await pg.wait_for_timeout(500)
                    await shot(i)
            print('OK  ' if not errs else 'FAIL', name, *errs[:5], flush=True)
            bad += errs
            await c.close()
        await b.close()
    sys.exit(bool(bad))

asyncio.run(main())
