"""치비 시안을 용병 옆에 세운 비교 그림: python3 scene.py (이 폴더에서) → now/a/b 그림. 용병은 받은것/화풍관련.psd"""
from PIL import Image, ImageDraw
from psd_tools import PSDImage
L = {l.name: l for l in PSDImage.open('받은것/화풍관련.psd').descendants() if l.kind == 'pixel'}; g = lambda n: L[n].topil().convert('RGBA')
def merc(im, n, x, y):
    b, w = g(n + ' 몸'), g(n + ' 무기'); im.alpha_composite(w, (x + 5, y - 1 - w.height)); im.alpha_composite(b, (x - b.width // 2, y - b.height))
def mon(im, m, x, y): im.alpha_composite(m, (x - m.width // 2, y - m.height))
for s, nm, bg, top in (('goblin', '고블린', 'grass', 144), ('armor', '망령갑옷', 'volcano', 106)):
    for k in ('now', 'a', 'b'):
        im = Image.open(f'../../../../site/bg/{bg}.webp').convert('RGBA').crop((90, top, 260, top + 105)); z = im.load()
        for y in range(103, -1, -1):   # 땅 띠 사이의 빈 도트를 바로 아래 풀로 메운다
            for x in range(170):
                if z[x, y][3] < 255: z[x, y] = z[x, y + 1][:3] + (255,)
        m = Image.open({'now': f'원본/now_{s}.png', 'a': f'{nm}_a.png', 'b': f'원본/r_{s[0]}b.png'}[k]).convert('RGBA'); m = m.crop(m.getbbox())
        d = Image.new('RGBA', im.size); q = ImageDraw.Draw(d)
        P = [(22, 72, '시구단'), (50, 84, '리켈트'), (24, 97, '브리세나')]; M = [(100, 66), (147, 78), (106, 101)]
        for x, y, *_ in P + M: q.ellipse((x - 9, y - 2, x + 9, y + 2), fill=(20, 15, 30, 90))
        im.alpha_composite(d)
        for x, y, n in P: merc(im, n, x, y)
        for x, y in M: mon(im, m, x, y)
        im.convert('RGB').resize((im.width * 5, im.height * 5), 0).save(f'{nm}_비교_{k}.png')
