"""글꼴 시안: 게임의 실제 문구와 틀(style.css)에 글꼴만 바꿔 입혀 찍는다. python3 shoot.py <글꼴 폴더>"""
import asyncio,functools,http.server,threading,os,sys
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(D+'/../../../../site'); F=os.path.abspath(sys.argv[1])
# 이름: (파일, 크기 배율 %, 숫자도 같은 글꼴로)
L=dict(now=('',100,0),a=('g/package/dist/Galmuri11-Bold.ttf',92,1),b=('g/package/dist/Galmuri14.ttf',98,1),c=('n/package/src/neodgm.ttf',106,1),d=('jua.ttf',100,1),e=('dohyeon.ttf',104,1),f=('blackhan.ttf',98,1),g=('bagel.ttf',98,1),h=('gugi.ttf',94,1),i=('dongle.ttf',150,1),j=('yeonsung.ttf',106,1),k=('songmyung.ttf',100,1),l=('hahmlet.ttf',94,1))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/style.css'
BODY='''<div id=q><div class=top><h1>환생 용병단 키우기</h1><div class=w><b>오로라 설원 4-2</b></div>
<div class="rb u" style="--c:#c23a2ecc;animation:none;margin:6px 0 0"><div><small>붉은 갈기 하그나</small>천둥 내려치기</div></div><div class="big">12,480 <em>치명 963!</em></div></div>
<div class="card row" style="margin:8px 6px 6px"><div class=bd><h3>공격력 <small>Lv.128</small></h3><p>×4.73 → <b>×4.85</b></p></div><button class="btn honey">1,250<small>+1</small></button></div>
<div class=tw><button class=btn>용병 모집</button><button class="btn rose">보스 도전</button></div><p class=ds>적 전체에 공격력 320% 피해를 주고 3초 동안 느리게 만듦</p></div>'''
CSS='''html,body{overflow:visible;height:auto;background:#e9dab6}#q{width:300px;background:#e9dab6;padding-bottom:8px}.top{background:linear-gradient(#4a78c8,#a9c8ec);padding:12px 10px 10px;color:#fff;border-bottom:4px solid #2b1d2f}h1{font:30px/1.1 Sun;text-align:center;text-shadow:var(--ol3);white-space:nowrap}.w{text-align:center;text-shadow:var(--ol);font-size:17px;margin-top:9px}.w b{font-weight:400}.big{font:30px/1.2 Gal;text-shadow:var(--ol);margin-top:8px;text-align:center}.big em{font-style:normal;color:#ffe27a}.tw{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:0 6px}.ds{font-size:14px;padding:7px 10px 0;word-break:keep-all}.rb.u{border-block:3px solid #ffd23a}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
        async def one(k):
            f,z,n=L[k]; c=await b.new_context(viewport=dict(width=320,height=560),device_scale_factor=2); g=await c.new_page(); await g.goto(U); ff=''
            if f: u='/__f/'+k; await g.route('**/__f/'+k,lambda q:q.fulfill(body=open(F+'/'+f,'rb').read(),content_type='font/ttf')); ff=''.join(f"@font-face{{font-family:{m};src:url({u});size-adjust:{z}%}}" for m in (('New','NewN') if n else ('New',)))
            css=open(R+'/style.css').read()
            await g.set_content('<base href="'+U+'"><style></style>'+BODY); await g.evaluate('([a,b])=>{document.querySelector("style").textContent=a+b}',[(css.split(chr(10),3)[3] if f else css).replace('url(./','url('+U.replace('style.css','')),(CSS+(ff.replace('NewN','Gal').replace('New','Sun')))]); n=await g.evaluate('Promise.all([document.fonts.load("20px Sun","가"),document.fonts.load("20px Gal","1")]).then(a=>a.map(x=>x.length))'); print(k,n); await g.wait_for_timeout(300); await g.locator('#q').screenshot(path=f'{D}/{k}.png'); await c.close()
        await asyncio.gather(*[one(k) for k in L]); await b.close()
asyncio.run(main())
