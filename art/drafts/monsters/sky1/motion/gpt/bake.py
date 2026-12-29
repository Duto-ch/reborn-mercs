"""GPT 시트(4x2칸, 도트 하나가 8px)를 perfect-pixel로 224x112 격자에 맞추고 여덟 칸 한 줄로. python3 art/drafts/monsters/sky1/motion/gpt/bake.py"""
import os, numpy as np
from PIL import Image
from scipy import ndimage as nd
from perfect_pixel import get_perfect_pixel
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));O=np.array(Image.open(G+'art/walk/hound.png').convert('RGBA'))[:,:56]
P=np.vstack([np.unique(o[o[...,3]>0][:,:3],axis=0),[[178,34,52]]]).astype(int)
for src in ('walk3','atk'):
    A=np.array(Image.open(H+src+'.png').convert('RGB'));out=np.zeros((56,448,4),'uint8')
    for i in range(8):  # 칸마다 몸만 잘라 맞추고 자리는 원본 좌표로 잡는다(한꺼번에 돌리면 격자선이 더 생겨 칸이 밀린다)
        k=A[i//4*448:i//4*448+448,i%4*448:i%4*448+448].astype(int);m=np.minimum(k[...,0],k[...,2])-k[...,1]<90;l,n=nd.label(m);m=l==1+np.argmax(nd.sum(m,l,range(1,n+1)))
        ys,xs=np.where(m);y0,x0=ys.min(),xs.min();w,h=round((xs.max()+1-x0)/8),round((ys.max()+1-y0)/8);k[~m]=(255,0,255)
        _,_,g=get_perfect_pixel(k[y0:ys.max()+1,x0:xs.max()+1].astype('uint8'),sample_method='majority',grid_size=(w,h),refine_intensity=.2,fix_square=False)
        g=np.asarray(g).astype(int);print((w,h),g.shape[1::-1],end=' ');c=np.full((56,56,3),(255,0,255));X=round(x0/8);c[50-g.shape[0]:50,X:X+g.shape[1]]=g;a=np.minimum(c[...,0],c[...,2])-c[...,1]<90
        f=np.zeros((56,56,4),'uint8');f[a]=np.c_[P[((c[a][:,None]-P[None])**2).sum(2).argmin(1)],np.full(a.sum(),255)]
        out[:,i*56:i*56+56]=O if i==0 else f
    print();Image.fromarray(out).save(H+src+'_8.png')
