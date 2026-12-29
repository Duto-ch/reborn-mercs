"""오크 도끼 전사: 자동으로 줄인 그림(axe_자동.png, castle1/make.py의 small로 42도트)에서 뭉개진 곳만 원본을 보며 되살린다 → axe_1차.png
윤곽, 색, 나머지 도트는 자동 그림 그대로다. python3 art/drafts/monsters/orc/fix_1차.py"""
import os,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';a=np.array(Image.open(H+'axe_자동.png').convert('RGBA'));A0=a.copy()
P={'#':'2b1d2f','G':'989655','g':'5f6341','W':'edd9b7','t':'dfbc96','s':'c8aa97','y':'ffb01c','o':'d8700f','m':'a99495','M':'5a5066','d':'443c54','b':'61382c'}
def at(x,y,r):
    for i,c in enumerate(r):
        if c!=' ': a[y,x+i]=tuple(bytes.fromhex(P[c]))+(255,)
# 얼굴: 눈썹 밑 그늘, 눈, 콧구멍, 입선, 엄니, 귓속
at(18,9,'#GGGGGGggG#G')
at(17,10,'##gg##yo#gg#G')
at(17,11,'W#GGGW#GGggg')
at(17,12,'W##G#Wt#Ggg#g')
at(17,13,'s####Wsgggg#gg')
at(17,14,'GGGGGGGGggg#g')
at(17,15,'#ggggggg##gg')
# 어깨 갑옷: 테두리와 가시
at(34,9,'Ws');at(33,10,'dts#');at(33,11,'M##');at(33,12,'W');at(32,13,'ts');at(33,14,'#');at(39,11,'W');at(38,12,'ts')
for x,y in ((30,14),(31,15),(32,16),(33,16),(34,15),(35,15),(36,14),(37,14),(38,14),(39,14)): at(x,y,'m')
at(30,15,'#');at(30,16,'##')
# 죔쇠, 손가락 선, 팔의 튀는 점
at(24,18,'mm');at(23,19,'mbbm');at(23,20,'mbbm');at(24,21,'mm')
at(12,25,'GgGgGG');at(12,26,'ggGgGg');at(31,28,'GgGgG');at(31,29,'GgGgG')
at(36,19,'G');at(38,21,'G');at(38,22,'g');at(21,24,'sttsttsts')
assert (a[...,3]==A0[...,3]).all(),'윤곽이 바뀌었다'
n=int((a!=A0).any(-1).sum());assert n<200;Image.fromarray(a).save(H+'axe_1차.png');print('되살린 도트',n,'/',int((a[...,3]>0).sum()))
