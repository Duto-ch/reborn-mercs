"""시안 셋을 게임 크기에서 파츠별로 다시 찍는다(2차). 안쪽 경계는 그 파츠의 어두운 색 선, 바깥은 어두운 보라 1도트.
python3 art/drafts/monsters/castle1/clean.py  → mimic.png guard.png mare.png"""
import os,numpy as np
from PIL import Image
from scipy import ndimage as nd
H=os.path.dirname(os.path.abspath(__file__))+'/';X=nd.generate_binary_structure(2,1);OUT='2b1d2f'
hx=lambda h:tuple(bytes.fromhex(h))+(255,)
class C:
    def __init__(s,w,h,pal): s.a=np.zeros((h+2,w+2,4),'uint8');s.p={k:hx(v) for k,v in pal.items()}
    def put(s,x,y,rows,line=None):
        """rows를 얹는다. line을 주면 이미 그려진 파츠 위로 겹치는 가장자리에 그 색 선을 긋는다"""
        m=np.zeros(s.a.shape[:2],bool);n=s.a.copy()
        for j,r in enumerate(rows):
            for i,c in enumerate(r):
                if c in ' .': continue
                Y,Z=y+j+1,x+i+1;m[Y,Z]=1;n[Y,Z]=s.p[c]
        if line: e=nd.binary_dilation(m,X)&~m&(s.a[...,3]>0);n[e]=s.p.get(line,hx(OUT))
        s.a=n
    def save(s,name):
        M=s.a[...,3]>0;assert not M[[0,-1]].any() and not M[:,[0,-1]].any(),name+' 여백'
        s.a[nd.binary_dilation(M,X)&~M]=hx(OUT);M=s.a[...,3]>0
        l,n=nd.label(M,np.ones((3,3)));assert n==1,name+' 떨어진 조각'
        ys,xs=np.where(M);o=s.a[ys.min():ys.max()+1,xs.min():xs.max()+1]
        Image.fromarray(o).save(H+name+'.png');print(name,o.shape[1],'x',o.shape[0],'색',len(np.unique(o[o[...,3]>0],axis=0)))

def mimic():
    c=C(28,33,dict(B='8a3d32',b='56262a',m='9d99a8',M='6d6679',n='453f52',G='e0a02a',g='a36420',Y='f8d758',W='f7ebc2',w='bfa98c',P='d63f7c',p='8f2456',Q='f283a6',u='6f4d74',v='4b3350',k='4a1c3c',e='ffd23c',o=OUT))
    low=lambda x:7+(x-4+1)//4  # 뚜껑 아랫선: 네 도트마다 한 칸, 고른 계단
    for y in range(8,19): c.put(0,y,[''.join('k' if (x>=11-(y-8)//3 and x<=24 and y>low(min(x,25))) else '.' for x in range(26))])
    for x,h in ((9,3),(14,3),(19,2)): c.put(x,19-h,(['.W.','WWw','WWw'])[3-h:],'k')
    for x,h in ((5,4),(10,3),(15,3)): c.put(x,low(x+1)+1,(['WWw','WWw','.Ww','.W.'] if h==4 else ['WWw','WWw','.W.']))
    c.put(18,13,['e...','eee.','.eoe'])
    s=[7,3,1,0,0,0,0,0]
    for i in range(22):  # 뚜껑
        for r in range(8):
            if not s[r]<=i<=(15 if r==0 else 21-s[r]): continue
            band=i-5 if 5<=i<=7 else i-14 if 14<=i<=16 else -1
            if r==7: q='m' if i<9 else 'M' if i<17 else 'n'
            elif band>=0: q='mMn'[band]
            elif i<=2 and r>=4: q='Y' if r==4 else 'G'
            elif i>=19 and r>=4: q='G' if r==4 else 'g'
            else: q='b' if r==4 or i>=17 else 'B'
            c.put(4+i,r+(i+1)//4,[q])
    for i in range(20):  # 상자: 한 면만 보인다
        for r in range(9):
            band=i-4 if 4<=i<=6 else i-13 if 13<=i<=15 else -1;cor=(i<=2 or i>=17)
            if cor and r in(0,1,7,8) and not(r in(1,7) and i in(2,17)): q='Y' if r==0 and i<3 else 'g' if i>=17 and r>=7 or r==8 else 'G'
            elif r==0: q='m' if i<10 else 'M'
            elif r==8: q='n'
            elif band>=0: q='mMn'[band]
            else: q='b' if r==4 or i>=17 else 'B'
            c.put(5+i,19+r,[q])
    for x in (8,18): c.put(x,28,['.uuuv','uuuuv','WuWuv'])
    c.put(0,17,['....PPPPP','..PQQPPPp','.PQPPPp..','PQPPp....','PQPPp....','PPPPp....','.PPp.....','..p......'],'p');c.save('mimic')

def guard():
    c=C(34,32,dict(H='4f6478',h='93a6b4',d='2f4050',R='c03a4c',r='7d1d3a',s='54132c',Y='f0c440',G='f8e8a8',g='b07522',W='f2edd2',w='bcae8a',T='a86a42',t='6e4029',S='d3dae2',o=OUT))
    c.put(25,20,['......r','.....rR','.....RR','....rRr','rrrRRr.','rrRRr..','.rrr...'])          # 꼬리
    c.put(13,25,['.rrrr','.rrrr','.rrrr','.rrrr','rrrrr','rrrrr'])                               # 먼 다리
    c.put(8,18,['.rrrrr','rrrrrr','rrrrr.'])                                                    # 방패 든 먼 팔
    c.put(13,16,['..RRRRRRRRr...','.RRRRRRRRRRr..','RRRRRRRRRRRrr.','RRRRRRRRRRRrr.','RRRRRRRRRRRrr.','RRRRRRRRRRRrrr','RRRRRRRRRRRrrr','RRRRRRRRRRrrrr','.RRRRRRRRRrrr.','..rrrrrrrrrr..'],'s')
    c.put(18,25,['.RRRRr','.RRRRr','.RRRrr','.RRRrr','RRRRRr','RRRRrr'],'s')                     # 가까운 다리
    c.put(3,9,['GYYYg']+['hHHdg']*20+['YYYgg'],'o')                                            # 방패: 옆에서 본 두께
    c.put(4,21,['T'*24,'t'*24],'o');c.put(0,19,['....S.','..Shh.','SShhHd','.HHHdd','...dd.','....d.'],'o')            # 창: 허리 높이로 쥔다
    c.put(20,17,['.RRR.','RRRRr','RRRRr','RRRRr','.RRRr'],'s');c.put(17,20,['RRRR','RRRR','RRRr','rrr.'],'s')  # 가까운 팔과 주먹
    c.put(12,0,['.....HHHHHH......','...hhHHHHHHHd....','..hhHHHHHHHHdd...','.hhHHHHHHHHHHdd..','.hHHHHHHHHHHHdd..','hhHHHHHHHHHHHHdd.','hHHHHHHHHHHHHHdd.','hhhhhhhhHHHHHHdd.','sssssssshHHHHHdd.','RsYYssssshHHHHddd','RRYYRRrshHHHHHddd','RRRRRRRshHHHHHddd','RRRRRRshHHHHHHddd','sWsRRRshHHHHHddd.','.RRRRRshHHHHHddd.','..rrrrshHHHHddd..'],'s')
    c.put(11,11,['R','R'])                                                                   # 코
    c.put(20,1,['........W','........W','.......WW','......WWw','..WWWWWWw','.WWWWWWw.','.WWWWWww.','..wwwww..'],'d');c.save('guard')

def mare():
    c=C(33,32,dict(N='43446f',l='6263a0',n='2f2c50',f='332f57',K='b9b6b8',j='7d7880',J='68626e',O='ece4d6',q='b3a794',C='00c2c0',c='00868f',L='84f9f3',E='7bf8f2',e='d9fffc',o=OUT))
    c.put(24,11,['...C....','..CC....','..CLC...','.CLLC..C','.CLLCC.C','CLLLLCCC','CCLLLLC.','cCCLLLC.','.cCLLC..','..cCLLCC','...cCLLC','....CLCC','.....cC.','......c.'])
    for x in (14,19): c.put(x,21,['fff']*7+['JJJ','JJJ','JJJ'] if x==14 else ['ffff','ffff','fff.','.ff.','.ff.','.fff','.fff','JJJ.','JJJ.','JJJ.'])       # 먼 다리는 한 도트 가늘게
    c.put(8,10,['....NNNN..........','...NNNNNN.........','...NNNNNNN........','...lNNNNNN........','...lNNNNNN........','..llNNNNNNN.......','..lNNNNNNNNNllll..','..lNNNNNNNNNNNNNN.','..lNNNNNNNNNNNNNNN','..lNNNNNNNNNNNNNNN','..NNNNNNNNNNNNNNNn','..NNNNNNNNNNNNNNNn','..nNNNNNNNnnNNNNnn','...nnnnnnnnnnnNnn.'],'o')
    c.put(9,20,['.lNNn','.lNNn','.lNNn','.lNN.','.lNN.','.lNN.','.lNN.','.lNN.','KKKj.','KKjj.','KKjj.'][0:11],'n')   # 가까운 앞다리
    c.put(21,19,['.lNNN','lNNNn','lNNNn','.NNNn','..NNn','..NNn','..NNn','..NNn','..NNn','.KKKj','.KKjj','.KKjj'][0:12],'n')
    c.put(6,0,['....C..........','...CC.....C....','..CLC....CC....','.CLLC...CLC....','CLLC..CCLC..C..','CLC...CLLC.CC..','.C...CLLLCCLC..','.....CLLLLLC...','.....cCLLLC..C.','......CLLLC.CC.','......cCLLCCLC.','.......CLLLLC..','.......cCLLC...','........CLLC.C.','........cCLLCC.','.........CLLC..','..........cC...'],'o')
    c.put(1,6,['.....NNNN....','....OONNNN...','...OOOONNNN..','..OOOOONNNNN.','..OOOOONNNNN.','.OOOOOqNNNNN.','.OOOOqNEEoNN.','.OOOqNNEeoNN.','.OOqNNNNEoNN.','lNNNNNNNNNNn.','NNNNNNNNNNn..','NoNNNNNNNn...','NNNNNNnnn....','.nooon.......'],'n')
    c.put(9,3,['.N.','.lN','lNN','lNn','lNn'],'o');c.save('mare')
mimic();guard();mare()
