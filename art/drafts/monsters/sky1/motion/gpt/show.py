"""픽셀랩과 GPT 움직임 비교(게임 배경, 게임 시간). python3 art/drafts/monsters/sky1/motion/gpt/show.py"""
import os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../../';S=6;WW,HH=120,72;T=40
bg=Image.open(G+'site/bg/sky.webp').convert('RGBA').crop((0,247,384,307))
def spr(p): s=Image.open(p).convert('RGBA');return [s.crop((i*56,0,i*56+56,56)) for i in range(8)]
def swing(t):  # view.js의 swing: 전체 .6초, 끝에서 .2초 전에 타격
    w=.6-t
    return 0 if w<=0 else min(4,1+int((.6-w)/.4*6)) if w>.2 else 5 if w>.09 else 6 if w>.04 else 7
def make(out,f,walk):
    n=52 if walk else 40;F=[]  # 왼쪽으로 걸으니 바닥은 오른쪽으로 흐른다. 게임의 걷기는 1초에 1.45바퀴
    for k in range(n):
        t=k*T/1000;im=Image.new('RGBA',(WW,HH));x=n-k if walk else 0;b=bg.crop((60+x,0,60+x+WW,60)).resize((WW,60));im.paste(b.crop((0,0,WW,12)),(0,0));im.paste(b,(0,12))
        im.alpha_composite(f[int(k/n*3*8)%8 if walk else swing(t-.5) if t>=.5 else 0],(32,HH-56-2));F.append(im.convert('RGB').resize((WW*S,HH*S),0))
    F[0].save(H+out,save_all=True,append_images=F[1:],duration=T,loop=0,lossless=True,method=4)
W=G+'art/drafts/monsters/sky1/motion/'
for o,p,w in (('walk_pl',G+'art/walk/hound.png',1),('walk_gpt',H+'walk3_8.png',1),('walk_repaint',H+'../repaint/walk_1차.png',1),('walk_repaint2',H+'../repaint/walk_2차.png',1),('walk_repaint3',H+'../repaint/walk_3차.png',1),('walk_repaint4',H+'../repaint/walk.png',1),('atk_pl',G+'art/walk/hound_atk.png',0),('atk_gpt',H+'atk_8.png',0)): make('show_'+o+'.webp',spr(p),w)
