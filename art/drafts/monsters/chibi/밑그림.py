import sys
from PIL import Image
from psd_tools import PSDImage
p=PSDImage.open(sys.argv[1]); L={l.name:l for l in p.descendants() if l.kind=='pixel'}
g=lambda n:L[n].topil().convert('RGBA')
S=Image.new('RGBA',(40,40)) # 본보기: 몸 넷
for n,(cx,by) in {'리켈트 몸':(10,18),'레온딘 몸':(30,19),'브리세나 몸':(10,38),'시구단 몸':(30,38)}.items():
    i=g(n); S.alpha_composite(i,(cx-i.width//2,by-i.height))
S.save('원본/본보기.png')
def body(i,box,w,h): return i.crop(box).resize((w,h),Image.NEAREST)
# 고블린: 머리는 그대로, 몸은 절반
G=Image.open('원본/now_goblin.png'); B=Image.new('RGBA',(40,40))
B.alpha_composite(body(G,(13,14,32,28),13,8),(15,28))
B.alpha_composite(G.crop((0,7,11,20)),(3,18))
B.alpha_composite(G.crop((10,0,32,15)).resize((25,17),0),(11,12)); B.save('원본/base_goblin.png')
A=Image.open('원본/now_armor.png'); B=Image.new('RGBA',(40,40))
B.alpha_composite(body(A,(0,14,30,34),20,9),(10,27))
B.alpha_composite(A.crop((3,0,22,15)).resize((22,18),0),(9,10)); B.save('원본/base_armor.png')
