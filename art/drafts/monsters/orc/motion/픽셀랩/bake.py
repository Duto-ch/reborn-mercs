"""PixelLab animate_image 결과(아홉 칸)를 게임용 여덟 칸으로: 색을 orc.png의 팔레트로 맞추고 티끌을 지운다. python3 art/drafts/monsters/orc/motion/픽셀랩/bake.py"""
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/'
o=np.array(Image.open(H+'../../orc.png').convert('RGBA'));P=np.unique(o[o[...,3]>0][:,:3],axis=0).astype(int)
P=np.vstack([P,[[243,237,220]]])   # 휘두른 자국
# 걷기 끝 칸은 첫 칸과 같아서 뺀다. 내려찍기는 [선 자세 · 준비 넷 · 타격 · 거두기 둘]: 젖힌 채 버티는 세 칸은 날이 온전한 첫째 것을 두 번 쓴다
for src,out,pick in(('walk1','walk',range(8)),('atk1','attack',(0,1,2,3,3,6,7,8))):
    s=np.array(Image.open(H+src+'.png'));c=s.shape[0];F=[]
    for n,i in enumerate(pick):
        f=s[:,i*c:i*c+c].copy();a=f[...,3]>127;l,_=nd.label(a,np.ones((3,3)));a&=(np.bincount(l.ravel())>=8)[l]
        q=f[a][:,:3].astype(int);d=((q[:,None]-P[None])**2).sum(2);r=np.zeros_like(f);r[a]=np.c_[P[d.argmin(1)],np.full(len(q),255)]
        if out=='walk' and n==7: t=r[43:,:14];t[(t[...,0]>120)&(t[...,2]<80)]=(0x54,0x2f,0x29,255)   # 먼 발 코만 밝아진 것
        ys,xs=np.where(a);print(out,n,'상자',xs.min(),ys.min(),xs.max()+1,ys.max()+1,'색 차이',round(d.min(1).max()**.5));F.append(r)
    Image.fromarray(np.hstack(F)).save(H+out+'.png')
