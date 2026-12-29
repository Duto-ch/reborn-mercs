"""고른 오크를 원본과 나란히, 게임 배경에 다른 몬스터와 세운 비교판 → 비교.png, card_42_small.png (시안 페이지)
python3 art/drafts/monsters/orc/side.py"""
import os,json
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../'
J=json.load(open(G+'site/art/art.json'))['fr'];pg=Image.open(G+'site/art/a0.webp').convert('RGBA')
def mon(k): p,x,y,w,h=J['m/'+k][:5];assert p==0;return pg.crop((x,y,x+w,y+h))
orc=Image.open(H+'orc.png').convert('RGBA');bg=Image.open(G+'site/bg/volcano.webp').convert('RGBA')
o=Image.open(H+'axe_gpt.png').convert('RGBA');o=o.crop(o.getchannel('A').point(lambda v:255*(v>128)).getbbox())
W=Image.new('RGB',(1500,600),(236,226,204));k=13;m=orc.resize((orc.width*k,orc.height*k),0);h=orc.height*k;o=o.resize((round(o.width*h/o.height),h),Image.LANCZOS)
for i,p in enumerate((o,m)): W.paste(p,(375+750*i-p.width//2,580-h),p)
W.save(H+'비교.png')
for n,i in (('orig',0),('42',1)): W.crop((750*i,0,750*i+750,600)).save(H+f'card_{n}.png')
s=4;S=bg.crop((0,bg.height-66,188,bg.height)).copy();x=4;y=54
for p in (mon('goblin'),orc,mon('armor'),mon('golem'),mon('imp')): S.alpha_composite(p,(x,y-p.height));x+=p.width+4
S.resize((752,264),0).convert('RGB').save(H+'card_42_small.png')
