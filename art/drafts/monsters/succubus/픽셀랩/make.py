"""3차: PixelLab create_image_pro_flash 84x84 한 장(seed 84, 28색까지, 리치를 외곽선·명암·디테일 본보기로). 지시문은 ../prompt.txt의 suit와 같은 내용. python3 make.py → card.png"""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent)); import make as M
from PIL import Image
o = Image.open(P / 'suit.png').convert('RGBA'); o = o.crop(o.getbbox()); L = [o, Image.open(P.parent / '84/suit_gemini_격자.png').convert('RGBA'), M.boss('b_demon', 1)]
W = Image.new('RGBA', (sum(q.width for q in L) + 40, 104), M.BG); x = 10
for q in L: W.alpha_composite(q, (x, 100 - q.height)); x += q.width + 10
W = W.resize((W.width * 5, W.height * 5), 0); W.save(P / '나란히.png'); print(o.size, W.size)
C = Image.new('RGBA', (750, 600), M.BG); b = M.boss('b_demon', 4); g = (750 - o.width * 4 - b.width) // 3; C.alpha_composite(o.resize((o.width * 4, o.height * 4), 0), (g, 570 - o.height * 4)); C.alpha_composite(b, (g * 2 + o.width * 4, 570 - b.height)); C.save(P / 'card.png')
