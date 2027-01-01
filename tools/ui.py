from PIL import Image, ImageDraw
import numpy as np
from paths import G
O=G/'site/ui';O.mkdir(exist_ok=True);Z=6
def h(c,a=255): c=c.lstrip('#');return tuple(int(c[i:i+2],16) for i in (0,2,4))+(a,)
def frame(name,line,fill,hi,lo,n=9,cut=2,lip=0,inner=None):
    im=Image.new('RGBA',(n,n+lip))
    def inside(x,y,d,H): 
        x0,y0,x1,y1=d,d,n-1-d,H-1-d
        if not(x0<=x<=x1 and y0<=y<=y1): return False
        dx=min(x-x0,x1-x);dy=min(y-y0,y1-y);return dx+dy>=max(0,cut-d*.5)
    H=n+lip
    for y in range(H):
        for x in range(n):
            if inside(x,y,0,H):
                im.putpixel((x,y),h(line))
                if inside(x,y,1,H):
                    c=fill
                    if y==1 or (y==2 and not inside(x,1,1,H)): c=hi
                    elif lip and y>=H-1-lip: c=lo
                    elif not lip and y==H-2: c=lo
                    im.putpixel((x,y),h(c))
                    if inner and (x in(2,n-3) or y in(2,H-3)) and inside(x,y,2,H): im.putpixel((x,y),h(inner))
    im=im.resize((im.width*Z,im.height*Z),0);im.save(O/f'{name}.png')
INK='#2b1d2f'
frame('card',INK,'#fbf3df','#ffffff','#e6d5af',n=11,cut=2)
frame('soft','#cdb98e','#f1e5c6','#e4d3ab','#fbf3df',n=9,cut=2)
frame('sage',INK,'#7f9f5c','#a9c67f','#55743c',cut=2,lip=2)
frame('honey',INK,'#f2b63c','#ffdf86','#bb7c1c',cut=2,lip=2)
frame('rose',INK,'#d5594c','#f3917d','#97322d',cut=2,lip=2)
frame('sky',INK,'#5b93d6','#93c1f2','#38619c',cut=2,lip=2)
frame('grey',INK,'#a69c8d','#c4bbab','#7c7365',cut=2,lip=2)
frame('dark',INK,'#3d2c44','#59425f','#2f2136',n=9,cut=2)
frame('hud',INK,'#33243a','#4d3956','#291b2f',n=9,cut=2)
for g,c,f in [(1,'#8b9896','#e9ece4'),(2,'#4aa45f','#e2f3dc'),(3,'#3b86dd','#dcebfb'),(4,'#e79a1d','#fff0c4')]: frame(f'g{g}',INK,f,'#ffffff',c,n=11,cut=2,inner=c)
# 스킬 버튼이 준비됐을 때 켜지는 테두리: 카드의 먹선 자리만 남겨 색을 바꾼 것이라 모양이 꼭 같다
for k,c in [('rdy','#ffe27a'),('rdy2','#ff8a3a')]:
    a=np.array(Image.open(O/'card.png'));m=(a==h(INK)).all(2);a[:]=0;a[m]=h(c);Image.fromarray(a).save(O/f'{k}.png')
frame('slot',INK,'#54405c','#3d2c44','#6d5676',n=9,cut=2)
# ── 별자리: 별 네 상태(잠김·열 수 있음·밝힘·완성), 고른 별을 비추는 빛, 내려와 박히는 별똥별. 1도트 = 화면 2px ──
import math,random
NAVY,CORE,LITE,GOLD,AMBER,DUSK='#0a0f28','#ffffff','#fff3b8','#ffd65c','#f09a32','#a4567a'
def star(x,y,L,p=.62): return (abs(x)/L)**p+(abs(y)/L)**p if L>0 else 9  # 네 갈래 별. 1보다 작으면 안쪽
def strip(name,n,w,f):
    im=Image.new('RGBA',(n*w,w))
    for i in range(n):
        for y in range(w):
            for x in range(w):
                c=f(i,x-w//2,y-w//2)
                if c: im.putpixel((i*w+x,y),h(c))
    im.save(O/f'{name}.png')
def icon(i,x,y):
    s=lambda x,y: min(star(x,y,[5,9,9.6,9.6][i]),star((x+y)*.71,(x-y)*.71,8,.58) if i==3 else 9)
    v=s(x,y)
    if v>=1: return NAVY if min(s(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)))<1 else None
    edge=max(s(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1)))>=1
    if i==0: return '#7884ba'
    if i==1: return '#a9dcff' if edge else '#2a3f7c'
    return (AMBER if edge and x+y>0 else GOLD) if v>.72 else LITE if v>.42 else CORE
strip('star',4,21,icon)
GD,OL=ImageDraw,h('#5a3208')
def ring(im):                                           # 모양 둘레에 한 도트 테두리
    a=np.array(im);m=a[...,3]>0;p=np.pad(m,1);a[(p[2:,1:-1]|p[:-2,1:-1]|p[1:-1,2:]|p[1:-1,:-2])&~m]=OL;return Image.fromarray(a)
def poly(im,p,c): GD.Draw(im).polygon([(round(x),round(y)) for x,y in p],fill=h(c))
def spark(im,x,y,r,c,inn='#ffffff'):                    # 네 갈래 별 조각
    if r<1: return
    poly(im,[(x+math.cos(k*math.pi/4)*(r if k%2==0 else r*.3),y+math.sin(k*math.pi/4)*(r if k%2==0 else r*.3)) for k in range(8)],c)
    if r>=4: spark(im,x,y,r*.5,inn)
def beam(f):                                            # 고른 별: 위에서 비추는 빛과 까딱이는 화살표. 별은 (12,58)
    o=Image.new('RGBA',(25,68))
    for q in (1,.55):
        t=Image.new('RGBA',o.size);GD.Draw(t).polygon([(12-5*q,0),(12+5*q,0),(12+11*q,67),(12-11*q,67)],fill=(255,206,96,70));o=Image.alpha_composite(o,t)
    a=np.array(o);a[...,3]=(a[...,3]*np.clip(np.arange(68)/24,0,1)[:,None]//17*17).astype(np.uint8);o=Image.fromarray(a)  # 위쪽은 옅게
    c=Image.new('RGBA',o.size);y=37+[0,1,2,1][f];poly(c,[(6,y-5),(18,y-5),(12,y+3)],'#ffc83a');poly(c,[(6,y-5),(18,y-5),(15,y-2),(9,y-2)],'#fff3b0');return Image.alpha_composite(o,ring(c))
o=Image.new('RGBA',(100,68));[o.paste(beam(f),(f*25,0)) for f in range(4)];o.save(O/'cursor.png')
def meteor(k):                                          # 별똥별이 내려와 박힌다. 앞 네 칸이 떨어지는 칸, 별은 (56,58)
    o=Image.new('RGBA',(112,96))
    if k<4:
        q=(k+1)/4;x,y=56+46*(1-q),58-58*(1-q);u,v=.621,-.784;c=Image.new('RGBA',o.size);poly(c,[(x-v*3,y+u*3),(x+u*26,y+v*26),(x+v*3,y-u*3)],'#ffc83a');poly(c,[(x-v*1.5,y+u*1.5),(x+u*15.6,y+v*15.6),(x+v*1.5,y-u*1.5)],'#ffffff');o=ring(c);c=Image.new('RGBA',o.size);spark(c,x,y,8,'#ffe884');return Image.alpha_composite(o,ring(c))
    j=k-4;rd=random.Random(4)
    if j<4: spark(o,56,58,[14,26,20,12][j],'#ffe884')
    for i in range(12):
        q=-math.pi*(.04+.92*i/11);w=rd.uniform(2.6,5.2);r=[0,4,4,4,3,3,3,2,2,1,1,0][j]
        if r: c=Image.new('RGBA',o.size);spark(c,56+math.cos(q)*(9+w*j*1.2),58+math.sin(q)*(9+w*j*1.05)+.34*j*j,r+(i%3==0),'#ffd23a' if i%2 else '#fff3b0');o=Image.alpha_composite(o,ring(c))
    return o
o=Image.new('RGBA',(16*112,96));[o.paste(meteor(k),(k*112,0)) for k in range(16)];o.save(O/'nova.png')
Image.open(G/'art/fx/burst.png').save(O/'burst.png')  # 대장간, 모집, 승급에서 터지는 금빛 별

for k in ('desk','paper','seal','stamp'): Image.open(G/f'art/ui/deed_{k}.png').save(O/f'deed_{k}.png',optimize=True)  # 모집 연출(deed.js)

# 모집 탭의 주점: 실내 그림에 벽난로와 등불의 빛, 불티를 얹은 16칸. 칸은 240×96도트(가장 넓은 화면만큼 왼쪽을 접어 늘림), 세로로 잇는다
import math
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
src=np.asarray(Image.open(G/'art/ui/tavern.png').convert('RGB'),float)[:96,:220]; src=np.pad(src,((0,0),(20,0),(0,0)),'symmetric'); yy,xx=np.mgrid[:96,:240]; bay=np.tile(B,(24,60)); N=16; L=[]
rnd=lambda s:(math.sin(s*127.1+3.7)*43758.5)%1
for k in range(N):
    a=k/N*2*math.pi; im=src.copy()
    for x,y,r,c,w in [(207,68,34+2*math.sin(a*3)+1.5*math.sin(a*5+1),(224,112,28),.55)]+[(x,21,13+.8*math.sin(a+x),(224,154,48),.4) for x in (81,129,177)]:
        v=np.clip(np.floor((1-np.hypot(xx-x,yy-y)/r)*5+bay),0,5)/5*w; im+=v[...,None]*np.array(c)
    im=np.clip(im,0,255)
    for i in range(10):
        u=(k/N+rnd(i+4))%1; x=round(207+(rnd(i+9)-.5)*14+math.sin(u*6+i)*2); y=round(72-u*28)
        if u<.9: im[y,min(239,x)]=[(255,243,176),(255,210,94),(255,154,58)][int(u/.9*3)]
    L.append(im.astype('uint8'))
Image.fromarray(np.concatenate(L)).save(O/'tavern.webp',lossless=True,method=6)
# 첫 10회 모집 할인 딱지: 톱니 도장에 50% SALE. 한 칸이 화면 2px
def sale():
    n=27;m=Image.new('RGBA',(n,n));p=m.load();k='#2a1226';c=13
    def r(a): return 12.6 if abs(math.sin(a*6))>.5 else 11.4
    ins=lambda x,y,d=0:math.hypot(x-c,y-c)<=r(math.atan2(y-c,x-c))-d
    for y in range(n):
        for x in range(n):
            if ins(x,y): p[x,y]=h(k if not ins(x,y,1.3) else '#ff7a5c' if y+x*.4<11 else '#c4242f' if y+x*.3>25 else '#e8402f')
    F={'5':'1111 1000 1110 0001 0001 1001 0110','0':'0110 1001 1001 1001 1001 1001 0110','%':'11001 11001 00010 00100 01000 10011 10011','S':'111 100 111 001 111','A':'010 101 111 101 101','L':'100 100 100 100 111','E':'111 100 110 100 111'}
    def word(s,x,y,col):
        for ch in s:
            g=F[ch].split()
            for j,l in enumerate(g):
                for i,v in enumerate(l):
                    if v=='1': p[x+i,y+j+1]=h('#7a1020');p[x+i,y+j]=h(col)
            x+=len(g[0])+1
    word('50%',6,6,'#fffbe4');word('SALE',6,15,'#ffd85a');m.save(O/'sale.png')
sale()
# 알림 점: 형광 빨강 마름모. dot 은 탭, dotn 은 숫자가 들어가는 것
for nm,r in (('dot',4),('dotn',6)):
    m=Image.new('RGBA',(2*r+1,)*2)
    for y in range(2*r+1):
        for x in range(2*r+1):
            d=abs(x-r)+abs(y-r)
            if d<=r: m.putpixel((x,y),h('#1b1220' if d==r else '#ff7d92' if d==r-1 and x+y<2*r and y<r else '#d1003c' if d==r-1 and y>r else '#ff1744'))
    m.save(O/f'{nm}.png')
# 새 용병 글자 NEW: 계단처럼 올라가는 금빛 글자 위로 빛이 훑고 지나간다(여덟 칸, 빛은 앞의 다섯 칸). 모집 카드는 deed_new 한 칸
def news():
    L=(('#..#','##.#','####','#.##','#..#','#..#'),('###','#..','##.','#..','#..','###'),('#...#','#...#','#.#.#','#.#.#','##.##','#...#'))
    C=['#fffbe0','#fff0a0','#ffdc5a','#ffc033','#ff9d2b','#f5762a'];W,H=18,13;sh=Image.new('RGBA',(W*8,H))
    for f in range(8):
        m=Image.new('RGBA',(W,H));p=m.load();x=2;ink=[]
        for n,g in enumerate(L):
            for j,r in enumerate(g):
                for i,v in enumerate(r):
                    if v=='#': ink.append((x+i,4-n*1+j,C[j]))
            x+=len(g[0])+1
        for X,Y,_ in ink:
            for a in (-1,0,1):
                for b in (-1,0,1,2): p[X+a,Y+b]=h('#3a1222')
        for X,Y,_ in ink: p[X,Y+1]=h('#a8243a')
        for X,Y,c in ink: p[X,Y]=h('#ffffff' if f<5 and 0<=X+Y//2-f*4+1<3 else c)
        sh.paste(m,(f*W,0))
        if f==7: m.save(O/'deed_new.png')
    sh.save(O/'new.png')
news()
# 출전과 의뢰: 금빛 봉에 걸린 제비꼬리 깃발. 문장은 엇갈린 검과 두루마리
def flag(name,lo,mid,hi,em):
    R=['.ooooooooooo.','oYyyyyyyyyyYo','.ooooooooooo.']+['..oHmmmmmlo..']*9+['..oHmmommlo..','..oHmo.omlo..','..oHo...olo..','..oo.....oo..']
    K={'o':'#241829','Y':'#fff0a0','y':'#e0a232','H':hi,'m':mid,'l':lo};m=Image.new('RGBA',(13,len(R)));p=m.load()
    for y,r in enumerate(R):
        for x,c in enumerate(r):
            if c!='.': p[x,y]=h(lo if y==3 and c in 'Hm' else K[c])
    for y,r in enumerate(em):
        for x,c in enumerate(r):
            if c!='.': p[3+x,4+y]=h({'w':'#fff6dc','s':'#cdb98e','g':'#ffc83c','b':'#8a5a2c'}[c])
    m.save(O/f'{name}.png')
flag('fl_in','#2f5a34','#4f8f45','#86c25c',['w.....w','.w...w.','..w.w..','...w...','.gw.wg.','..g.g..','.b...b.'])
flag('fl_job','#2c3f7a','#4a66b8','#82a2ea',['wwwwwww','.wwwww.','.wsssw.','.wwwww.','.wssww.','.wwwww.','wwwwwww'])
# 오늘의 임무 단추: 집게가 달린 명령서
def day():
    R=['...oooo....','.oooYYooo..','owwoYYowwo.','owwwwwwwwo.','owgwsssswo.','owwwwwwwwo.','owgwssswwo.','owwwwwwwwo.','owrwsssswo.','owwwwwwwwo.','.oooooooo..']
    K={'o':'#241829','Y':'#ffc83c','w':'#fff6dc','s':'#b79c72','g':'#6fae52','r':'#d0485a'};m=Image.new('RGBA',(11,11))
    for y,r in enumerate(R):
        for x,c in enumerate(r):
            if c!='.': m.putpixel((x,y),h(K[c]))
    m.save(O/'day.png')
day()
