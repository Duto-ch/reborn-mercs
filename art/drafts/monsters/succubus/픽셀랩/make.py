"""3차: PixelLab create_image_pro_flash 84x84, 28색까지, 리치를 외곽선·명암·디테일 본보기로. suit(seed 84)는 다리가 엉켜서 버림. suit2(seed 85)는 맨 앞에 "masterpiece, best quality, amazing quality, perfect anatomy"와 두 다리를 어깨너비로 벌리고 서라는 말을 더함. suit3(84x68, seed 85)는 거기에 날개를 양옆으로 활짝 펴라고 함. suit4(88x64, seed 85)는 머리를 키의 3분의 1, 얼굴 너비 13도트로 크게 하라고 했지만 5~6도트로 나옴. suit5(88x64)는 suit4의 머리를 1.7배로 키우고 몸을 줄인 suit5_밑그림.png를 edit_image_pro_flash(seed 88)로 다시 그리게 한 것(머리가 너무 크다고 함). suit6는 같은 방법으로 1.3배, 색은 밑그림의 것만(use_color_palette_correction이 금색을 살색으로 바꿔 못 씀). suit7은 그 옵션 없이 suit6_밑그림.png를 다시 그린 것. python3 make.py → 나란히.png(suit5, suit7, 마왕)"""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent)); import make as M
from PIL import Image
L = [(q := Image.open(P / f'{n}.png').convert('RGBA')).crop(q.getbbox()) for n in ('suit5', 'suit7')] + [M.boss('b_demon', 1)]
W = Image.new('RGBA', (sum(q.width for q in L) + 40, 104), M.BG); x = 10
for q in L: W.alpha_composite(q, (x, 100 - q.height)); x += q.width + 10
W = W.resize((W.width * 5, W.height * 5), 0); W.save(P / '나란히.png'); print([q.size for q in L], W.size)
