"""픽셀랩이 준 칸을 손대지 않고 모은다. python3 sheet.py → 전부.png(펼친 것), <이름>.webp(움직임)"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
H = pathlib.Path(__file__).parent; S = 4; C = 56; BG = (52, 66, 74, 255)
N = ['이동_a', '이동_b', '이동_c', '공격_a', '공격_b', '공격_c']; f = ImageFont.truetype(str(H.parents[3] / 'build/galmuri.ttf'), 22)
W = Image.new('RGBA', (70 + 9 * C * S, 6 * C * S), BG); d = ImageDraw.Draw(W)
for r, n in enumerate(N):
    F = [Image.open(H / f'뽑은것/{n}_{k}.png').convert('RGBA') for k in range(9)]; d.text((6, r * C * S + 90), n[:2] + '\n ' + n[-1].upper(), 'white', font=f); d.line((0, r * C * S, W.width, r * C * S), (90, 110, 120))
    for k, q in enumerate(F): W.alpha_composite(q.resize((C * S, C * S), 0), (70 + k * C * S, r * C * S))
    A = [Image.alpha_composite(Image.new('RGBA', (C * S,) * 2, BG), q.resize((C * S,) * 2, 0)).convert('RGB') for q in F[:8]]
    A[0].save(H / f'{n}.webp', save_all=True, append_images=A[1:], duration=120 if n[0] == '이' else 110, loop=0, lossless=True)
W.convert('RGB').save(H / '전부.png')
G = []
for k in range(8):   # 여섯을 한 번에: 위는 이동, 아래는 공격
    o = Image.new('RGB', (3 * C * S, 2 * (C * S + 30)), BG[:3]); d = ImageDraw.Draw(o)
    for i, n in enumerate(N):
        x, y = i % 3 * C * S, i // 3 * (C * S + 30); q = Image.open(H / f'뽑은것/{n}_{k}.png').convert('RGBA').resize((C * S,) * 2, 0); o.paste(q, (x, y + 30), q); d.text((x + 8, y + 6), n.replace('_', ' ').upper(), 'white', font=f)
    G.append(o)
G[0].save(H / '전부.gif', save_all=True, append_images=G[1:], duration=120, loop=0)
