"""오크 걷기 여덟 칸: 고른 도트(../orc.png)에서 다리만 떼어 움직이고, 상체는 그대로 얹어 오르내린다. → walk.png
python3 art/drafts/monsters/orc/motion/walk.py
45도로 튼 몸이라 두 발의 길이 화면에서 어긋나 있다: 가까운 다리(화면 오른쪽)가 먼 다리 앞을 지난다."""
import os,math,numpy as np
from PIL import Image
from flesh import flesh,ink,over,THIGH,SHIN,SKIN,DARK
H=os.path.dirname(os.path.abspath(__file__))+'/';C=56;OX,OY=7,9   # 칸 안에서 그림의 왼쪽 위. 발바닥이 50번 줄
P={'#':'2b1d2f','k':'3f4632','g':'5f6341','m':'7d7f4b','G':'989655','L':'b3ae6a'}
rgb=lambda c:(*bytes.fromhex(P[c]),255)
o=np.array(Image.open(H+'../orc.png').convert('RGBA'));I0=o.copy()
BOOT={'far':o[36:42,11:22].copy(),'near':o[36:42,29:40].copy()}
BOOT['far'][0,:3]=0
BASE={'far':11,'near':29}
body=o.copy();body[36:42]=0;body[36:38,22:28]=o[36:38,22:28]
for y in range(29,36): body[y,14:20]=0 if y>29 else o[y,14:20]
body[30:36,19]=rgb('#')
for y in range(33,36): body[y,29:38]=0
body[33:36,28]=rgb('#')
# 도끼날은 한 박자 늦게 따라 흔들린다
blade=np.zeros_like(o);blade[24:38,0:13]=o[24:38,0:13];blade[24:29,9:13]=0;body[blade[...,3]>0]=0
def put(D,s,x,y):
    for j in range(s.shape[0]):
        for i in range(s.shape[1]):
            if s[j,i,3] and 0<=y+j<C and 0<=x+i<C: D[y+j,x+i]=s[j,i]
HIP={'far':(20,27),'near':(30.5,28)};TOE={'far':6.5,'near':4}   # 고관절, 장화 목의 가운데(장화 왼쪽 끝에서)
def leg(D,k,dx,lift):
    bx,by=BASE[k]+dx,36-lift;S=HIP[k];A=(bx+TOE[k],by+1.5);l=5.6          # 고관절 → 무릎(앞으로 굽는다) → 장화 목
    vx,vy=A[0]-S[0],A[1]-S[1];d=math.hypot(vx,vy);h=math.sqrt(max(.6,l*l-d*d/4));E=(S[0]+vx/2-vy/d*h,S[1]+vy/2+vx/d*h)
    q=lambda p:(OX+p[0],OY+p[1]);L=ink(flesh([(q(E),q(A),SHIN),(q(S),q(E),THIGH)],DARK if k=='far' else SKIN));L[OY+by:]=0;over(D,L)
    B=BOOT[k].copy()
    if k=='far':
        for a,b in zip(('6b3b2b','542f29'),('542f29','45292b')): B[(BOOT[k][...,:3]==list(bytes.fromhex(a))).all(-1)]=(*bytes.fromhex(b),255)
    put(D,B,OX+bx,OY+by)
A=5
def foot(u):   # u 0~1. 앞에서 디뎌 뒤로 밀고(0~.62), 들어서 앞으로. (앞뒤 자리, 드는 높이)
    u%=1
    if u<.62: return -A+2*A*u/.62,0
    t=(u-.62)/.38;return A-2*A*(.5-.5*math.cos(math.pi*t)),math.sin(math.pi*t)*3.4
def frame(i,n=8):
    D=np.zeros((C,C,4),'uint8');u=i/n
    fx,fl=foot(u);nx,nl=foot(u+.5)
    B=[1,1,0,0,1,1,0,0];bob=B[i]                             # 디딜 때 내려앉고 지날 때 올라온다
    leg(D,'far',round(3+fx),round(fl));leg(D,'near',round(-3+nx),round(nl))
    put(D,blade,OX,OY+bob);put(D,blade,OX,OY+B[i-1]);put(D,body,OX,OY+bob);return D
if __name__=='__main__':
    F=[frame(i) for i in range(8)];Image.fromarray(np.hstack(F)).save(H+'walk.png')
    for f in F: assert f[OY+42:].max()==0 and f[OY+41].any(),'발바닥 줄'
