"""고른 처치 연기 셋(밝게 고친 A)을 art/fx에 굽는다. trio.py를 먼저 돌린다. 그다음 python3 tools/atlas.py"""
import json
from PIL import Image
from poof import D, CX, FY
O = D.parents[2] / 'fx'; J = json.loads((O / 'fx.json').read_text())
for key, n in (('death', 'l1'), ('death2', 'l2'), ('death3', 'l3')):
    s = Image.open(D / f'out_trio_{n}.png'); F = [s.crop((x, 0, x + 112, 100)) for x in range(0, s.width, 112)]; B = [f.getbbox() for f in F]; x0, y0, x1, y1 = min(b[0] for b in B), min(b[1] for b in B), max(b[2] for b in B), max(b[3] for b in B)
    o = Image.new('RGBA', ((x1 - x0) * len(F), y1 - y0)); [o.paste(f.crop((x0, y0, x1, y1)), (i * (x1 - x0), 0)) for i, f in enumerate(F)]; o.quantize(96, method=Image.Quantize.FASTOCTREE, dither=0).convert('RGBA').save(O / f'{key}.png', optimize=True)
    J[key] = dict(w=x1 - x0, h=y1 - y0, n=len(F), ax=CX - x0, ay=FY - y0, ms=60); print(key, J[key])
(O / 'fx.json').write_text(json.dumps(J, ensure_ascii=False, indent=1) if '\n' in (O / 'fx.json').read_text() else json.dumps(J, ensure_ascii=False))
