"""사용자가 준 이펙트(pvfx ice/blizzard)를 솔베이그 '영원한 겨울'로 굽는다. 그다음 python3 tools/atlas.py.
무리 전체를 덮는 기술이라 크기는 그대로 두고 셋을 박자를 어긋나게 겹친다. 도는 그림이라 처음과 끝만 서서히 나타나고 사라지게 한다"""
import json
from pathlib import Path
from PIL import Image
D = Path(__file__).resolve().parent; O = D.parents[2] / 'fx'; M = json.loads((D / 'manifest.json').read_text()); S = Image.open(D / 'sprite-sheet.png').convert('RGBA'); w, h = M['source_size']; F = [S.crop((f['sheet']['x'], f['sheet']['y'], f['sheet']['x'] + w, f['sheet']['y'] + h)) for f in M['frames']]
AT = [(0, 0, 5), (92, 5, 11), (46, 14, 0)]; W, H, n = w + 92, h + 14, 26   # x, y, 앞선 박자 (뒤에서 앞으로)
o = Image.new('RGBA', (W * n, H))
for i in range(n):
    c = Image.new('RGBA', (W, H)); a = min(1, (i + 1) / 4, (n - i) / 6)
    for x, y, p in AT: c.alpha_composite(F[(i + p) % 16], (x, y))
    c.putalpha(c.getchannel('A').point(lambda v: round(v * a))); o.paste(c, (i * W, 0))
o.save(O / 'solveig_3.png', optimize=True)
J = json.loads((O / 'fx.json').read_text()); J['solveig_3'] = dict(w=W, h=H, n=n, ax=W // 2, ay=M['pivot'][1] + 7, ms=70, kind='front', pk=.5); (O / 'fx.json').write_text(json.dumps(J, ensure_ascii=False, indent=1)); print(J['solveig_3'])
