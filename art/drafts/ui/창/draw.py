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
