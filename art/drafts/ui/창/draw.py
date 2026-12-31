"""창 다듬기 시안의 틀 그림을 찍는다. 1도트 = 화면 2px. python3 draw.py"""
from PIL import Image
P={'#':'#2b1d2f','L':'#fff0b0','G':'#f0b43c','D':'#a8681c','d':'#6e3f16','r':'#d5433c','R':'#ff9a80','k':'#7e1f28','p':'#4a3552','P':'#5d4566','q':'#392841','c':'#fbf3df','.':None}
def hx(c): return tuple(int(c[i:i+2],16) for i in (1,3,5))+(255,)
def save(n,rows):
    w=len(rows[0]);assert all(len(r)==w for r in rows),(n,[len(r) for r in rows]);im=Image.new('RGBA',(w,len(rows)))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if P[c]:im.putpixel((x,y),hx(P[c]))
    im.save(n+'.png')
def mirror(q): # 왼쪽 위 사분면 → 전체 (가운데 줄은 한 번만)
    t=[r+r[-2::-1] for r in q];return t+t[-2::-1]
# 창 테두리: 금줄 두 겹, 모서리에 루비를 박은 쇠장식. 밝은 쪽은 위
Q=['.#######...'[:11],'##GGGGG####','#GLLLLG#GGG','#GL###LG#LL','#GL#R#LG###','#GL#r#LGccc'.replace('c','c'),'#GLLLLGG#cc'.replace('c','c'),'##GGGGG##cc','.#.G#G##ccc','.#G#..#cccc','.#G#cccccc.']
Q=['.######....','##GGGG#####','#GLLLLGGGGG','#GL##LGDDDD','#GL#RrG####','#GLGrkGccccc'[:11],'#GGGGG#cccc','##GD##ccccc','.#GD#cccccc','.#GD#cccccc','.#GD#cccccc']
save('frame',mirror(Q))
# 어두운 창은 속만 보랏빛
save('frame_d',[r.replace('c','q') for r in mirror(Q)])
# 이름판: 양 끝이 갈라진 띠
T=['...##########','..#GGGGGGGGGG','.#GLLLLLLLLLL','##G##########','#pG#PPPPPPPPP','#pG#pppppppppp'[:13],'.#G#ppppppppp','..G#ppppppppp','.#G#ppppppppp','#qG#ppppppppp','#qG#qqqqqqqqq','##G##########','.#DDDDDDDDDDD','..#dddddddddd','...##########']
T=[r.replace('..G#','.#G#') if i==7 else r for i,r in enumerate(T)]
save('plate',[r+r[-2::-1] for r in T])
# 종이 무늬: 옅은 마름모 격자
im=Image.new('RGBA',(16,16))
for y in range(16):
    for x in range(16):
        if (x+y)%16==0 or (x-y)%16==0: im.putpixel((x,y),(176,132,62,26))
for x,y in((0,0),(8,8)):
    for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1)): im.putpixel(((x+a)%16,(y+b)%16),(176,132,62,60))
im.save('weave.png')
# 그림 액자: 금테 한 줄과 네 모서리 못
save('pic',mirror(['#######','#GGGGGG','#GL####','#G#....','#G#....','#G#....','#G#....']))
# 별 하나(켜짐, 꺼짐)
S=['....#....','...#L#...','...#L#...','####G####','#LLGGGGD#','.#LGGGD#.','.#GGGGD#.','#GGD#DGD#','##D#.#D##'][:9]
save('star1',S);save('star0',[r.replace('L','P').replace('G','p').replace('D','q') for r in S])
# 2차: 수배서 종이(가장자리가 뜯긴 양피지). 씨앗을 고정해 늘 같은 모양
import random
random.seed(7);N=48;edge=[[0]*N for _ in range(4)]
for e in edge:
    v=2
    for i in range(N): v=max(1,min(4,v+random.choice((-1,0,0,0,1))));e[i]=v
    for i in range(4): e[i]=max(e[i],4-i);e[-1-i]=max(e[-1-i],4-i)
inside=lambda x,y:0<=x<N and 0<=y<N and y>=edge[0][x] and N-1-y>=edge[1][x] and x>=edge[2][y] and N-1-x>=edge[3][y]
im=Image.new('RGBA',(N,N))
for y in range(N):
    for x in range(N):
        if not inside(x,y):
            if any(inside(x+a,y+b) for a,b in((1,0),(-1,0),(0,1),(0,-1))): im.putpixel((x,y),hx('#2b1d2f'))
            continue
        d=min(k for k in range(1,9) if k==8 or not all(inside(x+a*k,y+b*k) for a,b in((1,0),(-1,0),(0,1),(0,-1))))
        im.putpixel((x,y),hx('#a87a44' if d==1 else '#c9a064' if d==2 else '#dcbc82' if d<5 else '#ead3a0'))
im.save('scroll.png')
im=Image.new('RGBA',(32,32),hx('#ead3a0'))
for _ in range(26):
    x,y,l=random.randrange(32),random.randrange(32),random.randrange(2,6)
    for i in range(l): im.putpixel(((x+i)%32,y),hx(random.choice(('#e2c88f','#f1dfb4'))))
im.save('scrollbg.png')
# 고른 B 를 게임으로: 테두리와 별(한 칸 10도트)
import pathlib,shutil
O=pathlib.Path(__file__).resolve().parents[4]/'site/ui';shutil.copy('frame.png',O/'frame.png')
for i in (0,1): im=Image.new('RGBA',(10,9));im.paste(Image.open(f'star{i}.png'));im.save(O/f'star{i}.png')
