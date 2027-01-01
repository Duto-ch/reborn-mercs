"""공격 비교 그림: 게임처럼 준비를 길게, 타격은 빠르게. python3 공격비교.py → 공격_*.webp"""
from PIL import Image
exec(open('scene.py').read().split('for s, nm')[0])
now = Image.open('../../../walk/goblin_atk.png').convert('RGBA'); w = now.width // 8
S = dict(now=[now.crop((k * w, 0, k * w + w, now.height - 6)) for k in range(8)], **{k: [Image.open(f'공격/{d}/{i}.png').convert('RGBA').crop((0, 0, 40, 37)) for i in range(8)] for k, d in (('a', '글'), ('b', '뼈대'), ('c', '손질'))})
for k, F in S.items():
    O = []
    for f in F:
        im = Image.new('RGBA', (80, 50), (126, 168, 150, 255)); q = ImageDraw.Draw(im); q.rectangle((0, 40, 80, 50), fill=(96, 150, 70))
        b = g('리켈트 몸'); im.alpha_composite(b, (14, 45 - b.height)); im.alpha_composite(f, (52 - f.width // 2, 45 - f.height)); O.append(im.convert('RGB').resize((800, 500), 0))
    O[0].save(f'공격_{k}.webp', save_all=True, append_images=O[1:], duration=[500, 90, 90, 130, 60, 160, 100, 100], loop=0, lossless=True)
