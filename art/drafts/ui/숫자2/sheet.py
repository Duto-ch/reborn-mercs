"""숫자 시안 2차: 모두 도트 숫자를 제 크기로 찍고 정수배로만 키운다(1차는 1.5배로 늘려 획이 일그러졌다). python3 sheet.py <@fontsource 를 푼 폴더>. a, b는 직접 찍은 것, 나머지는 SIL OFL"""
import io, os, sys
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.abspath(D + '/../../../../site'); G = sys.argv[1]
A = {k: v.split('/') for k, v in {   # 통통한 7x9
 '0': '.#####./#######/###.###/###.###/###.###/###.###/###.###/#######/.#####.', '1': '..###/.####/#####/..###/..###/..###/..###/#####/#####'.replace('/', '/'), '2': '.#####./#######/###.###/....###/..####./.####../####.../#######/#######',
 '3': '.#####./#######/##..###/....###/..####./....###/##..###/#######/.#####.', '4': '...####/..#####/.######/###.###/##..###/#######/#######/....###/....###', '5': '#######/#######/###..../######./#######/....###/##..###/#######/.#####.',
 '6': '.#####./#######/###..../######./#######/###.###/###.###/#######/.#####.', '7': '#######/#######/....###/...###./...###./..###../..###../.###.../.###...', '8': '.#####./#######/###.###/###.###/.#####./###.###/###.###/#######/.#####.',
 '9': '.#####./#######/###.###/###.###/#######/.######/....###/#######/.#####.', ',': '.../.../.../.../.../.../.../###/###/.##/##.', '.': '.../.../.../.../.../.../.../###/###', '!': '###/###/###/###/###/###/.../###/###', '+': '......./......./..###../..###../#######/#######/..###../..###../.......'}.items()}
B = {}                                # b: a를 위로 갈수록 오른쪽으로 민 것(세 줄에 한 도트)
for k, v in A.items(): B[k] = ['.' * max(0, (8 - y) // 3) + r + '.' * (2 - max(0, (8 - y) // 3)) for y, r in enumerate(v)]
def bits(T, t): return np.concatenate([np.pad(np.array([[c == '#' for c in r] for r in T[k]]), ((0, 11 - len(T[k])), (0, 1 if T is A else 0))) for k in t], 1)
def font(n, w):                       # 글자 윤곽의 좌표에서 도트 한 칸의 크기를 읽어 딱 떨어지는 크기로 찍는다
    from math import gcd
    f = TTFont(f'{G}/{n}/package/files/{n}-latin-{w}-normal.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b); b.seek(0); u = 0; cm = f.getBestCmap()
    for c in '0123456789': X, _, _ = f['glyf'][cm[ord(c)]].getCoordinates(f['glyf']); P = [tuple(q) for q in X]; [u := gcd(u, abs(q[k] - P[0][k])) for q in P for k in (0, 1)]
    z = f['head'].unitsPerEm / u; F = ImageFont.truetype(b, z); print(n, '한 칸', u, '크기', z)
    def g(t): im = Image.new('L', (400, 80)); ImageDraw.Draw(im).text((4, 8), t, font=F, fill=255); a = np.array(im); print('  흐린 칸', int(((a > 20) & (a < 235)).sum())) if t == '130' else 0; return a > 110
    return g
def dots(f, t, c, two):               # two: 아래쪽 절반을 한 단계 어둡게, 외곽선은 아래로 한 도트 더
    a = f(t); y, x = np.where(a); a = np.pad(a[y.min():y.max() + 1, x.min():x.max() + 1], 2); o = nd.binary_dilation(a, np.ones((3, 3))); o |= np.roll(o, 1, 0); r = np.zeros((*a.shape, 4), np.uint8); r[o] = (0x2b, 0x1d, 0x2f, 255); C = np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]); r[a] = (*C, 255)
    if two: m = a.copy(); m[:a.shape[0] // 2] = 0; r[m] = (*(C * (.86, .72, .7)).astype(int), 255); hi = a & ~np.roll(a, 1, 0); hi[a.shape[0] // 2:] = 0; r[hi] = (*(C + (255 - C) * .6).astype(int), 255)
    return Image.fromarray(r)
gal = TTFont(S + '/font/Galmuri11-Bold.woff2'); gal.flavor = None; gb = io.BytesIO(); gal.save(gb); gb.seek(0); GF = ImageFont.truetype(gb, 12)
def galf(t): im = Image.new('L', (400, 60)); ImageDraw.Draw(im).text((4, 8), t, font=GF, fill=255); return np.array(im) > 110
L = dict(now=(galf, 0), a=(lambda t: bits(A, t), 1), b=(lambda t: bits(B, t), 1), c=(galf, 1), d=(font('press-start-2p', 400), 1), e=(font('jersey-10', 400), 1), f=(font('jersey-15', 400), 1))
g = Image.open(S + '/bg/grass.webp').convert('RGB'); W, H = 188, 132; bg = g.crop((60, g.height - 53, 136, g.height)).resize((760, 530), 0).crop((0, 0, W * 4, H * 4))
for k, (f, two) in L.items():
    o = bg.copy()
    for y, row in ((18, (('1,284', '#ffffff', 4), ('9,602!', '#ffb27a', 5), ('+1,357', '#8ef0a0', 4))), (120, (('24,680!', '#ffd23a', 8), ('130', '#ff8a7a', 4), ('75', '#c9f58a', 3))), (290, (('913,500!', '#f07aff', 11),))):
        I = [(dots(f, t, c, two), m) for t, c, m in row]
        while sum(i.width * m for i, m in I) + 20 * len(I) > W * 4 - 20: I = [(i, m - 1) for i, m in I]
        x = 20
        for i, m in I: i = i.resize((i.width * m, i.height * m), 0); o.paste(i, (x, y), i); x += i.width + 20
    o.save(f'{D}/{k}.png')
s = Image.new('RGB', (W * 8 + 10, (H * 4 + 10) * 4))
for n, k in enumerate(L): s.paste(Image.open(f'{D}/{k}.png'), (n % 2 * (W * 4 + 10), n // 2 * (H * 4 + 10)))
s.resize((s.width * 3 // 4, s.height * 3 // 4)).save('/tmp/numsheet.png') if len(sys.argv) > 2 else None
