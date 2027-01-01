"""고블린 걷기: 팔과 몸은 픽셀랩 뼈대 방식(걷기/뼈대), 다리는 팔과 반대로 가게 직접 찍는다 → 걷기/손질/*.png. 그리고 비교 그림
python3 걷기.py   왼쪽으로 걷는다. 그림 왼쪽(몽둥이 쪽) 다리가 near, 오른쪽이 far"""
import os
from PIL import Image
from 고블린 import P
base = Image.open('고블린_base.png'); D, LN, LF, FR, BELT = P[0], P[1], P[2], P[6], P[9]
W2 = [Image.open(f'걷기/뼈대/{i}.png').convert('RGBA') for i in range(8)]
def mid(im):                                      # 칸마다 몸이 한 도트씩 밀려 있어 정수리를 맞춘다
    x = min(x for x in range(32) if im.getpixel((x, 14))[3] > 128) - 14; o = Image.new('RGBA', (32, 32)); o.paste(im, (-x, 0)); return o
# 팔 그림 번호, 몸 들림, near 발 x, near 들림, far 발 x, far 들림. 0은 near 다리가 앞 + 몽둥이 팔이 뒤, 4는 그 반대
F = [(0, 0, 12, 0, 18, 0), (1, 0, 13, 0, 18, 1), (3, 1, 14, 0, 16, 1), (4, 0, 16, 0, 13, 1), (4, 0, 17, 0, 13, 0), (5, 0, 17, 1, 13, 0), (7, 1, 16, 1, 14, 0), (1, 0, 13, 1, 16, 0)]
def leg(im, hip, x, up, c, top):
    foot = 27 - up; cells = []
    for y in range(top, foot + 1):
        k = 1 if foot == top else (y - top) / (foot - top); a = round(hip + (x - hip) * (.35 + .65 * k)); cells += [(a, y), (a + 1, y)]
    for a, y in cells:
        for q in ((a - 1, y), (a + 1, y), (a, y + 1)):
            if q not in cells: im.putpixel(q, D)
    for q in cells: im.putpixel(q, c)
def frame(a, bob, nx, nu, fx, fu):
    s = mid(W2[a]); o = Image.new('RGBA', (32, 32)); z = s.load()
    for y in range(21, 32):
        for x in range(32):
            if z[x, y][3] < 128 or y > 25 and 12 <= x <= 19 or y > 26 or y == 26 and sum(z[x, y][:3]) > 160: continue
            o.putpixel((x, y - bob), z[x, y])
    o.paste(base.crop((0, 14, 32, 21)), (0, 14 - bob))
    for x in range(14, 19): o.putpixel((x, 25 - bob), BELT)
    for x in (13, 19): o.putpixel((x, 25 - bob), D)
    c = nx > fx + 1                               # 다리가 엇갈리면 고관절도 가운데로 모은다
    leg(o, 15 if c else 17, fx, fu, LF, 26 - bob); leg(o, 16 if c else 14, nx, nu, LN, 26 - bob)
    for x in range(13):                           # 머리를 바꾸며 잘린 몽둥이 윗선과 왼쪽 선
        for y in (19, 20):
            if z[x, y][3] > 128 and o.getpixel((x, y - bob))[3] == 0 and z[x, y + 1][3] > 128: o.putpixel((x, y - bob), D)
        for y in range(18, 26):
            if o.getpixel((x, y)) in P[9:] and o.getpixel((x - 1, y))[3] == 0: o.putpixel((x - 1, y), D)
            if o.getpixel((x, y)) in P[9:] and o.getpixel((x, y - 1))[3] == 0: o.putpixel((x, y - 1), D)
    return o
H = [frame(*f) for f in F]
os.makedirs('걷기/손질', exist_ok=True)
for i, h in enumerate(H): h.save(f'걷기/손질/{i}.png')
if __name__ == '__main__':
    o = Image.new('RGBA', (1600, 720), (110, 120, 110, 255))
    for i, h in enumerate(H): o.alpha_composite(h.crop((5, 12, 25, 30)).resize((400, 360), 0), (i % 4 * 400, i // 4 * 360))
    o.save('/tmp/claude-0/s/732362400762/scratchpad/q_psd/w4.png')
