"""처치 '펑 터지는 연기' 추가 시안 두 가지. 60ms 한 장, 기준점은 발밑 가운데.  python3 poof.py
A 고리 연기: 굵은 테두리, 사방으로 튀며 안쪽부터 비어 사라진다 / B 버섯구름: 테두리 없이 위로 솟아 갓이 말리고 흩어진다
고르면 out_a, out_b(장면 PNG)를 art/fx/death.png로 굽는다."""
import math, random, json, sys
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(__file__).resolve().parent; W, H, CX, FY = 112, 100, 56, 88; YY, XX = np.mgrid[:H, :W]
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
def draw(P, ramp, edge=None):
    """P: (x, y, r, 빈 곳 0~1, 빈 쪽 dx, dy). 뒤에서 앞으로 덮는다. ramp: 어두운 색 → 밝은 색 네 단계"""
    lv = np.full((H, W), -1)
    for x, y, r, q, bx, by in P:
        if r < .8: continue
        d = np.hypot(XX - x, YY - y); m = d <= r
        if q > 0: m &= np.hypot(XX - x - bx * r * (1.05 - q * .75), YY - y - by * r * (1.05 - q * .75)) > r * q * 1.12
        k = np.hypot(XX - x + r * .32, YY - y + r * .42) / r; l = np.where(k < .38, 3, np.where(k < .86, 2, np.where(k < 1.2, 1, 0))); lv = np.where(m, l, lv)
    o = np.zeros((H, W, 4), np.uint8); on = lv >= 0
    for i, c in enumerate(ramp): o[lv == i] = (*hx(c), 255)
    if edge:
        n = np.zeros_like(on); n[1:] |= on[:-1]; n[:-1] |= on[1:]; n[:, 1:] |= on[:, :-1]; n[:, :-1] |= on[:, 1:]; o[n & ~on] = (*hx(edge), 255)
    return o
def dot(o, x, y, c, s=1):
    x, y = round(x), round(y); o[max(0, y):max(0, y + s), max(0, x):max(0, x + s)] = (*hx(c), 255)
out = lambda t, k=3.2: 1 - math.exp(-k * t)
def ring():
    R = random.Random(4); cy = FY - 17; F = []
    big = [(i / 9 * math.tau + R.uniform(-.12, .12), R.uniform(25, 30), R.uniform(8.5, 11.5)) for i in range(9)]; bit = [(R.uniform(0, math.tau), R.uniform(34, 43), R.uniform(2, 3.6)) for _ in range(11)]
    for f in range(14):
        t = f / 13
        if f == 0: o = draw([(CX, cy, 13, 0, 0, 0)], ['#ffffff'] * 4, '#3a2a48')
        else:
            e = out(t, 5); q = max(0, (t - .3) / .7); P = []
            for a, d, r in sorted(big, key=lambda b: math.sin(b[0])): P.append((CX + math.cos(a) * d * e, cy + math.sin(a) * d * .8 * e - t * 5, r * min(1, .55 + e * .6) * (1 - q * .35), q ** .8, -math.cos(a), -math.sin(a)))
            if f < 4: P.append((CX, cy, [0, 17, 13, 7][f], 0, 0, 0))
            for a, d, r in bit: P.append((CX + math.cos(a) * d * e, cy + math.sin(a) * d * .8 * e - t * 4, r * (1 - t) * 1.1, 0, 0, 0))
            o = draw(P, ['#ffffff'] * 4 if f == 1 else ['#a79bc4', '#d3cae6', '#f3eefc', '#ffffff'], '#3a2a48')
            if f < 5:                                                       # 터지는 순간의 줄
                for i in range(10):
                    a = (i + .5) / 10 * math.tau
                    for d in np.arange(22 + f * 6, 22 + f * 6 + (12, 12, 9, 6, 3)[f]): dot(o, CX + math.cos(a) * d, cy + math.sin(a) * d * .8, '#fff3b0' if f < 3 else '#ffd25a')
        F.append(o)
    return F
def shroom():
    R = random.Random(11); F = []; cap = [(s * x, R.uniform(0, math.tau), r + R.uniform(-.8, .8)) for x, r in ((1, 7), (.62, 9.5), (.3, 10)) for s in (-1, 1)]; base = [(s * R.uniform(.45, 1), R.uniform(3.5, 6.5)) for s in (-1, 1) for _ in range(5)]
    for f in range(16):
        t = f / 15; e = out(t, 4.2); q = max(0, (t - .42) / .58); top = FY - 12 - 42 * e
        if f == 0: o = draw([(CX, FY - 13, 12, 0, 0, 0)], ['#fff6c8'] * 4)
        else:
            P = [(CX + x * 34 * out(t, 6), FY - r * .7 - 1, r * min(1, .6 + e) * (1 - max(0, (t - .3) / .7)), 0, 0, 0) for x, r in base]
            for i in range(14):                                             # 기둥: 아래부터 끊긴다
                u = i / 13; k = max(0, min(1, (t - .3 - u * .22) / .3)); P.append((CX + math.sin(u * 4 + t * 5) * 1.5, FY - 5 + (top + 8 - FY + 5) * u, (8.5 - 3 * math.sin(u * math.pi)) * (1 - k), 0, 0, 0))
            for x, a, r in cap:                                             # 갓: 바깥이 아래로 말린다
                w = 23 * out(t, 5); P.append((CX + x * w, top + abs(x) ** 2 * (6 + 8 * t) + math.sin(a + t * 4) * 1.6, r * (.6 + .55 * e) * (1 - q ** 1.4), q * .55, math.copysign(.6, x), .8))
            P.append((CX, top - 5, 12 * (.6 + .55 * e) * (1 - q ** 1.4), q * .5, 0, .9))
            hot = f < 4; o = draw(P, ['#ff9a3c', '#ffc95a', '#ffeaa0', '#ffffff'] if f < 3 else ['#c48a78', '#e8c0a0', '#fbe8cc', '#ffffff'] if hot else ['#8d84ad', '#b9afd0', '#ded6ec', '#fbf8ff'])
        F.append(o)
    return F
if __name__ == '__main__':
    A = D.parents[2]; j = json.loads((A / 'fx/fx.json').read_text())['death']; im = Image.open(A / 'fx/death.png').convert('RGBA'); now = []
    for i in range(j['n']): o = Image.new('RGBA', (W, H)); o.paste(im.crop((i * j['w'], 0, i * j['w'] + j['w'], j['h'])), (CX - j['ax'], FY - j['ay'])); now.append(np.array(o))
    mon, none = (Image.open(D / f'{n}.png').convert('RGBA') for n in ('mon', 'none')); S = dict(now=now, a=ring(), b=shroom()); chk = Image.new('RGB', (W * 9, H * 3))
    for r, (k, F) in enumerate(S.items()):
        Z = [mon] * 6 + [Image.alpha_composite(none, Image.fromarray(f)) for f in F] + [none] * (22 - len(F)); Z = [z.convert('RGB').resize((W * 3, H * 3), 0) for z in Z]
        Z[0].save(D / f'{k}.webp', save_all=True, append_images=Z[1:], duration=60, loop=0, lossless=True, method=4)
        if k != 'now': s = Image.new('RGBA', (W * len(F), H)); [s.paste(Image.fromarray(f), (i * W, 0)) for i, f in enumerate(F)]; s.save(D / f'out_{k}.png')
        for i, f in enumerate((0, 1, 2, 3, 5, 7, 9, 11, 13)): chk.paste(Z[6 + f].resize((W, H), 0), (i * W, r * H))
    if len(sys.argv) > 1: chk.resize((W * 18, H * 6), 0).save(sys.argv[1])
