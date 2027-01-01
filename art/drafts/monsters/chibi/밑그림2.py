"""2차: 용병 몸 크기(16x17쯤) 고블린 밑그림과 24x24 본보기. python3 밑그림2.py (이 폴더에서)"""
from PIL import Image
from psd_tools import PSDImage
P=[tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,) for c in '#2b1d2f #9ab62c #7a9426 #566a1e #94511f #6b3217 #ffcc00 #c47a00 #f5f0e0'.split()]
G='''
.........00000
.......001111100
......0111111120
.....011111111220000
.....0111111112222220
.....011111111223220
.....00011001122220
.....060110612220
.....060110612220
.....011111112220
......0108011220
.......00000000
..00..011112220
.0110..0555550
.0110..011022
.......000.000'''.split('\n')[1:]
im=Image.new('RGBA',(24,24))
for y,r in enumerate(G):
    for x,c in enumerate(r):
        if c.isdigit(): im.putpixel((x+2,y+5),P[int(c)])
# 손과 몽둥이는 용병 무기처럼 몸 왼쪽에 따로 선다
for y in range(17,20):
    for x in range(2,7): im.putpixel((x,y),(0,0,0,0))
for y,r in {9:'.000',10:'04450',11:'04450',12:'04450',13:'.0450',14:'.0450',15:'..040',16:'..0110',17:'..0110',18:'...00'}.items():
    for x,c in enumerate(r):
        if c.isdigit(): im.putpixel((x+1,y),P[int(c)])
im.save('원본/base2_goblin.png'); print(im.getbbox())
b=next(l for l in PSDImage.open('받은것/화풍관련.psd').descendants() if l.name=='시구단 몸').topil().convert('RGBA')
s=Image.new('RGBA',(24,24)); s.alpha_composite(b,(6,21-b.height)); s.save('원본/본보기2.png')

