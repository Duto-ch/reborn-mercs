"""메뉴 글꼴 굽기: python3 tools/font.py → site/font/dangdang.woff2 (카페24 당당해에서 게임이 쓰던 글자만), site/font/sym.woff2 (당당해에 빈 기호를 해바라기에서), LICENSE-Cafe24-OFL.txt"""
import os
from fontTools.pens.boundsPen import BoundsPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = R + '/site/font/'
def full(t):
    gs, o = t.getGlyphSet(), set()
    for u, g in t.getBestCmap().items():
        p = BoundsPen(gs); gs[g].draw(p)
        if p.bounds or chr(u).isspace(): o.add(u)
    return o
def bake(src, use, out):
    t = TTFont(src); o = Options(); o.flavor = 'woff2'; o.layout_features = ['kern']; o.name_IDs = ['*']; o.hinting = False; s = Subsetter(o); s.populate(unicodes=use); s.subset(t); t.flavor = 'woff2'; t.save(S + out); print(out, len(use), os.path.getsize(S + out) // 1024, 'KB')
D = R + '/art/font/cafe24dangdanghae-normal.woff'; d = TTFont(D); has = full(d)
kr, la = (TTFont(S + f'sunflower-{k}.woff2') for k in ('kr', 'la')); a, b = full(kr), full(la) & {*range(256), *range(0x2000, 0x2070), 0xD7, 0x2212}; old = a | b
bake(D, old & has, 'dangdang.woff2')
miss = old - has; assert not any(0xAC00 <= u < 0xD7A4 for u in miss), '빈 한글이 있다'
bake(S + 'sunflower-la.woff2', miss & b, 'sym.woff2'); print('두 글꼴에 없는 것', ''.join(map(chr, sorted(miss - b))))
lic = d['name'].getDebugName(13); open(S + 'LICENSE-Cafe24-OFL.txt', 'w').write('Cafe24 Dangdanghae (카페24 당당해)\n' + d['name'].getDebugName(0) + '\n\n' + lic + '\n')
print('예약된 이름', 'Reserved Font Name' in lic, [l for l in lic.split('.') if 'eserved' in l][:3])
