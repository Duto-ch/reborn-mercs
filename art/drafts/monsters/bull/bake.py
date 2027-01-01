"""사용자가 준 2장 보스(황소 해골을 쓴 족장). python3 art/drafts/monsters/bull/bake.py → tools/sprites.py → tools/atlas.py
받은 것은 72도트 칸 아홉(첫 칸은 선 자세). 오른쪽을 보고 있어 뒤집고 크기와 색은 그대로 둔다."""
import pathlib
from PIL import Image, ImageOps
H = pathlib.Path(__file__).parent; G = H.parents[3]; C = 72
def cut(n): im = Image.open(H / f'받은것/{n}.png').convert('RGBA'); return [ImageOps.mirror(im.crop((i % 3 * C, i // 3 * C, i % 3 * C + C, i // 3 * C + C))) for i in range(9)]
W, A = cut('걷기'), cut('공격'); b = W[0].getbbox(); dx, dy = (C - b[2] + b[0]) // 2 - b[0], C - 8 - b[3]
W[0].crop(b).save(G / 'art/figma/b_bull.png')
for n, F in (('b_bull', W[1:]), ('b_bull_atk', [A[i] for i in (0, 1, 2, 3, 5, 8, 7, 0)])):   # 공격: 준비 넷, 타격 하나, 거두기 둘
    o = Image.new('RGBA', (C * 8, C))
    for i, f in enumerate(F):
        q = f.getbbox(); assert q[0] + dx >= 0 and q[2] + dx <= C and q[1] + dy >= 0, (n, i, q); o.paste(f.crop(q), (i * C + q[0] + dx, q[1] + dy))
    o.save(G / f'art/walk/{n}.png')
