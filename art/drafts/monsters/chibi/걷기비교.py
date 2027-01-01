"""걷기 비교 그림: 바닥은 오른쪽으로 흐르고 고블린은 제자리에서 왼쪽으로 걷는다. python3 걷기비교.py → 걷기_*.webp"""
from PIL import Image
exec(open('scene.py').read().split('for s, nm')[0])
now = Image.open('../../../walk/goblin.png').convert('RGBA')
S = dict(now=[now.crop((k * 56, 0, k * 56 + 56, 50)) for k in range(8)], **{k: [Image.open(f'걷기/{d}/{i}.png').convert('RGBA').crop((0, 0, 32, 29)) for i in range(8)] for k, d in (('a', '글'), ('b', '뼈대'), ('c', '손질'))})
for k, F in S.items():
    O = []
    for i, f in enumerate(F):
        im = Image.new('RGBA', (80, 44), (126, 168, 150, 255)); q = ImageDraw.Draw(im); q.rectangle((0, 34, 80, 44), fill=(96, 150, 70)); o = (0, 1, 2, 4, 5, 6, 7, 9)[i]
        for x in range(-10, 90, 10): q.line((x + o, 36, x + o + 3, 36), fill=(70, 120, 58)); q.line((x + o + 5, 41, x + o + 7, 41), fill=(70, 120, 58))
        merc(im, '리켈트', 12, 39); im.alpha_composite(f, (54 - f.width // 2, 39 - f.height)); O.append(im.convert('RGB').resize((800, 440), 0))
    O[0].save(f'걷기_{k}.webp', save_all=True, append_images=O[1:], duration=110, loop=0, lossless=True)
