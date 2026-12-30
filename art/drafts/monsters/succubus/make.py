"""서큐버스 보스 원본 시안 카드. 배경을 떼고 perfect-pixel로 격자를 맞춰 지금 보스 옆에 놓는다. python3 make.py → card_*.png
원본은 피그마 generate_image(gown_gpt: gpt-image-2.5-sunburst, suit_gemini: gemini-3.1-flash-image, jacket_gpt: gpt-image-2.5-flare). 지시문은 prompt.txt"""
from PIL import Image
from scipy import ndimage
import numpy as np, json, pathlib
from perfect_pixel import get_perfect_pixel
H = pathlib.Path(__file__).resolve().parent; G = H.parents[3]
def load(n, flip=0):
    a = np.array(Image.open(H / f'{n}.png').convert('RGBA')); rgb, al = a[..., :3].copy(), a[..., 3]
    if al.min() < 200: m = al > 200   # 투명 배경
    else:
        d = np.abs(rgb.astype(int) - np.median(rgb[:8].reshape(-1, 3), 0)).max(2) < 14; lb, k = ndimage.label(d); e = np.unique(np.concatenate([lb[0], lb[-1], lb[:, 0], lb[:, -1]])); m = ~np.isin(lb, e[e > 0])
        sz = ndimage.sum(d, lb, range(k + 1)); m &= ~np.isin(lb, [i for i in range(1, k + 1) if sz[i] > 250])   # 팔과 꼬리 사이로 보이는 배경
    lb, k = ndimage.label(m); sz = ndimage.sum(m, lb, range(k + 1)); m &= np.isin(lb, [i for i in range(1, k + 1) if sz[i] > 400])
    rgb[~m] = (255, 0, 255); _, _, o = get_perfect_pixel(rgb, sample_method='majority', refine_intensity=.3, fix_square=False); o = np.asarray(o).astype(np.uint8)
    on = ~((o[..., 0] > 200) & (o[..., 1] < 70) & (o[..., 2] > 200))
    v = o.astype(int); f = on & ndimage.binary_dilation(~on, iterations=2) & (np.minimum(v[..., 0], v[..., 2]) - v[..., 1] > 55); o[f] = (43, 29, 47)   # 배경색이 섞인 가장자리는 외곽선 색으로
    ys, xs = np.where(on); o = np.dstack([o, on * np.uint8(255)])[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return Image.fromarray(o[:, ::-1] if flip else o)
A = json.loads((G / 'site/art/art.json').read_text())['fr']; P = [Image.open(G / f'site/art/a{i}.webp').convert('RGBA') for i in range(3)]
def boss(k, s): f = A['m/' + k]; b = P[f[0]].crop((f[1], f[2], f[1] + f[3], f[2] + f[4])); return b.resize((b.width * s, b.height * s), 0)
BG = (235, 224, 203, 255)
if __name__ == '__main__':
    W = Image.new('RGBA', (750, 600), BG)
    for i, k in enumerate(['b_demon', 'b_lich', 'b_lava', 'b_treant']): b = boss(k, 3); W.alpha_composite(b, (i % 2 * 375 + (375 - b.width) // 2, i // 2 * 300 + 280 - b.height))
    W.save(H / 'card_now.png')
    for c, (n, fl) in dict(a=('gown_gpt', 0), b=('suit_gemini', 1), c=('jacket_gpt', 0)).items():
        o = load(n, fl); o.save(H / f'{n}_격자.png'); k = max(1, 570 // o.height); big = o.resize((o.width * k, o.height * k), 0) if o.height * k > 480 else o.resize((round(o.width * 560 / o.height),) + (560,), 0)
        W = Image.new('RGBA', (750, 600), BG); W.alpha_composite(big, (max(8, (500 - big.width) // 2), 585 - big.height))
        for i, q in enumerate(['b_demon', 'b_lich']): b = boss(q, 2); W.alpha_composite(b, (625 - b.width // 2, 290 + i * 295 - b.height))
        W.save(H / f'card_{c}.png'); print(c, o.size, k)
