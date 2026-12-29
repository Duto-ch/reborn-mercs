"""여섯 명일 때 스킬 버튼 줄 시안. 실제 게임에 스타일만 얹어 찍는다: python3 art/drafts/ui/skillrow/film.py
고른 뒤로 게임이 C라서 다시 찍으면 'now'도 C로 나온다. 고를 때의 그림은 now.png, a.png, b.png, c.png에 있다."""
import asyncio, functools, http.server, os, shutil, threading
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
D = Path(__file__).resolve().parent; SITE = D.parents[3] / 'site'
CSS = {
 'now': '',
 # A 얼굴 칸: 정사각형에 얼굴을 크게
 'a': '#skills{gap:4px}.sk{height:52px;max-width:56px}.sk .in img{width:108px;height:99px;max-width:none;bottom:-22px;left:56%}#ram{height:60px}',
 # B 두 줄: 옆으로 넓은 칸을 세 명씩
 'b': '#skills{display:grid;grid-template-columns:repeat(3,1fr) 58px;grid-template-rows:42px 42px;gap:5px}.sk{max-width:none;height:42px}.sk .in img{width:108px;height:99px;max-width:none;bottom:-20px;left:36%}.sk .t{place-items:center end;padding-right:12px}#ram{grid-column:4;grid-row:1/3;height:89px;width:58px}#ram b{margin-top:10px}#field[data-ch] .sk:nth-child(n+4).rdy:after{display:none}',
 # C 빗금 카드: 비스듬한 칸에 몸 전체를 크게
 'c': '#skills{gap:3px;padding-left:5px}.sk{height:63px;max-width:58px;transform:skewX(-7deg)}.sk .in img{width:108px;height:99px;max-width:none;bottom:-14px;left:54%;transform:translateX(-50%) skewX(7deg)}.sk .t{transform:skewX(7deg)}#ram{margin-left:5px}',
}
async def main():
    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(s, *a): pass
    sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(SITE))); threading.Thread(target=sv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium') or '/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
        async def one(k, css, w):
            pg = await b.new_page(viewport=dict(width=w, height=844), device_scale_factor=2); pg.on('pageerror', lambda e: print(k, '오류', e))
            await pg.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await pg.wait_for_function('window.ok||window.G&&G.ui&&G.st?.art', timeout=80000); await pg.add_style_tag(content=css + '#hand,#toasts,.big{visibility:hidden}')
            await pg.evaluate("async()=>{const s=G.st.s;for(const i of ['arthur','isolde','ragnar','solveig','oberon','elin'])s.mercs[i]={s:1,c:0};s.top=60;s.q=29;s.opt.auto=0;s.party=['arthur','isolde','elin','ragnar','solveig','oberon'];s.train.hp=300;s.cur=s.best=41;s.farm=1;G.st.calc();G.B.begin();await G.view.biome(G.D.STG.bio(41),true);window.requestAnimationFrame=()=>0;window.R=(t)=>{for(let k=0;k<t;k+=1/60){G.B.step(1/60);G.B.flush();G.view.frame(G.B,1/60,1/60);G.ui.frame(1/60)}}}")
            for n, js in enumerate(["R(3);G.B.h.forEach((h,i)=>{h.cd=[0,0,h.cdm*.7,0,h.cdm*.35,h.cdm*.9][i]});G.B.ramLv=1;R(.05)", "G.B.h.forEach(h=>h.cd=0);G.B.cast(0,true);R(.5);G.B.cast(1,true);R(.7)"]):
                await pg.evaluate(js); await pg.wait_for_timeout(250); q = await pg.evaluate("(()=>{const r=document.querySelector('#field').getBoundingClientRect(),o=document.querySelector('#skills').getBoundingClientRect(),z=[...document.querySelectorAll('.sk')].map(e=>e.getBoundingClientRect()),m=document.querySelector('#ram').getBoundingClientRect();return [r.bottom,z.length,z[0].width,z[0].height,m.right,innerWidth]})()")
                f = D / f'{k}{n}.png' if w == 390 else Path(f'/tmp/skill_{k}{n}_{w}.png'); await pg.screenshot(path=f, clip=dict(x=0, y=q[0] - 260, width=w, height=260))
            print(k, w, [round(v) for v in q]); await pg.close()
        await asyncio.gather(*[one(k, c, 390) for k, c in CSS.items()]); await asyncio.gather(*[one(k, c, 320) for k, c in CSS.items()]); await b.close()
    for k in CSS:   # 고르는 페이지용: 버튼 줄만 원래 크기로, 위는 평소, 아래는 CHAIN 중
        o = Image.new('RGB', (780, 696), '#2b1d2f'); [o.paste(Image.open(D / f'{k}{n}.png').convert('RGB').crop((0, 180, 780, 520)), (0, n * 356)) for n in (0, 1)]; o.save(D / f'{k}.png')
    F = [Image.open(D / f'{k}{n}.png').convert('RGB') for k in CSS for n in (0, 1)]; o = Image.new('RGB', (1570, 530 * 4)); [o.paste(f, ((i % 2) * 790, i // 2 * 530)) for i, f in enumerate(F)]; o.save('/tmp/skillrow.png')
    F = [Image.open(f'/tmp/skill_{k}0_320.png').convert('RGB') for k in CSS]; o = Image.new('RGB', (1290, 1050)); [o.paste(f, ((i % 2) * 650, i // 2 * 530)) for i, f in enumerate(F)]; o.save('/tmp/skillrow320.png')
asyncio.run(main())
