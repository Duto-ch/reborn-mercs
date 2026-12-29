"""오크 걷기 여덟 칸: 고른 도트(../orc.png)에서 다리만 떼어 움직이고, 상체는 그대로 얹어 오르내린다. → walk.png
python3 art/drafts/monsters/orc/motion/walk.py
45도로 튼 몸이라 두 발의 길이 화면에서 어긋나 있다: 가까운 다리(화면 오른쪽)가 먼 다리 앞을 지난다."""
import os,math,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';C=56;OX,OY=7,9   # 칸 안에서 그림의 왼쪽 위. 발바닥이 50번 줄
P={'#':'2b1d2f','k':'3f4632','g':'5f6341','m':'7d7f4b','G':'989655','L':'b3ae6a'}
rgb=lambda c:(*bytes.fromhex(P[c]),255)
o=np.array(Image.open(H+'../orc.png').convert('RGBA'));I0=o.copy()
BOOT={'far':o[36:42,11:22].copy(),'near':o[36:42,29:40].copy()}
BOOT['far'][0,:3]=0
# 허벅지: 장화 위로 이어지는 한 줄. 장화 왼쪽 끝에서 몇 칸 안쪽인지와 도트
THIGH={'far':(3,'#gmmgk#'),'near':(0,'#kgmGmgk#')}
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
def leg(D,k,dx,lift,dark=False,hip=29,hx=0):
    by=36-lift;bx=BASE[k]+dx;off,row=THIGH[k];S=np.array([rgb(c) for c in row],'uint8')[None]
    h0=BASE[k]+off+hx                                    # 고관절 자리
    L=np.zeros((C,C,4),'uint8')
    for y in range(hip,by):
        t=(y-hip+1)/(by-hip+1);put(L,S,OX+round(h0+(bx+off-h0)*t),OY+y)
    put(L,BOOT[k],OX+bx,OY+by)
    if dark:  # 뒤로 간 다리는 한 단계 어둡게
        ramp=['b3ae6a','989655','7d7f4b','5f6341','3f4632'];br=['9e5932','884a2e','6b3b2b','542f29'];
        for R in(ramp,br):
            q=[np.array((*bytes.fromhex(c),255)) for c in R];M=[(L==v).all(-1) for v in q]
            for m,v in zip(M[:-1],q[1:]): L[m]=v
    put(D,L,0,0)
A=5
def foot(u):   # u 0~1. 앞에서 디뎌 뒤로 밀고(0~.62), 들어서 앞으로. (앞뒤 자리, 드는 높이)
    u%=1
    if u<.62: return -A+2*A*u/.62,0
    t=(u-.62)/.38;return A-2*A*(.5-.5*math.cos(math.pi*t)),math.sin(math.pi*t)*3.4
def frame(i,n=8):
    D=np.zeros((C,C,4),'uint8');u=i/n
    fx,fl=foot(u);nx,nl=foot(u+.5)
    B=[1,1,0,0,1,1,0,0];bob=B[i]                             # 디딜 때 내려앉고 지날 때 올라온다
    leg(D,'far',round(3+fx),round(fl),True,29,2);leg(D,'near',round(-3+nx),round(nl),False,29,-2)
    put(D,blade,OX,OY+B[i-1]);put(D,body,OX,OY+bob);return D
if __name__=='__main__':
    F=[frame(i) for i in range(8)];Image.fromarray(np.hstack(F)).save(H+'walk_1차.png')
    for f in F: assert f[OY+42:].max()==0 and f[OY+41].any(),'발바닥 줄'
