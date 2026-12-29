"""오크 공격 여덟 칸 [선 자세 · 준비 넷 · 타격 · 거두기 둘]: 가까운 팔로 도끼를 어깨 위로 들었다가 앞으로 내려찍는다. → attack.png
python3 art/drafts/monsters/orc/motion/attack.py
머리와 몸통, 다리는 고른 도트 그대로. 가까운 팔과 도끼 자루만 자리마다 다시 그리고, 도끼날은 고른 도트를 돌려 쓴다. 두 발은 땅에서 움직이지 않는다."""
import math,numpy as np
from PIL import Image
from scipy import ndimage as nd
from walk_1차 import o,C,OX,OY,H,put
hx=lambda c:np.array((*bytes.fromhex(c),255),'uint8')
INK=hx('2b1d2f');SKIN=[hx(c) for c in('5f6341','7d7f4b','989655','b3ae6a')];FUR=[hx(c) for c in('b88b6e','dfbc96','edd9b7')];WOOD=[hx(c) for c in('6b3b2b','884a2e','9e5932')]
new=lambda:np.zeros((C,C,4),'uint8');YY,XX=np.mgrid[0:C,0:C]
def over(D,s): D[s[...,3]>0]=s[s[...,3]>0]
def ink(L):    # 1도트 외곽선. 모서리는 비워 더블 픽셀을 만들지 않는다
    m=L[...,3]>0;e=nd.binary_dilation(m)&~m;L[e]=INK;return L
# 몸통: 팔과 도끼를 뗀 자리
torso=o.copy();torso[17:,:14]=0;torso[18:,31:]=0;torso[17,10:14]=o[17,10:14];torso[29:]=0
torso[29:38,20:29]=o[29:38,20:29];torso[29:36,19]=INK;torso[29:36,28]=INK
for y,row in {24:'##nnnnnnnnnnnnn#',25:'##nbbbbbbbbbbbb#',26:'##bBBBBBBBBBBbn#',27:'##nbbbbbbbbbbbn#',28:'################'}.items():
    for i,c in enumerate(row): torso[y,15+i]={'#':INK,'n':hx('542f29'),'b':hx('6b3b2b'),'B':hx('884a2e')}[c]
torso[18:29,14]=INK;torso[18:29,30]=INK
legs=np.zeros_like(o);legs[29:36,15:20]=o[29:36,15:20];legs[36:,11:22]=o[36:,11:22];legs[32:,29:40]=o[32:,29:40];legs[36:38,22:28]=0;legs[36,:14]=0
legs[26:36,28:40]=0
for y,(x,row) in {26:(29,'####'),27:(28,'#mmGm##'),28:(28,'#gmGGmg#'),29:(28,'#gmGGmmg#'),30:(28,'#ggmGGmg#'),31:(28,'#ggmGGmgk#'),32:(29,'#gmGGmgk#'),33:(29,'#ggmGmgk#'),34:(29,'#kgmmggk#'),35:(29,'#kggggkk#')}.items():  # 골반에서 이어지는 허벅지
    for i,c in enumerate(row): legs[y,x+i]=hx({'#':'2b1d2f','k':'3f4632','g':'5f6341','m':'7d7f4b','G':'989655'}[c])
# 도끼날: 자루가 끼는 자리(6,25)를 축으로
bl=np.zeros((60,60,4),'uint8');b=o[23:38,0:13].copy();b[1:6,9:]=0;bl[23:38,24:37]=b   # 축은 (30,25)
def blade(L,px,py,deg,flip=False):  # 8배로 키워 돌린 뒤 많은 색으로 되돌린다
    s=bl[:,::-1] if flip else bl;ax=29 if flip else 30;ay=25;a=math.radians(deg);T=new()
    for y in range(C):
        for x in range(C):
            v={}
            for j in(.17,.5,.83):
                for i in(.17,.5,.83):
                    u,w=x+i-px-.5,y+j-py-.5;sx=u*math.cos(a)+w*math.sin(a)+ax+.5;sy=-u*math.sin(a)+w*math.cos(a)+ay+.5
                    if 0<=sx<60 and 0<=sy<60: k=tuple(s[int(sy),int(sx)]);v[k]=v.get(k,0)+1
            if v:
                k=max(v,key=v.get)
                if k[3]: T[y,x]=k
    m=T[...,3]>0;dark=(T[...,:3].sum(-1)<150)&m;T[dark]=0;q,n=nd.label(T[...,3]>0);T[(np.bincount(q.ravel())<8)[q]]=0;ink(T);over(L,T)
def seg(p,q,r0,r1):
    (x0,y0),(x1,y1)=p,q;dx,dy=x1-x0,y1-y0;t=np.clip(((XX-x0)*dx+(YY-y0)*dy)/(dx*dx+dy*dy+1e-6),0,1);return np.hypot(XX-x0-t*dx,YY-y0-t*dy)<=r0+(r1-r0)*t
def shade(L,m,R):  # 빛은 왼쪽 위. 그늘은 오른쪽 아래를 딱 끊어서
    n=len(R);L[m]=R[-2]
    L[m&~np.roll(np.roll(m,-2,0),-1,1)]=R[0]
    if n>3: L[m&np.roll(np.roll(m,-1,0),-1,1)&~np.roll(np.roll(m,-3,0),-2,1)]=R[1]
    hi=m&~np.roll(np.roll(m,3,0),2,1)&np.roll(m,1,0);L[hi&~(m&~np.roll(np.roll(m,-2,0),-1,1))]=R[-1]
def limb(D,S,W,bend,r=(3.6,3.1)):   # 어깨 → 팔꿈치 → 손목. 소매는 손목 쪽 털
    dx,dy=W[0]-S[0],W[1]-S[1];d=math.hypot(dx,dy);l=max(8.2,d/2+.3);h=math.sqrt(max(0,l*l-d*d/4));E=(S[0]+dx/2-dy/d*h*bend,S[1]+dy/2+dx/d*h*bend)
    L=new();m=seg(S,E,*r);shade(L,m,SKIN);ink(L);over(D,L)
    L=new();m=seg(E,W,r[1],2.7);shade(L,m,SKIN);ink(L);over(D,L)
    t=.42;c=(E[0]+(W[0]-E[0])*t,E[1]+(W[1]-E[1])*t);e=math.hypot(W[0]-E[0],W[1]-E[1]);v=((W[0]-E[0])/e,(W[1]-E[1])/e)
    L=new();m=seg((c[0]-v[0]*.7,c[1]-v[1]*.7),(c[0]+v[0]*.7,c[1]+v[1]*.7),3.6,3.6);shade(L,m,FUR);ink(L);over(D,L)
def fist(D,p,ang):  # 자루를 쥔 주먹: 6x7에 손가락 마디 줄
    x,y=round(p[0]),round(p[1]);L=new();v=abs(math.sin(math.radians(ang)))>.7
    h,w=(7,6) if v else (6,7)
    for j in range(h):
        for i in range(w):
            if i in(0,w-1) and j in(0,h-1): continue
            k=j if v else i;L[y+j-3,x+i-3]=SKIN[0] if (i==w-1 if v else j==h-1) else SKIN[1] if k%2 and (i>1 if v else j>1) else SKIN[3 if i+j<6 else 2]
    ink(L);over(D,L)
def shaft(D,p,ang,a,b_):
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang));m=seg((p[0]+c*a,p[1]+s*a),(p[0]+c*b_,p[1]+s*b_),1.05,1.05);L=new();L[m]=WOOD[1];L[m&~np.roll(m,1,0)]=WOOD[2];L[m&~np.roll(m,-1,0)]=WOOD[0];ink(L);over(D,L)
# 먼 팔은 고른 도트 그대로(도끼날만 뺀다)
FAR=np.zeros_like(o);FAR[17:30,7:15]=o[17:30,7:15];FAR[17,7:14]=0;FAR[23:30,7:9]=0;FAR[24:30,14]=o[24:30,14]
FAR[24:28,9]=INK
# 칸마다: 몸 기울기(어깨에서 dx), 내려앉기, 주먹 자리, 자루 방향(날 쪽, 도), 팔꿈치 굽는 쪽
K=[None,
 dict(dx=1,dy=0,h=(33,27),a=278,b=-1),
 dict(dx=2,dy=0,h=(40,19),a=278,b=-1),
 dict(dx=3,dy=-1,h=(42,11),a=278,b=-1),
 dict(dx=4,dy=-1,h=(42,10),a=278,b=-1),
 dict(dx=-4,dy=2,h=(9,25),a=188,b=-1),
 dict(dx=-5,dy=2,h=(9,26),a=188,b=-1),
 dict(dx=-1,dy=1,h=(20,25),a=188,b=-1)]
def frame(i):
    D=new()
    if i==0: put(D,o,OX,OY);return D
    k=K[i];dx,dy=k['dx'],k['dy'];put(D,legs,OX,OY)
    sh=lambda y:round(dx*np.clip((30-y)/12,0,1))
    a=k['a'];c,s=math.cos(math.radians(a)),math.sin(math.radians(a));p=(OX+k['h'][0],OY+k['h'][1]+dy)
    up=i in(2,3,4)
    def axe(): shaft(D,p,a,-6,9);blade(D,round(p[0]+c*10),round(p[1]+s*10),a-188)
    if up: axe()
    T=new()
    for y in range(42): put(T,torso[y:y+1],OX+sh(y),OY+dy+y)
    over(D,T);put(D,FAR,OX+dx,OY+dy)
    if not up: axe()
    limb(D,(OX+35+dx,OY+21+dy),p,k['b'],(4.3,3.7));fist(D,p,a)
    P=np.zeros_like(o);P[8:20,28:41]=o[8:20,28:41];P[17:20,33:]=0;P[18:20,28]=0;put(D,P,OX+dx,OY+dy)   # 어깨 갑옷은 팔 위
    return D
if __name__=='__main__':
    F=[frame(i) for i in range(8)];Image.fromarray(np.hstack(F)).save(H+'attack_1차.png')
    for i,f in enumerate(F): assert (f[OY+41]==F[0][OY+41]).all() and not f[OY+42:].any(),('발이나 땅',i)
