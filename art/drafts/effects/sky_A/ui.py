from PIL import Image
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
frame('slot',INK,'#54405c','#3d2c44','#6d5676',n=9,cut=2)
# ── 별자리: 별 네 상태(잠김·열 수 있음·밝힘·완성), 고른 별 테두리, 별이 켜지는 빛. 1도트 = 화면 2px ──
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
def cursor(i,x,y):
    x,y=abs(x),abs(y);r=13-i
    def on(x,y,g=0): return r-7-g<=min(x,y) and r-1-g<=max(x,y)<=r+g and min(x,y)<=r+g
    return (CORE if max(x,y)==r else GOLD) if on(x,y) else NAVY if on(x,y,1) else None
strip('cursor',2,31,cursor)
R=random.Random(7);MOTE=[(k*math.tau/14+R.uniform(-.16,.16),R.uniform(24,44),R.uniform(.62,1)) for k in range(14)];GAP=[R.random() for _ in range(48)]
def nova(i,x,y):
    t=i/11;d=math.hypot(x,y);a=math.atan2(y,x)%math.tau
    L=[16,42,46,38,27,17,9][i] if i<7 else 0;s=min(star(x,y,L,.5),star((x+y)*.71,(x-y)*.71,L*.5,.5))  # 번쩍
    if i<5: s=min(s,d/[7,11,9,6,4][i])
    if s<1: return CORE if s<.8 else LITE if s<.92 else GOLD
    for m,(b,far,life) in enumerate(MOTE):  # 흩어지는 작은 별
        k=(i-1)/(10*life)
        if 0<=k<1:
            e=far*(1-(1-k)**3);u,v=abs(x-round(math.cos(b)*e)),abs(y-round(math.sin(b)*e));z=[3,2,1,0][min(3,int(k*4))] if m%2 else [2,1,1,0][min(3,int(k*4))]
            if u*v==0 and u+v<=z or z>2 and u==v==1: return CORE if u+v==0 and k<.7 else [LITE,GOLD,AMBER,DUSK][min(3,int(k*4))]
    k=(i-1)/7  # 퍼지다 끊어지는 고리
    if 0<=k<1:
        r=8+30*(1-(1-k)**2.4)
        if abs(d-r)<1.7*(1-k)+.45 and GAP[int(a/math.tau*48)%48]>k*1.15-.25: return [CORE,LITE,GOLD,AMBER][int(k*4)]
strip('nova',12,96,nova)
