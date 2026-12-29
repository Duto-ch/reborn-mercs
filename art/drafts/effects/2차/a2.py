# 시안 A(두 번째 묶음): 고르신 레벨 업 A와 같은 굵은 외곽선 그림
import math,random
from a import *
def shard(c,x,y,a,l,w,col): u,v=math.cos(a),math.sin(a); c.poly([(x+u*l,y+v*l),(x-v*w,y+u*w),(x-u*l*.5,y-v*l*.5),(x+v*w,y-u*w)],col)
def dia(c,x,y,r,col,inn=None):
    star4(c,x,y,r,col,inn); q=r*.6; c.poly([(x+math.cos(math.pi/4+i*math.pi/4)*(q if i%2==0 else q*.42),y+math.sin(math.pi/4+i*math.pi/4)*(q if i%2==0 else q*.42)) for i in range(8)],inn or col)
def ring(o,k,rx,ry,t,col,O):                                                  # 바닥 고리
    c=C(); c.d.ellipse([CX-rx,G-3-ry,CX+rx,G-3+ry],fill=hx(col))
    if rx>t*1.6+1 and ry>t*.6+.5: c.d.ellipse([CX-rx+t*1.6,G-3-ry+t*.6,CX+rx-t*1.6,G-3+ry-t*.6],fill=(0,0,0,0))
    over(o,c.out(O,False))
def hit():
    F=[]; O='#7a3a10'; Y=G-14
    for f in range(8):
        o=Image.new('RGBA',(W,H)); c=C()
        for i in range(6):
            a=-1.25+i*.5; k=f-1
            if 0<=k<6: q=9+eo(k/5)*17; shard(c,CX+math.cos(a)*q,Y+math.sin(a)*q*.85+k*k*.25,a,[4,4,3,3,2,1][k],[2,2,1,1,1,0][k],'#ffc83a' if i%2 else '#fff3b0')
        over(o,c.out(O,False)); r=[9,17,15,10,6,3,0,0][f]
        if r: c=C(); dia(c,CX,Y,r,'#ffe27a','#ffffff'); over(o,c.out(O,False))
        F.append(o)
    return F
def shit():
    F=[]; O='#5c0f1a'; Y=G-14
    for f in range(11):
        o=Image.new('RGBA',(W,H))
        if f<4: c=C(); R=[11,21,24,17][f]; c.poly(spiky(CX,Y,R,R*.5,9,f*.2,3),'#ff5a30'); c.poly(spiky(CX,Y,R*.72,R*.38,9,f*.2,3),'#ffc23d'); c.disc(CX,Y,R*.36,'#ffffff'); over(o,c.out(O,False))
        k=f-2
        if 0<=k<7:                                                            # 바깥으로 벌어지는 두 초승달
            for s in (0,math.pi): c=C(); c.poly(cres(CX,Y,15+eo(k/6)*13,-1.15,1.15,[7,7,6,5,4,3,2][k],1,s-.5),'#ff8a2a'); c.poly(cres(CX,Y,15+eo(k/6)*13,-.95,.95,[4,4,3,2,2,0,0][k],1,s-.5),'#fff3a6'); over(o,c.out(O,False))
        c=C()
        for i in range(7):
            k=f-2; a=i*.9+.3
            if 0<=k<8: q=14+eo(k/7)*20; shard(c,CX+math.cos(a)*q,Y+math.sin(a)*q*.8+k*k*.2,a,[5,5,4,4,3,3,2,1][k],[2,2,2,1,1,1,1,0][k],'#ff8a2a' if i%2 else '#ffe26b')
        over(o,c.out(O,False)); F.append(o)
    return F
def slash():
    F=[]; O='#24345e'; Y=G-14
    for f in range(9):
        o=Image.new('RGBA',(W,H)); z=[.3,.8,1,1,1,1,1,1,1][f]; t=[0,0,.06,.25,.45,.62,.76,.88,1][f]; w=[9,15,14,11,8,5,3,2,0][f]; a0,a1=-2.5+t*3.5,-2.5+z*3.5
        if w: c=C(); c.poly(cres(CX-6,Y+2,31,a0,a1,w,.72,.35),'#8fc4f4'); c.poly(cres(CX-6,Y+2,31,a0,a1,w*.72,.72,.35),'#e4f3ff'); c.poly(cres(CX-6,Y+2,31,a0,a1,w*.4,.72,.35),'#ffffff'); over(o,c.out(O,False))
        c=C()
        for i in range(5):
            k=f-2
            if 0<=k<6: a=-.5+i*.42; q=20+eo(k/5)*18; shard(c,CX+math.cos(a)*q,Y+math.sin(a)*q*.8+k*k*.25,a,[5,5,4,3,2,1][k],[2,2,1,1,1,0][k],'#ffffff' if i%2 else '#bfe0ff')
        over(o,c.out(O,False)); F.append(o)
    return F
def die():
    F=[]; O='#3a3252'; Y=G-13; P=[(0,-2,12),(-13,2,9),(13,1,9),(-7,-11,8),(8,-11,8),(0,6,9)]
    for f in range(13):
        o=Image.new('RGBA',(W,H)); c=C()
        if f<2: c.disc(CX,Y,[10,16][f],'#ffffff'); over(o,c.out(O))
        else:
            k=f-2; L=[]
            for i,(x,y,r) in enumerate(P): m=1+eo(k/8)*.75; s=[.85,1,1,.95,.85,.72,.58,.42,.28,.14,0][min(10,k+i%2)]; L.append((CX+x*m,Y+y*m-k*1.1,r*s))
            cloud(c,[q for q in L if q[2]>1],('#8f88ac','#cbc6de','#ffffff')); over(o,c.out(O))
        for i,(a,q) in enumerate([(-2.5,24),(-.7,26),(-1.6,30),(-3,20),(-.1,21)]):
            k=f-2-i%2
            if 0<=k<8: c=C(); e=8+eo(k/7)*q; star4(c,CX+math.cos(a)*e,Y+math.sin(a)*e,[2,4,5,4,4,3,2,1][k],'#ffd84a','#ffffff'); over(o,c.out('#8a4a10',False))
        F.append(o)
    return F
def pillar():
    F=[]; O='#8a4a10'
    for f in range(15):
        o=Image.new('RGBA',(W,H)); w=[2,5,17,20,18,17,17,15,12,8,5,3,1,0,0][f]
        k=f-2
        if 0<=k<10: q=eo(k/8); ring(o,k,14+q*32,3+q*6,max(.6,5-k*.55),'#fff3b0' if k<3 else '#ffc83a',O)
        if w:
            c=C()
            for z,col in ((1,'#ffb52a'),(.74,'#ffe884'),(.45,'#ffffff')):
                r=max(.5,w*z); c.d.rectangle([CX-round(r),0,CX+round(r),G-3],fill=hx(col)); 
                if w>4: c.d.ellipse([CX-round(r),G-3-r*.28,CX+round(r),G-3+r*.28],fill=hx(col))
            over(o,c.out(O,False))
        c=C()
        for i in range(8):
            k=f-2-i%4
            if 0<=k<8: x=CX+(i-3.5)*8.5; y=G-6-eo(k/8)*(36+i%3*18); shard(c,x,y,-math.pi/2,[3,6,7,6,5,4,3,2][k],[1,2,2,2,2,1,1,1][k],'#fff3b0' if i%2 else '#ffc83a')
        over(o,c.out(O,False)); F.append(o)
    return F
def buff():
    F=[]; O='#5c1a14'
    for f in range(18):
        o=Image.new('RGBA',(W,H))
        k=f
        if k<9: q=eo(k/7); ring(o,k,6+q*15,2+q*3,max(.5,3.6-k*.4),'#ff8a4a',O)
        for i,(dx,s) in enumerate([(-13,1),(12,2),(-8,4),(15,5),(9,7)]):
            k=f-s
            if 0<=k<7: c=C(); y=G-6-eo(k/7)*34; l=[4,9,11,9,6,3,1][k]; c.d.rectangle([CX+dx,y,CX+dx+1,y+l],fill=hx('#ffb27a')); over(o,c.im)
        k=f-3
        if 0<=k<14:                                                           # 머리 위로 솟는 칼
            y=G-33-[-14,-4,5,3,1,2,2,2,2,2,2,2,2,2][k]; c=C(); s=1
            if k<12 or k%2==0:
                c.poly([(CX,y-14),(CX+3,y-10),(CX+3,y+1),(CX-3,y+1),(CX-3,y-10)],'#ffffff' if k in (2,3,4) else '#ffd9c0'); c.poly([(CX,y-14),(CX+3,y-10),(CX+3,y+1),(CX,y+1)],'#ffffff' if k in (2,3) else '#ff9a6a'); c.d.rectangle([CX-6,y+2,CX+6,y+3],fill=hx('#ffc83a')); c.d.rectangle([CX-1,y+4,CX+1,y+7],fill=hx('#b04a2a')); over(o,c.out(O,False))
        k=f-6
        if 0<=k<7: c=C(); star4(c,CX+3,G-49,[2,5,8,6,4,3,1][k],'#ffe27a','#ffffff'); over(o,c.out('#8a4a10',False))
        F.append(o)
    return F
def heal():
    F=[]; O='#1a5230'
    for f in range(17):
        o=Image.new('RGBA',(W,H)); k=f
        if k<9: q=eo(k/7); ring(o,k,6+q*16,2+q*3,max(.5,3.6-k*.4),'#6fe08a',O)
        for i,(dx,s,z,up) in enumerate([(-15,1,3,40),(14,3,4,46),(-3,5,5,52),(20,6,2,34),(-20,7,2,30)]):
            k=f-s
            if not 0<=k<10: continue
            y=G-8-eo(k/10)*up; r=round(z*[.5,1,1.25,1,1,1,1,.8,.6,.35][k]); x=CX+dx+round(math.sin(k*.7+i)*1.4); t=max(0,(r-1)//2); c=C()
            if r>0: c.d.rectangle([x-r,y-t,x+r,y+t],fill=hx('#5fdc7e')); c.d.rectangle([x-t,y-r,x+t,y+r],fill=hx('#5fdc7e')); c.d.rectangle([x-r,y-t,x+r-1,y-t+max(0,t-1)],fill=hx('#c8ffcf')); c.d.rectangle([x-t,y-r,x-t+max(0,t-1),y+r-1],fill=hx('#f2fff0')); over(o,c.out(O,False))
        F.append(o)
    return F
def star5(c,x,y,r,col,rot=0): c.poly([(x+math.cos(rot-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.5),y+math.sin(rot-math.pi/2+i*math.pi/5)*(r if i%2==0 else r*.5)) for i in range(10)],col)
def stun(n=36):
    F=[]
    for f in range(n):
        o=Image.new('RGBA',(W,H)); Q=[(f/18+i/3)*2*math.pi for i in range(3)]
        for a in sorted(Q,key=math.sin): d=math.sin(a); c=C(); r=5+d*1.3; star5(c,CX+math.cos(a)*15,G-37+d*4,r,'#ffc83a' if d>-.3 else '#d88a1c'); star5(c,CX+math.cos(a)*15-.6,G-37+d*4-.6,r*.55,'#fff3b0' if d>-.3 else '#ffc83a'); over(o,c.out('#6a340c',False))
        F.append(o)
    return F
def dot(n=36):
    F=[]; O='#1d4426'
    for f in range(n):
        o=Image.new('RGBA',(W,H))
        for i,(dx,s,z,up) in enumerate([(-9,0,4,26),(7,4,5,32),(-2,8,3,24),(13,11,3,20),(-14,14,4,22)]):
            k=(f-s)%18; x=CX+dx+math.sin(k*.6+i)*1.6; y=G-7-up*k/14; c=C()
            if k<14: r=z*min(1,.4+k*.12); c.disc(x,y,r,'#58b84a'); c.disc(x-.4,y-.6,r*.72,'#9be86a'); c.d.point([round(x-r*.4),round(y-r*.5)],fill=hx('#ffffff')); over(o,c.out(O,False))
            elif k<17:
                for a in range(4): b=a*math.pi/2+.78; q=z+(k-13)*1.8; c.d.rectangle([x+math.cos(b)*q,y+math.sin(b)*q,x+math.cos(b)*q+(k<16),y+math.sin(b)*q+(k<16)],fill=hx('#c8f58a'))
                over(o,c.out(O,False) if k<16 else c.im)
        F.append(o)
    return F
def forge():                                                                  # 별자리 C와 같은 금빛 별 조각
    F=[]; rd=random.Random(5); T=[(-math.pi*(.03+.94*i/12)+rd.uniform(-.1,.1),rd.uniform(3,5.8),i) for i in range(13)]; Y=G-46
    for f in range(12):
        o=Image.new('RGBA',(W,H)); r=[8,16,11,6,0,0,0,0,0,0,0,0][f]
        if r: c=C(); dia(c,CX,Y,r,'#ffe27a','#ffffff'); over(o,c.out('#8a4a10',False))
        for a,v,i in T:
            k=f-1
            if k>=0: c=C(); z=[2,4,5,4,4,3,3,2,2,1,1][k]; star4(c,CX+math.cos(a)*(13+v*k*1.1),Y+math.sin(a)*(13+v*k*1.0)+.42*k*k,z+(i%3==0 and k<8),'#ffd23a' if i%2 else '#fff3b0','#ffffff'); over(o,c.out('#8a4a10',False))
        F.append(o)
    return F
ALL2=dict(hit=hit,shit=shit,slash=slash,die=die,pillar=pillar,buff=buff,heal=heal,stun=stun,dot=dot,forge=forge)
if __name__=='__main__':
    o=Image.new('RGB',(9*W,len(ALL2)*H),(86,140,80))
    for j,fn in enumerate(ALL2.values()):
        L=fn(); n=min(len(L),18)
        for i in range(9): im=L[min(n-1,round(i*(n-1)/8))]; o.paste(im,(i*W,j*H),im)
    o.save('/tmp/claude-0/s/578638611783/scratchpad/fx/a2new.png'); print(o.size)
