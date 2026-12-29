"""수호견 걷기 리페인트 4차(빛과 그늘 두 영역): 어깨와 허벅지(고관절)까지 통째로 움직인다. python3 art/drafts/monsters/sky1/motion/repaint/walk.py
원화에서 머리, 목걸이, 등, 꼬리만 쓰고 배와 다리 넷은 새로 그린다. 외곽선 규칙: 바깥은 어두운 1도트, 겹친 모서리는 지운다, 안쪽 경계는 색 선"""
import os, math, numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));c=lambda h:np.array(tuple(bytes.fromhex(h))+(255,),'uint8')
OUT,IN,MID=c('2b1d2f'),c('392036'),c('5b424c');E,A,B8,B7,B6=map(c,('f1e3c4','c5b79f','ab9c8c','98877f','826e6f'))
NEAR=(E,B8,B8,MID);FAR=(B7,B6,B6,MID);C4=nd.generate_binary_structure(2,1);X0,Y0=8,17;GY=Y0+31;Q=4
sy,sx=np.mgrid[0:56*Q,0:56*Q];sy=(sy+.5)/Q-.5;sx=(sx+.5)/Q-.5
DUTY,REACH,LIFT=.6,5.6,2.5
#          고관절     디딘 발 가운데 윗다리 아랫다리 시작 색
LEGS=dict(ff=((14.5,20.5),13,5.2,4.6,.75,FAR),fh=((28,20.5),27.5,5,4.6,.5,FAR),nh=((29,20),30,5,4.6,0,NEAR),nf=((18,20.5),16.5,5.2,4.6,.25,NEAR))
def foot(p):
    p%=1
    if p<DUTY: return -REACH+2*REACH*p/DUTY,0
    q=(p-DUTY)/(1-DUTY);return REACH-2*REACH*(.5-.5*math.cos(math.pi*q)),LIFT*math.sin(math.pi*q)
def cap(a,b,ra,rb):
    vx,vy=b[0]-a[0],b[1]-a[1];t=np.clip(((sx-a[0])*vx+(sy-a[1])*vy)/(vx*vx+vy*vy+1e-6),0,1);d=np.hypot(sx-a[0]-t*vx,sy-a[1]-t*vy);r=ra+(rb-ra)*t
    return d/r,(sx-a[0]-t*vx)/r,(sy-a[1]-t*vy)/r,r  # 가운데서 떨어진 정도, 면의 방향, 굵기
def lit(nx,ny): return -.5*nx-.62*ny+.6*np.sqrt(np.clip(1-nx*nx-ny*ny,0,1))  # 왼쪽 위 앞에서 오는 빛
def down(m): return m.reshape(56,Q,56,Q).mean((1,3))
def leg(k,ph,bob):
    (hx,hy),fx,L1,L2,st,pal=LEGS[k];hind=k[1]=='h';dx,up=foot(ph-st+1);slim=k=='fh' and dx>0;h=(X0+hx+dx*.14,Y0+hy+bob);px,py=round(X0+fx+dx),round(GY-up)  # 고관절도 다리를 따라 조금 돈다
    an=(px+(2.4 if slim else 1.9 if hind else .9)+(up*.35),py-(4 if hind else 2.8));L1,L2=(4.6,4.4) if slim else (L1,L2);d=math.hypot(an[0]-h[0],an[1]-h[1]);m=min(d,L1+L2-.05)
    t=math.atan2(an[1]-h[1],an[0]-h[0]);b=math.acos(max(-1,min(1,(L1*L1+m*m-L2*L2)/(2*L1*m))))*(1 if hind and not slim else -1);kn=(h[0]+L1*math.cos(t+b),h[1]+L1*math.sin(t+b))
    P=[cap(h,kn,2.6 if slim else (4.7 if hind else 3.9)-(pal is FAR)*.7,1.7 if slim else 2.8 if hind else 2.5),cap(kn,an,1.7 if slim else 2.5 if hind else 2.4,1.3 if slim else 1.6 if hind else 1.8),cap(an,(px+(1.6 if slim else .3),py-1),1.3 if slim else 1.6 if hind else 1.8,1.3 if slim else 1.8)]  # 먼 뒷다리는 뒤로 뻗을 때 정강이만 보이므로 발목을 잘록하게
    s=down(np.min([q[0] for q in P],0)<=1)>=.5;z=[np.where(q[0]<=1,q[3]*np.sqrt(np.clip(1-q[0]**2,0,1)),-1) for q in P];i=np.argmax(z,0)[None]  # 가장 앞으로 나온 덩어리의 면을 쓴다
    pick=lambda n:np.take_along_axis(np.array([q[n] for q in P]),i,0)[0]
    v=down(np.where(np.min([q[0] for q in P],0)<=1,lit(pick(1),pick(2)),0))/np.maximum(down((np.min([q[0] for q in P],0)<=1)*1.),.01)
    Yy,Xx=np.mgrid[0:56,0:56];paw=(Yy<=py)&(Yy>=py-2)&(Xx>=px-3)&(Xx<=px+3);paw&=~((Yy==py-2)&(Xx<px-1+2*slim));s=(s&(Yy<=py))|paw
    s=nd.binary_opening(s,C4)|paw;s=((nd.convolve(s.astype(int),np.ones((3,3),int),mode='constant')>=(4 if slim else 5))&(Yy<=py))|paw;s&=Yy>=Y0+19+bob;  # 튀어나온 한 칸을 깎고 등선 위로는 넘지 않는다
    # 양감은 외곽선이 맡는다. 면은 빛받는 곳과 그늘 둘로만 끊고, 그늘은 대비 있는 한 색
    sh=(v<(.2 if pal is NEAR else .3))&s;n=nd.convolve(sh.astype(int),np.ones((3,3),int),mode='constant');sh=((sh&(n>=4))|(n>=6))&s  # 외톨이 도트 정리
    f=np.zeros((56,56,4),'uint8');f[s]=pal[0];f[sh]=pal[1]
    if pal is NEAR:  # 원화의 대리석 무늬: 빛받는 면에만, 고관절에 붙어 같이 움직인다
        for x,y in ((-2,1),(-1,1),(1,3)) if hind else ((-3,1),(-2,1),(0,3),(1,3)):
            q=(round(h[1]+y),round(h[0]+x))
            if s[q] and not sh[q]: f[q]=A
    f[~s]=0
    f[paw]=pal[0];f[paw&(Xx>=px+2)]=pal[1];f[paw&(Yy==py)&((Xx==px-2)|(Xx==px))]=pal[3];f[paw&(Yy==py-2)&(Xx>=px+2)]=pal[2]
    return s,f,h
def torso(bob,i):
    t=np.zeros((56,56,4),'uint8')
    for y in range(25):
        for x in range(39):
            if not o[y,x,3] or (x>=14 and y>=19 and x<34 and tuple(o[y,x,:3]) not in GOLD and y>=19+(x>30)*-0): continue
            if x<14 and y>=22 and x<9: continue
            t[Y0+y+bob,X0+x+(x>=32 and y<=17)*[0,0,1,1,0,0,0,0][i]]=o[y,x]
    for x in range(13,34):  # 배: 가슴은 깊고 뒤로 갈수록 올라간다
        end=25 if x<20 else 24 if x<28 else 23 if x<31 else 22 if x<33 else 20
        for y in range(19,end+1):
            if t[Y0+y+bob,X0+x,3]==0: t[Y0+y+bob,X0+x]=E if y<end-2 else B8
    t[Y0+19+bob,X0+23]=IN;return t
GOLD={tuple(bytes.fromhex(h)) for h in('80522b','b27c2b','cf9a30','e8b53a','f8d456')}|{tuple(OUT[:3]),tuple(IN[:3])}
def frame(i):
    p=i/8;bob=[0,1,0,0][i%4];im=np.zeros((56,56,4),'uint8');t=torso(bob,i);T=t[...,3]>0
    for k in ('fh','ff'): s,f,_=leg(k,p,bob);r=nd.binary_dilation(s,C4)&~s;im[r]=OUT;im[s]=f[s]
    dk=(t[...,:3]==OUT[:3]).all(2)|(t[...,:3]==IN[:3]).all(2);r=nd.binary_dilation(T&~dk,C4)&~T;yy=np.mgrid[0:56,0:56][0];im[r&(yy>Y0+17)]=IN;im[T]=t[T]
    for k in ('nh','nf'):
        s,f,h=leg(k,p,bob);r=nd.binary_dilation(s,C4)&~s&(yy>=Y0+19+bob)
        for y,x in zip(*np.where(r)):
            if not T[y,x]: im[y,x]=OUT
            elif y>=h[1]+4: im[y,x]=IN
            elif y>=h[1]+2: im[y,x]=B6
            elif y>=h[1] and x<h[0]: im[y,x]=A
        g=T&s&(yy<h[1]-1);im[s&~g]=f[s&~g]  # 어깨 위쪽은 등과 이어진다
    # 겹친 모서리(더블 픽셀): 색 칸과 맞닿지 않는 바깥 어두운 도트는 지운다
    d=(im[...,3]>0)&((im[...,:3]==OUT[:3]).all(2)|(im[...,:3]==IN[:3]).all(2));fill=(im[...,3]>0)&~d;e=(im[...,3]==0)
    d&=yy>Y0+18;im[d&nd.binary_dilation(e,C4)&~nd.binary_dilation(fill,C4)]=0
    l,n=nd.label(im[...,3]==0)
    for j in range(1,n+1):
        if (l==j).sum()<3 and np.where(l==j)[0].min()>=Y0+25: im[l==j]=OUT  # 다리 사이의 한두 칸짜리 구멍
    # 꼬리 밑에서 몸과 먼 다리의 선이 뭉친 곳은 먼 다리 색으로 푼다
    d=(im[...,3]>0)&(im[...,:3].astype(int).sum(2)<170);e=nd.binary_dilation(im[...,3]==0,C4);q=d&~e&(nd.convolve(d.astype(int),np.ones((3,3),int),mode='constant')>=7);q[:Y0+19]=0;q[Y0+28:]=0;q[:,:X0+24]=0;im[q]=B6
    return im
S=np.concatenate([frame(i) for i in range(8)],1);[Image.fromarray(S).save(p) for p in (H+'walk.png',G+'art/walk/hound.png')]  # 게임에 쓰는 걷기
if __name__=='__main__':
    for i in range(8): assert sum(foot(i/8-LEGS[k][4]+1)[1]==0 for k in LEGS)>=2
    d=[LEGS['nf'][1]+foot(i/8-.25+1)[0]-LEGS['ff'][1]-foot(i/8-.75+1)[0] for i in range(8)];assert min(d)<0<max(d)
    print('앞발 간격',[round(v,1) for v in d],'색',len(np.unique(S[S[...,3]>0],axis=0)),'발밑',[int(np.where(S[:,i*56:i*56+56,3].any(1))[0].max()) for i in range(8)])
