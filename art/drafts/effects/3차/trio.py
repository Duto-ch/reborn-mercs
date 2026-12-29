"""무작위로 섞어 쓸 처치 연기 셋: python3 trio.py [확인용 그림]. forms.mjs가 구운 것을 게임과 같은 색 수로 줄여 세 칸으로 나란히 튼다"""
import subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from poof import D, CX, FY
T = tempfile.mkdtemp(); subprocess.run(['node', D / 'forms.mjs', T], check=True); C = 84; X0, Y0 = CX - C // 2, 100 - C; FT = ImageFont.load_default(26)
def load(n):
    a = np.fromfile(f'{T}/{n}.bin', np.uint8).reshape(-1, 160, 160, 4).astype(int); a[..., 3] = np.clip((a[..., 3] + 8) // 17 * 17, 0, 255); a[a[..., 3] < 60] = 0; a[..., :3] = np.clip((a[..., :3] + 4) // 9 * 9, 0, 255); a[a[..., 3] == 0] = 0; F = []
    for f in a.astype(np.uint8): o = Image.new('RGBA', (112, 100)); o.paste(Image.fromarray(f), (CX - 80, FY - 120 + 3)); F.append(o)
    while not F[-1].getbbox(): F.pop()
    s = Image.new('RGBA', (112 * len(F), 100)); [s.paste(f, (i * 112, 0)) for i, f in enumerate(F)]; s.save(D / f'out_trio_{n}.png'); return F
mon, none = (Image.open(D / f'{n}.png').convert('RGBA') for n in ('mon', 'none')); F = {n: load(n) for n in ('now', 'a2', 'a3', 'b2', 'b3', 'l1', 'l2', 'l3')}; chk = []
for k, S in dict(now=('now',) * 3, a=('now', 'a2', 'a3'), b=('now', 'b2', 'b3'), l=('l1', 'l2', 'l3')).items():
    Z = []
    for i in range(34):
        o = Image.new('RGB', (C * 9 + 12, C * 3), '#2b1d2f')
        for j, n in enumerate(S):
            f = i - 5 - j * 4; im = mon if f < 0 else Image.alpha_composite(none, F[n][f]) if f < len(F[n]) else none; o.paste(im.convert('RGB').crop((X0, Y0, X0 + C, Y0 + C)).resize((C * 3, C * 3), 0), (j * (C * 3 + 6), 0))
            if k != 'now': ImageDraw.Draw(o).text((j * (C * 3 + 6) + 10, 4), str(j + 1), font=FT, fill='#ffe27a', stroke_width=3, stroke_fill='#1e1428')
        Z.append(o)
    Z[0].save(D / f'trio_{k}.webp', save_all=True, append_images=Z[1:], duration=60, loop=0, lossless=True, method=4)
if len(sys.argv) > 1:
    c = Image.new('RGB', (112 * 9, 800))
    for r, L in enumerate(F.values()):
        for i, f in enumerate((0, 1, 2, 3, 5, 7, 9, 11, 13)): c.paste((Image.alpha_composite(none, L[f]) if f < len(L) else none).convert('RGB'), (i * 112, r * 100))
    c.resize((2016, 1600), 0).save(sys.argv[1]); print({k: len(v) for k, v in F.items()})
