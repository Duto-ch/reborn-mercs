"""픽셀랩이 준 공격 칸을 손대지 않고 모은다. python3 sheet.py → 공격_전부.png, 공격_전부.gif"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; S = 3; C = 72 * S; BG = (60, 74, 82); f = ImageFont.truetype(str(H.parents[3] / 'build/galmuri.ttf'), 22)
N = [(f'해골칼_{k}', f'해골 병사 칼 {k.upper()}') for k in 'abc'] + [(f'기사_{k}', f'태엽 기사 {k.upper()}') for k in 'abc'] + [(f'해골_{k}', f'맨손 {k.upper()} (칼 받기 전)') for k in 'abc']
def cell(n, k): i = Image.open(H / f'공격/{n}_{k}.png').convert('RGBA'); o = Image.new('RGBA', (72, 72)); o.paste(i, ((72 - i.width) // 2, 72 - i.height - (2 if i.width < 72 else 0))); return o.resize((C, C), 0)
W = Image.new('RGB', (9 * C, len(N) * (C + 20)), BG); d = ImageDraw.Draw(W)
for r, (n, t) in enumerate(N):
    d.line((0, r * (C + 20), W.width, r * (C + 20)), (100, 120, 130)); d.text((8, r * (C + 20) + 6), t, 'white', font=f)
    for k in range(9): c = cell(n, k); W.paste(c, (k * C, r * (C + 20) + 20), c)
W.save(H / '공격_전부.png'); G = []
for k in range(8):
    o = Image.new('RGB', (3 * 290, 3 * (C + 34)), BG); d = ImageDraw.Draw(o)
    for i, (n, t) in enumerate(N): x, y = i % 3 * 290, i // 3 * (C + 34); c = cell(n, k); o.paste(c, (x + 37, y + 34), c); d.text((x + 8, y + 8), t, 'white', font=f)
    G.append(o)
G[0].save(H / '공격_전부.gif', save_all=True, append_images=G[1:], duration=120, loop=0)
