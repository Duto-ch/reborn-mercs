"""1_match.py 다음에 돌린다 → build/mercs_70.psd. 용병 이름 폴더마다 [이름 몸 · 방패 · 반짝임 · 무기 · 활시위] 레이어. 손은 없음, 오른쪽을 봄"""
import json,pickle,warnings;warnings.simplefilter('ignore')
from PIL import Image,ImageChops;import numpy as np
from psd_tools import PSDImage
S='build/';R=pickle.load(open(S+'cmp.pkl','rb'));d=json.load(open('site/art/art.json'));fr=d['fr'];A={}
def g(k):
    f=fr[k];A.setdefault(f[0],None)
    if A[f[0]] is None:A[f[0]]=Image.open(f'site/art/a{f[0]}.webp').convert('RGBA')
    return A[f[0]].crop((f[1],f[2],f[1]+f[3],f[2]+f[4])),f[5],f[6]
TP=np.array([[c=='1' for c in r] for r in ('0111110','1111111','1111111','1111111','1111111','0111110','0011100','0001000')])
PL=[(0,-1),(-1,0),(0,0),(1,0),(0,1)];L=[];cnt=dict(방패=0,반짝임=0,활시위=0)
def pick(t,m):v=np.zeros_like(t);v[m]=t[m];return v
for i,c in d['chars'].items():
    e,_,k,q,t=R[i];D=(q!=t).any(-1);ys,xs=np.where(D);sh=sp=st=np.zeros_like(D)
    P=set(zip(xs.tolist(),ys.tolist()))
    for x,y in sorted(P):   # 반짝임: 흰 십자 다섯 도트
        if all((x+a,y+b) in P and tuple(t[y+b,x+a,:3])==(255,255,255) for a,b in PL) and not any((x+a,y+b) in P for a,b in((1,1),(1,-1),(-1,1),(-1,-1))) :
            sp=np.zeros_like(D);
            for a,b in PL:sp[y+b,x+a]=1
            break
    r=D&~sp;s=r&(t[...,:3]==(0xee,0xf6,0xff)).all(-1)
    if s.sum()==14:st=s;r=r&~s
    if r.sum()>20:        # 방패: 몸과 색이 겹친 칸까지 틀 모양대로 채운다
        ok=[(y,x) for y in range(50) for x in range(50) if (lambda M:not (r&~M).any())((lambda M:(M.__setitem__((slice(y,y+8),slice(x,x+7)),TP),M)[1])(np.zeros_like(D)))]
        assert len(ok)==1,(i,ok);y,x=ok[0];sh=np.zeros_like(D);sh[y:y+8,x:x+7]=TP;assert (t[sh][:,3]>0).all();r=r&~sh
    b=q.copy();b[r]=t[r]
    if r.any():print('몸에 둔 도트',i,int(r.sum()))
    chk=b.copy()
    for m in(st,sh,sp):chk[m]=t[m]
    assert (chk==t).all(),i
    f=fr[f'c/{i}/{k}'];ox,oy=20-f[5],20-f[6]
    w,wx,wy=g('w/'+i);z=c['rf'][str(c['idle'][0])];W=np.zeros_like(t);wx=int(ox+z[0]-c['wp'][0]+wx);wy=int(oy+z[1]-c['wp'][1]+wy)
    I=Image.new('RGBA',(64,64));I.paste(w,(wx,wy));W=np.array(I);W[W[...,3]==0]=0
    fl=lambda a:a[:,::-1]
    q1=[('몸',fl(b))]+[(n,fl(pick(t,m))) for n,m in(('방패',sh),('반짝임',sp)) if m.any()]
    q2=[('무기',fl(W))]+([('활시위',fl(pick(t,st)))] if st.any() else [])
    for n,_ in q1[1:]+q2[1:]:cnt[n]+=1
    L.append((i,c['n'],q1,q2))
print(cnt,{n:[x[1] for x in L if any(a==n for a,_ in x[2]+x[3])] for n in cnt})
def bb(q):
    o=np.zeros((64,64),bool)
    for _,a in q:o|=a[...,3]>0
    y,x=np.where(o);return x.min(),y.min(),x.max()+1,y.max()+1
B1=[bb(x[2]) for x in L];B2=[bb(x[3]) for x in L];w1=max(b[2]-b[0] for b in B1);w2=max(b[2]-b[0] for b in B2);H=max(b[3]-b[1] for b in B1+B2)
CW,CH=w1+w2+10,H+7;size=(CW*10,CH*7);print('칸',w1,w2,H,CW,CH,size)
flat=Image.new('RGBA',size);P=PSDImage.new('RGBA',size,color=0);O=[]
for n,((i,nm,q1,q2),b1,b2) in enumerate(zip(L,B1,B2)):
    X,Y=n%10*CW,n//10*CH;G=[]
    # 방패 끝이 발밑으로 내려가도 발은 같은 줄에: 몸의 바닥을 맞춘다
    foot=np.where(q1[0][1][...,3]>0)[0].max()+1
    for q,b,x0,ww,base in((q1,b1,X+3,w1,foot),(q2,b2,X+w1+7,w2,b2[3])):
        dx=x0+(ww-(b[2]-b[0]))//2-b[0];dy=Y+CH-4-base
        for t,a in q:
            I=Image.fromarray(a.copy());z=I.getbbox();G.append((nm+' '+t,I.crop(z),int(z[0]+dx),int(z[1]+dy)))
    for _,im,x,y in G:
        assert X<=x and Y<=y and x+im.width<=X+CW and y+im.height<=Y+CH,(nm,x-X,y-Y,im.size);flat.alpha_composite(im,(x,y))
    O.append((nm,G))
for nm,G in reversed(O):
    F=P.create_group(name=nm,open_folder=False)
    for t,im,x,y in G:F.append(P.create_pixel_layer(im,name=t,left=x,top=y))
fn=S+'mercs_70.psd';P.save(fn);P=PSDImage.open(fn);P.low_level.image_data.set_data([c.tobytes() for c in flat.split()],P.low_level.header)
with open(fn,'wb') as f:P.low_level.write(f)
Q=PSDImage.open(fn);out=Image.new('RGBA',size);bad=0;N=0
for G in Q:
    for l in G:
        im=l.topil().convert('RGBA');N+=1;bad+=len(set(np.unique(np.array(im)[...,3]))-{0,255});out.alpha_composite(im,(l.left,l.top))
print('폴더',len(list(Q)),'레이어',N,'합친 것 = 원본',ImageChops.difference(out,flat).getbbox() is None,'반투명',bad,'미리보기',ImageChops.difference(Image.open(fn).convert('RGBA'),flat).getbbox() is None)
def show(im,s,p):B=Image.new('RGBA',im.size,(205,190,165,255));B.alpha_composite(im);B.resize((im.width*s,im.height*s),0).save(p)
show(flat,3,S+'psd2_view.png')
# 레이어를 벌려 본 것: 방패·반짝임·활시위가 있는 용병만
E=[o for o in O if len(o[1])>2];Z=Image.new('RGBA',(5*110,((len(E)+4)//5)*32))
for n,(nm,G) in enumerate(E):
    x=n%5*110+2
    for t,im,_,_ in G:Z.alpha_composite(im,(x,n//5*32+28-im.height));x+=im.width+3
show(Z,3,S+'psd2_parts.png')
