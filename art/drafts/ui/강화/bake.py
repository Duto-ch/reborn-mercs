"""강화 연출 시안에 쓸 이펙트 조각을 모은다(모두 저장소에 있는 Pixel VFX Studio, pixelfx, 게임 이펙트): python3 bake.py → 조각/*.png, 조각/fx.json"""
import json, os
from PIL import Image
O = os.path.dirname(os.path.abspath(__file__)) + '/'; G = O + '../../../../'; C = json.load(open(G + 'skills/cand.json')); F = json.load(open(G + 'art/fx/fx.json')); R = {}
for n, k in dict(crit='px-impacts/crit-hit', clang='impacts/metal-clang', soot='smoke/soot-burst', steam='smoke/steam-vent', flame='fire/ground-flames', pillar='fire/fire-pillar', dust='smoke/dust-puff', splash='water/water-splash', beam='holy/blessing-beam').items():
    m = C['fx'][k]; S = Image.open(G + f"skills/cand/{m['pg']}.webp").convert('RGBA'); f = [q[1:] for q in C['fr'][k]]
    x0 = min(q[4] for q in f); y0 = min(q[5] for q in f); w = max(q[4] + q[2] for q in f) - x0; h = max(q[5] + q[3] for q in f) - y0; o = Image.new('RGBA', (w * len(f), h))
    for i, (x, y, a, b, ax, ay) in enumerate(f): o.paste(S.crop((x, y, x + a, y + b)), (i * w + ax - x0, ay - y0))
    # 옅은 빛무리는 밝은 카드 위에서 때처럼 보여 지운다
    o.putalpha(o.getchannel('A').point(lambda v: v if v > 215 else 0)); o.save(O + f'조각/{n}.png'); R[n] = dict(w=w, h=h, n=len(f), ax=-x0, ay=-y0, ms=m['ms'])
for n in ('burst', 'star', 'leak', 'rays'):
    Image.open(G + f'art/fx/{n}.png').save(O + f'조각/{n}.png'); q = F[n]; R[n] = {**q, 'ms': q['ms'] if isinstance(q['ms'], (int, float)) else q['ms'][0]}
json.dump(R, open(O + '조각/fx.json', 'w')); print({k: (v['w'], v['h'], v['n'], v['ax'], v['ay'], v['ms']) for k, v in R.items()})
