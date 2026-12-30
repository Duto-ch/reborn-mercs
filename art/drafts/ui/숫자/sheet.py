"""숫자 글꼴 시안: 피해 숫자(게임 atlas.py 처럼 도트로 굽는다)와 메뉴 숫자를 한 장에. python3 sheet.py <카페24 폴더> <@fontsource 폴더>. 모두 SIL OFL"""
import glob, os, sys, base64, io
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from scipy import ndimage as nd
from playwright.sync_api import sync_playwright
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../../site'); C, G = sys.argv[1:3]
one = lambda n: sorted(glob.glob(f'{G}/{n}/package/files/*-latin-[0-9]*-normal.woff2'))[-1]
L = dict(now=(S + '/font/Galmuri11-Bold.woff2', 12), a=(C + '/cafe24-dangdanghae/package/fonts/cafe24dangdanghae-normal.woff', 15), **{k: (one(n), z) for k, n, z in (('b', 'lilita-one', 15), ('c', 'russo-one', 14), ('d', 'bangers', 18), ('e', 'anton', 15), ('f', 'jersey-25', 18), ('g', 'bungee', 16))})
def dots(f, t, z, col):                                                # 피해 숫자: 1도트 외곽선, 안티앨리어싱 없음
    T = TTFont(f); T.flavor = None; b = io.BytesIO(); T.save(b); b.seek(0); F = ImageFont.truetype(b, z); w = int(F.getlength(t)) + 10; im = Image.new('L', (w, 34)); ImageDraw.Draw(im).text((4, 6), t, font=F, fill=255); a = np.array(im) > 110; o = nd.binary_dilation(a, np.ones((3, 3))); o |= np.roll(o, 1, 0); r = np.zeros((*a.shape, 4), np.uint8); r[o] = (0x2b, 0x1d, 0x2f, 255); r[a] = (*[int(col[i:i + 2], 16) for i in (1, 3, 5)], 255); y, x = np.where(o); return Image.fromarray(r[y.min():y.max() + 1, x.min():x.max() + 1])
grass = Image.open(S + '/bg/grass.webp').convert('RGB'); bg = grass.crop((0, grass.height - 70, 188, grass.height))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); g = b.new_page(viewport=dict(width=376, height=300), device_scale_factor=2)
    for k, (f, z) in L.items():
        T = bg.copy().resize((188, 70)); x = 8
        for t, c, m in (('1,284', '#ffffff', 1), ('35.7', '#ffd23a', 1), ('9,602!', '#ff8a3a', 1)): i = dots(f, t, z, c); T.paste(i, (x, 40 - i.height), i); x += i.width + 7
        i = dots(f, '24,680!', z, '#ffe27a'); i = i.resize((i.width * 3 // 2, i.height * 3 // 2), 0); T.paste(i, (min(100, 184 - i.width), 66 - i.height), i); i = dots(f, '+1,357', z, '#8fe08a'); T.paste(i, (8, 64 - i.height), i)
        q = io.BytesIO(); T.resize((752, 280), 0).save(q, 'png'); u = lambda x: base64.b64encode(x).decode(); ko = u(open(S + '/font/dangdang.woff2', 'rb').read())
        g.set_content(f"""<style>@font-face{{font-family:N;src:url(data:font/woff2;base64,{u(open(f,'rb').read())})}}@font-face{{font-family:K;src:url(data:font/woff2;base64,{ko})}}*{{box-sizing:border-box}}body{{margin:0;background:#fbf0d8;color:#33243a;font:24px K;width:376px}}b{{font:400 30px N,K}}.t{{background:#3d2c47;color:#fff;display:flex;justify-content:space-between;padding:8px 14px}}.t b{{font-size:26px}}.r{{display:flex;align-items:center;justify-content:space-between;padding:10px 14px}}.r span b{{font-size:24px}}.r u{{text-decoration:none;background:#f0b83a;border:3px solid #2b1d2f;box-shadow:inset 0 -5px #c98a1f;padding:5px 16px 9px}}img{{display:block;width:376px}}</style><img src="data:image/png;base64,{u(q.getvalue())}"><div class=t><b>9-2</b><b>500.1만</b><b>3,200</b><b>14</b></div><div class=r><span>공격력 <b>Lv.132</b><br><b style="color:#3f8a3a">182 &gt; 184</b></span><u><b>16.17만</b></u></div>""")
        g.evaluate('document.fonts.ready'); g.wait_for_timeout(120); h = g.evaluate('document.body.offsetHeight'); g.screenshot(path=f'{D}/{k}.png', clip=dict(x=0, y=0, width=376, height=h))
    b.close()
