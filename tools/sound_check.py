"""휴대폰에서 소리가 켜지는지 본다: python3 tools/sound_check.py [site 폴더]. 아이폰 규칙(손을 뗄 때만 켜 줌, 전화 뒤 interrupted)을 흉내 낸다. 진짜 아이폰은 아니다"""
import asyncio,functools,http.server,os,sys,threading
from playwright.async_api import async_playwright
R=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.abspath(__file__))+'/../site')
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start()
IOS="""(()=>{const A=window.AudioContext,ok=()=>['touchend','pointerup','click','keydown'].includes(window.event?.type);let c;window.AudioContext=function(){c=new A();c._s=ok()?'running':'suspended';if(c._s!=='running')A.prototype.suspend.call(c);Object.defineProperty(c,'state',{get:()=>c._s});c.resume=async()=>{if(!ok())throw new DOMException('no gesture','NotAllowedError');c._s='running';return A.prototype.resume.call(c)};window.CUT=()=>{c._s='interrupted';A.prototype.suspend.call(c)};return c}})()"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ.get('CHROME') or '/opt/pw-browsers/chromium'); c=await b.new_context(viewport=dict(width=390,height=844),has_touch=True,is_mobile=True); await c.add_init_script(IOS); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.ok',timeout=30000); await g.evaluate("(()=>{const a=G.audio,p=a.play;window.N=0;a.play=function(...x){N++;return p.apply(this,x)}})()")
        lv="(async()=>{const a=G.audio;if(!a.ctx)return 0;const n=a.ctx.createAnalyser(),d=new Float32Array(2048);a.out.connect(n);let m=0;for(let i=0;i<40;i++){await new Promise(r=>setTimeout(r,50));n.getFloatTimeDomainData(d);for(const v of d)m=Math.max(m,Math.abs(v))}return m})()"
        bad=0
        for name,pre in (('처음 누른 뒤',None),('전화가 온 뒤 다시 누름','CUT()')):
            if pre: await g.evaluate(pre)
            await g.touchscreen.tap(195,330); await g.wait_for_timeout(1500); v=await g.evaluate(lv); s=await g.evaluate('G.audio.ctx?.state'); ok=s=='running' and v>.005; bad+=not ok; print('OK ' if ok else 'BAD',name,s,'크기',round(v,3),'효과음',await g.evaluate('N'))
        print('오류',er); await b.close(); sys.exit(bad>0 or bool(er))
asyncio.run(main())
