# 시안 A: 굵은 만화풍 이펙트를 코드로 그린다. 캔버스 128x112, 바닥 y=100, 가운데 x=64
import math, random, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import binary_dilation
W,H,G,CX=128,112,100,64
hx=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))+(255,)
class C:
    def __init__(s): s.im=Image.new('RGBA',(W,H)); s.d=ImageDraw.Draw(s.im)
    def poly(s,p,c): s.d.polygon([(round(x),round(y)) for x,y in p],fill=hx(c))
    def disc(s,x,y,r,c):
        if r>=.8: s.d.ellipse([round(x-r),round(y-r),round(x+r),round(y+r)],fill=hx(c))
    def cut(s,x,y,r):
        if r>=.8: s.d.ellipse([round(x-r),round(y-r),round(x+r),round(y+r)],fill=(0,0,0,0))
    def out(s,c,clip=True):
        a=np.array(s.im); 
        if clip: a[G:]=0
        m=a[...,3]>0; e=binary_dilation(m)&~m; 
        if clip: e[G+1:]=0; e[G]|=m[G-1]
        a[e]=hx(c); return Image.fromarray(a)
def star4(c,x,y,r,col,inn=None):
    if r<1: return
    p=[]; 
    for i in range(8): a=i*math.pi/4; q=r if i%2==0 else r*.3; p.append((x+math.cos(a)*q,y+math.sin(a)*q))
    c.poly(p,col); 
    if inn and r>=4: star4(c,x,y,r*.5,inn)
def over(o,im): o.alpha_composite(im); return o
eo=lambda t:1-(1-min(1,max(0,t)))**3
def level():
    F=[]; O='#8a4a10'
    for f in range(15):
        o=Image.new('RGBA',(W,H)); t=f/14
        c=C(); q=eo(f/8); rx,ry=6+q*24,2+q*4.5; w=max(0,4.2-f*.42)          # 발밑 고리
        if w>.6:
            c.d.ellipse([CX-rx,G-3-ry,CX+rx,G-3+ry],fill=hx('#fff3b0' if f<4 else '#ffc83a')); 
            if f>0: c.d.ellipse([CX-rx+w*1.5,G-3-ry+max(1,w*.5),CX+rx-w*1.5,G-3+ry-max(1,w*.5)],fill=(0,0,0,0))
            over(o,c.out(O,False))
        for i,(dx,s) in enumerate([(-17,0),(15,1),(-9,3),(20,4),(8,5)]):      # 솟는 빛줄기
            k=f-s-1
            if 0<=k<6: 
                c=C(); y=G-8-eo(k/6)*(44+i*4); l=[6,14,16,12,8,4][k]; c.d.rectangle([CX+dx,y,CX+dx+1,y+l],fill=hx('#ffe27a')); over(o,c.im)
        for i in range(3):                                                    # 위로 솟는 화살표 셋
            k=f-1-i*2
            if k<0: continue
            y=G-10-eo(k/7)*(56-i*17); th=[4,8,8,8,8,7,6,4,2][k] if k<9 else 0; hw=[7,13,16,15,14,14,14,14,13][k] if k<9 else 0
            if not th: continue
            c=C(); hh=hw*.75; p=[(CX,y-hh),(CX+hw,y),(CX+hw,y+th),(CX,y-hh+th),(CX-hw,y+th),(CX-hw,y)]
            c.poly(p,'#ffb52a'); c.poly([(CX,y-hh),(CX+hw,y),(CX+hw,y+th*.55),(CX,y-hh+th*.55),(CX-hw,y+th*.55),(CX-hw,y)],'#ffe884' if k>1 else '#ffffff')
            if th>4 and k>1: c.poly([(CX,y-hh),(CX,y-hh+2),(CX-hw,y+2),(CX-hw,y)],'#ffffff')
            over(o,c.out(O,False))
        for i,(dx,dy,s) in enumerate([(-24,34,3),(24,46,4),(-20,60,6),(18,66,7),(28,24,2)]):
            k=f-s
            if 0<=k<8: c=C(); star4(c,CX+dx,G-dy-k*1.6,[2,5,7,6,5,4,3,2][k],'#ffd23a','#ffffff'); over(o,c.out(O,False))
        F.append(o)
    return F
def spiky(x,y,R,r,n,rot,seed):
    rd=random.Random(seed); p=[]
    for i in range(n*2): a=rot+i*math.pi/n; q=(R*(.82+.3*rd.random()) if i%2==0 else r); p.append((x+math.cos(a)*q,y+math.sin(a)*q))
    return p
def cloud(c,L,col):                                                        # 덩이들을 층마다 한꺼번에 칠해 하나의 구름으로 잇는다
    for dx,dy,q,k in ((0,0,1,0),(-.14,-.2,.8,1),(-.3,-.42,.42,2)):
        for x,y,r in L: c.disc(x+dx*r,y+dy*r,r*q,col[k])
def puff(c,x,y,r,col): cloud(c,[(x,y,r)],col)
def boom():
    F=[]; O='#7a1420'; Y=G-24; rd=random.Random(5)
    P=[(rd.uniform(0,6.28),rd.uniform(.25,1.1),rd.uniform(8,14),rd.randint(0,2)) for i in range(20)]
    D=[(-math.pi*(.1+.8*i/6)+rd.uniform(-.1,.1),rd.uniform(3.6,5.4),rd.uniform(3,5)) for i in range(7)]
    HOT=('#e8481e','#ff9a2a','#ffe27a'); RED=('#a8262a','#e2502a','#ff9a4a'); SM=('#5a3440','#875058','#bb7f70')
    for f in range(15):
        o=Image.new('RGBA',(W,H))
        if f>=3:                                                              # 연기 덩이가 바깥으로 굴러 나감
            k=f-3; c=C(); z=eo(k/8); L=[]
            for a,s,r,l in P:
                rr=r*([.8,1.05,1.1,1.05,.95,.82,.66,.5,.32,.16,0,0][min(11,max(0,k+l-1) if k>3 else k)]); x,y=CX+math.cos(a)*(14+z*24)*s*1.1,min(Y+math.sin(a)*(12+z*18)*s,G-rr*.5)-k*1.1
                if rr>1.5: L.append((x,y,rr))
            cloud(c,L,HOT if k<2 else RED if k<4 else SM)
            over(o,c.out(O if k<4 else '#2e1f38'))
        if f<5:
            R=[9,30,38,42,34][f]; r=[7,16,21,24,24][f]; c=C(); 
            if f==0: c.disc(CX,Y,9,'#ffffff')
            else:
                c.poly(spiky(CX,Y,R,r,11,.2,2),['','#fff3b0','#ff9a2a','#ff7a1e','#e8481e'][f]); c.poly(spiky(CX,Y,R*.72,r*.72,11,.2,2),['','#ffffff','#ffe27a','#ffc83a','#ff9a2a'][f])
                if f<4: c.poly(spiky(CX,Y,R*.42,r*.45,11,.2,2),'#ffffff')
                if f==4: c.cut(CX,Y,15)
            over(o,c.out(O))
        if 1<=f<12:                                                           # 튀는 파편
            c=C(); k=f-1
            for a,v,s in D:
                x=CX+math.cos(a)*v*(k+3)*1.5; y=Y+math.sin(a)*v*(k+3)*1.35+.42*k*k; s2=s*(1-k/12)
                if y<G and s2>1: b=a+k*.7; c.poly([(x+math.cos(b+j*2.09)*s2,y+math.sin(b+j*2.09)*s2) for j in range(3)],'#ffc83a' if k<5 else '#e8481e')
            over(o,c.out(O))
        F.append(o)
    return F
def tongue(x,y,w,h,sw):
    L=[];R=[]
    for i in range(13):
        t=i/12; b=(math.sin(min(1,t*1.9+.32)*math.pi/2 if t<.36 else math.pi/2)*(1-max(0,t-.3)/.7)**.85); m=math.sin(t*3.6+sw*2)*sw*7*t
        L.append((x+m-w*b,y-h*t)); R.append((x+m+w*b,y-h*t))
    return L+R[::-1]
def fire():
    F=[]; O='#6e1026'
    T=[(-34,8,26,0),(-19,10,42,1),(0,13,62,2),(18,11,46,3),(33,8,30,4)]; g=[.35,.8,1.12,1.0,.94,1.0,.9,.7,.45,.2]
    for f in range(16):
        o=Image.new('RGBA',(W,H)); order=sorted(T,key=lambda q:q[2]); c=C()
        for layer,(col,ws,hs) in enumerate([('#d2282a',1,1),('#ff7a1e',.76,.78),('#ffc43a',.52,.56),('#fff0a0',.3,.34)]):
            for x,w,h,s in order:
                k=f-s
                if 0<=k<10: 
                    lift=max(0,k-6)*7; sw=math.sin(f*1.15+s*1.7)*.95; hh=h*g[k]; ww=w*(1 if k<7 else [.85,.6,.35][k-7]); c.poly(tongue(CX+x,G-lift-(layer*0),ww*ws,hh*hs,sw),col)
        over(o,c.out(O))
        c=C()
        for i in range(9):                                                    # 뜯겨 오르는 불씨
            k=f-3-(i*5)%7
            if 0<=k<7: x=CX-34+(i*29%68)+math.sin(k+i)*3; y=G-22-(i*37%34)-k*5.5; r=[2,3.4,3.6,3,2.4,1.8,1][k]; c.poly([(x,y-r*1.5),(x+r,y),(x,y+r),(x-r,y)],'#ffc43a' if k<4 else '#ff7a1e')
        over(o,c.out(O,False)); F.append(o)
    return F
def spike(c,x,y,a,L,w,white=False):
    d=(math.cos(a),math.sin(a)); n=(-d[1],d[0]); P=lambda l,s:(x+d[0]*l+n[0]*s,y+d[1]*l+n[1]*s)
    b=[P(-4,-w*.7),P(L*.68,-w),P(L,0),P(L*.68,w),P(-4,w*.7)]
    if white: c.poly(b,'#ffffff'); return
    c.poly(b,'#4a8ae0'); c.poly([P(-4,-w*.7),P(L*.68,-w),P(L,0),P(-4,0)],'#a8e4ff'); c.poly([P(-4,-w*.2),P(L*.64,-w*.38),P(L,0),P(L*.6,w*.1),P(-4,w*.1)],'#5fb4f6'); c.poly([P(L*.3,-w*.86),P(L*.68,-w),P(L*.9,-w*.3),P(L*.62,-w*.55)],'#ffffff')
def ice():
    F=[]; O='#1c2f6e'; rd=random.Random(3)
    T=[(-32,-2.2,24,5,0),(-20,-1.95,40,7,1),(26,-.85,28,6,4),(14,-1.12,48,8,3),(-2,-1.6,62,10,2),(34,-.6,18,4,5)]
    S=[]
    for x,a,L,w,s in T:
        for j in range(4): q=rd.uniform(.2,.95)*L; S.append((CX+x+math.cos(a)*q,G+math.sin(a)*q,rd.uniform(-3.4,3.4)+x*.05,rd.uniform(-5.2,-1.5),rd.uniform(3,6.5),rd.random()*6))
    for f in range(17):
        o=Image.new('RGBA',(W,H))
        if f<10:
            c=C()
            for x,a,L,w,s in T:
                k=f-s*.8
                if k>=0: g=[.45,1.12,1.04,1][min(3,int(k))]; spike(c,CX+x,G+2,a,L*g,w*min(1,.6+g*.4),k<1 or f==9)
            if f>1:
                for i in range(min(7,2+f)): puff(c,CX-36+i*12,G-1,3.6+(i*5%3),('#a8e4ff','#dff6ff','#ffffff'))
            over(o,c.out(O))
        else:
            k=f-10; c=C()
            for x,y,vx,vy,r,b in S:
                X=x+vx*(k+1)*1.7; Y=y+vy*(k+1)*1.3+.75*(k+1)**2; q=r*(1-k/7.5); b+=k*.6
                if q>1 and Y<G: c.poly([(X+math.cos(b)*q*1.5,Y+math.sin(b)*q*1.5),(X+math.cos(b+2.3)*q*.7,Y+math.sin(b+2.3)*q*.7),(X+math.cos(b-2.3)*q*.7,Y+math.sin(b-2.3)*q*.7)],'#ffffff' if k<1 or int(b*2)%3==0 else '#8fd6ff')
            over(o,c.out(O))
        F.append(o)
    return F
def cres(x,y,R,a0,a1,w,sq,rot):
    A=[];B=[]; n=22
    for i in range(n+1):
        t=i/n; a=a0+(a1-a0)*t; q=math.sin(math.pi*t)**.7*w; 
        for l,r in ((A,R),(B,R-q)): u,v=math.cos(a)*r,math.sin(a)*r*sq; l.append((x+u*math.cos(rot)-v*math.sin(rot),y+u*math.sin(rot)+v*math.cos(rot)))
    return A+B[::-1]
def wind():
    F=[]; O='#1f5a34'; Y=G-25
    T=[(0,38,-.35,.62,1),(3,42,.5,.5,-1),(6,46,-.05,.78,1)]
    for f in range(16):
        o=Image.new('RGBA',(W,H))
        for s,R,rot,sq,di in T:
            k=f-s
            if not 0<=k<8: continue
            z=[.25,.62,.95,1,1,1,1,1][k]; tail=[0,0,0,.18,.42,.62,.8,.92][k]; w=[8,14,16,14,10,7,4,2][k]; a0,a1=-2.6+tail*4.4,-2.6+z*4.4
            if di<0: a0,a1=math.pi-a1,math.pi-a0
            c=C(); c.poly(cres(CX,Y,R,a0,a1,w,sq,rot),'#4fbf6a'); c.poly(cres(CX,Y,R,a0,a1,w*.68,sq,rot),'#b6f28a'); 
            if k<6: c.poly(cres(CX,Y,R,a0,a1,w*.34,sq,rot),'#ffffff')
            over(o,c.out(O))
        c=C()
        for i in range(9):
            k=f-1-i%5
            if 0<=k<10:
                a=i*.72+k*.42*(1 if i%2 else -1); q=12+k*5+(i%3)*3; x,y=CX+math.cos(a)*q,Y+math.sin(a)*q*.6-k*.8; r=[3,5,5,5,5,4,4,3,2,2][k]; b=a+k*.8; u=(math.cos(b)*r,math.sin(b)*r); v=(-u[1]*.42,u[0]*.42)
                if y<G-2: c.poly([(x+u[0],y+u[1]),(x+v[0],y+v[1]),(x-u[0],y-u[1]),(x-v[0],y-v[1])],'#7ad65a' if i%3 else '#d8f28a')
        over(o,c.out(O,False)); F.append(o)
    return F
ALL={'level':level,'boom':boom,'fire':fire,'ice':ice,'wind':wind}
if __name__=='__main__':
    S='/tmp/claude-0/s/578638611783/scratchpad/fx/'
    o=Image.new('RGB',(17*W,5*H),(86,140,80))
    for j,(n,fn) in enumerate(ALL.items()):
        for i,im in enumerate(fn()): o.paste(im,(i*W,j*H),im)
    o=o.crop((0,0,17*W,5*H)); o.save(S+'a.png'); a=o.crop((0,0,9*W,5*H)).resize((9*W*3//2,5*H*3//2),0); a.save(S+'a1.png'); o.crop((8*W,0,17*W,5*H)).resize((9*W*3//2,5*H*3//2),0).save(S+'a2.png'); print(a.size)
