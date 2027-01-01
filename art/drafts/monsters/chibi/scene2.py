"""고블린 2차: 픽셀랩이 준 그림을 손대지 않고 그대로 보여 준다. 위는 전장, 아래는 용병과 나란히 확대. python3 scene2.py"""
from PIL import Image
src = open('scene.py').read().split('for s, nm')[0]; exec(src)
bg = Image.open('../../../../site/bg/grass.webp').convert('RGBA').crop((90, 144, 260, 249)); z = bg.load()
for y in range(103, -1, -1):
    for x in range(170):
        if z[x, y][3] < 255: z[x, y] = z[x, y + 1][:3] + (255,)
SET = {'고블린2': dict(now='now_goblin', a='r2_goblin_밑그림', b='r2_goblin_글', c='r_ga', d='r_gb'),
       '고블린3': dict(now='now_goblin', a='r3_goblin_정면1', b='r3_goblin_정면2', c='r2_goblin_글')}
for N, k, f in [(N, k, f) for N, S in SET.items() for k, f in S.items()]:
    m = Image.open(f'원본/{f}.png').convert('RGBA'); m = m.crop(m.getbbox()); A = m.getchannel('A').tobytes(); print(N, k, f, m.size, '칠한 도트', sum(p > 0 for p in A), '색', len(set(m.get_flattened_data())) - 1)
    im = bg.copy(); d = Image.new('RGBA', im.size); q = ImageDraw.Draw(d)
    P = [(22, 72, '시구단'), (50, 84, '리켈트'), (24, 97, '브리세나')]; M = [(100, 66), (147, 78), (106, 101)]
    for x, y, *_ in P + M: q.ellipse((x - 9, y - 2, x + 9, y + 2), fill=(20, 15, 30, 90))
    im.alpha_composite(d)
    for x, y, n in P: merc(im, n, x, y)
    for x, y in M: mon(im, m, x, y)
    o = Image.new('RGBA', (850, 525 + 370), (110, 120, 110, 255)); o.paste(im.resize((850, 525), 0), (0, 0))
    b = Image.new('RGBA', (85, 37)); merc(b, '리켈트', 14, 34); t = g('시구단 몸'); b.alpha_composite(t, (40, 34 - t.height)); mon(b, m, 67, 34)
    o.alpha_composite(b.resize((850, 370), 0), (0, 525)); o.convert('RGB').save(f'{N}_{k}.png')
