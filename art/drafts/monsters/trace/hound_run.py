"""본뜬 관절(dog_run.json)에 수호견을 입힌다 → hound_run.png (72x56 열두 칸). python3 art/drafts/monsters/trace/hound_run.py
머리, 목걸이, 꼬리는 원화를 옮기고, 몸통은 원화 도트를 고관절과 어깨 사이에서 늘이고 줄인다. 발은 기준 하나(가까운 쪽 7, 먼 쪽 6도트)"""
import os,json,math,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));J=json.load(open(H+'dog_run.json'))
c=lambda h:np.array(tuple(bytes.fromhex(h))+(255,),'uint8');OUT,IN,MID,E,C,A,B8,B7,B6=map(c,('2b1d2f','392036','5b424c','f1e3c4','dacbb1','c5b79f','ab9c8c','98877f','826e6f'))
DARK={tuple(a[:3]):b for a,b in ((E,B8),(C,B8),(A,B7),(B8,B6),(B7,B6),(B6,B6))}
W,GY,K=72,48,1.25;C4=nd.generate_binary_structure(2,1);yy,xx=np.mgrid[0:56,0:W];Q=4
sy,sx=np.mgrid[0:56*Q,0:W*Q];sy=(sy+.5)/Q-.5;sx=(sx+.5)/Q-.5
T=lambda p:np.array([38-(p[0]-19)*K,GY-(J['ground']-p[1])*K])  # 개 좌표 → 수호견 좌표(왼쪽을 본다)
SH,HP=np.array([18,21.5]),np.array([29,21.5])  # 원화의 어깨, 고관절
EDGE={**{y:23 for y in range(17)},17:20,18:19,19:16,20:15,21:13}  # 줄마다 목걸이의 오른쪽 끝
head=np.zeros_like(o);tail=np.zeros_like(o);body=np.zeros_like(o)
for y in range(33):
    for x in range(39):
        if not o[y,x,3]: continue
        if y<25 and x<=EDGE.get(y,12) and not(x<9 and y>=22): head[y,x]=o[y,x]
        elif y<=21 and x>=33: tail[y,x]=o[y,x]
        elif y<=25 and 12<=x<=33:
            q=o[y,x];dk=int(q[:3].sum())<330;body[y,x]=A if dk and y>=19 else (q if not dk else (0,0,0,0))
for y in range(14,26):  # 몸통 안의 빈 곳과 배 밑 그늘
    for x in range(12,34):
        if y>=24 and (body[y,x,3] or x<33): body[y,x]=B8
        elif y>=17 and not body[y,x,3] and x<23: body[y,x]=E if (x+y*2)%5 else A
PAW={0:[[None,E,B6,B6,A,A,B8],[C,E,E,E,B6,A,B8],[E,MID,E,MID,E,B7,B6]],1:[[None,E,B6,A,A,B8],[C,E,E,B6,A,B8],[E,MID,E,MID,B7,B6]]}
SPECK=[(.12,-.3),(.14,-.05),(.3,.1),(.32,.35),(.45,-.35),(.47,-.1),(.62,.05),(.78,-.2)]
def cap(a,b,ra,rb):
    v=b-a;t=np.clip(((sx-a[0])*v[0]+(sy-a[1])*v[1])/(v@v+1e-6),0,1);r=ra+(rb-ra)*t;return np.hypot(sx-a[0]-t*v[0],sy-a[1]-t*v[1])<=r
def leg(root,kn,ft,hind,far):
    im=np.zeros((56,W,4),'uint8');fx,fy=ft;py=min(GY,round(fy+.4));back=fx-root[0]>4 and py<GY-1;w=7-far;s0=.9 if far else 1
    an=np.array([fx+(1.2 if not back else -1),py-(3 if not back else 2.5)]);s=cap(root,kn,(4.6 if hind else 3.9)*s0,2.7*s0)|cap(kn,an,2.7*s0,1.9*s0)
    s=s.reshape(56,Q,W,Q).mean((1,3))>=.5;im[s]=E
    sh=s&~(np.roll(s,-2,1)&np.roll(s,-1,0));n=nd.convolve(sh.astype(int),np.ones((3,3),int));im[sh&(n>=4)]=B8  # 빛 반대쪽(오른쪽 아래) 그늘
    for t,u in SPECK:
        L=np.hypot(*(kn-root)),np.hypot(*(an-kn));d=t*(sum(L));a,b,r=(root,kn,3.6) if d<L[0] else (kn,an,2);v=(b-a)/max(1e-6,np.hypot(*(b-a)));m=a+v*(d if d<L[0] else d-L[0])+np.array([-v[1],v[0]])*u*r*1.6
        for k in (0,1):
            y,x=int(round(m[1])),int(round(m[0]))+k
            if 0<=y<56 and 0<=x<W and (im[y,x]==E).all(): im[y,x]=A
    p=PAW[far];x0=round(fx)-w//2
    for r in range(3):
        for q in range(w):
            if p[r][q] is None: continue
            y,x=(py-2+r,x0+q) if not back else (py-w//2+(w-1-q)-1,round(fx)-1+r)  # 뒤로 찬 발은 세워서 발바닥이 뒤를 본다
            if y<=GY and 0<=x<W: im[y,x]=p[r][q]
    if far:
        for y,x in zip(*np.where(im[...,3]>0)): im[y,x]=DARK.get(tuple(im[y,x,:3]),MID)
    return im
def put(im,p,dx,dy):
    for y,x in zip(*np.where(p[...,3]>0)):
        Y,X=y+dy,x+dx
        if 0<=Y<56 and 0<=X<W: im[Y,X]=p[y,x]
def ring(im,m,col,over=None):
    r=nd.binary_dilation(m,C4)&~m
    if over is not None: r&=over
    im[r]=col
def frame(i):
    f=J['frames'][i];S,Hh=T(f['shoulder']),T(f['hip']);S=S+[0,-1.5];Hh=Hh+[0,-1.5];im=np.zeros((56,W,4),'uint8');arch=max(0,12.5-(Hh-S)[0]*.8)*.35
    b=np.zeros_like(im)
    for X in range(W):
        u=(X-S[0])/(Hh[0]-S[0]);x=SH[0]+(X-S[0]) if u<0 else HP[0]+(X-Hh[0]) if u>1 else SH[0]+u*(HP-SH)[0];x=round(x)
        if not 12<=x<=33: continue
        k=min(1,max(0,u));dy=S[1]+(Hh-S)[1]*k-21.5-arch*math.sin(math.pi*k)
        for y in range(14,26):
            Y=y+round(dy)
            if body[y,x,3] and 0<=Y<56: b[Y,X]=body[y,x]
    # 등선: 목걸이 뒤 끝에서 엉덩이 위까지 곧게 잇는다(늘어난 몸에서 목덜미가 파이거나 혹이 남지 않게)
    hx,hy=round(S[0]-SH[0]),round(S[1]-SH[1]+(T(f['collar'])-T(f['shoulder']))[1]*.35+3.4);x0,y0=22+hx,15+hy;x1=round(Hh[0]-1);y1=int(np.where(b[:,x1,3])[0].min());y0=min(y0,y1+1)
    for X in range(x0-6,x1+1):
        k=max(0,(X-x0)/(x1-x0));top=round(y0+(y1-y0)*k-arch*.6*math.sin(math.pi*k));ys=np.where(b[:,X,3])[0]
        if not len(ys): continue
        b[:top,X]=0
        for Y in range(top,max(ys.min(),top+1)): b[Y,X]=A if Y==top and k>.45 else E
    far=T(f['fh'][1]);near=T(f['nh'][1]);pull=min(3.5,max(0,far[0]-max(near[0]-1,Hh[0]-1)))  # 먼 뒷발은 엉덩이 뒤로 빠지지 않게 당긴다
    legs={k:leg(S if k[1]=='f' else Hh,T(f[k][0])-[pull*.5*(k=='fh'),0],T(f[k][1])-[pull*(k=='fh'),0],k[1]=='h',k[0]=='f') for k in ('fh','ff','nh','nf')}
    for k in ('fh','ff'): m=legs[k][...,3]>0;ring(im,m,OUT);im[m]=legs[k][m]
    m=b[...,3]>0;ring(im,m,OUT);im[m]=b[m]
    t0,t1=T(f['tail']),T(f['hip']);lift=round((t1-t0)[1]*.5-2);dx,dy=round(Hh[0]-HP[0]),round(Hh[1]-HP[1])
    for y,x in zip(*np.where(tail[...,3]>0)):
        Y=y+dy-round(lift*(x-33)/5)
        if 0<=Y<56 and 0<=x+dx<W: im[Y,x+dx]=tail[y,x]
    for k in ('nh','nf'):
        l=legs[k];m=l[...,3]>0;cut=yy>(Hh if k=='nh' else S)[1]+1.5;ring(im,m&cut,IN,(b[...,3]>0)&cut);ring(im,m,OUT,b[...,3]==0);im[m]=l[m]
    put(im,head,hx,hy)
    l,n=nd.label(im[...,3]>0,np.ones((3,3)));z=nd.sum(im[...,3]>0,l,range(1,n+1))
    for j in range(n):
        if z[j]<20: im[l==j+1]=0
    l,n=nd.label(im[...,3]==0)
    for j in range(1,n+1):
        if (l==j).sum()<3: im[l==j]=OUT
    return im
S=np.concatenate([frame(i) for i in range(12)],1);Image.fromarray(S).save(H+'hound_run.png');assert S.shape==(56,864,4)
