"""받은 PSD를 부위로 나눠 112도트 칸(발밑 8도트 비움)에 놓는다. 반투명은 켜거나 끄고, 왼쪽 날개 레이어에 섞인 오른쪽 날개 조각은 제자리로. python3 parts.py → 이 폴더의 body·wing_l·wing_r·flat.png"""
import pathlib, numpy as np
from psd_tools import PSDImage
from PIL import Image
from scipy import ndimage as nd
P = pathlib.Path(__file__).resolve().parent; S = 112; DX, DY = 12, 40
L = {}
for l in PSDImage.open(P / '서큐버스.psd'):
    c = Image.new('RGBA', (S, S)); c.paste(l.topil().convert('RGBA'), (l.left + DX, l.top + DY)); a = np.array(c); a[a[..., 3] < 128] = 0; a[a[..., 3] > 0, 3] = 255; L[l.name] = a
wr, wl, tail, body, fire = (L['레이어 ' + k] for k in '54613')
lab, n = nd.label(wl[..., 3] > 0, np.ones((3, 3))); big = 1 + int(np.argmax([(lab == i).sum() for i in range(1, n + 1)])); m = (lab > 0) & (lab != big)
wr[m] = wl[m]; wl[m] = 0
def over(*q):
    o = np.zeros((S, S, 4), 'u1')
    for a in q: k = a[..., 3] > 0; o[k] = a[k]
    return o
OUT = dict(body=over(tail, body, fire), nofire=over(tail, body), fire=fire, wing_l=wl, wing_r=wr, wings=over(wr, wl), flat=over(wr, wl, tail, body, fire))
if __name__ == '__main__':
    for k, a in OUT.items(): Image.fromarray(a).save(P / f'{k}.png'); print(k, Image.fromarray(a).getbbox())
