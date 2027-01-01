"""묘지의 귀신: 사용자가 고른 이동 A와 공격 A를 게임 칸으로. python3 art/drafts/monsters/ghostlady/bake.py → tools/sprites.py → tools/atlas.py
공격 6번 칸은 때린 뒤 팔이 적 반대쪽으로 나가 있어, 그 팔만 떼어 왼쪽으로 뒤집어 붙인다. 나머지는 픽셀랩이 준 그대로."""
import pathlib
from PIL import Image
H = pathlib.Path(__file__).parent; G = H.parents[3]; C = 56; INK = (0, 0, 0, 255)
cut = lambda n, k: Image.open(H / f'뽑은것/{n}_{k}.png').convert('RGBA')
def turn(im):
    arm = {}
    for y in range(31, 44):
        for x in range(29 if y < 37 else 35, C):
            p = im.getpixel((x, y))
            if p[3]: arm[49 - x, y] = p; im.putpixel((x, y), (0, 0, 0, 0))
    for y in range(32, 36): im.putpixel((29, y), INK)   # 팔을 뗀 어깨선
    for (x, y), p in arm.items(): im.putpixel((x, y), p)
    return im
base = cut('이동_a', 0); base.crop(base.getbbox()).save(G / 'art/figma/wraith.png')
for name, F in (('wraith', [cut('이동_a', k) for k in range(8)]), ('wraith_atk', [turn(cut('공격_a', k)) if k == 6 else cut('공격_a', k) for k in range(8)])):
    o = Image.new('RGBA', (C * 8, C)); [o.paste(f, (k * C, 0)) for k, f in enumerate(F)]; o.save(G / f'art/walk/{name}.png')
