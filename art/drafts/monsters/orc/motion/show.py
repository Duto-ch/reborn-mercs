"""오크 걷기와 공격을 게임 배경, 게임 시간으로. python3 art/drafts/monsters/orc/motion/show.py → show_walk.webp, show_atk.webp"""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../';S=6;WW,HH=120,90;T=40
bg=Image.open(G+'site/bg/volcano.webp').convert('RGBA');bg=bg.crop((0,bg.height-HH,384,bg.height))
def swing(t):  # view.js의 swing: 전체 .6초, 끝에서 .2초 전에 타격
    w=.6-t
    return 0 if w<=0 else min(4,1+int((.6-w)/.4*6)) if w>.2 else 5 if w>.09 else 6 if w>.04 else 7
for out,p,walk in (('show_walk',H+'walk.png',1),('show_atk',H+'attack.png',0),('픽셀랩/show_walk',H+'픽셀랩/walk.png',1),('픽셀랩/show_atk',H+'픽셀랩/attack.png',0),('픽셀랩/show_atk_한손',H+'픽셀랩/attack_한손.png',0)):
    s=Image.open(p);c=s.height;f=[s.crop((i*c,0,i*c+c,c)) for i in range(8)];n=52 if walk else 40;F=[]
    for k in range(n):
        t=k*T/1000;x=60+(n-k if walk else 0);im=bg.crop((x,0,x+WW,HH))
        im.alpha_composite(f[int(k/n*3*8)%8 if walk else swing(t-.5) if t>=.5 else 0],(34-(c-56)//2,HH-14-c+(6 if c==56 else 8)));F.append(im.convert('RGB').resize((WW*S,HH*S),0))
    F[0].save(H+out+'.webp',save_all=True,append_images=F[1:],duration=T,loop=0,lossless=True,method=4)
