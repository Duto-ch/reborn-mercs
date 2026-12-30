"""FEVER 글자를 도트로 그린다: python3 logo.py → logo_{a,b,c}.png (가로 다섯 칸 = 글자 다섯, 세로 두 칸 = 불이 켜진 때와 꺼진 때), logo.png 는 견줘 볼 그림"""
import os
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation as dil, binary_erosion as ero
D = os.path.dirname(os.path.abspath(__file__)); CW, CH, OX, OY = 44, 58, 7, 9; S = 1.35
G = dict(F=[[(0,0),(20,0),(18,7),(8,7),(8,10),(16,10),(15,16),(8,16),(8,26),(0,26)]], E=[[(0,0),(19,0),(18,7),(8,7),(8,10),(16,10),(16,16),(8,16),(8,19),(19,19),(20,26),(0,26)]], V=[[(0,0),(8,0),(11,14),(14,0),(22,0),(15,26),(7,26)]], R=[[(0,0),(15,0),(20,4),(20,12),(16,16),(21,26),(12,26),(9,18),(8,18),(8,26),(0,26)],[(8,6),(12,6),(12,11),(8,11)]])
K = dict(F=[[(18,3),(4,3),(4,24)],[(4,13),(14,13)]], E=[[(18,3),(4,3),(4,23),(18,23)],[(4,13),(14,13)]], V=[[(3,3),(11,23),(19,3)]], R=[[(4,24),(4,3),(13,3),(17,6),(17,10),(13,13),(4,13)],[(11,13),(18,24)]])
C8, C4 = np.ones((3, 3), bool), np.array([[0,1,0],[1,1,1],[0,1,0]], bool); rgb = lambda h: tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def P(L, s=S): return [(round(x * s) + OX, round(y * s) + OY) for x, y in L]
def solid(ch):
    m = Image.new('1', (CW, CH)); d = ImageDraw.Draw(m); [d.polygon(P(L), fill=1 - i) for i, L in enumerate(G[ch])]; return np.array(m)
def line(ch, w=1):
    m = Image.new('1', (CW, CH)); d = ImageDraw.Draw(m); [d.line(P(L), fill=1, width=w) for L in K[ch]]; return np.array(m)
def put(a, m, c, al=255): a[m] = (*rgb(c), al)
def sh(m, dx, dy): return np.roll(np.roll(m, dy, 0), dx, 1)
def arcade(ch, lit):                                                   # 두툼한 입체 글자: 노랑에서 분홍으로 끊어지는 면, 아래로 뽑은 보라 옆면
    a = np.zeros((CH, CW, 4), np.uint8); m = solid(ch); ex = m.copy(); side = np.zeros_like(m)
    for i in range(1, 7): side |= sh(m, 0, i)
    put(a, dil(m | side, C8, 2), '#1b0f33'); put(a, dil(m | side, C4, 1), '#ffffff' if lit else '#ffd9f0'); put(a, side, '#6a1f9c'); low = np.zeros_like(m); [low.__ior__(sh(m, 0, i)) for i in (4, 5, 6)]; put(a, low & ~sh(m, 0, 3), '#43127a')
    y = np.arange(CH)[:, None] - OY; h = 26 * S; F = ['#fff7c8', '#ffe14a', '#ffb52a', '#ff6a9a', '#ff3f8e'] if lit else ['#ffe98a', '#ffc83a', '#ff9a2a', '#f0508a', '#d8327a']
    for i, (t0, c) in enumerate(zip((0, .16, .38, .55, .78), F)): put(a, m & (y >= t0 * h), c)
    put(a, m & (y == round(.53 * h)), '#ffffff'); e = m & ~sh(m, 0, 1); put(a, e, '#ffffff'); put(a, m & ~sh(m, 0, -1), '#a81f6e'); l = m & ~sh(m, 1, 0) & (y < .5 * h); put(a, l, '#ffffff'); return a
def bulb(ch, lit):                                                     # 놀이공원 간판: 붉은 판에 금테, 가운데 줄을 따라 전구
    a = np.zeros((CH, CW, 4), np.uint8); m = solid(ch); s = np.zeros_like(m); [s.__ior__(sh(m, i, i)) for i in (1, 2, 3)]
    put(a, dil(m | s, C8, 2), '#2b1020'); put(a, s, '#8a4a12'); put(a, dil(m, C4, 1), '#ffd23a'); put(a, dil(m, C4, 1) & ~sh(dil(m, C4, 1), 0, 1), '#fff6c8'); put(a, m, '#d8283a'); put(a, m & ~ero(m, C8), '#a3152e')
    n = 0
    for L in K[ch]:
        Q = [(x * S + OX, y * S + OY) for x, y in L]; T = 0; seg = [(p, q, float(np.hypot(q[0] - p[0], q[1] - p[1]))) for p, q in zip(Q, Q[1:])]; tot = sum(q[2] for q in seg); k = max(1, round(tot / 5.4)); br = L is not K[ch][0]
        for i in range(1 if br else 0, k + 1):
            d = tot * i / k
            for p, q, ln in seg:
                if d <= ln + 1e-6: break
                d -= ln
            x, yy = round(p[0] + (q[0] - p[0]) * d / ln), round(p[1] + (q[1] - p[1]) * d / ln); on = (n + lit) % 2; n += 1
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    c = ('#ffffff' if (dx, dy) == (0, 0) or (dx, dy) == (0, -1) else '#ffe98a' if dx * dy == 0 else '#ff9a4a') if on else ('#ffcf7a' if (dx, dy) == (0, 0) else '#c8683a' if dx * dy == 0 else None)
                    if c: a[yy + dy, x + dx] = (*rgb(c), 255)
    return a
def neon(ch, lit):                                                     # 네온관 두 겹: 바깥 하늘색, 안쪽 분홍. 관 둘레가 물든다
    a = np.zeros((CH, CW, 4), np.uint8); o = solid(ch); out = dil(o, C8, 1); tube = out & ~ero(out, C4, 1); k = line(ch, 1); inn = dil(k, C4, 1)
    put(a, dil(out, C8, 3), '#150a2e', 235); put(a, dil(out, C8, 3) & ~dil(out, C8, 2), '#0a0418')
    if lit: put(a, dil(tube, C8, 2) & ~o, '#0f3f6e'); put(a, dil(tube, C4, 1), '#1a7fb0'); put(a, dil(inn, C8, 1), '#6a1458')
    put(a, tube, '#7ff6ff' if lit else '#2a5a78'); put(a, inn, '#ff4fb0' if lit else '#6a2a58'); put(a, k, '#ffe6f6' if lit else '#8a4a78')
    return a
if __name__ == '__main__':
    cmp = Image.new('RGB', (CW * 5 + 20, CH * 3), '#1c2354')
    for j, (n, f) in enumerate((('a', arcade), ('b', bulb), ('c', neon))):
        I = Image.new('RGBA', (CW * 5, CH * 2)); [I.paste(Image.fromarray(f(c, 1 - r)), (i * CW, r * CH)) for i, c in enumerate('FEVER') for r in (0, 1)]; I.save(f'{D}/logo_{n}.png')
        for i in range(5): t = I.crop((i * CW, 0, i * CW + CW, CH)); cmp.paste(t, (i * 33 + 4, j * CH), t)
    cmp.resize((cmp.width * 4, cmp.height * 4), 0).save(f'{D}/logo.png')
