"""사용자가 고친 용병 PSD를 게임 그림으로 만든다. python3 tools/mercs.py → art/mercs/ (그다음 tools/atlas.py)
RTD의 칸마다 예전 몸의 몇째 줄이 어디로 밀렸는지 찾아 새 몸에 똑같이 입힌다. 몸이 아닌 것(마법 고리, 반짝임, 활시위)은 그대로 얹고, 깜빡임은 새 눈에 옮긴다.
OLD와 NEW를 견주어 바뀐 용병만 만든다. 필요: pip install psd-tools, sh tools/sources.sh"""
import json, sys, warnings; warnings.simplefilter('ignore')
import numpy as np, scipy.ndimage as nd
from PIL import Image
from psd_tools import PSDImage
from paths import G, RTD
OLD, NEW = (G / 'art/drafts/mercs_psd' / f for f in ('mercs_70.psd', 'mercs_70_v2.psd'))
CU = RTD / 'public/assets/custom'; man = json.load(open(CU / 'manifest.json'))['sprites']
ID = {v[0]: k for k, v in json.loads((G / 'art/names.json').read_text()).items()}
BOW = {c['id']: c['style'] == 'bow' for c in json.load(open(G / 'build/roster.json'))['ROSTER']}
N, CX, CY = 64, 32, 44; OUT = G / 'art/mercs'; PAD = 9; INK = (0x2b, 0x1d, 0x2f)
op = lambda q: q[..., 3] > 0
def clean(im):
    q = np.array(im.convert('RGBA')); on = q[..., 3] >= 128; q[on, 3] = 255; q[~on] = 0; return q
def read(p):   # 이름 → {레이어: (왼쪽, 위, 그림)}. 게임은 왼쪽을 보므로 좌우를 뒤집고 x도 뒤집은 자리로 센다
    o = {}
    for g in PSDImage.open(p):
        if not g.is_group(): continue
        o[ID[g.name]] = r = {}
        for l in g:
            if not l.has_pixels(): continue
            q = clean(l.topil()); ys, xs = np.where(op(q))
            if '무기' in l.name:   # 멀리 떨어진 점은 잘못 찍힌 것이라 버린다
                lb, n = nd.label(nd.binary_dilation(op(q), np.ones((3, 3)), 2)); q[lb != 1 + np.argmax(nd.sum(op(q), lb, range(1, n + 1)))] = 0
                ys, xs = np.where(op(q))
            q = q[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; x, y = l.left + xs.min(), l.top + ys.min()
            r[l.name.split(' ', 1)[1]] = (-(x + q.shape[1]), int(y), q[:, ::-1].copy())
    return o
def put(c, L, ox, oy):
    x, y, q = L; x += ox; y += oy; m = op(q); c[y:y + q.shape[0], x:x + q.shape[1]][m] = q[m]; return c
blank = lambda: np.zeros((N, N, 4), np.uint8)
def frames(i):
    m = man['char_' + i]; s = Image.open(CU / m['file']).convert('RGBA'); H = s.height; px = m.get('pivotX', 28); a = m['animations']
    foot = int(np.where(op(np.array(s.crop((0, 0, 56, H)))).any(1))[0].max()) + 1; o = {}
    for k in sorted(set(a['idle']['frames'] + a['attack']['frames'])):
        q = np.array(s.crop((k * 56, 0, k * 56 + 56, H))); q[~op(q)] = 0; c = blank(); X, Y = CX - px, CY - foot
        y0, x0 = max(0, Y), max(0, X); c[y0:Y + H, x0:X + 56] = q[y0 - Y:N - Y, x0 - X:N - X]; o[k] = c
    return o, s, px, foot, a
SY, DX = np.meshgrid(np.arange(-6, 7), np.arange(-PAD, PAD + 1), indexing='ij'); SY, DX = SY.ravel(), DX.ravel()
JUMP = .55 * (np.abs(SY[:, None] - SY) + np.abs(DX[:, None] - DX)); HOME = .02 * (np.abs(SY) + np.abs(DX))
def fit(t, body, skip):
    """칸 t의 줄마다 몸의 어느 줄(y+sy)이 얼마나(dx) 밀려 왔나. 이웃 줄과 다르게 움직일수록 값을 물린다"""
    ys = np.where(op(t).any(1))[0]; C = []
    B = np.stack([np.roll(body, d, 1) for d in range(-PAD, PAD + 1)]); Bo = op(B)
    for y in range(ys.min(), ys.max() + 1):
        r, ok = t[y], ~skip[y]; S = np.clip(y + SY, 0, N - 1); b, o = B[DX + PAD, S], Bo[DX + PAD, S]
        c = 2. * (o & (b != r).any(-1) & ok).sum(1) + (~o & op(r) & ok).sum(1); c[(y + SY < 0) | (y + SY >= N)] = 99
        C.append(c)
    D = C[0] + HOME; P = []
    for c in C[1:]:
        z = D[:, None] + JUMP; k = z.argmin(0); P.append(k); D = z.min(0) + c + HOME
    j = int(D.argmin()); J = [j]
    for k in P[::-1]: j = int(k[j]); J.append(j)
    return {int(y): (int(SY[j]), int(DX[j])) for y, j in zip(range(ys.min(), ys.max() + 1), J[::-1])}
def warp(M, body):
    o = blank(); a, b = min(M), max(M)
    for y in range(N):
        s, d = M[min(max(y, a), b)]
        if 0 <= y + s < N: o[y] = np.roll(body[y + s], d, 0)
    return o
def rigid(t, L, ox, oy):   # 방패는 통째로 움직인다
    best = None
    for dy in range(-5, 6):
        for dx in range(-8, 9):
            c = put(blank(), L, ox + dx, oy + dy); m = op(c); s = (int((c[m] != t[m]).any(-1).sum()), abs(dx) + abs(dy))
            if best is None or s < best[0]: best = (s, dx, dy)
    return best[1:]
dark = lambda p: p[3] and int(p[:3].sum()) < 260
def eyes(b, near):
    """세로 두 도트(진한 것 위, 색 아래)인 눈 한 쌍. 예전 눈에서 가까운 것"""
    c = [(x, y) for y in range(1, N - 1) for x in range(1, N - 1) if dark(b[y, x]) and op(b[y + 1, x]) and int(b[y + 1, x, :3].sum()) != int(b[y, x, :3].sum()) and any(int(b[y, x + s, :3].sum()) > 380 for s in (-1, 1))]
    best = None
    for p in c:
        for q in c:
            if p[1] == q[1] and abs((q[0] - p[0]) - (near[1][0] - near[0][0])) <= 1:
                s = sum(abs(a - b) for u, v in zip((p, q), near) for a, b in zip(u, v))
                if best is None or s < best[0]: best = (s, [p, q])
    return best[1] if best and best[0] <= 8 else None
def one(j):
    i, a, b = j; log = None
    same = lambda n: n in a and n in b and a[n][:2] == b[n][:2] and np.array_equal(a[n][2], b[n][2])
    bn = [n for n in {**a, **b} if '무기' not in n]; wn = [n for n in {**a, **b} if '무기' in n]
    if all(map(same, bn + wn)): return
    F, sheet, px, foot, an = frames(i); e = {}
    x, y, q = a['몸']; h, w = q.shape[:2]; m = op(q); I = {F[k].tobytes(): F[k] for k in an['idle']['frames']}.values()   # PSD의 몸이 칸의 어디인지
    miss, ox, oy = min((int((t[v:v + h, u:u + w][m] != q[m]).any(-1).sum()), u - x, v - y) for t in I for v in range(N - h) for u in range(N - w))
    assert miss <= (56 if "방패" in a else 24), (i, 'PSD의 몸과 칸이 다르다', miss)
    if not all(map(same, bn)):
        ob, nb = put(blank(), a['몸'], ox, oy), put(blank(), b['몸'], ox, oy); new = {}; nosp = '반짝임' in a and '반짝임' not in b
        T = {k: (rigid(t, a['방패'], ox, oy) if '방패' in a else None) for k, t in F.items()}; U = {}; R = {}
        for k, t in F.items():
            key = t.tobytes()
            if key in U: R[k] = R[U[key]]; continue
            U[key] = k; z = blank(); sk = np.zeros((N, N), bool)
            if T[k]: put(z, a['방패'], ox + T[k][0], oy + T[k][1]); sk = op(z)
            M = fit(t, ob, sk); w = warp(M, ob); w[op(z)] = z[op(z)]; d = (w != t).any(-1)
            R[k] = (M, d & op(t), t)
        # 예전 눈: 깜빡이는 칸에서 몸 안쪽만 네 도트 바뀐 자리
        eye = None
        for k in an['idle']['frames']:
            M, d, t = R[k]; w = warp(M, ob); c = [(x - M[y][1], y + M[y][0]) for y, x in zip(*np.where(d & op(w))) if y in M]; c = [(x, y) for x, y in c if (x, y + 1) in c]
            if len(c) == 2 and c[0][1] == c[1][1]: eye = sorted(c); break
        ne = eyes(nb, eye) if eye else None
        for k, (M, d, t) in R.items():
            w = warp(M, nb); old = warp(M, ob); res = d.copy(); shut = False
            if eye:
                for y, x in zip(*np.where(d & op(old))):
                    q = (x - M[y][1], y + M[y][0]) if y in M else None
                    if q and (q in eye or (q[0], q[1] - 1) in eye): res[y, x] = False; shut = True
            if shut and ne:
                for x, y in ne:
                    hit = [(Y, x + D) for Y, (s, D) in M.items() if Y + s in (y, y + 1)]
                    side = nb[y, x - 1] if int(nb[y, x - 1, :3].sum()) > int(nb[y, x + 1, :3].sum()) else nb[y, x + 1]
                    for Y, X in hit: w[Y, X] = side if Y + M[Y][0] == y else (*INK, 255)
            if T[k] and '방패' in b: put(w, b['방패'], ox + T[k][0], oy + T[k][1])
            if nosp and k in an['idle']['frames']: res[:] = False
            # 어두운 몇 도트는 예전 몸이 눌린 자국이라 버린다. 궁수의 화살 테두리는 밝은 도트에 붙어 있을 때 남긴다
            lit = res & (t[..., :3].max(-1) >= 200) & (op(old) | (t[..., :3].sum(-1) >= 200)); near = lit.copy()
            for ax, d1 in ((0, 1), (0, -1), (1, 1), (1, -1)): near |= np.roll(lit, d1, ax)
            for ax, d1 in ((0, 1), (0, -1)): near |= np.roll(near, d1, ax)
            res &= near if BOW[i] else lit
            w[res] = t[res]; new[k] = w
        n = max(new) + 1; o = np.zeros((sheet.height + 4, n * 56, 4), np.uint8); X, Y = CX - px, CY - foot
        for k, w in new.items():
            h = o.shape[0]; cell = w[max(0, Y):Y + h, max(0, X):X + 56]; o[max(0, -Y):max(0, -Y) + cell.shape[0], k * 56 + max(0, -X):k * 56 + max(0, -X) + cell.shape[1]] = cell
            assert op(cell).sum() == op(w).sum(), (i, k, '칸 밖으로 나감')
        Image.fromarray(o).save(OUT / f'{i}.png'); e.update(px=px, foot=foot); log = (i, '눈', eye, ne)
    if not all(map(same, wn)):
        rig = man['char_' + i]['rig']; q0 = a['무기'][2]; W = Image.open(CU / man[rig['weapon']]['file']).convert('RGBA').getbbox(); pv = (rig['pivot'][0] - W[0], rig['pivot'][1] - W[1])   # 그림 둘레의 빈 칸을 뺀 쥐는 곳
        L = sorted((b[n] for n in b if '무기' in n), key=lambda l: l[0])   # 뒤집었으니 왼쪽이 원래 오른쪽 = 주무기
        for j, (x, y, q) in enumerate(L):
            # PSD에는 무기가 손이 아니라 칸 가운데에 놓여 있다. 손잡이 끝(뒤집은 그림의 오른쪽 아래)에서 잰 거리를 지킨다
            p = [pv[0] - q0.shape[1] + q.shape[1], pv[1] - q0.shape[0] + q.shape[0]]
            if j: p[0] = q.shape[1] - p[0]
            Image.fromarray(q).save(OUT / f'{i}_w{"2" if j else ""}.png'); e['wq' if j else 'wp'] = [round(float(v), 2) for v in p]
    return i, e, log
def main():
    from multiprocessing import Pool
    A, B = read(OLD), read(NEW); OUT.mkdir(exist_ok=True)
    with Pool(4) as p: R = [r for r in p.map(one, [(i, A[i], B[i]) for i in A], 1) if r]
    (OUT / 'mercs.json').write_text(json.dumps({i: e for i, e, _ in R}, indent=1, sort_keys=True) + '\n'); print(len(R), '명', *[l for *_, l in R if l and not l[3]], sep='\n')
if __name__ == '__main__': main()
