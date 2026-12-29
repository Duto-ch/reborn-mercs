"""굴곡 있는 팔다리. 뼈마다 양옆 굵기를 따로 적는다(근육이 불룩한 자리가 양쪽에서 서로 어긋난다). 마디는 한 덩어리로 잇고 외곽선은 바깥에만."""
import math,numpy as np
from scipy import ndimage as nd
C=56;YY,XX=np.mgrid[0:C,0:C].astype(float)
hx=lambda c:np.array((*bytes.fromhex(c),255),'uint8')
INK=hx('2b1d2f');CREASE=hx('3f4632');SKIN=[hx(c) for c in('5f6341','7d7f4b','989655','b3ae6a')];DARK=[hx(c) for c in('3f4632','5f6341','7d7f4b','989655')]
new=lambda:np.zeros((C,C,4),'uint8')
# (진행 방향 왼쪽 굵기, 오른쪽 굵기). 시작에서 끝까지 고르게 나눈 자리
UPPER=([3.4,4.3,4.1,3.0,2.7],[3.2,3.5,4.4,3.9,2.6])      # 삼두는 위쪽, 이두는 아래쪽이 불룩
FORE=([2.7,4.3,4.0,2.9,2.1],[2.6,3.3,3.5,2.7,2.1])       # 팔꿈치 바로 아래가 굵고 손목이 가늘다
THIGH=([4.2,4.0,3.5,2.9,2.7],[3.6,4.8,4.7,3.7,2.8])      # 앞(왼쪽 화면)이 불룩하고 무릎에서 잘록
SHIN=([2.8,3.4,3.3,3.0,2.9],[2.8,2.7,2.7,2.8,2.9])       # 뒤가 불룩한 종아리
def bone(p,q,w):
    dx,dy=q[0]-p[0],q[1]-p[1];l=math.hypot(dx,dy);ux,uy=dx/l,dy/l
    t=((XX-p[0])*ux+(YY-p[1])*uy)/l;d=-(XX-p[0])*uy+(YY-p[1])*ux   # d>0: 진행 방향 오른쪽(화면 기준)
    k=np.linspace(0,1,5);tc=np.clip(t,0,1);r=np.where(d<0,np.interp(tc,k,w[0]),np.interp(tc,k,w[1]))
    over=np.maximum(np.maximum(-t,t-1),0)*l;m=np.hypot(d,over)<=r
    e=.12;s=np.where(d<0,np.interp(tc+e,k,w[0])-np.interp(tc-e,k,w[0]),np.interp(tc+e,k,w[1])-np.interp(tc-e,k,w[1]))/(2*e*l)
    n=d/r;nx=-uy*n-ux*s*1.1;ny=ux*n-uy*s*1.1             # 옆으로 도는 면 + 불룩한 근육의 앞뒤 면
    return m,-(nx*.62+ny*.78)
def flesh(bones,skin=SKIN):
    """bones: [(시작, 끝, 굵기)]. 뒤에 적은 뼈가 앞에 온다"""
    M=np.zeros((C,C),bool);T=np.zeros((C,C),int);cr=np.zeros((C,C),bool)
    for p,q,w in bones:
        m,v=bone(p,q,w);t=np.digitize(v,[-.62,-.18,.5]);far=np.hypot(XX-p[0],YY-p[1])>w[0][0]+1.2
        edge=nd.binary_dilation(m)&~m&M&far;cr=(cr&~m)|edge
        T[m]=t[m];M|=m
    # 홀로 튄 명암은 이웃을 따른다
    for _ in range(2):
        cnt=np.stack([nd.convolve(((T==k)&M).astype(int),np.array([[0,1,0],[1,0,1],[0,1,0]]),mode='constant') for k in range(4)])
        own=np.take_along_axis(cnt,T[None],0)[0];T=np.where(M&(own==0),cnt.argmax(0),T)
    L=new()
    for k in range(4): L[M&(T==k)]=skin[k]
    L[cr]=CREASE;return L
def ink(L):
    m=L[...,3]>0;L[nd.binary_dilation(m)&~m]=INK;return L
def over(D,s): D[s[...,3]>0]=s[s[...,3]>0]
FURC=[hx(c) for c in('b88b6e','dfbc96','edd9b7')]
def cuff(L,E,W,t=.62):
    """손목을 두른 털. 팔보다 조금 넓고, 손 쪽 가장자리는 들쭉날쭉"""
    dx,dy=W[0]-E[0],W[1]-E[1];l=math.hypot(dx,dy);ux,uy=dx/l,dy/l;x=E[0]+dx*t;y=E[1]+dy*t
    a=(XX-x)*ux+(YY-y)*uy;d=-(XX-x)*uy+(YY-y)*ux;bow=.09*d*d                # 둥근 손목을 따라 휜다
    m=(np.abs(d)<=3.6-.25*np.abs(a))&(a>=-1.2-bow*.6)&(a<=1.3-bow*.6+(np.round(d)%2)*.8)
    n=-(-uy*d*.62+ux*d*.78)/3.6;L[m]=FURC[1];L[m&(n>.05)]=FURC[2];L[m&(n<-.5)]=FURC[0];return L
