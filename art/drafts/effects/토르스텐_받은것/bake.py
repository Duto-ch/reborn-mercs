"""사용자가 준 이펙트(pvfx explosions/implosion)를 토르스텐 '부단장의 일갈'로 굽는다. 그다음 python3 tools/atlas.py. 터지는 순간은 14번째 장(0.98초) = data.js SKILL_HIT"""
import json
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent; O = D.parents[2] / 'fx'; M = json.loads((D / 'manifest.json').read_text()); S = Image.open(D / 'sprite-sheet.png').convert('RGBA'); w, h = M['source_size']; n = len(M['frames'])
o = Image.new('RGBA', (w * n, h))
for i, f in enumerate(M['frames']):
    q = f['sheet']; c = S.crop((q['x'], q['y'], q['x'] + w, q['y'] + h)); assert list(c.getchannel('A').getbbox() or ()) == list(f['visible_bounds'] or ()), i; o.paste(c, (i * w, 0))
o.save(O / 'thorsten_3.png', optimize=True)
J = json.loads((O / 'fx.json').read_text()); J['thorsten_3'] = dict(w=w, h=h, n=n, ax=M['pivot'][0], ay=M['pivot'][1], ms=70); (O / 'fx.json').write_text(json.dumps(J, ensure_ascii=False, indent=1)); print(J['thorsten_3'])
