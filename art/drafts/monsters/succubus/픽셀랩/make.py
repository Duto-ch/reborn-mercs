"""3차: PixelLab create_image_pro_flash 84x84, 28색까지, 리치를 외곽선·명암·디테일 본보기로. suit(seed 84)는 다리가 엉켜서 버림. suit2(seed 85)는 맨 앞에 "masterpiece, best quality, amazing quality, perfect anatomy"와 두 다리를 어깨너비로 벌리고 서라는 말을 더함. python3 make.py → 나란히.png(suit, suit2, 마왕)"""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent)); import make as M
from PIL import Image
L = [(q := Image.open(P / f'{n}.png').convert('RGBA')).crop(q.getbbox()) for n in ('suit', 'suit2')] + [M.boss('b_demon', 1)]
W = Image.new('RGBA', (sum(q.width for q in L) + 40, 104), M.BG); x = 10
for q in L: W.alpha_composite(q, (x, 100 - q.height)); x += q.width + 10
W = W.resize((W.width * 5, W.height * 5), 0); W.save(P / '나란히.png'); print([q.size for q in L], W.size)
