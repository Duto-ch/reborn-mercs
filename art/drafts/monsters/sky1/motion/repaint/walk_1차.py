"""수호견 걷기 리페인트: 몸통은 원화 그대로, 다리 넷만 관절로 다시 그린다. python3 art/drafts/monsters/sky1/motion/repaint/walk.py
걸음은 [뒤 → 앞 → 반대 뒤 → 반대 앞] 순서. 디딘 발은 바닥과 같이 오른쪽으로 밀리고 든 발은 왼쪽으로 넘어간다"""
import os, math, numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';G=H+'../../../../../../'
o=np.array(Image.open(G+'art/figma/hound.png').convert('RGBA'));c=lambda h:tuple(bytes.fromhex(h))+(255,)
OUT,IN=c('2b1d2f'),c('392036');NEAR=[c(x) for x in('f1e3c4','c5b79f','ab9c8c','5b424c')];FAR=[c(x) for x in('ab9c8c','98877f','826e6f','392036')]
X0,Y0=8,17;GY=Y0+31;C4=nd.generate_binary_structure(2,1);yy,xx=np.mgrid[0:56,0:56]
DUTY,REACH,LIFT=.6,5.2,3
# 엉덩이 x,y / 디딜 때 발 가운데 / 윗다리, 아랫다리 길이 / 무릎이 꺾이는 쪽(+는 오른쪽) / 시작 시점
LEGS=dict(ff=((14,21),13,5.2,5.2,1,.75,FAR),fh=((28,21),28.5,5.4,5.4,-1,.5,FAR),nh=((29.5,21),31,5.6,5.4,-1,0,NEAR),nf=((17.5,21),16,5.4,5.2,1,.25,NEAR))
def foot(p):
    p%=1
    if p<DUTY: return -REACH+2*REACH*p/DUTY,0,0
    q=(p-DUTY)/(1-DUTY);return REACH-2*REACH*(.5-.5*math.cos(math.pi*q)),LIFT*math.sin(math.pi*q)**.8,1-q
def cap(ax,ay,bx,by,ra,rb):
    vx,vy=bx-ax,by-ay;t=np.clip(((xx-ax)*vx+(yy-ay)*vy)/(vx*vx+vy*vy+1e-6),0,1);return np.hypot(xx-ax-t*vx,yy-ay-t*vy)<=ra+(rb-ra)*t
def leg(im,k,ph,bob,torso):
    (hx,hy),fx,L1,L2,bend,st,pal=LEGS[k];dx,up,tip=foot(ph-st+1);hx+=X0;hy+=Y0+bob;px=X0+fx+dx;py=GY-up
    ax,ay=px+1.2,py-2.6;d=math.hypot(ax-hx,ay-hy);m=min(d,L1+L2-.05);A=math.atan2(ay-hy,ax-hx);B=math.acos(max(-1,min(1,(L1*L1+m*m-L2*L2)/(2*L1*m))))
    kx,ky=hx+L1*math.cos(A-bend*B),hy+L1*math.sin(A-bend*B)
    hind=k[1]=='h';limb=cap(hx,hy,kx,ky,3.5 if hind else 3,2.3)|cap(kx,ky,ax,ay,2.3,1.9)
    bx=round(px);by=round(py);paw=(yy<=by)&(yy>=by-2)&(xx>=bx-3)&(xx<=bx+2);paw&=~((yy==by-2)&(xx<bx-1))
    s=(limb&(yy<=by))|paw;fill=np.zeros((56,56,4),'uint8');vis=s&~torso if pal is NEAR else s
    # 왼쪽 위에서 빛: 오른쪽 가장자리로 갈수록 어둡게
    r1=s&~np.roll(s,-1,1);r2=s&~np.roll(s,-2,1);fill[s]=pal[0];fill[r2]=pal[1];fill[r1]=pal[2]
    fill[paw&(yy==by)&((xx==bx-2)|(xx==bx))]=pal[3];fill[paw&(yy==by-2)&(xx>=bx+1)]=pal[2]
    ring=nd.binary_dilation(s,C4)&~s
    if pal is NEAR: ring&=~torso;inner=s&torso;fill[inner]=im[inner]  # 어깨와 허벅지는 원화를 그대로 살린다
    im[ring]=OUT;im[s]=fill[s]
def frame(i):
    p=i/8;bob=[0,1,0,0][i%4];im=np.zeros((56,56,4),'uint8');for_=o.copy();for_[25:]=0
    t=np.zeros((56,56,4),'uint8')
    for y in range(25):
        for x in range(39):
            if for_[y,x,3]: 
                Y=Y0+y+bob;X=X0+x
                if x>=32 and y<=17: X+=[0,0,1,1,0,0,0,0][i]
                t[Y,X]=for_[y,x]
    # 배: 원화에서 다리 사이 어두운 금을 지우고 밑줄을 긋는다
    for x in range(10,34):
        for y in (22,23,24):
            if 22<=x<=26 and (y>22 or x in(22,26)): t[Y0+y+bob,X0+x]=c('ab9c8c') if y==24 else c('c5b79f')
    T=t[...,3]>0
    for k in ('fh','ff'): leg(im,k,p,bob,T)
    im[T]=t[T];b=np.zeros((56,56),bool);b[Y0+25+bob,X0+10:X0+34]=1;b&=~T;im[b]=IN
    for k in ('nh','nf'): leg(im,k,p,bob,T)
    return im
S=np.concatenate([frame(i) for i in range(8)],1);Image.fromarray(S).save(H+'walk_1차.png')
if __name__=='__main__':  # 디딘 발은 언제나 둘 이상이고, 앞발 둘은 한 바퀴에 두 번 서로 지나간다
    for i in range(8): assert sum(foot(i/8-LEGS[k][5]+1)[1]==0 for k in LEGS)>=2
    d=[LEGS['nf'][1]+foot(i/8-.25+1)[0]-LEGS['ff'][1]-foot(i/8-.75+1)[0] for i in range(8)];assert min(d)<0<max(d);print('앞발 간격',[round(v,1) for v in d])
