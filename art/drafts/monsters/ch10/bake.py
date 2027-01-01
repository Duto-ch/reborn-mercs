"""사용자가 준 해골 병사와 태엽 기사(10장에 쓸 몬스터). python3 art/drafts/monsters/ch10/bake.py → tools/sprites.py → tools/atlas.py
받은 것은 3x3 아홉 칸: 첫 칸은 선 자세, 2~9번이 걷기 한 바퀴. 오른쪽을 보고 있어 뒤집고, 크기와 색은 그대로 둔다.
공격은 픽셀랩이 준 것에서 사용자가 고른 해골 맨손 B와 기사 A(공격/). 해골에게 칼을 쥐여 본 것은 칼.py에 남겨 두었고 게임에는 쓰지 않는다."""
import pathlib
from PIL import Image, ImageOps
H = pathlib.Path(__file__).parent; G = H.parents[3]
for src, k, c in (('해골병사', 'skeleton', 56), ('태엽기사', 'clockwork', 72)):   # c: 게임의 칸. 발밑을 56은 6, 72는 8도트 띄운다(atlas.py)
    im = Image.open(H / f'받은것/{src}.png').convert('RGBA'); s = im.width // 3
    F = [ImageOps.mirror(im.crop((i % 3 * s, i // 3 * s, i % 3 * s + s, i // 3 * s + s))) for i in range(9)]; b = F[0].getbbox()
    F[0].crop(b).save(G / f'art/figma/{k}.png'); o = Image.new('RGBA', (c * 8, c)); dx, dy = (c - b[2] + b[0]) // 2 - b[0], c - (8 if c > 56 else 6) - b[3]
    for i, f in enumerate(F[1:]):
        q = f.getbbox(); assert q[3] == b[3] and 0 <= q[0] + dx and q[2] + dx <= c; o.paste(f.crop(q), (i * c + q[0] + dx, q[1] + dy))
    o.save(G / f'art/walk/{k}.png')
ATK = {'skeleton': ('해골_b', 56, (0, 1, 2, 2, 3, 4, 6, 7)), 'clockwork': ('기사_a', 72, (0, 1, 2, 2, 3, 4, 5, 6))}   # 게임의 칸: 준비 넷, 타격 하나(다섯째), 거두기 둘
for k, (n, c, F) in ATK.items():
    o = Image.new('RGBA', (c * 8, c))
    for i, f in enumerate(F): o.paste(Image.open(H / f'공격/{n}_{f}.png').convert('RGBA'), (i * c, 0))
    o.save(G / f'art/walk/{k}_atk.png')
