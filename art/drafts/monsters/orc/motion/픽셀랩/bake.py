"""PixelLab animate_image 결과(아홉 칸)를 게임용 여덟 칸으로: 색을 orc.png의 팔레트로 맞추고 티끌을 지운다. python3 art/drafts/monsters/orc/motion/픽셀랩/bake.py"""
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/'
o=np.array(Image.open(H+'../../orc.png').convert('RGBA'));P=np.unique(o[o[...,3]>0][:,:3],axis=0).astype(int)
P=np.vstack([P,[[243,237,220]]])   # 휘두른 자국
# 걷기 끝 칸은 첫 칸과 같아서 뺀다. 내려찍기는 [선 자세 · 준비 넷 · 타격 · 거두기 둘]: 젖힌 채 버티는 세 칸은 날이 온전한 첫째 것을 두 번 쓴다
def onehand(m):
    """한 손 휘두르기의 타격 두 칸: 픽셀랩이 앞에 그려 넣은 둘째 주먹을 지우고 자루를 뒤 주먹까지 잇는다"""
    m=m.copy();INK=(0x2b,0x1d,0x2f,255);HI,LO=[tuple(c) for c in o[(o[...,3]>0)&(o[...,0]>140)&(o[...,0]<175)&(o[...,2]<70)][:1]][0],(0x6b,0x3b,0x2b,255)
    for k,cut,x0,y0,sl in((2,{46:(9,10),47:(8,14),48:(8,14),49:(8,14),50:(7,14),51:(7,13),52:(8,13),53:(9,13),54:(10,12)},8,47.5,.36),
                          (3,{47:(10,10),48:(9,16),49:(8,16),50:(8,14),51:(7,14),52:(7,14),53:(7,13),54:(8,13),55:(10,12)},7,50.5,.26)):
        X=k*80+18
        for y,(a,b) in cut.items(): m[y,X+a:X+b+1]=0
        for x in range(x0,15):
            c=int(y0+(x-x0+1)*sl);col=[INK,HI,LO,INK]
            for d in range(4):
                if m[c-1+d,X+x,3]==0 or d in(1,2): m[c-1+d,X+x]=col[d]
    for k,y in((2,49),(2,51),(3,51),(3,53)): m[y,k*80+34:k*80+37]=(0x5f,0x63,0x41,255)   # 손가락 골
    return m
SRC=lambda n:np.array(Image.open(H+n+'.png'))
one,rdy,sl=SRC('one1'),SRC('one_ready'),onehand(SRC('one_slash'))
Image.fromarray(np.hstack([t[:,i*80:i*80+80] for t,i in((one,0),(one,1),(rdy,3),(sl,0),(sl,1),(sl,2),(sl,3),(sl,7))])).save(H+'one.png')   # 대기, 준비 넷, 타격, 거두기 둘
for src,out,pick in(('walk1','walk',range(8)),('atk1','attack',(0,1,2,3,3,6,7,8)),('one','attack_한손',range(8))):
    s=np.array(Image.open(H+src+'.png'));c=s.shape[0];F=[]
    for n,i in enumerate(pick):
        f=s[:,i*c:i*c+c].copy();a=f[...,3]>127;l,_=nd.label(a,np.ones((3,3)));a&=(np.bincount(l.ravel())>=8)[l]
        q=f[a][:,:3].astype(int);d=((q[:,None]-P[None])**2).sum(2);r=np.zeros_like(f);r[a]=np.c_[P[d.argmin(1)],np.full(len(q),255)]
        if out=='walk' and n==7: t=r[43:,:14];t[(t[...,0]>120)&(t[...,2]<80)]=(0x54,0x2f,0x29,255)   # 먼 발 코만 밝아진 것
        ys,xs=np.where(a);print(out,n,'상자',xs.min(),ys.min(),xs.max()+1,ys.max()+1,'색 차이',round(d.min(1).max()**.5));F.append(r)
    Image.fromarray(np.hstack(F)).save(H+out+'.png')
