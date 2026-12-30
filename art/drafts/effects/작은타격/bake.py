"""고른 것(마법탄 B, 저격 C)을 게임에 굽는다: art/fx/magic_{red,blue,green}.png, hit_snipe.png, fx.json. 다음에 tools/atlas.py"""
import json
from PIL import Image
from make import G, COL, cand, tint
P = G / 'art/fx/fx.json'; J = json.load(open(P))
def put(name, F, ms):
    F = [(Image.composite(f, Image.new('RGBA', f.size), f.getchannel('A').point(lambda a: 255 if a > 60 else 0)), x, y) for f, x, y in F]   # 옅은 번짐은 뺀다. 게임이 빛번짐을 따로 낸다
    l, t = min(x for _, x, _ in F), min(y for *_, y in F); w, h = max(x + f.width for f, x, _ in F) - l, max(y + f.height for f, _, y in F) - t
    s = Image.new('RGBA', (w * len(F), h))
    for i, (f, x, y) in enumerate(F): s.paste(f, (i * w + x - l, y - t))
    s.save(G / f'art/fx/{name}.png'); J[name] = dict(w=w, h=h, n=len(F), ax=-l, ay=-t, ms=ms); print(name, J[name])
F, ms = cand('projectiles/arcane-bolt-impact', 1, 8, 50)
for k, c in zip(('red', 'blue', 'green'), COL): put(f'magic_{k}', [(tint(f, c), x, y) for f, x, y in F], ms)
put('hit_snipe', *cand('px-impacts/hit-spark', 1, 12, 33))
P.write_text(json.dumps(J, ensure_ascii=False, indent=1))
