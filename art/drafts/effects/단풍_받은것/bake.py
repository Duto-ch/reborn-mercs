"""사용자가 준 날리는 단풍(pvfx falling-leaves, 128x128 이어지는 타일 96장)을 site/bg/leaves.webp로 옮긴다.
잎이 크다고 해서 잎마다 제자리에서 K배로 줄인다(수와 움직임은 그대로, 도트 한 칸 크기도 그대로)."""
from pathlib import Path
from collections import Counter
from PIL import Image
from scipy import ndimage
import numpy as np
K, T, P = .68, 128, 24
D = Path(__file__).resolve().parent; s = np.array(Image.open(D / 'sprite-sheet.png').convert('RGBA')); assert s.shape == (1536, 1024, 4)
o = np.zeros_like(s); big = 0
for i in range(96):
    Y, X = i // 8 * T, i % 8 * T; f = np.pad(s[Y:Y + T, X:X + T], ((P, P), (P, P), (0, 0)), 'wrap')   # 가장자리에 걸친 잎도 통째로 줄인다
    lb, n = ndimage.label(f[..., 3] > 60, np.ones((3, 3)))
    for k, (a, b) in enumerate(ndimage.find_objects(lb), 1):
        cy, cx = (a.start + a.stop) / 2 - P, (b.start + b.stop) / 2 - P
        if not (0 <= cy < T and 0 <= cx < T): continue
        q, on = f[a, b], lb[a, b] == k; h, w = on.shape; H, W = max(1, round(h * K)), max(1, round(w * K)); y0, x0 = round(cy - H / 2), round(cx - W / 2); big = max(big, H, W)
        for y in range(H):
            for x in range(W):
                r = slice(y * h // H, max(y * h // H + 1, -(-(y + 1) * h // H))), slice(x * w // W, max(x * w // W + 1, -(-(x + 1) * w // W))); m = on[r]
                if m.mean() >= .4: o[Y + (y0 + y) % T, X + (x0 + x) % T] = Counter(map(tuple, q[r][m])).most_common(1)[0][0]
o = o.reshape(12, T, 8, T, 4)[:, :, :, ::-1].reshape(1536, 1024, 4)   # 오른쪽에서 왼쪽으로 날리게 타일마다 좌우로 뒤집는다
f = D.parents[3] / 'site/bg/leaves.webp'; Image.fromarray(o).save(f, lossless=True, method=6); print(f.stat().st_size // 1024, 'KB, 가장 긴 잎', big, '칸, 덮는 비율', round((s[..., 3] > 60).mean(), 4), '→', round((o[..., 3] > 0).mean(), 4))
