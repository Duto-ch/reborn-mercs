"""고른 치비 고블린을 게임에 넣는다: 걷기 B(걷기/뼈대), 공격 C(공격/손질) → art/figma/goblin.png, art/walk/goblin*.png. 이 폴더에서 python3 bake.py → tools/sprites.py → tools/atlas.py
56도트 칸, 발밑 6도트 비움. 걷기는 32x32(바닥 29), 공격은 40x40(바닥 37)에서 옮긴다. 예전 고블린은 예전/"""
import os, shutil
from PIL import Image
R = '../../../'; os.makedirs('예전', exist_ok=True)
for q in ('', '_atk'):
    if not os.path.exists(f'예전/goblin{q}.png'): shutil.copy(f'{R}walk/goblin{q}.png', f'예전/goblin{q}.png')
base = Image.open('고블린_base.png'); base.crop(base.getbbox()).save(R + 'figma/goblin.png')
cx = (base.getbbox()[0] + base.getbbox()[2]) // 2
def sheet(fs, x, foot, out):
    s = Image.new('RGBA', (448, 56))
    for k, f in enumerate(fs): f = Image.open(f).convert('RGBA'); c = Image.new('RGBA', (56, 56)); c.alpha_composite(f, (28 - x, 50 - foot)); s.paste(c, (k * 56, 0))
    s.save(out)
sheet([f'걷기/뼈대/{i}.png' for i in range(8)], cx, 29, R + 'walk/goblin.png')
sheet([f'공격/손질/{i}.png' for i in range(8)], cx + 6, 37, R + 'walk/goblin_atk.png')
