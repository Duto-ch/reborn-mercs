"""film2.py a|b|c 유니크(1/0) [찍을 시각,...]  시각을 주면 칸을 이어 붙인 확인용 사진, 안 주면 움직이는 webp"""
import sys,base64,io,time; N,U=sys.argv[1],int(sys.argv[2]); ONLY=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None
import asyncio,functools,http.server,threading
from playwright.async_api import async_playwright
from PIL import Image
from pathlib import Path
SP=str(Path(__file__).resolve().parent)+'/'; ROOT=str(Path(__file__).resolve().parents[5])+'/'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
JS="""async([n,u,ts,dt])=>{const f=new FontFace('Sun','url(/site/font/sunflower-kr.woff2)');document.fonts.add(await f.load());const m=await(await import('/board/play/gacha2.js')).default(),s=m.make(n,!!u),c=document.createElement('canvas');c.width=376;c.height=780;const o=c.getContext('2d');let t=0,i=0;const F=[];let p={x:94,y:0,down:0,tap:0},cost=0,nd=0;
 const E=(k)=>1-(1-k)**2,hand=(t)=>{ if(n==='a'){const a=1.6;if(t<a)return{x:94,y:120,down:0,tap:0};const k=(t-a);return{x:94+Math.sin(k*3)*8*(1-Math.min(1,k/1.6)),y:120+(k<.9?95*E(k/.9):k<1.25?95:95+(k-1.25)*95),down:k<3?1:0,tap:0}}
  if(n==='b')return{x:94,y:120,down:0,tap:[.9,1.35,2.0].some((q)=>t>=q&&t<q+.016)?1:0};
  const a=1.3;return{x:94,y:330-Math.max(0,Math.min(1,(t-a)/.22))*90,down:t>a&&t<a+.24?1:0,tap:0}};
 const end=ts[ts.length-1]+.001;while(t<end&&i<ts.length){t+=1/60;s.step(1/60,hand(t));if(t>=ts[i]){const q=performance.now();s.draw(o,2);cost+=performance.now()-q;nd++;F.push(c.toDataURL('image/png'));i++}}return[F,s.over,cost/nd]}"""
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=await b.new_page(); L=[]; pg.on('pageerror',lambda e:L.append(str(e))); await pg.goto(f'http://127.0.0.1:{srv.server_port}/board/play/merc.js'); T={'a':(17 if U else 9.5),'b':(12.6 if U else 9),'c':(13.6 if U else 9)}[N]; ts=ONLY or [i/10+.02 for i in range(int(T*10))]
        F,over,cost=await pg.evaluate(JS,[N,U,ts,0]); F=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))).convert('RGB') for x in F]; print(N,U,len(F),'over',over,'draw ms',round(cost,1),L); await b.close()
        if ONLY:
            c=6; r=-(-len(F)//c); o=Image.new('RGB',(c*250,r*518)); [o.paste(f.resize((246,510),Image.BILINEAR),((i%c)*250,(i//c)*518)) for i,f in enumerate(F)]; o.save(SP+f'chk_{N}{U}.png')
        else: F[0].save(SP+f'{N}{U}.webp',save_all=True,append_images=F[1:],duration=100,loop=0,lossless=True,method=4,quality=60)
asyncio.run(main())
