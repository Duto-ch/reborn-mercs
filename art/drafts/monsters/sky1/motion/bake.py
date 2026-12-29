"""PixelLab animate_image 결과(아홉 칸, 끝 칸은 첫 칸과 같음)를 art/walk/hound*.png 여덟 칸으로. python3 art/drafts/monsters/sky1/motion/bake.py"""
import os, numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));P=np.unique(o[o[...,3]>0][:,:3],axis=0).astype(int)
P=np.vstack([P,[[178,34,52]]])  # 입 안 빨강
for src,out in (('walk1','hound'),('paw','hound_atk')):
    s=np.array(Image.open(H+src+'.png').convert('RGBA'))[:,:448].copy();a=s[...,3]>127
    for f in range(8):  # 떨어져 나온 티끌
        c=a[:,f*56:f*56+56];l,n=nd.label(c,np.ones((3,3)))
        for i in range(1,n+1):
            if (l==i).sum()<8: c[l==i]=False
    c=s[a][:,:3].astype(int);d=((c[:,None]-P[None])**2).sum(2);print(out,'칸',[int(a[:,f*56:f*56+56].sum()) for f in range(8)],'가장 먼 색 차이',int(d.min(1).max()**.5))
    r=np.zeros_like(s);r[a]=np.c_[P[d.argmin(1)],np.full(len(c),255)];Image.fromarray(r).save(H+'walk_픽셀랩.png' if out=='hound' else G+f'art/walk/{out}.png')  # 걷기는 repaint/walk.py 것을 쓴다
