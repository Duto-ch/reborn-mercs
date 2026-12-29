"""손으로 찍은 팔다리. 줄마다 (y, 시작 x, 도트). 자리는 ../orc.png의 자리와 같다.
굴곡: 어깨와 이두가 불룩 → 팔꿈치가 잘록 → 전완이 팔꿈치 쪽에서 굵고 손목으로 가늘게. 허벅지는 앞이 불룩하고 무릎에서 잘록. 접힌 곳은 k(짙은 피부)."""
import numpy as np
P={'#':'2b1d2f','k':'3f4632','g':'5f6341','m':'7d7f4b','G':'989655','L':'b3ae6a','W':'edd9b7','t':'dfbc96','u':'b88b6e'}
def sprite(T,n=60):
    a=np.zeros((n,n,4),'uint8')
    for l in T.strip().split('\n'):
        y,x,r=l.split(' ',2)
        for i,c in enumerate(r):
            if c!='.': a[int(y),int(x)+i]=(*bytes.fromhex(P[c]),255)
    return a
RAISED=sprite('''
7 37 ####
8 36 #LLGG#
9 35 #LGGGGg#
10 35 #mmmmmg#
11 35 #LGGGGg#
12 35 #mmmmmg#
13 36 #GGGgg#
14 36 #WWWtu#
15 35 #WWtWtuu#
16 35 #tWttutu#
17 29 mGGGGmk#GLGGmg#
18 29 gGLLGG#GLLGGmmg#
19 29 #GLLG#GLLLGGGmg#
20 29 #GLLGkGLLLLGGmmg#
21 29 #GLGGmkGLLLGGGmmg#
22 29 #mGGGGmkGGGGGGmmg#
23 30 #GLGGGkGGGGmmgg#
24 31 #GLLGGmmmmmmgg#
25 32 #GLLLGGGmmgg#
26 33 #mGGGGGmmgg#
27 34 #gmmmmmggg#
28 35 ##gggggg##
29 37 ######''')
STRUCK=sprite('''
16 34 #######
17 33 #GLLGGm#
18 32 #GLLLGGm#
19 12 ####...............#GLLLLGGmg#
20 11 #LLLG#......####...#GGLLLGGmmg#
21 10 #LGLGLG###.##GLLG##.#mGGLLGGmmg#
22 10 #GmGmGm#WW#GLLLLGG##mGGGGGGmmg#
23 10 #GmGmGm#tWWGLLLLLGGkmGGGGmmgg#
24 10 #GmGmGm#tWtGGLLLGGGmkmGGmmgg#
25 10 #gmgmgm#utWmGGGGGGGGmkmmmgg#
26 11 ######.#utmmmGGGGGGmmmmmgg#
27 18 ###gmmmGGGGmmmmgg#
28 21 ##ggmmmmmmmggg#
29 23 ##ggggggggg#
30 25 #########''')
NEAR=[(28,'#mGGm##'),(28,'#GLLGGm#'),(28,'#GLLLGGm#'),(28,'#GLLLGGmg#'),(28,'#mGLLGGmgg#'),(29,'#mGGGGmgg#'),(30,'#mGGmmg#'),(30,'#GLGmgk#'),(30,'#mmmggk#')]   # 27~35번 줄
FAR=[(15,'#gmmgk#'),(14,'#gmmmgk#'),(13,'#gmGmmgk#'),(13,'#gmGmmgk#'),(13,'#gmmmmgk#'),(14,'#gmmmgk#'),(15,'#gmmgk#'),(15,'#ggggk#')]   # 28~35번 줄
def row(r): return np.array([(*bytes.fromhex(P[c]),255) for c in r],'uint8')[None]
def plug(D):   # 팔과 갑옷 사이에 생긴 여섯 점 아래의 바늘구멍은 외곽선색으로 메운다
    from scipy import ndimage as nd
    q,n=nd.label(D[...,3]==0);D[(np.bincount(q.ravel())<6)[q]&(q>0)]=(*bytes.fromhex(P['#']),255);return D
