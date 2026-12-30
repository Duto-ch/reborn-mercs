"""2차: 84x84, 한 칸에 1도트를 절대 규칙으로 적은 지시문(prompt.txt)으로 뽑은 것. 줄이지 않고 격자만 맞춰 지금 보스와 같은 도트 크기로 나란히 세운다. python3 make.py → card_*.png"""
import sys, pathlib
P = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(P.parent)); import make as M
from PIL import Image
M.H = P
for c, (n, fl, s) in dict(a=('suit_gemini', 1, 4), b=('gown_gemini', 0, 4), c=('suit_gpt', 0, 3), d=('gown_gpt', 0, 3), e=('jacket_gpt', 0, 3)).items():
    o = M.load(n, fl); o.save(P / f'{n}_격자.png'); W = Image.new('RGBA', (750, 600), M.BG); b = M.boss('b_demon', s); w = o.width * s; g = (750 - w - b.width) // 3
    W.alpha_composite(o.resize((w, o.height * s), 0), (g, 570 - o.height * s)); W.alpha_composite(b, (g * 2 + w, 570 - b.height)); W.save(P / f'card_{c}.png'); print(c, n, o.size)
