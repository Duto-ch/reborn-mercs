"""7장 공중 정원의 물줄기가 흐르게: 배경(site/bg/sky.webp)의 폭포 자리에만 얹을 24장짜리 띠를 굽는다 → site/bg/sky_water.webp. backgrounds.py 다음에 python3 tools/water.py. 장수와 자리는 view.js의 FLOW와 같아야 한다
색은 폭포마다 제 색에서 밝게, 어둡게만 바꾸고 결은 세로로만 내린다. 한 바퀴(24장)가 끝나면 처음과 이어진다."""
from PIL import Image
import numpy as np
from scipy.ndimage import binary_closing
from paths import G
N, Y, H = 24, 40, 112   # 장수, 띠가 시작하는 줄, 띠의 높이
im = np.array(Image.open(G / 'site/bg/sky.webp').convert('RGB')).astype(np.float32); W = im.shape[1]
# x0, x1, 위, 아래, 한 장에 내려가는 도트, 결의 세기(먼 것일수록 느리고 옅게)
FALLS = [(51, 55, 48, 77, 1, .4), (59, 65, 45, 104, 2, .5), (66, 72, 72, 104, 1, .25), (103, 113, 46, 126, 2, .6), (138, 140, 95, 109, 1, .4), (153, 157, 82, 114, 2, .55), (173, 174, 62, 92, 1, .45), (188, 190, 63, 96, 1, .5), (230, 237, 91, 134, 2, .7), (316, 327, 102, 149, 3, .8), (344, 354, 102, 148, 3, .8), (381, 387, 102, 144, 3, .8)]
out = np.zeros((N, H, W, 4), np.float32)
for i, (x0, x1, y0, y1, st, k) in enumerate(FALLS):
    r = np.random.default_rng(40 + i); w, h, P = x1 - x0, y1 - y0, N * st; xs = np.arange(x0, x1) % W; a = im[y0:y1, xs]; on = np.pad(a[..., 2] >= 215, 2, mode='edge'); on = binary_closing(on, np.ones((3, 3)))[2:-2, 2:-2]
    if i == 1: on[30:46, :4] = 0   # 앞을 지나는 다리
    base = a.copy()
    for y in range(h):   # 그림에 박힌 결을 지우고 바탕색만 남긴다
        t, b = max(0, y - 9), min(h, y + 10)
        for x in range(w):
            q = a[t:b, max(0, x - 1):x + 2].reshape(-1, 3)[on[t:b, max(0, x - 1):x + 2].ravel()]
            if len(q): base[y, x] = np.median(q, 0)
    tr = np.zeros((P, w), int)   # 결: 1 짙은 골, 2 밝은 결, 3 흰 물머리
    for _ in range(max(2, round(P * w / 27))):
        c, y, n, d = int(r.integers(w)), int(r.integers(P)), int(r.integers(5, 13)), 1 if w < 4 else int(r.choice([1, 1, 2])); lite = r.random() < .62
        for j in range(n): tr[(y + j) % P, c:c + d] = (3 if j >= n - 2 else 2) if lite else 1
    for f in range(N):
        v = tr[(np.arange(h) - f * st) % P]; c = base.copy()
        for q, to, m in ((1, (40, 150, 235), .45 * k), (2, (236, 250, 255), .55 * k), (3, (255, 255, 255), .95 * k)): c[v == q] = c[v == q] * (1 - m) + np.array(to) * m
        m = on.copy(); m[:2] = 0; o = out[f, y0 - Y:y1 - Y]; o[:, xs, :3] = np.where(m[..., None], c, o[:, xs, :3]); o[:, xs, 3] = np.where(m, 255, o[:, xs, 3])
    for _ in range(w if w > 3 else 0):   # 구름에 닿는 자리의 물보라: 떠올랐다 사라진다
        px, ph, vx, up = r.uniform(x0 - 1, x1), int(r.integers(N)), r.uniform(-2.5, 2.5), r.uniform(3, 7)
        for f in range(N):
            t = ((f + ph) % N) / N; X, Yy = round(px + vx * t), round(y1 - 1 - Y - up * t); s = 2 if t < .5 else 1
            for q in range(s): 
                for z in range(s):
                    if 0 <= Yy - z < H: out[f, Yy - z, (X + q) % W] = (246, 252, 255, 255)
o = out.reshape(-1, W, 4).round().astype(np.uint8); o[o[..., 3] == 0] = 0
Image.fromarray(o).save(G / 'site/bg/sky_water.webp', lossless=True, quality=100, method=6); print(o.shape, (G / 'site/bg/sky_water.webp').stat().st_size // 1024, 'KB')
