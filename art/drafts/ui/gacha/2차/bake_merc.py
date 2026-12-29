"""시안에 쓰는 용병 열한 명을 게임에서 그려 board/play/merc.png와 merc.js로 굽는다"""
import asyncio,base64,functools,http.server,io,json,threading
from pathlib import Path
from PIL import Image
from playwright.async_api import async_playwright
ROOT=str(Path(__file__).resolve().parents[5])+'/'; P=ROOT+'board/play/'
async def f(pg):
    r=await pg.evaluate("""()=>{const C=G.st.art.chars,by=(k)=>Object.keys(C).filter((i)=>C[i].g===k),L=[by(1)[0],by(2)[0],by(1)[1],by(3)[0],by(2)[1],by(4)[2],by(1)[2],by(3)[1],by(2)[2],by(1)[3],by(3)[2]];
      const M=L.map((i)=>{const c=C[i],f=[...new Set([...c.idle,...c.atk])];return{n:c.n,g:c.g,f,idle:c.idle.map((q,k)=>[f.indexOf(q),c.ims[k]??c.ims[0]]),atk:c.atk.map((q)=>f.indexOf(q))}}),w=Math.max(...M.map((m)=>m.f.length)),cv=document.createElement('canvas');cv.width=w*64;cv.height=L.length*56;const x=cv.getContext('2d');
      M.forEach((m,j)=>{m.f.forEach((q,i)=>{const t=document.createElement('canvas');t.width=64;t.height=56;G.ui.drawMerc(t.getContext('2d'),L[j],q,32,48,1);x.drawImage(t,i*64,j*56)});delete m.f});return[M,cv.toDataURL()]}""")
    im=Image.open(io.BytesIO(base64.b64decode(r[1].split(',')[1]))); im.save(P+'merc.png'); print(im.size,[m['n'] for m in r[0]])
    open(P+'merc.js','w').write('export default '+json.dumps(r[0],ensure_ascii=False,separators=(',',':'))+';\n')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
async def main():
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT+'site')); threading.Thread(target=sv.serve_forever,daemon=True).start()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport=dict(width=376,height=780)); await pg.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await pg.wait_for_function('window.G&&G.ui&&G.st?.art',timeout=30000); await f(pg); await b.close()
asyncio.run(main())
