"""부위별로 뽑은 픽셀랩 움직임(픽셀랩/*.png, 아홉 칸)을 겹쳐 게임 규격 여덟 칸으로. python3 compose.py → art/walk/b_succubus*.png, art/figma/b_succubus.png, 보기.gif
날개는 뿌리를 몸에 맞추고, 몸이 움직인 만큼(머리로 잼) 같이 옮긴다. 불은 손끝에 둔다"""
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from parts import OUT, P, over, S as C
GAME = P.parents[3]; C2 = 216; O = (C2 - C) // 2, C2 - C          # 불이 멀리 나가는 공격만 큰 칸
PAL = np.unique(np.concatenate([a[a[..., 3] > 0][:, :3] for a in OUT.values()]), axis=0).astype(int)
def strip(n, keep=6, pal=True):
    s = np.array(Image.open(P / f'픽셀랩/{n}.png').convert('RGBA')); q = []
    for i in range(9):
        a = s[:, i * C:i * C + C].copy(); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255
        l, k = nd.label(a[..., 3] > 0, np.ones((3, 3)))
        for j in range(1, k + 1):
            if (l == j).sum() < keep: a[l == j] = 0
        m = a[..., 3] > 0
        if pal: c = a[m][:, :3].astype(int); a[m, :3] = PAL[((c[:, None] - PAL[None]) ** 2).sum(2).argmin(1)]
        q.append(a)
    return q
def mv(a, dx, dy):
    o = np.zeros_like(a); h, w = a.shape[:2]; dx, dy = int(dx), int(dy)
    o[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)] = a[max(0, -dy):h - max(0, dy), max(0, -dx):w - max(0, dx)]; return o
HEAD = (slice(40, 58), slice(38, 72))
def head(a):                                  # 처음 그림의 머리가 어디로 갔나
    t = OUT['nofire'][HEAD].astype(int); best = None
    for dy in range(-6, 9):
        for dx in range(-10, 8):
            q = a[HEAD[0].start + dy:HEAD[0].stop + dy, HEAD[1].start + dx:HEAD[1].stop + dx].astype(int); e = np.abs(q - t).sum()
            if best is None or e < best[0]: best = e, dx, dy
    return best[1:]
def root(a, left):                            # 날개 뿌리: 몸 쪽 끝
    y, x = np.where(a[..., 3] > 0); e = x.max() if left else x.min(); return e, int(round(y[abs(x - e) < 2].mean()))
W = []
for a in strip('wing1'):
    l, k = nd.label(a[..., 3] > 0, np.ones((3, 3))); cx = nd.center_of_mass(l > 0, l, range(1, k + 1)); L, R = np.zeros_like(a), np.zeros_like(a)
    for j, (_, x) in enumerate(cx, 1): (L if x < 56 else R)[l == j] = a[l == j]
    W.append((L, R))
W[0] = OUT['wing_l'], OUT['wing_r']; r0 = root(W[0][0], 1), root(W[0][1], 0)
W = [[mv(q, r0[i][0] - root(q, 1 - i)[0], r0[i][1] - root(q, 1 - i)[1]) for i, q in enumerate(w)] for w in W]
def wings(i, d=(0, 0)): return mv(over(W[i][1], W[i][0]), *d)
walk, atk, F = strip('walk1'), strip('atk3'), strip('fire3', 1, False)
walk[0] = OUT['body']; atk[0] = OUT['nofire']
foot = lambda a: np.where(a[70:, 38:66, 3])[0].max() + 70
for q in (walk, atk): q[:] = [mv(a, 0, 103 - foot(a)) for a in q]   # 가장 낮은 발을 늘 같은 바닥에
def fire(i, at):                              # 불꽃의 오른쪽 끝(원래 자리 x 91, y 58)을 at 으로, 큰 칸에
    o = np.zeros((C2, C2, 4), 'u1'); o[:C, :C] = F[i]; return mv(o, at[0] - 91 + O[0], at[1] - 58 + O[1])
def epx(a):                                   # 도트 모양을 살려 두 배로(Scale2x)
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), 'edge'); e = lambda u, v: (u == v).all(-1); A, B, C_, D = p[:-2, 1:-1], p[1:-1, 2:], p[1:-1, :-2], p[2:, 1:-1]; o = np.repeat(np.repeat(a, 2, 0), 2, 1)
    for (y, x), m, v in (((0, 0), e(C_, A) & ~e(C_, D) & ~e(A, B), A), ((0, 1), e(A, B) & ~e(A, C_) & ~e(B, D), B), ((1, 0), e(D, C_) & ~e(D, B) & ~e(C_, A), C_), ((1, 1), e(B, D) & ~e(B, A) & ~e(D, C_), D)): t = o[y::2, x::2]; t[m] = v[m]
    return o
def lean(a, at, deg=0, z=1):                  # 손끝을 축으로 불을 아래로 기울이고 z 배로 줄인다. 여덟 배로 키워 돌리고 도로 집어 선이 깨지지 않는다
    b = epx(epx(epx(a))); y, x = np.mgrid[:C2, :C2]; px, py = at[0] + O[0], at[1] + O[1]; t = np.deg2rad(deg); dx, dy = (x - px) / z, (y - py) / z
    u = ((px + dx * np.cos(t) - dy * np.sin(t) + .5) * 8).astype(int); w = ((py + dx * np.sin(t) + dy * np.cos(t) + .5) * 8).astype(int); ok = (u >= 0) & (w >= 0) & (u < C2 * 8) & (w < C2 * 8); o = np.zeros_like(a); o[ok] = b[w[ok], u[ok]]; return o
LEAN = {4: (50, .82)}                         # 뿜는 불만. 보스 바로 앞에 붙은 앞줄 용병의 몸에 떨어지는 각도와 길이
def big(a): o = np.zeros((C2, C2, 4), 'u1'); o[O[1]:, O[0]:O[0] + C] = a; return o
sml = lambda a: a[O[1]:, O[0]:O[0] + C]
WALK = [over(wings(w, head(b)), b) for b, w in zip(walk, (0, 1, 2, 2, 1, 1, 0, 0))]
home = 40, 54
IDLE = [over(wings(w), OUT['nofire'], sml(fire(f, home)) if f else OUT['fire']) for w, f in zip((0, 0, 1, 2, 2, 2, 1, 0), (0, 1, 8, 1, 0, 1, 8, 1))]
#        몸, 날개, 불 칸, 불의 오른쪽 끝(112 칸 좌표)
ATK = [(0, 0, None, None), (1, 1, 1, (37, 52)), (2, 2, 1, (37, 50)), (4, 2, 2, (43, 66)), (4, 2, 2, (42, 66)), (3, 0, 4, (26, 61)), (6, 0, 1, (28, 61)), (7, 1, 1, (31, 52))]
A = []
for b, w, f, at in ATK:
    q = [big(wings(w, head(atk[b]))), big(atk[b])]; q.append(lean(fire(f, at), at, *LEAN.get(f, ())) if f is not None else big(OUT['fire'])); A.append(over2 := q[0])
    for a in q[1:]: k = a[..., 3] > 0; over2[k] = a[k]
for n, q in (('', WALK), ('_idle', IDLE), ('_atk', A)): Image.fromarray(np.concatenate(q, 1)).save(GAME / f'walk/b_succubus{n}.png'); print(n, [int((a[..., 3] > 0).sum()) for a in q])
# 땅에서 터지는 불: 사용자가 준 불폭발.gif. 첫 칸은 위의 뿜는 불과 같은 그림(216 칸의 왼쪽 아래 130x74)이라 나머지 여덟 칸만 이펙트로 뺀다. 타격 칸이 끝나면 view.js 의 mon 이 튼다
g = Image.open(P / '불폭발.gif'); B = []
for i in range(g.n_frames): g.seek(i); B.append(np.array(g.convert('RGBA')))
t = lean(fire(4, (26, 61)), (26, 61), *LEAN[4])[142:, :130]; k = t[..., 3] > 0; assert (k == (B[0][..., 3] > 0)).all() and abs(t[k].astype(int) - B[0][k]).max() < 9
Image.fromarray(np.concatenate(B[1:], 1)).save(GAME / 'fx/b_succubus_atk.png')
Image.fromarray(WALK[0][40:104, 12:100]).save(GAME / 'figma/b_succubus.png')
print('발', [int(foot(b)) for b in walk[:8]], '빈 옆', int(min(np.where(a[..., 3])[1].min() for a in A))); print('머리', [head(b) for b in walk[:8]], [head(atk[b]) for b, *_ in ATK])

# 보기: 게임과 같은 빠르기(대기 .55, 걷기 .8바퀴/초, 공격 .72초)와 세 배 느린 공격
def cells(n): i = Image.open(GAME / f'walk/b_succubus{n}.png'); c = i.height; return [i.crop((k * c, 0, k * c + c, c)) for k in range(8)]
w, d, k = cells(''), cells('_idle'), cells('_atk'); G = (150, 190, 140, 255)
def swing(t): return d[int(t * .55 * 8) % 8] if t < 0 else k[min(4, 1 + int(t / .48 * 6))] if t < .48 else k[5] if t < .612 else k[6] if t < .672 else k[7] if t < .72 else d[int((t - .72) * .55 * 8) % 8]
R = []
for f in range(125):
    t = f * .04; B = Image.new('RGBA', (470, 190), G)
    for q, x, y in ((d[int(t * .55 * 8) % 8], 50, 90), (w[int(t * .8 * 8) % 8], 165, 90), (swing(t % 1.67 - .5), 355, 90), (swing((t % 5) / 3 - .3), 355, 185)): B.alpha_composite(q, (x - q.width // 2, y + 8 - q.height)) if y + 8 >= q.height else B.alpha_composite(q.crop((0, q.height - y - 8, q.width, q.height)), (x - q.width // 2, 0))
    R.append(B.resize((1410, 570), 0).convert('RGB'))
p = R[0].quantize(200);
m = Image.new('RGB', (1410, 570 * 3)); [m.paste(R[j], (0, 570 * i)) for i, j in enumerate((0, 30, 70))]; p = m.quantize(200)
[r.quantize(palette=p, dither=0) for r in R][0].save(P / '보기.gif', save_all=True, append_images=[r.quantize(palette=p, dither=0) for r in R[1:]], duration=40, loop=0)
