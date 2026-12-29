"""사용자가 준 독 이펙트(pvfx alchemy-bubbles)를 art/fx/bubble로 굽는다. 그다음 python3 tools/atlas.py"""
import json
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent; O = D.parents[2] / 'fx'; M = json.loads((D / 'manifest.json').read_text()); S = Image.open(D / 'sprite-sheet.png').convert('RGBA'); w, h = M['source_size']; F = []
for f in M['frames']:
    q = f['sheet']; c = S.crop((q['x'], q['y'], q['x'] + w, q['y'] + h)); assert list(c.getchannel('A').getbbox()) == f['visible_bounds'], f['frame']; F.append(c)
o = Image.new('RGBA', (w * len(F), h)); [o.paste(c, (i * w, 0)) for i, c in enumerate(F)]; o.save(O / 'bubble.png', optimize=True)
t = (O / 'fx.json').read_text(); J = json.loads(t); J['bubble'] = dict(w=w, h=h, n=len(F), ax=M['pivot'][0], ay=M['pivot'][1], ms=80); (O / 'fx.json').write_text(json.dumps(J, ensure_ascii=False, indent=1 if '\n' in t else None)); print(J['bubble'])
B = Image.open(D.parent / '3차/mon.png').convert('RGBA'); Z = []
for c in F: b = B.copy(); b.alpha_composite(c, (56 - M['pivot'][0], 88 - M['pivot'][1])); Z.append(b.convert('RGB').resize((336, 300), 0).crop((0, 34, 336, 300)))
Z[0].save(D / '시안_d.webp', save_all=True, append_images=Z[1:], duration=80, loop=0, lossless=True, method=4)
