"""유니크 공격 모션 시안: python3 show.py → <id>_now.webp(지금 게임의 공격)과 <id>_a.webp(스프라이트 젠 pixel-draw 가 그린 여덟 칸 raw/<id>.png). 같은 자리, 같은 빠르기로 견준다"""
import asyncio, base64, functools, http.server, io, json, os, sys, threading
from PIL import Image
from playwright.async_api import async_playwright
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../site'); W, H, Z = 78, 52, 4
MS = [420, 110, 170, 50, 120, 90, 100, 130]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s, *a): pass
sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=S)); threading.Thread(target=sv.serve_forever, daemon=True).start()
BG = Image.new('RGB', (W * Z, H * Z), '#6f8f5a'); BG.paste('#5f7f4c', (0, 40 * Z, W * Z, H * Z))
def save(F, ms, out): F[0].save(out, save_all=True, append_images=F[1:], duration=ms, loop=0, quality=90, method=4)
async def main():
    ids = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(D + '/raw') if f.endswith('.png'))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/opt/pw-browsers/chromium', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); t = await b.new_page(); await t.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await t.wait_for_function('window.ok', timeout=60000)
        for i in ids:
            R = await t.evaluate("([id,W,H,Z])=>{const c=G.st.art.chars[id],F=[c.idle[0],...c.atk],o=F.map(f=>{const e=document.createElement('canvas');e.width=W*Z;e.height=H*Z;const x=e.getContext('2d');x.imageSmoothingEnabled=false;G.ui.drawMerc(x,id,f,26*Z,46*Z,Z);return e.toDataURL().split(',')[1]});return [o,[300,...c.ams]]}", [i, W, H, Z])
            F = []
            for d in R[0]: o = BG.copy(); m = Image.open(io.BytesIO(base64.b64decode(d))); o.paste(m, (0, 0), m); F.append(o)
            save(F, R[1], f'{D}/{i}_now.webp'); s = Image.open(f'{D}/raw/{i}.png').convert('RGBA'); f0 = s.crop((0, 0, 48, 48)).getbbox(); F = []
            for k in range(8): o = BG.copy(); m = s.crop((k * 48, 0, k * 48 + 48, 48)).resize((48 * Z, 48 * Z), 0); o.paste(m, (16 * Z, (46 - f0[3]) * Z), m); F.append(o)
            save(F, MS, f'{D}/{i}_a.webp'); print(i, len(R[0]))
        await b.close()
asyncio.run(main())
