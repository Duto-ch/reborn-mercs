"""오크 도끼 전사 2차: 자동으로 줄인 그림(axe_자동.png)에서 도끼날과 색은 그대로 두고, 뭉개진 [얼굴 · 어깨 갑옷 · 가슴 · 팔 · 다리]를
원본(axe_gpt.png)의 구조대로 큰 면으로 다시 찍는다 → axe_손으로.png.  python3 art/drafts/monsters/orc/fix_2차.py   (1차는 fix_1차.py)"""
import os,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';a=np.array(Image.open(H+'axe_자동.png').convert('RGBA'))
P={'#':'2b1d2f','G':'989655','g':'5f6341','W':'edd9b7','t':'dfbc96','s':'c8aa97','u':'b88b6e','y':'ffb01c','o':'d8700f','m':'a99495','p':'756574','M':'5a5066','d':'443c54','k':'372c35','n':'542f29','b':'61382c','B':'884a2e','O':'9e5932'}
# 줄마다 (시작 칸, 도트). 적은 줄은 12번 칸부터 비우고(29번 줄부터는 도끼날 끝이 있어 13번 칸부터) 새로 찍는다. '.'은 빈칸
R='''5 20 #kkkkkkk#
6 19 #WGGGGkkkk#.....#
7 18 #WWGGGGGgkk#G#..#W#
8 17 #GGGGGGGGgk#GG####Ws##
9 17 #GGGGGGG###GGgG#mMWspd#
10 18 #gGG##yygGg#g#MM##dddW#
11 16 #W#GgGgGWgGGg##mMMMdddWs#
12 16 #WGG###GWsGgg#mMWsMMdddd#
13 16 #sG#GGG#WsGgg#mMspMMMdddd#
14 13 ##t#GGGGGGGGgggg#mMMMMmmmmmmp#
15 13 #ttt#ggggggggg##t#mMMmp######
16 13 #tttt##########tt##mmp#gggg#
17 13 #gGttt#BB#gggttttt####gGGGg#
18 13 #GGguu##BBmmmuttut##gGGGGGGg#
19 13 #GGGg#GGG#mbmBuu###gGGGGGGgg#
20 12 #GGGGg#GGGgmmmBBgg##ggGGGGgGgg#
21 12 #tttgg#gGGGg#BBBbg###gggGgGGggg#
22 11 #tttttg#gGGgGg#bBbb###tttttgGggg#
23 12 #GGttuu#ggGGgg#bb###tttttttuggg#
24 12 GGGGbu##tttttttttu##uuBbbButu#
25 12 GGGGGg###ututtutu##BBmbbbuu#
26 12 GgGgGgOOOO#####bb##GGGBBmbu#
27 11 #GgGgGgBOOOOOOO###GGGGGg#bb#
28 12 #ggggg##BBBBOOOOO#GgGgGg###
29 13 #####bb####BBBBB#GgGgGg##.####
30 16 #ttt#B#mm#####GgGgGg#B#mpp#
31 15 #ttttu#BmmmmBB#gggggg#b#pdd#
32 16 #bbb#BBBBBBB###gggg####pdd#
33 16 #bbk##BBBBB###bbbbkk#..###
34 15 #Bkkk###BBB#..#kkkkkk#
35 14 #OBBBBn#.#B#...#OBBBBb#
36 14 ##BBBnn#..#....##BBBbb#
37 15 #bbnn#.........#bbnn#
38 14 #OBbbnn#........#bOBbbb#
39 13 #OOBbbbn#........#bBBbbbb#
40 13 #Bbbbbbn#........#nbbbbbb#
41 14 #######..........#######'''
for l in R.split('\n'):
    y,x,r=l.split(' ',2);y,x=int(y),int(x);assert x+len(r)<=44,(y,x+len(r))
    a[y,(13 if y>28 else min(12,x)):]=0
    for i,c in enumerate(r):
        if c!='.': a[y,x+i]=tuple(bytes.fromhex(P[c]))+(255,)
assert len({tuple(p) for p in a[a[...,3]>0]})<=22;Image.fromarray(a).save(H+'axe_손으로.png')
