"""고블린 공격: 픽셀랩 글 방식(공격/글)에서 하얀 점을 지우고, 머리 위에서 커지는 몽둥이를 다른 칸과 같은 크기로 다시 찍는다 → 공격/손질/0~7.png
칸 차례는 게임과 같다: 원화, 준비 넷, 타격(5), 거두기 둘"""
from PIL import Image
from 고블린 import P
N4 = ((1, 0), (-1, 0), (0, 1), (0, -1)); T = (0, 0, 0, 0)
green = lambda p: p[3] > 128 and p[1] > p[0] + 8 and p[1] > p[2] + 20
brown = lambda p: p[3] > 128 and p[0] > p[1] + 25
pale = lambda p: p[3] > 128 and min(p[:3]) > 120
# 위로 든 몽둥이: 왼쪽 위 자리에서 아래로. 마지막 두 줄은 자루
CLUB = ['.0000.', '099990', '0999a0', '0999a0', '0999a0', '.09a0.', '.09a0.', '..00..']
TOP = {2: (26, 12), 3: (27, 12)}
for i in range(8):
    im = Image.open(f'공격/글/{i}.png').convert('RGBA'); z = im.load(); at = lambda x, y: z[x, y] if 0 <= x < 40 and 0 <= y < 40 else T
    todo = {}
    for y in range(40):
        for x in range(40):
            if pale(z[x, y]):
                n = [at(x + a, y + b) for a, b in N4]
                if sum(map(green, n)) < 2: todo[x, y] = P[9] if sum(map(brown, n)) or i == 4 and 29 <= x else T
    for q, c in todo.items(): z[q] = c
    if i == 4:
        for y in range(17, 23): z[27, y] = T                 # 하얀 점이 있던 세로 줄
    for (x, y), c in todo.items():
        if c != T and any(at(x + a, y + b)[3] < 128 for a, b in N4): z[x, y] = P[0]
    if i in TOP:
        X, Y = TOP[i]
        for y in range(Y + 7):
            for x in range(24, 40): z[x, y] = T if y < 20 else z[x, y]
        for y, r in enumerate(CLUB):
            for x, c in enumerate(r):
                if c != '.' : z[X + x, Y + y] = P[9 if c == '9' else 10 if c == 'a' else 0]
    b = im.getbbox()[3]; o = Image.new('RGBA', (40, 40)); o.paste(im, (0, 37 - b)); im = o   # 발은 늘 같은 땅에
    im.save(f'공격/손질/{i}.png')
if __name__ == '__main__':
    o = Image.new('RGBA', (1600, 800), (110, 120, 110, 255))
    for i in range(8): o.alpha_composite(Image.open(f'공격/손질/{i}.png').resize((400, 400), 0), (i % 4 * 400, i // 4 * 400))
    o.save('/tmp/claude-0/s/732362400762/scratchpad/q_psd/at2.png')
