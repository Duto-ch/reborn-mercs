"""지금 쓰는 뭉게구름과 같은 느낌의 처치 연기 세 가지: 하얀 섬광, 아래가 어두운 둥근 뭉치, 별빛.  python3 puff.py
A 탱글: 큰 덩이 몇 개가 크게 부풀었다 움츠린 뒤 터진다 / B 팝콘: 잔 덩이가 사방으로 튀어 흩어진다 / C 퐁퐁퐁: 가운데, 왼쪽, 오른쪽 차례로 터진다"""
import math, random, json, sys
import numpy as np
from PIL import Image
from poof import D, W, H, CX, FY, XX, YY, hx, dot, out
RAMP = [hx(c) for c in ('#8f87ad', '#aaa2c4', '#c9c3dc', '#e6e2f1', '#ffffff')]; cy = FY - 19
def cloud(P, y0=cy):
    """P: (x, y, r, 밝기 더하기). 위쪽 덩이는 밝고 아래쪽은 그늘진다. 위에 있는 덩이가 앞으로 온다"""
    lv = np.full((H, W), -1)
    for x, y, r, b in sorted(P, key=lambda p: -p[1]):
        if r < .8: continue
        k = np.hypot(XX - x + r * .32, YY - y + r * .42) / r; l = np.where(k < .4, 4, np.where(k < .95, 3, 2)) - (2 if y > y0 + 6 else 1 if y > y0 - 3 else 0) + b
        lv = np.where(np.hypot(XX - x, YY - y) <= r, np.clip(l, 0, 4), lv)
    o = np.zeros((H, W, 4), np.uint8)
    for i, c in enumerate(RAMP): o[lv == i] = (*c, 255)
    return o
def flash(o, f, x, y, r, n=10, seed=0):                       # 터지는 두 장: 하얀 공과 뻗는 줄
    d = np.hypot(XX - x, YY - y); o[(d <= r * (1.35, 1.2)[f]) & ((XX + YY) % 2 == 0)] = (255, 255, 255, 255); o[d <= r] = (255, 255, 255, 255)
    if f:
        for i in range(n):
            a = (i + .5) / n * math.tau + seed
            for q in np.arange(r * 1.25, r * (1.6 if i % 2 else 1.9)): dot(o, x + math.cos(a) * q, y + math.sin(a) * q, '#ffffff')
def stars(o, t, S):                                            # 별빛: 튀어 올라 깜빡이다 꺼진다
    for a, d, s in S:
        if not 0 < t < s: continue
        x, y, z = CX + math.cos(a) * d * out(t, 6), cy - 6 - abs(math.sin(a)) * d * out(t, 6), 1 if t > s * .7 else 2; c = '#ffffff' if t < s * .5 else '#ffe27a'
        for q in range(-z, z + 1): dot(o, x + q, y, c); dot(o, x, y + q, c)
star = lambda R, n: [(R.uniform(0, math.tau), R.uniform(24, 40), R.uniform(.45, .85)) for _ in range(n)]
def bouncy():
    R = random.Random(3); F = []; S = star(R, 6); B = [(-17, 7, 11), (0, 10, 12), (17, 7, 11), (-11, -8, 13), (11, -9, 13), (0, -14, 12)]; Z = [0, .7, 1.22, 1.12, .94, .97, 1.04, 1.02, 1, 1, .98]
    for f in range(17):
        o = np.zeros((H, W, 4), np.uint8); t = f / 16
        if f < 2: flash(o, f, CX, cy, (11, 19)[f])
        else:
            z = Z[f] if f < len(Z) else .98; P = []
            for i, (x, y, r) in enumerate(B):
                g = f - 9 - (0, 1, 0, 3, 2, 4)[i]                    # 아래 덩이부터 차례로 '톡' 꺼진다
                if g < 0: P.append((CX + x * z, cy + y * (2 - z) * .95 - max(0, f - 5) * .4, r * z * .98, 1 if f < 4 else 0))
                elif g < 3:
                    for j in range(5): a = j / 5 * math.tau + i; P.append((CX + x + math.cos(a) * r * (.7 + g * .22), cy + y - 3 + math.sin(a) * r * (.7 + g * .22), (3.2, 2.2, 1.2)[g], 1))
            o = cloud(P); stars(o, t, S)
        F.append(o)
    return F
def popcorn():
    R = random.Random(8); F = []; S = star(R, 8); B = []
    for i in range(26): a = i * 2.4; d = 33 * math.sqrt((i + .1) / 26); B.append((a, d + R.uniform(-1.5, 1.5), R.uniform(4.5, 7.5) * (1.15 - d / 90), R.uniform(0, .34)))
    for f in range(15):
        o = np.zeros((H, W, 4), np.uint8); t = f / 14
        if f < 2: flash(o, f, CX, cy, (10, 18)[f], 14, .1)
        else:
            e = out(t, 6); P = []
            for a, d, r, w in B: k = max(0, min(1, (t - .28 - w) / .36)); P.append((CX + math.cos(a) * d * 1.05 * e, cy + math.sin(a) * d * .78 * e + (t * 2.2) ** 2 * 1.2 * math.sin(a) - t * 7, r * (.75 + .35 * e) * (1 - k * k), 1 if f < 4 else 0))
            o = cloud(P, cy - t * 7); stars(o, t, S)
        F.append(o)
    return F
def triple():
    R = random.Random(5); F = []; S = star(R, 6); C = [(0, 3, 1, 0), (-18, -5, .8, 3), (17, -10, .86, 6)]; G = [[(math.cos(i * math.tau / 7 + j) * 9.5, math.sin(i * math.tau / 7 + j) * 8, R.uniform(6.5, 8.5), R.uniform(0, 2.5)) for i in range(7)] + [(0, -2, 10, 2.5)] for j in range(3)]
    for f in range(19):
        P = []; fl = []
        for (x, y, z, s), g in zip(C, G):
            n = f - s
            if n < 0: continue
            if n < 2: fl.append((n, CX + x, cy + y, (8, 14)[n] * z)); continue
            q = out(n / 9, 5)
            for dx, dy, r, w in g: k = max(0, min(1, (n - 5 - w) / 4.5)); P.append((CX + x + dx * z * (.5 + .7 * q), cy + y + dy * z * (.5 + .7 * q) - n * .7, r * z * (.7 + .35 * q) * (1 - k * k), 1 if n < 4 else 0))
        o = cloud(P, cy - 3); [flash(o, n, x, y, r, 8, n) for n, x, y, r in fl]; stars(o, f / 18, S); F.append(o)
    return F
if __name__ == '__main__':
    mon, none = (Image.open(D / f'{n}.png').convert('RGBA') for n in ('mon', 'none')); A = D.parents[2]; j = json.loads((A / 'fx/fx.json').read_text())['death']; im = Image.open(A / 'fx/death.png').convert('RGBA'); now = []
    for i in range(j['n']): o = Image.new('RGBA', (W, H)); o.paste(im.crop((i * j['w'], 0, i * j['w'] + j['w'], j['h'])), (CX - j['ax'], FY - j['ay'])); now.append(np.array(o))
    chk = Image.new('RGB', (W * 10, H * 4))
    for r, (k, F) in enumerate(dict(now=now, a=bouncy(), b=popcorn(), c=triple()).items()):
        assert k == 'now' or not F[-1][..., 3].any() or F[-1][..., 3].astype(bool).sum() < 60, f'{k}: 끝에 연기가 남는다'
        Z = [mon] * 6 + [Image.alpha_composite(none, Image.fromarray(f)) for f in F] + [none] * (24 - len(F)); Z = [z.convert('RGB').resize((W * 3, H * 3), 0) for z in Z]
        if k != 'now': Z[0].save(D / f'puff_{k}.webp', save_all=True, append_images=Z[1:], duration=60, loop=0, lossless=True, method=4); s = Image.new('RGBA', (W * len(F), H)); [s.paste(Image.fromarray(f), (i * W, 0)) for i, f in enumerate(F)]; s.save(D / f'out_puff_{k}.png')
        for i, f in enumerate((0, 1, 2, 3, 5, 7, 9, 11, 13, 15)): chk.paste(Z[6 + f].resize((W, H), 0), (i * W, r * H))
    if len(sys.argv) > 1: chk.resize((W * 20, H * 8), 0).save(sys.argv[1])
