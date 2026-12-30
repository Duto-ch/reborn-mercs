"""유니크 공격 모션 2차: 몸 동작 일곱 칸(body/<id>.png, 스프라이트 젠이 무기 없이 그림)에 게임의 무기 그림을 그대로 얹어 [자리 · 각도]만 움직인다. 무기 도트는 바꾸지 않는다(사용자가 정함).
python3 rig.py [id ...] → <id>_b.webp. 본보기는 아르젠의 움직임(길게 버티다 한 칸에 파고든다). 왼쪽이 적이고, 비교 그림은 show.py 처럼 뒤집어 낸다"""
import json, math, os, sys
from PIL import Image, ImageDraw
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../site/art'); A = json.load(open(S + '/art.json')); P = Image.open(S + '/a0.webp').convert('RGBA')
W, H, Z, OX, OY = 78, 52, 4, 52, 46
def spr(k): b = A['fr'][k]; return P.crop((b[1], b[2], b[1] + b[3], b[2] + b[4])), b[5], b[6]
# [ms, 몸 칸, 몸 dx, dy, 쥔 자리 x, y, 각도, 무기가 뒤로, 손들, 이펙트]
def melee(jump=0, end=-65, far=11, up=None, low=0):
    h = [(-5, -6), (6, -6)]; c = [(-5, -8), (8, -4)]; s = [(-6, -4)]
    K = [[50, 2, 0, 0, -3.5, -3.5, 45, 0, h], [50, 2, 1, 0, -1.5, -3.5, 80, 1, h], [70, 3, 2, 0, -2.5, -5.5, 105, 1, c], [100, 3, 2, 0, -2.5, -5.5, 117, 1, c], [110, 3, 2, 0, -2.5, -5.5, 122, 1, c], [110, 3, 3, 0, -2.5, -5.5, 126, 1, c], [90, 3, 1, -jump, -2.5, -6.5, 111, 1, c],
            [60, 4, -far + 3, -jump // 3, -4.5, -2.5, end + 10, 0, s, ('arc', 100)], [60, 4, -far, 0, -4.5, -1.5, end + 2, 0, s, ('hit',)], [80, 5, -far, 0, -4.5, -1.5, end + 1, 0, s], [90, 5, -far, 0, -4.5, -1.5, end, 0, s], [70, 5, -far, 0, -4.5, -1.5, end - 1, 0, s], [50, 6, -far + 3, 0, -4.5, -2.5, -45, 0, s], [40, 6, -5, 0, -4.5, -3.5, -25, 0, s], [40, 6, -2, 0, -3.5, -3.5, -8, 0, h], [30, 1, 0, 0, None, None, 0, 0, h]]
    if up:                                                 # 자루가 짧은 도끼: 머리 위로 치켜든다
        for n, k in enumerate(K[2:7]): k[4:7] = [up[0], up[1] - min(n, 2), up[2] + n * 4]; k[8] = [(-5, -8), (int(up[0]) - 1, int(up[1]) - 1 - min(n, 2))]
    for k in K[7:12]: k[4] -= 4 if up else 0; k[5] -= low
    return K
def dash():
    s = [(-7, -4)]; c = [(5, -5)]
    return [[50, 2, 0, 0, -1.5, -3.5, 20, 0, [(-3, -6)]], [50, 2, 2, 0, 3.5, -3.5, 60, 0, c], [70, 3, 3, 0, 5.5, -3.5, 85, 0, c], [110, 3, 4, 0, 6.5, -3.5, 92, 0, c], [110, 3, 4, 0, 6.5, -3.5, 95, 0, c], [110, 3, 5, 0, 6.5, -3.5, 97, 0, c],
            [50, 4, -8, 0, -9.5, -3.5, -45, 0, s, ('dash',)], [70, 4, -14, 0, -10.5, -3.5, -45, 0, s, ('hit',)], [60, 5, -12, 0, -4.5, -6.5, 60, 0, [(-5, -8)]], [60, 5, -10, 0, -3.5, -8.5, 88, 0, [(-4, -9)]], [50, 4, -15, 0, -9.5, -2.5, -75, 0, s, ('arc', 120)], [90, 5, -15, 0, -9.5, -1.5, -80, 0, s], [80, 5, -15, 0, -9.5, -1.5, -82, 0, s], [50, 6, -10, -3, -5.5, -3.5, -40, 0, s], [40, 6, -5, -4, -4.5, -3.5, -20, 0, s], [40, 6, -1, -1, -3.5, -2.5, -5, 0, s], [30, 1, 0, 0, None, None, 0, 0, [(-5, -5)]]]
def bow():
    r = lambda ms, b, x, a, p, fx=None, gx=-7.5: [ms, b, x, 0, gx, -6.5, a, 0, [], ('bow', p, fx)]
    return [r(60, 2, 0, 15, 0), r(60, 2, 0, 30, 0), r(70, 3, 0, 32, 3), r(70, 3, 1, 32, 6), r(90, 4, 1, 32, 9), r(110, 4, 1, 32, 10, 1), r(110, 4, 2, 32, 10, 2), r(110, 4, 1, 32, 10, 3), r(50, 5, 2, 36, 0, 'fly', -8.5), r(70, 5, 3, 41, 0, 'puff'), r(90, 5, 3, 38, 0), r(80, 6, 2, 28, 0), r(60, 6, 1, 12, 0), r(40, 1, 0, 0, None)]
def cast():
    h = [(-7, -4), (5, -6)]; r = lambda ms, b, x, y, gx, gy, a, fx=None, hs=h: [ms, b, x, y, gx, gy, a, 0, hs, fx]; u = [(-11, -9), (5, -9)]; f = [(-10, -5)]
    return [r(60, 2, 0, 0, None, -.5, 6), r(70, 2, 0, 0, None, .5, 12), r(70, 3, 0, -1, -8.5, -4.5, 28, ('orb', 1), u), r(80, 3, 0, -2, -9.5, -6.5, 34, ('orb', 2), u), r(90, 4, 1, -3, -9.5, -7.5, 38, ('orb', 3), u), r(110, 4, 1, -3, -9.5, -7.5, 40, ('orb', 4), u), r(110, 4, 2, -3, -9.5, -7.5, 42, ('orb', 5), u), r(100, 4, 2, -3, -9.5, -7.5, 43, ('orb', 4), u),
            r(50, 5, -4, 0, -8.5, -4.5, -32, ('burst', 0), f), r(70, 5, -6, 0, -8.5, -3.5, -42, ('burst', 1), f), r(90, 5, -6, 0, -8.5, -3.5, -40, ('burst', 2), f), r(80, 6, -4, 0, -7.5, -3.5, -24, None, f), r(60, 6, -2, 0, None, -2.5, -8), r(40, 1, 0, 0, None, None, 0)]
F, O, B = ('#fff1d0', '#ffc86b'), '#2b1d2f', None
M = dict(ragnar=(melee(7, -48, 11, (6.5, -10.5, 48), 2), ('#fff1d0', '#ff9a4a')), richard=(melee(0, -52, 12, None, 3), ('#fff1f0', '#ff6a6a')), ivar=(dash(), ('#ffffff', '#ffe27a')), william=(bow(), ('#ffffff', '#7fd0ff')), bjorn=(bow(), ('#ffffff', '#ffd76a')), isolde=(cast(), ('#fff6d0', '#ff8a2a')), solveig=(cast(), ('#ffffff', '#7fc4ff')), oberon=(cast(), ('#fff0f6', '#ff7fb4')), asta=(cast(), ('#f0ffff', '#a86aff')), eleanor=(cast(), ('#ffffff', '#ffe08a')), freydis=(cast(), ('#f6ffe0', '#7ddc5a')))
def make(i):
    c = A['chars'][i]; K, (c0, c1) = M[i]; sh = Image.open(f'{D}/body/{i}.png').convert('RGBA'); idle, ix, iy = spr(f"c/{i}/{c['idle'][0]}"); r0 = c['rf'][str(c['idle'][0])]; w, wx, wy = spr(f'w/{i}'); hd, hx, hy = spr(f'h/{i}'); wp = c['wp']
    b1 = sh.crop((0, 0, 48, 48)).getbbox(); ax, ay = b1[0] - ix, b1[1] - iy     # 첫 칸(원화)과 게임 기준점을 맞춘다
    px = [(x, y) for y in range(w.height) for x in range(w.width) if w.getpixel((x, y))[3]]; tip = min(px, key=lambda p: p[0] + p[1]); e0, e1 = max(((a, b) for a in px for b in px), key=lambda q: (q[0][0] - q[1][0]) ** 2 + (q[0][1] - q[1][1]) ** 2) if i in ('william', 'bjorn') else (None, None); R = math.hypot(tip[0] + wx - wp[0], tip[1] + wy - wp[1]); out = []; last = 0
    for k in K:
        ms, bi, bx, by, gx, gy, a, back, hands = k[:9]; fx = k[9] if len(k) > 9 else None; gx = r0[0] if gx is None else gx; gy = r0[1] if gy is None else gy
        if bi == 1 and k is K[-1]: hands = r0[4]
        X, Y = OX + bx + gx, OY + by + gy; t = math.radians(a); C, N = math.cos(t), math.sin(t)
        at = lambda p: (X + (p[0] + .5 + wx - wp[0]) * C - (p[1] + .5 + wy - wp[1]) * N, Y + (p[0] + .5 + wx - wp[0]) * N + (p[1] + .5 + wy - wp[1]) * C)
        o = Image.new('RGBA', (W * Z, H * Z)); lo = Image.new('RGBA', (W, H)); hi = Image.new('RGBA', (W, H)); g, q = ImageDraw.Draw(lo), ImageDraw.Draw(hi); T = at(tip) if e0 is None else (X, Y)
        wl = Image.new('RGBA', o.size); s = w.resize((w.width * Z, w.height * Z), 0); wl.paste(s, (0, 0)); gx0, gy0 = (wp[0] - wx) * Z, (wp[1] - wy) * Z; wl = wl.transform(o.size, Image.AFFINE, (C, N, gx0 - C * X * Z - N * Y * Z, -N, C, gy0 + N * X * Z - C * Y * Z), 0)
        if fx:
            n = fx[0]
            if n == 'arc':
                a0 = math.atan2(T[1] - Y, T[0] - X); 
                for v, col, r1 in ((1, c1, R + 2), (.62, c0, R + 1)):
                    pts = [(X + math.cos(a0 + math.radians(fx[1] * v * j / 14)) * r1, Y + math.sin(a0 + math.radians(fx[1] * v * j / 14)) * r1) for j in range(15)]; pts += [(X + math.cos(a0 + math.radians(fx[1] * v * j / 14)) * (r1 - 8 * (1 - j / 14)), Y + math.sin(a0 + math.radians(fx[1] * v * j / 14)) * (r1 - 8 * (1 - j / 14))) for j in range(14, -1, -1)]; g.polygon(pts, fill=col)
            if n == 'dash': [g.line((T[0] + 8 + j * 3, OY - y, T[0] + 26 + j * 4, OY - y), fill=c0 if j else c1) for j, y in enumerate((5, 9, 13))]
            if n == 'hit':
                for j, (dx, dy) in enumerate(((-3, -3), (-5, 0), (-2, 3), (1, -5), (2, 4))): x, y = round(T[0] + dx), min(OY - 1, round(T[1] + dy)); q.rectangle((x, y, x + (j % 2), y + (j % 2)), fill=c1 if j % 2 else c0)
            if n == 'orb':
                r = fx[1]; x, y = T[0], T[1] - r - 1
                if r > 1: q.ellipse((x - r, y - r, x + r, y + r), fill=c1)
                e = max(.4, r - 1.2); q.ellipse((x - e, y - e, x + e, y + e), fill=c0)
                if r == 5: q.ellipse((x - 8, y - 8, x + 8, y + 8), outline=c1)
                for j in range(4): u = j * 1.7 + len(out); d = 11 - (len(out) * 3 + j * 2) % 7; q.point((round(x + math.cos(u) * d), round(y + math.sin(u) * d)), fill=c1)
            if n == 'burst':
                x, y, v = round(T[0]) - 1, round(T[1]), fx[1]
                if v < 2: r = 6 - v * 2; q.line((x - r, y, x + r, y), fill=c1); q.line((x, y - r, x, y + r), fill=c1); q.ellipse((x - 3 + v, y - 3 + v, x + 3 - v, y + 3 - v), fill=c0)
                if v: [q.point((x - 4 - v * 2 - j * 2, y + dy * v), fill=c1 if j % 2 else c0) for j, dy in enumerate((-2, 1, 3, -1))]
            if n == 'bow' and fx[1] is not None:
                p, f = fx[1:]; u, v = at(e0), at(e1); mx, my = (u[0] + v[0]) / 2, Y; nx = mx + p; col = '#f4ead2'; q.line((u, (nx, my)), fill=col); q.line(((nx, my), v), fill=col)
                if p: L = nx - 13; y = round(my); q.line((L, y, nx, y), fill='#c98a4b'); q.line((L - 1, y, L + 1, y), fill='#ffffff'); q.point((L, y - 1), fill='#dfe8f2'); q.point((L, y + 1), fill='#dfe8f2'); q.line((nx - 1, y - 1, nx, y - 1), fill=c1); hands = [(round(nx) - OX - bx - 1, round(my) - OY - 2)]
                if isinstance(f, int): r = 1 + f; q.line((L - 1 - r, y, L - 1 + r, y), fill=c1); q.line((L - 1, y - r, L - 1, y + r), fill=c1); q.point((L - 1, y), fill='#ffffff')
                if f == 'fly': y = round(my); q.line((0, y, X - 4, y), fill=c0); q.line((8, y - 1, X - 8, y - 1), fill=c1); q.ellipse((X - 9, y - 4, X - 5, y + 4), outline=c1)
                if f == 'puff': [q.point((X - 7 - j * 5, round(my) + (j % 3) - 1), fill=c1) for j in range(6)]
        big = lambda m: m.resize(o.size, 0); o.alpha_composite(big(lo)); b = Image.new('RGBA', (W, H)); fr = sh.crop(((bi - 1) * 48, 0, bi * 48, 48)); b.paste(fr, (OX + bx - ax, OY + by - ay), fr); b = big(b)
        for m in ((wl, b) if back else (b, wl)): o.alpha_composite(m)
        o.alpha_composite(big(hi)); m = Image.new('RGBA', (W, H)); [m.alpha_composite(hd, (int(OX + bx + e[0] + hx), int(OY + by + e[1] + hy))) for e in hands if 0 <= OX + bx + e[0] + hx < W - 4]; o.alpha_composite(big(m)); out.append(o)
    BG = Image.new('RGB', (W * Z, H * Z), '#6f8f5a'); BG.paste('#5f7f4c', (0, 40 * Z, W * Z, H * Z)); G = []
    for o in [out[-1]] + out: b = BG.copy(); o = o.transpose(0); b.paste(o, (0, 0), o); G.append(b)
    G[0].save(f'{D}/{i}_b.webp', save_all=True, append_images=G[1:], duration=[300] + [k[0] for k in K], loop=0, quality=90, method=4); return G
if __name__ == '__main__':
    for i in sys.argv[1:] or sorted(f[:-4] for f in os.listdir(D + '/body')):
        G = make(i); print(i, len(G))
        if os.environ.get('SHEET'): o = Image.new('RGB', (W * 3 * 6, H * 3 * 3)); [o.paste(f.resize((W * 3, H * 3), 0), (n % 6 * W * 3, n // 6 * H * 3)) for n, f in enumerate(G)]; o.save(f"{os.environ['SHEET']}/{i}.png")
