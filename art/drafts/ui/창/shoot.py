"""[지금 · A · B · C]를 게임에서 찍는다: python3 shoot.py [d e f] → now.webp, a.webp, b.webp, c.webp (용병 정보와 탑을 나란히)"""
import asyncio,sys,os,pathlib,functools,threading,http.server,io
from PIL import Image
from playwright.async_api import async_playwright
H0=pathlib.Path(__file__).resolve().parent;R=H0.parents[3]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def translate_path(s,p):
        from urllib.parse import unquote
        p=unquote(p.split('?')[0]);return str(R/p[1:]) if p.startswith('/art/drafts') else str(R/'site'/p[1:])
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=S.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=swiftshader','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':360,'height':760},device_scale_factor=2);E=g.evaluate;g.on('pageerror',lambda e:print('오류',e))
        await g.goto(f'http://127.0.0.1:{S.server_port}/index.html');await g.wait_for_function('window.ok',timeout=90000)
        await E("()=>{const s=G.st.s,C=G.st.art.chars;G.st.save=()=>0;G.ui.hold=1;Object.assign(s,{top:46,best:3,runs:1,gem:99,ten:1});s.day.d=new Date().toDateString();for(const i in C)s.mercs[i]={s:1+C[i].g%4,c:1};s.mercs.thorsten={s:4,c:9};G.st.week();s.wk.tow[0]=10;G.st.calc()}")
        for k in (sys.argv[1:] or list('abcdef')+['now']):
            F=[]
            for js in ("G.ui.info('thorsten');G.ui.wid='thorsten'","G.ui.prep('tow',0)"):
                await E("()=>{document.querySelector('#modal').innerHTML='';document.querySelector('#wst')?.remove()}");await E('()=>{'+js+'}')
                if k!='now': await E("async k=>{const m=await import('/art/drafts/ui/창/mod.js');m.dress(k,G.ui,G.D)}",k)
                await g.wait_for_timeout(700);F.append(Image.open(io.BytesIO(await g.screenshot(timeout=60000))).convert('RGB').crop((0,160,720,1520)))
            im=Image.new('RGB',(1456,1360),'#241a2b');im.paste(F[0],(0,0));im.paste(F[1],(736,0));im.save(H0/f'{k}.webp',quality=92)
        await b.close()
asyncio.run(main())
