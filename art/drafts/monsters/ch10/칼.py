"""사용자가 준 칼(배경이 깔린 15x16)을 떼어 해골 병사의 앞손에 쥐여 준다. python3 칼.py → 칼_도트.png, 해골_칼.png(선 자세, 걷기 여덟 칸)"""
import pathlib
import numpy as np
from PIL import Image, ImageOps
H = pathlib.Path(__file__).parent; G = H.parents[3]; C = 56
def sword():
    q = np.array(Image.open(H / '받은것/해골병사_칼.png').convert('RGBA')); bg = q[0, 0, :3].astype(int)
    d = np.abs(q[..., :3].astype(int) - bg).sum(-1); on = d > 34
    o = np.zeros((18, 17, 4), 'uint8'); o[1:17, 1:16][on] = q[on]; m = o[..., 3] > 0; e = np.zeros_like(m)
    e[1:] |= m[:-1]; e[:-1] |= m[1:]; e[:, 1:] |= m[:, :-1]; e[:, :-1] |= m[:, 1:]; o[e & ~m] = (0, 0, 0, 255)   # 해골과 같은 까만 윤곽
    return ImageOps.mirror(Image.fromarray(o))   # 왼쪽(적)으로 뻗게
GRIP = (13, 14); HAND = [(23, 42), (23, 42), (24, 42), (25, 41), (25, 41), (24, 42), (24, 42), (23, 41), (23, 42)]   # 쥐는 곳과, 선 자세와 걷기 여덟 칸의 앞손. 손이 몸에 가린 칸은 앞뒤 칸에서 이어지게
def hold(im, hand, off=(0, 0)):   # 칼은 몸 뒤에. 손과 몸이 자루를 덮는다
    o = Image.new('RGBA', im.size); o.paste(sword(), (hand[0] - GRIP[0] + off[0], hand[1] - GRIP[1] + off[1])); o.alpha_composite(im); return o
def frames():
    b = Image.open(H / '맨손/skeleton.png').convert('RGBA'); w = Image.open(H / '맨손/걷기.png').convert('RGBA'); f = Image.new('RGBA', (C, C)); f.paste(b, ((C - b.width) // 2, C - 6 - b.height))
    return [hold(x, h) for x, h in zip([f] + [w.crop((k * C, 0, k * C + C, C)) for k in range(8)], HAND)]
if __name__ == '__main__':
    sword().save(H / '칼_도트.png'); F = frames(); o = Image.new('RGBA', (C * 9, C)); [o.paste(f, (i * C, 0)) for i, f in enumerate(F)]; o.save(H / '해골_칼.png')
