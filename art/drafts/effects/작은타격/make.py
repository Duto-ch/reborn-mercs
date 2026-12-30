"""마법탄, 저격, 강화 실패 조각 시안. python3 art/drafts/effects/작은타격/make.py
지금 것은 site/art 에서, 시안은 skills/cand(Pixel VFX Studio, pixelfx)에서 꺼내 게임 크기(1도트 = 4px)로 풀밭의 몬스터 위에 튼다."""
import json, pathlib
from PIL import Image, ImageChops
G = pathlib.Path(__file__).resolve().parents[4]; O = pathlib.Path(__file__).parent
A = json.load(open(G / 'site/art/art.json')); C = json.load(open(G / 'skills/cand.json')); pg = {}
def im(p): return pg.setdefault(p, Image.open(G / p).convert('RGBA'))
def at(k): p, x, y, w, h, ox, oy = A['fr'][k]; return im(f'site/art/a{p}.webp').crop((x, y, x + w, y + h)), ox, oy
def now(k): return [at(f'f/{k}/{i}') for i in range(A['fx'][k]['n'])], A['fx'][k]['ms'][0]
def cand(k, lo, hi, ms, core=0):   # core 번째 칸의 가운데를 맞는 자리에 둔다
    F = [(im(f"skills/cand/{C['fx'][k]['pg']}.webp").crop((x, y, x + w, y + h)), ox, oy) for _, x, y, w, h, ox, oy in C['fr'][k][lo:hi]]
    f, ox, oy = F[core]; a = f.getchannel('A').point(lambda v: 255 if v > 200 else 0).getbbox(); dx, dy = ox + (a[0] + a[2]) // 2, oy + (a[1] + a[3]) // 2
    return [(f, x - dx, y - dy) for f, x, y in F], ms
def tint(f, c):   # 밝기만 남기고 속성 색으로. 거의 흰 도트는 흰 채로 둔다(지금 것은 통째로 물든다)
    o = f.copy(); q = o.load()
    for y in range(o.height):
        for x in range(o.width):
            r, g, b, a = q[x, y]; v = max(r, g, b) / 255
            if a and min(r, g, b) < 225: q[x, y] = (*(int(k * (.55 + .45 * v)) for k in c), a)
    return o
def mul(f, c): return ImageChops.multiply(f, Image.new('RGBA', f.size, (*c, 255)))
W, H = 156, 76
def field():
    b = A['bg']['grass']['bands']; g = im('site/bg/grass.webp'); o = Image.new('RGBA', (W, H), (60, 170, 60, 255))
    for i, y in ((3, 0), (4, 30)): o.alpha_composite(g.crop((40, b[i]['sy'], 40 + W, b[i]['sy'] + b[i]['h'])).crop((0, 0, W, H - y)), (0, y))
    return o
def scene(F, ms, cols, name, mons=('goblin', 'slime', 'bat')):
    base = field(); T = 16; out = []
    ks = [next(k for k in A['fr'] if k.startswith(f'm/{m}')) for m in mons]
    for i, k in enumerate(ks): f, ox, oy = at(k); base.alpha_composite(f, (28 + i * 50 + ox, 60 + oy))
    for t in range(T * 3):   # 40ms 한 칸. 몬스터 셋이 조금씩 어긋나게 맞는다
        o = base.copy()
        for i in range(3):
            n = int(((t - i * 5) % 24) * 40 / ms) if t >= i * 5 else 99
            if n < len(F): f, ox, oy = F[n]; f = (mul if name.endswith('now') else tint)(f, cols[i]) if cols else f; o.alpha_composite(f, (max(0, 28 + i * 50 + ox), max(0, 44 + oy)))
        out.append(o.convert('RGB').resize((W * 4, H * 4), 0))
    out[0].save(O / f'{name}.webp', save_all=True, append_images=out[1:], duration=40, loop=0, lossless=True, method=4)
    return out
COL = [(255, 120, 90), (130, 160, 255), (150, 220, 90)]
if __name__ == '__main__':   # '지금'은 바꾸기 전 아틀라스(커밋 e68ed1f의 site/art)에만 있다
    S = [
      ('마법탄_now', *now('hit_magic'), COL), ('마법탄_a', *cand('impacts/magic-hit', 1, 9, 45), COL), ('마법탄_b', *cand('projectiles/arcane-bolt-impact', 1, 8, 50), COL),
      ('저격_now', *now('hit_snipe'), None), ('저격_a', *cand('impacts/metal-clang', 1, 9, 45), None), ('저격_b', *cand('scifi/bullet-impact', 1, 10, 45), None), ('저격_c', *cand('px-impacts/hit-spark', 1, 12, 33), None)]
    sh = Image.new('RGB', (6 * 316, len(S) * 156))
    for r, (n, F, ms, c) in enumerate(S):
        o = scene(F, ms, c, n)
        for i in range(6): sh.paste(o[24 + i * 2].resize((312, 152), 0), (i * 316, r * 156))
    sh.save('/tmp/claude-0/s/732362400762/scratchpad/hits.png')
