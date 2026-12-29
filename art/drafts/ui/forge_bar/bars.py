# 대장간 타이밍 막대 시안: A 달군 쇠와 망치, B 놋쇠 계기판, C 칼날. 1도트 = 화면 4픽셀(2배 화면)
import math,sys,random; sys.path.insert(0,'/tmp/claude-0/s/578638611783/scratchpad')
from PIL import Image,ImageDraw,ImageFont
import numpy as np
W,H,T0=170,44,20                                    # T0 = 막대 위쪽이 놓일 줄
hx=lambda s:tuple(int(s[i:i+2],16) for i in (1,3,5))
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def new(): return Image.new('RGBA',(W,H))
def ramp(v,x,y,R):                                  # 계단 색: 경계만 도트로 섞는다
    f=v*(len(R)-1); i=int(f); return hx(R[min(len(R)-1,i+(f-i>.35+.3*BAY[y%4][x%4]))])
def put(d,x,y,c): d.point([(x,y)],fill=hx(c) if isinstance(c,str) else c)
INK='#2a1b30'
def sprite(d,x,y,rows,pal):
    for j,r in enumerate(rows):
        for i,c in enumerate(r):
            if c in pal: put(d,x+i,y+j,pal[c])
HAM=['..kkkkkkk....','.kLLLLLLLk...','kLMMMMMMMDk..','kMMMMMMMMDk..','kMMMMMMMDDk..','.kDDDDDDDk...','..kkkhHkk....','....khHk.....','....khHk.....']
def hammer(up=0):                                   # 옆에서 본 망치: 머리가 아래, 자루가 위
    im=Image.new('RGBA',(17,19)); d=ImageDraw.Draw(im); P=dict(k=INK,L='#e6ecf4',M='#a9b4c6',D='#6c7690',h='#c98a4a',H='#8a5530',g='#ffd25e')
    R=['.......kkk.......','.......khk.......','......khhHk......','......khhHk......','......khhHk......','......khhHk......','......khhHk......','..kkkkkkkkkkkkk..','.kLLLLLLLLLLLLMk.','.kLMMMgMMMgMMMDk.','.kLMMMgMMMgMMDDk.','.kMMMMgMMMgMMDDk.','.kMMMMgMMMgMDDDk.','.kDDDDDDDDDDDDDk.','..kkkkkkkkkkkkk..']
    sprite(d,0,0,R,P); return im
def A(t,p,hit=None):
    im=new(); d=ImageDraw.Draw(im); y0,y1=T0,T0+13; R=['#3c3650','#4c4664','#5c4a60','#7a3640','#b03a30','#e0582a','#ff8a2e','#ffb83c','#ffe070','#fff6c0']
    d.rectangle([3,y0,W-4,y1],fill=hx(INK))
    for x in range(4,W-4):
        q=abs((x+.5)/W-.5)
        v=1-q/.5; h=.05+.12*v if q>.21 else (.17+.3*(.21-q)/.025 if q>.185 else (.52+.16*(.185-q)/.12 if q>.065 else .86+.1*(1-q/.065)))
        h+=.02*math.sin(t*9+x*.35)*(q<.2)
        for y in range(y0+1,y1): k=(y-y0-1)/11; u=h+(.1 if y==y0+1 else .05 if y==y0+2 else 0)-(.12 if y==y1-1 else .06 if y>=y1-3 else 0); d.point([(x,y)],fill=ramp(max(0,min(1,u)),x,y,R))
    for q in (-.185,.185,-.065,.065):                  # 구간 끝: 정으로 찍은 홈
        x=round((.5+q)*W); d.line([x,y0+1,x,y0+3],fill=hx('#5a1c22' if abs(q)>.1 else '#a8481e')); d.line([x,y1-3,x,y1-1],fill=hx('#5a1c22' if abs(q)>.1 else '#a8481e'))
    for s in (0,1):                                    # 양끝을 무는 집게
        x=0 if not s else W-11; d.rectangle([x,y0-2,x+10,y1+2],fill=hx(INK)); d.rectangle([x+1,y0-1,x+9,y1+1],fill=hx('#6c7690')); d.line([x+1,y0-1,x+9,y0-1],fill=hx('#c4cede')); d.line([x+1,y0-1,x+1,y1+1],fill=hx('#a9b4c6')); d.line([x+1,y1+1,x+9,y1+1],fill=hx('#454d66')); d.line([x+9,y0,x+9,y1+1],fill=hx('#454d66'))
        for yy in (y0+2,y1-4): d.rectangle([x+4,yy,x+6,yy+2],fill=hx('#454d66')); put(d,x+4,yy,'#e6ecf4')
    rn=random.Random(5)
    for i in range(9):                                 # 가운데에서 오르는 불티
        o,sp=rn.random(),.5+rn.random()*.5; k=(t*sp+o)%1; x=W/2+(rn.random()-.5)*50+math.sin(k*6+i)*2; y=y0-1-k*14
        if k<.8: put(d,round(x),round(y),['#fff0a0','#ffc23d','#ff7a2a'][int(k/.8*3)])
    X=round(p*W); dy=0 if hit is None else [3,5,5,3,1,0,0,0][min(7,hit)]
    if hit is not None and hit<7:
        for i in range(16):
            a=-math.pi*(.08+.84*i/15); r=4+hit*(2.2+(i*7%5)*.5); x,y=X+math.cos(a)*r*1.5,y0+math.sin(a)*r+hit*hit*.22
            d.line([x,y,x-math.cos(a)*max(0,3-hit*.5),y-math.sin(a)*max(0,3-hit*.5)],fill=hx(['#ffffff','#fff0a0','#ffd25e','#ffc23d','#ff8a2e','#e0582a','#b03a30'][hit]))
        if hit<3: d.ellipse([X-9+hit*2,y0-3+hit,X+9-hit*2,y0+7-hit],fill=(255,255,255,255))
    im.alpha_composite(hammer(),(max(0,min(W-17,X-8)),max(0,y0-13+dy))); return im
def B(t,p,hit=None):
    im=new(); d=ImageDraw.Draw(im); y0,y1=T0-2,T0+15; X=round(p*(W-13))+6
    d.rectangle([1,y0,W-2,y1],fill=hx(INK)); d.rectangle([0,y0+1,W-1,y1-1],fill=hx(INK))
    d.rectangle([1,y0+1,W-2,y1-1],fill=hx('#c98a34')); d.line([2,y0+1,W-3,y0+1],fill=hx('#ffe9a0')); d.line([1,y0+2,1,y1-2],fill=hx('#f0b850')); d.line([2,y1-1,W-3,y1-1],fill=hx('#7a4a24')); d.line([W-2,y0+2,W-2,y1-2],fill=hx('#8a5a2a'))
    d.rectangle([4,y0+3,W-5,y1-3],fill=hx(INK)); d.rectangle([5,y0+4,W-6,y1-4],fill=hx('#1c1830'))
    for x in range(5,W-5):
        for y in range(y0+4,y1-3): d.point([(x,y)],fill=ramp((y-y0-4)/11,x,y,['#141024','#1c1833','#28224a']))
    for i in range(0,11): x=6+round(i*(W-13)/10); d.line([x,y1-6 if i%5 else y1-8,x,y1-4],fill=hx('#6a5a8a'))
    n=26; cw=(W-10)/n                                  # 보석 칸
    for i in range(n):
        c=(i+.5)/n; q=abs(c-.5)
        if q>.185: continue
        g=q<.066; x0=round(5+i*cw)+0; x1=round(5+(i+1)*cw)-2; near=max(0,1-abs(c-p)/.08); lit=near>.35 or (hit is not None and hit<6)
        C=(['#a8641a','#ffc23d','#fff3b0'] if not lit else ['#ffc23d','#fff0a0','#ffffff']) if g else (['#1c5a4a','#36a878','#a0f0c0'] if not lit else ['#36a878','#8af0b8','#ffffff'])
        d.rectangle([x0,y0+4,x1,y1-4],fill=hx(C[1])); d.line([x0,y0+4,x1,y0+4],fill=hx(C[2])); d.line([x0,y0+4,x0,y1-5],fill=hx(C[2])); d.line([x0,y1-4,x1,y1-4],fill=hx(C[0])); d.line([x1,y0+5,x1,y1-4],fill=hx(C[0]))
    for x in (3,W-4):
        for y in (y0+3,y1-3): pass
    for x in range(14,W-10,28): put(d,x,y0+2,'#fff6d0'); put(d,x+1,y0+2,'#7a4a24'); put(d,x,y1-2,'#ffe9a0'); put(d,x+1,y1-2,'#5a3420')
    cx=W//2; d.polygon([(cx-7,y0),(cx-4,y0-4),(cx+4,y0-4),(cx+7,y0)],fill=hx(INK)); d.polygon([(cx-5,y0),(cx-3,y0-3),(cx+3,y0-3),(cx+5,y0)],fill=hx('#f0b850')); d.rectangle([cx-1,y0-3,cx+1,y0-1],fill=hx('#e0302c')); put(d,cx-1,y0-3,'#ffc0a0')
    k=0 if hit is None or hit>5 else 1
    d.rectangle([X-2,y0+2,X+2,y1-2],fill=hx(INK)); d.rectangle([X-1,y0+3,X+1,y1-3],fill=hx('#ffffff' if k else '#ff5a4a')); d.line([X-1,y0+3,X-1,y1-3],fill=hx('#ffd0c0'))
    for s in (0,1):
        Y,e=(y0-1,1) if not s else (y1+1,-1); 
        for j in range(5): w=4-j; d.line([X-w-1,Y+e*(j-1),X+w+1,Y+e*(j-1)],fill=hx(INK))
        for j in range(4): w=3-j; d.line([X-w,Y+e*(j-1),X+w,Y+e*(j-1)],fill=hx('#fff6d0' if j==0 and not s else '#ffd25e' if j<2 else '#e0a32a'))
    if hit is not None and hit<6:
        for i in range(10): a=i/10*6.28; r=5+hit*3.2; x,y=X+math.cos(a)*r*1.3,(y0+y1)/2+math.sin(a)*r; s=max(0,2-hit//2); d.line([x-s,y,x+s,y],fill=hx('#fff0a0')); d.line([x,y-s,x,y+s],fill=hx('#fff0a0'))
    return im
def C(t,p,hit=None):
    im=new(); d=ImageDraw.Draw(im); m=T0+7; bx,ex=26,W-2; L=ex-bx; X=bx+p*L
    def half(x): return 6 if x<ex-13 else max(0,6-(x-(ex-13))*.5)
    for x in range(bx-2,ex+1):
        h=half(x); d.line([x,m-h-1,x,m+h+1],fill=hx(INK))
    for x in range(bx-2,ex-1):
        h=int(half(x)); c=(x-bx)/L; q=abs(c-.5); z=2 if q<.065 else 1 if q<.185 else 0
        for y in range(m-h,m+h+1):
            k=(y-m)/6.5; near=max(0,1-abs(x-X-(y-m)*.5)/7); base=['#5a6480','#7c88a4','#a9b4c6','#dfe7f2','#ffffff'] if z==0 else ['#1c5a7a','#2c86b0','#4ab8e0','#a0ecff','#ffffff'] if z==1 else ['#b0641a','#e89a2a','#ffc23d','#fff0a0','#ffffff']
            v=.72 if k<-.55 else .5 if k<-.12 else .12 if abs(k)<=.12 else .34 if k<.6 else .16
            v+=near*.6+(.3 if hit is not None and hit<6 and z else 0)+(.05*math.sin(t*6+x*.2) if z else 0); d.point([(x,y)],fill=ramp(max(0,min(1,v)),x,y,base))
    RU=[['#.#','###','#.#'],['##.','#.#','##.'],['.#.','###','#.#'],['#..','##.','#.#'],['###','.#.','.#.'],['#.#','.#.','#.#']]
    for i,c in enumerate([.345,.395,.5,.605,.655]):
        x=round(bx+c*L)-1
        for j,r in enumerate(RU[i]):
            for e,s in enumerate(r):
                if s=='#': put(d,x+e,m-1+j,'#fff8d8' if i==2 else '#e0fbff'); 
    d.rectangle([bx-5,m-10,bx-1,m+10],fill=hx(INK)); d.rectangle([bx-4,m-9,bx-2,m+9],fill=hx('#e0a32a')); d.line([bx-4,m-9,bx-4,m+9],fill=hx('#ffe9a0')); d.line([bx-2,m-8,bx-2,m+9],fill=hx('#8a5a2a')); d.rectangle([bx-5,m-2,bx-1,m+2],fill=hx(INK)); d.rectangle([bx-4,m-1,bx-2,m+1],fill=hx('#e0302c')); put(d,bx-4,m-1,'#ffc0a0')
    d.rectangle([6,m-4,bx-6,m+4],fill=hx(INK))
    for x in range(6,bx-5):
        for y in range(m-3,m+4): d.point([(x,y)],fill=hx('#6a3a4a' if (x+y)%5<3 else '#3c2030') if y>m-3 else hx('#a86a6a' if (x+y)%5<3 else '#5a3444'))
    d.ellipse([-1,m-5,8,m+5],fill=hx(INK)); d.ellipse([0,m-4,7,m+4],fill=hx('#e0a32a')); d.ellipse([1,m-3,4,m],fill=hx('#ffe9a0'))
    x=round(X); r=[4,3][int(t*12)%2] if hit is None else max(3,12-hit*2); w='#ffffff'
    for s in range(-r-3,r+4): put(d,x,m+s,w)
    for s in range(-r,r+1): put(d,x+s,m,w)
    d.rectangle([x-1,m-3,x+1,m+3],fill=hx(w)); d.rectangle([x-2,m-1,x+2,m+1],fill=hx(w))
    if hit is not None and hit<7:
        for i in range(12): a=i/12*6.28; q=6+hit*3; X2,Y2=x+math.cos(a)*q*1.5,m+math.sin(a)*q*.9; s=2-hit//3; d.line([X2-s,Y2,X2+s,Y2],fill=hx('#fff0a0')); d.line([X2,Y2-s,X2,Y2+s],fill=hx('#fff0a0'))
    return im
