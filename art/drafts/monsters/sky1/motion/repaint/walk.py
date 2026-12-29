"""수호견 걷기 리페인트 7차: 원화의 다리 도트를 줄 단위로 밀어 걷게 한다(털 무늬가 대기, 공격과 같다). python3 art/drafts/monsters/sky1/motion/repaint/walk.py
고관절은 거의 그대로, 아래로 갈수록 많이 밀린다. 먼 다리 둘은 같은 다리를 한 단계 어둡게 쓰고, 픽셀랩처럼 가까운 다리 안쪽에 둔다"""
import os, math, numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));c=lambda h:np.array(tuple(bytes.fromhex(h))+(255,),'uint8')
OUT,IN,MID=c('2b1d2f'),c('392036'),c('5b424c');E,C,A,B8,B7,B6=map(c,('f1e3c4','dacbb1','c5b79f','ab9c8c','98877f','826e6f'))
C4=nd.generate_binary_structure(2,1);X0,Y0=8,17;DUTY,REACH,LIFT=.6,5,2.4;TOP=20
# 원화에서 떼어 낸 다리: 줄마다 왼쪽, 오른쪽 끝
FRONT={20:(15,21),21:(15,21),22:(14,21),23:(14,21),24:(14,21),25:(15,21),26:(16,21),27:(16,21),28:(16,21),29:(15,21),30:(14,21),31:(14,21)}
HIND={20:(28,32),21:(28,32),22:(28,33),23:(28,32),24:(27,32),25:(27,33),26:(27,34),27:(28,34),28:(31,35),29:(31,35),30:(31,36),31:(31,36)}
def part(R):
    t={y:o[y,a:b+1].copy() for y,(a,b) in R.items()};dk=lambda p:int(p[:3].sum())<170
    for y,p in t.items():
        for i in range(len(p)):
            if dk(p[i]) or (y in (25,26) and R is FRONT and i<4 and p[i][:3].sum()<400): p[i]=E if y<28 else A  # 원화에서 다리를 가르던 선과 가슴 그늘
    if R is FRONT: t[25]=np.array([A,E,E,E,E,A,B8]);t[26]=np.array([E,E,E,E,A,B8])  # 다리를 가로지르던 그늘 줄
    return t
# 발은 기준 하나를 네 다리가 같이 쓴다: 가까운 발 7도트, 먼 발은 한 도트 작게
PAW={0:{29:(1,[E,B6,B6,A,A,B8]),30:(0,[C,E,E,E,B6,A,B8]),31:(0,[E,MID,E,MID,E,B7,B6])},1:{29:(1,[E,B6,A,A,B8]),30:(0,[C,E,E,B6,A,B8]),31:(0,[E,MID,E,MID,B7,B6])}}
def limb(R,far):  # 줄마다 (왼쪽 끝, 도트들). 발목은 발보다 두 도트 가늘게
    T=part(R);right=21 if R is FRONT else 36;w=7-far;L={}
    for y,p in T.items():
        a=R[y][0]
        if y>=29: d,p=PAW[far][y];a=right-w+1+d;p=np.array(p)
        elif R is FRONT and y>=25: p=p[-(5-far):];a=right-len(p)+1
        elif R is HIND and y==28: p=p[-(5-far):];a=35-len(p)+1
        elif far: p=p[1:];a+=1
        L[y]=(a,p)
    return L
#        다리  떼어 낸 발 가운데, 고관절 옮김, 디딘 발 가운데, 시작, 먼 쪽
LEGS=dict(ff=(FRONT,limb(FRONT,1),18.5,-3,14,.75,1),fh=(HIND,limb(HIND,1),33.5,-3,27,.5,1),nh=(HIND,limb(HIND,0),33,0,31.5,0,0),nf=(FRONT,limb(FRONT,0),18,0,17,.25,0))
DARK={tuple(a[:3]):b for a,b in ((E,B8),(C,B8),(A,B7),(B8,B6),(B7,B6),(B6,B6))}
def foot(p):
    p%=1
    if p<DUTY: return -REACH+2*REACH*p/DUTY,0
    q=(p-DUTY)/(1-DUTY);return REACH-2*REACH*(.5-.5*math.cos(math.pi*q)),LIFT*math.sin(math.pi*q)
def leg(k,ph,bob):
    R,T,rest,hip,fx,st,far=LEGS[k];dx,up=foot(ph-st+1);dx*=.65 if k=='fh' else 1;up=round(up);im=np.zeros((56,56,4),'uint8');sh=fx+dx-rest
    for y in range(TOP+bob,32-up):
        if y>=29-up: src=y+up
        else: src=round(TOP+(y-TOP-bob)*(28-TOP)/(28-up-TOP-bob))  # 발을 들거나 몸이 내려오면 그만큼 다리가 접힌다
        k_=min(1,(src-TOP)/(28-TOP));k_=k_*k_*(3-2*k_)*.4+k_*.6  # 고관절은 천천히, 발목으로 갈수록 많이
        knee=(1 if R is HIND else -1)*-up*.7*math.sin(math.pi*min(1,(src-TOP)/9))  # 든 다리는 무릎이 꺾인다
        a,p=T[src];x=X0+a+round(hip*(1-k_)+sh*k_+knee)
        im[Y0+y,x:x+len(p)]=[DARK.get(tuple(q[:3]),MID) for q in p] if far else p
    return im
def torso(bob,i):
    t=np.zeros((56,56,4),'uint8')
    for y in range(25):
        for x in range(39):
            if not o[y,x,3] or (x<9 and y>=22): continue
            q=o[y,x]
            if 14<=x<=32 and y>=21 and int(q[:3].sum())<330: q=A  # 원화에서 다리를 가르던 선
            if 13<=x<=32 and y>=24: q=B8
            t[Y0+y+bob,X0+x+(x>=32 and y<=17)*[0,0,1,1,0,0,0,0][i]]=q
    t[Y0+25+bob,X0+13:X0+31]=B6;return t
def frame(i):
    p=i/8;bob=[0,1,0,0][i%4];im=np.zeros((56,56,4),'uint8');t=torso(bob,i);T=t[...,3]>0;yy=np.mgrid[0:56,0:56][0]
    near=leg('nh',p,bob)[...,3]>0
    for k in ('fh','ff'):
        f=leg(k,p,bob);s=f[...,3]>0
        if k=='fh' and abs(np.where(near[Y0+28])[0].mean()-np.where(s[Y0+28])[0].mean())<4.5:  # 두 뒷다리가 겹치면 엉덩이 뒤로 조각이 남지 않게 숨긴다
            for y in range(56):
                n=np.where(near[y])[0];s[y,(n.max() if len(n) else 0):]=0
        im[nd.binary_dilation(s,C4)&~s]=OUT;im[s]=f[s]
    dk=(t[...,:3].astype(int).sum(2)<170);r=nd.binary_dilation(T&~dk,C4)&~T;im[r&(yy>Y0+17)]=IN;im[T]=t[T]
    for k in ('nh','nf'):
        f=leg(k,p,bob);s=f[...,3]>0;r=nd.binary_dilation(s,C4)&~s
        for y,x in zip(*np.where(r)):
            if not T[y,x]: im[y,x]=OUT
            elif y>=Y0+24+bob: im[y,x]=IN
            elif y>=Y0+22+bob: im[y,x]=B6
        im[s]=f[s]
    d=(im[...,3]>0)&(im[...,:3].astype(int).sum(2)<170);fill=(im[...,3]>0)&~d;e=im[...,3]==0  # 겹친 모서리(더블 픽셀)
    d&=yy>Y0+18;im[d&nd.binary_dilation(e,C4)&~nd.binary_dilation(fill,C4)]=0
    l,n=nd.label(im[...,3]==0)
    for j in range(1,n+1):
        if (l==j).sum()<3 and np.where(l==j)[0].min()>=Y0+25: im[l==j]=OUT  # 다리 사이의 한두 칸짜리 구멍
    return im
S=np.concatenate([frame(i) for i in range(8)],1);[Image.fromarray(S).save(p) for p in (H+'walk.png',G+'art/walk/hound.png')]  # 게임에 쓰는 걷기
def dense(m):  # 몸통과 다리에서 이웃한 털 도트의 색이 바뀌는 비율
    r=[]
    for i in range(8):
        a=m[34:51,i*56:i*56+56].astype(int);g=a[...,:3].sum(2);f=(a[...,3]>0)&(g>330)&(a[...,0]-a[...,2]<90);h=f[:,1:]&f[:,:-1];v=f[1:]&f[:-1]
        r.append((((abs(g[:,1:]-g[:,:-1])>20)&h).sum()+((abs(g[1:]-g[:-1])>20)&v).sum())/(h.sum()+v.sum()))
    return r
if __name__=='__main__':
    for i in range(8): assert sum(foot(i/8-LEGS[k][5]+1)[1]==0 for k in LEGS)>=2
    d=[LEGS['nf'][4]+foot(i/8-.25+1)[0]-LEGS['ff'][4]-foot(i/8-.75+1)[0] for i in range(8)];assert min(d)<0<max(d)
    for k in LEGS:  # 어느 칸에서든 가까운 발 둘끼리, 먼 발 둘끼리 크기가 같다
        for i in range(8): m=leg(k,i/8,0)[...,3]>0;assert m[np.where(m.any(1))[0].max()].sum()==7-LEGS[k][6],k
    D=dense(S);print('털 밀도',[round(v,2) for v in D],'공격',[round(v,2) for v in dense(np.array(Image.open(G+'art/walk/hound_atk.png').convert('RGBA')))]);assert min(D)>.36
