"""배경 원화 -> 480x270 도트 -> 가로로 이어지는 원경 + 시차 띠로 나눈 땅. python3 tools/backgrounds.py [이름만 다시 구울 곳]"""
from PIL import Image
from scipy.ndimage import median_filter
import numpy as np, cv2, json, sys
from paths import G,RTD,BUILD
A=G/'art/figma';O=G/'site/bg';O.mkdir(parents=True,exist_ok=True)
W,H,OV=480,270,96;L=W-OV;J=5
HZ=dict(grass=187,desert=140,autumn=144,snow=141,volcano=145,grave=142,sky=153,
    dungeon1=148,dungeon2=145,dungeon3=135,dungeon4=142,dungeon5=143,arena=154,castle=149,abyss=158)
SRC=dict(grass=RTD/'public/assets/lobby/lobby_key.webp',desert='bg_desert.png',autumn='bg_autumn.png',snow='bg_snow.png',volcano='bg_volcano.png',grave='bg_grave.png',sky='bg_sky.png',**{k:f'bg_{k}.png' for k in ['dungeon1','dungeon2','dungeon3','dungeon4','dungeon5','arena','castle']},abyss=None)
def small(f):
    im=np.array(Image.open(A/f).convert('RGB')).astype(np.float32)/255
    s=cv2.resize(im**2.2,(W,H),interpolation=cv2.INTER_AREA)**(1/2.2)
    b=cv2.GaussianBlur(s,(0,0),.9);return np.clip(s+(s-b)*.6,0,1)
def quant(s,k):
    lab=cv2.cvtColor((s*255).astype(np.uint8),cv2.COLOR_RGB2LAB).reshape(-1,3).astype(np.float32)
    rng=np.random.default_rng(1);sub=lab[rng.choice(len(lab),24000,replace=False)]
    cv2.setRNGSeed(5);_,_,c=cv2.kmeans(sub,k,None,(3,25,.5),1,cv2.KMEANS_PP_CENTERS)
    idx=np.concatenate([((p[:,None]-c[None])**2).sum(2).argmin(1) for p in np.array_split(lab,20)])
    pal=cv2.cvtColor(np.clip(c,0,255).astype(np.uint8).reshape(-1,1,3),cv2.COLOR_LAB2RGB).reshape(-1,3)
    return pal[idx].reshape(s.shape)
def loop(p,L=L):
    """오른쪽 OV 픽셀을 왼쪽 위에 겹치고 차이가 가장 작은 길로 잘라 이음매를 없앤다"""
    OV=p.shape[1]-L;a=p[:,L:].astype(np.float32);b=p[:,:OV].astype(np.float32);e=((a-b)**2).sum(2);h=len(p)
    e=e+np.abs(np.arange(OV)-OV/2)[None]*4
    c=e.copy()
    for y in range(1,h):
        q=np.pad(c[y-1],2,constant_values=1e12);c[y]+=np.min([q[i:i+OV] for i in range(5)],0)
    x=int(c[-1].argmin());cut=[x]
    for y in range(h-2,-1,-1):
        lo=max(0,x-2);x=lo+int(c[y,lo:x+3].argmin());cut.append(x)
    cut=cut[::-1];o=p[:,:L].copy()
    for y in range(h): o[y,:cut[y]]=p[y,L:L+cut[y]]
    return o
MIST=dict(autumn=(240,136,122),grave=(46,108,146))   # 하늘색을 그대로 쓰면 탁해지는 두 곳
AIR=dict(grass=[(128,.52),(81,.32)],snow=[(107,.45),(67,.28)],volcano=[(87,.38)],grave=[(102,.42)],sky=[(133,.52),(102,.4),(76,.3)])   # 층마다 (지도 값 이만큼부터, 세기). 맨 뒤가 가장 세고, 여기 없는 맨 앞 층과 땅에는 넣지 않는다(사용자가 정한 규칙)
SOFT='desert autumn'.split()   # 층으로 가르지 않고 지도 값 그대로 서서히 묻는 두 곳(사용자가 예전 것으로 되돌림). 지평선 가까운 땅에도 조금
def haze(far,gr,n):
    """대기 원근: 먼 층일수록 같은 높이의 하늘색에 묻는다. art/figma/haze_지역.png의 값으로 층을 가르고(0은 하늘) 세기는 AIR"""
    a=np.array(Image.open(A/f'haze_{n}.png')).astype(np.float32)/255;sky=[];c=None
    for y in range(len(far)):
        p=far[y][a[y]==0]
        if len(p)>=60 and y<len(far)*.72: c=np.median(p,0)
        sky.append(c)
    sky=cv2.GaussianBlur(np.array(sky,np.float32)[:,None],(1,31),0).reshape(-1,1,3)
    if n in MIST: sky=np.full_like(sky,MIST[n])
    if n in SOFT:
        a=np.round(a*32)[...,None]/32;k=(.16*(1-np.arange(len(gr))/20).clip(0,1))[:,None,None];gr=(gr*(1-k)+sky[-1]*k).round().astype(np.uint8)
    else: a=np.select([a*255>v-.5 for v,_ in AIR[n]],[k for _,k in AIR[n]],0)[...,None]
    return (far*(1-a)+sky*a).round().astype(np.uint8),gr
meta={}
def cut(f,sc,box,k,holes=()):
    """투명한 층 하나를 sc배 도트로. box는 원화에서 쓸 곳(x0,y0,x1,y1)"""
    a=np.array(Image.open(A/f).convert('RGBA').crop(box)).astype(np.float32)/255;w,h=[round(v*sc) for v in (box[2]-box[0],box[3]-box[1])]
    for x0,y0,x1,y1 in holes:   # 새까만 틈을 뚫는다
        b=a[y0:y1,x0:x1];m=(cv2.GaussianBlur(b[...,:3].max(2),(0,0),1.5)<.155).astype(np.uint8);b[...,3]*=1-cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    al=a[...,3:];z=cv2.resize(np.dstack([a[...,:3]**2.2*al,al]),(w,h),interpolation=cv2.INTER_AREA);v=z[...,3]>.5
    c=(z[...,:3]/np.maximum(z[...,3:],.01)).clip(0,1)**(1/2.2);c=np.clip(c+(c-cv2.GaussianBlur(c,(0,0),.9))*.6,0,1);c[~v]=c[v].mean(0)
    return np.dstack([quant(c,k),v*np.uint8(255)])*v[...,None]
def side(q,seed):
    """원화 끝에서 반듯하게 잘린 섬의 옆면을 바위처럼 들쭉날쭉하게 깎고 어두운 선을 두른다"""
    r=np.random.default_rng(seed);h=len(q);d=np.repeat(r.integers(1,7,h//4+1),4)[:h];d=np.round(np.convolve(np.pad(d,2,mode='edge'),np.ones(5)/5,'valid')+np.linspace(0,5,h)).astype(int)
    for y in range(h):
        on=q[y,0,3]>0;q[y,:d[y]]=0
        if on and q[y,d[y],3]: q[y,d[y],:3]=(28,20,38)
    return q
def abyss():
    """8장: 사용자가 준 네 장(하늘, 산맥, 폐허, 땅)을 층마다 따로 흘린다. y는 지평선에서 층의 맨 위까지, s는 흐르는 빠르기, bob은 떠 있는 흔들림"""
    sky=cut('abyss_1하늘.webp',.36,(0,170,1216,609),110)[...,:3];gr=cut('abyss_4땅.webp',480/1344,(0,484,1195,756),90)[...,:3]
    m=loop(cut('abyss_2산맥.webp',.33,(0,222,1195,560),90));f=cut('abyss_3폐허.webp',.235,(0,37,1344,573),90)
    m[...,:3]=(m[...,:3]*.62+np.array([92,86,190])*.38)*(m[...,3:]>0)   # 대기 원근: 하늘이 곧 공기색이라 산맥만 묻고, 떠 있는 폐허와 땅은 없음
    f=side(side(f,3)[:,::-1],5)[:,::-1];f=np.pad(f,((0,0),(0,L-f.shape[1]),(0,0)))   # 남는 틈으로 하늘의 균열이 보인다
    return loop(sky),loop(gr),[(m,dict(y=-80,s=.17)),(f,dict(y=5-len(f),s=.28,bob=1.5))]
U=[-1.484,-.864,-.312,.308,.864]   # 마왕의 성 원화에서 잰 세로 이음새의 기울기. 네 칸 너비를 똑같이 편다
ROWS=dict(castle=[616,666,738,828],dungeon1=[742,818],dungeon2=[737,808],dungeon3=[716,826],dungeon4=[700,808],dungeon5=[669,758])   # 원화의 가로 이음새. 이 타일 줄을 되풀이해 원화에 없는 아래쪽을 잇는다
def tiles(n):
    """타일 바닥은 띠로 나눠 흘리면 선이 끊긴다. 소실점에서 부챗살로 편 뒤 줄마다 원근에 맞는 너비로 줄여, 줄마다 제 속도로 흘린다. 벽에서 비친 빛은 떼어 돌려준다"""
    a=(np.array(Image.open(A/SRC[n]).convert('RGB')).astype(np.float32)/255)**2.2;hz=HZ[n];top=round(hz*3.2);V=(hz-44)*3.2;k0,kb,P,N,M=.4,.4/44,250,293,1400;Y=ROWS[n];mine=n=='castle'
    e=a[top:];e=median_filter(cv2.resize(e,(384,len(e)//4),interpolation=cv2.INTER_AREA),(15,1,1),mode='nearest');e=cv2.GaussianBlur(cv2.resize(e,(1536,len(a)-top)),(0,0),sigmaX=2,sigmaY=4);t=np.percentile(e,35,1)[:,None];a[top:]*=np.minimum(1,t/np.maximum(e,1e-5));e=np.maximum(e-t,0)
    def flat(y0,y1,u,ov):   # y0~y1 줄을 u만큼 편 그림. ov가 있으면 좌우를 잇는다
        y=np.arange(y0,y1,dtype=np.float32)[:,None];m=(768+u[None]*(y-V)).astype(np.float32);f=cv2.remap(a,m,np.broadcast_to(y,m.shape).copy(),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        return loop(f,len(u)-ov) if ov else f
    lin=lambda u0,w,ov:u0+np.arange(w+ov)*2.27/M
    full=np.interp(np.arange(M)/M*4,range(5),U) if mine else lin(-1.4,M,330);ov=0 if mine else 330
    src=flat(top,H*16//5,full,ov);blk=[flat(Y[i],Y[i+1],full,ov) for i in range(len(Y)-1)] if mine else []
    half=[flat(Y[-2],Y[-1],np.interp(np.arange(M//2)/M*4+j,range(5),U) if mine else lin(-1.2+.4*j,M//2,200),0 if mine else 200) for j in (1,2,0)]
    d1=1/(Y[-1]-V);gap=1/(Y[-2]-V)-d1;cut=round(Y[-1]/3.2)-hz;out=np.zeros((N,L,3),np.float32);sub=(np.arange(8)+.5)/8
    for y in range(N):
        k=k0+kb*y;w=int(np.ceil(P*k/(1 if y<cut else 2)));ys=(hz+y+sub)*3.2;q=(d1-1/(ys-V))/gap;m=int(np.floor(q.mean()))
        if y>=cut: z=half[m%3];z=z[((q-m).clip(0,.999)*len(z)).astype(int)]
        elif mine and y>5: z=np.roll(blk[m%3],(m//3)*M//4,1);z=z[((q-m).clip(0,.999)*len(z)).astype(int)]
        else: z=src[(ys-top).astype(int).clip(0,len(src)-1)]
        out[y,:w]=cv2.resize(z.mean(0)[None],(w,1),interpolation=cv2.INTER_AREA)[0]
    out=out**(1/2.2);out=np.clip(out+(out-cv2.GaussianBlur(out,(0,0),.9))*.6,0,1)
    small=lambda z:cv2.resize(z,(W,H-hz),interpolation=cv2.INTER_AREA);b=small(np.broadcast_to(t,e.shape).copy());g=small(e)
    i=g.max(2);c=g[i>=np.percentile(i,99.5)].mean(0);c=(c/c.max())**(1/2.2)*max(.5,float((g+b).max())**(1/2.2));v=((g+b)**(1/2.2)).max(2);b=(b**(1/2.2)).max(2)
    al=np.round(((v-b)/np.maximum(c.max()-b,.05)).clip(0,.9)*np.linspace(3,0,len(v))[:,None].clip(0,1)*16)/16;glow=np.dstack([np.full(al.shape,x*255) for x in c.clip(0,1)]+[al*255]).astype(np.uint8);glow[al==0]=0
    return quant(out,90),glow,dict(k=k0,b=kb,p=P,cut=cut,n=N)
def castle():
    """9장: 사용자가 준 세 장(벽, 회랑, 무너진 회랑)을 바닥 위에 세워 따로 흘린다. 셋 다 좌우가 이어지는 그림이라 너비만 맞춘다"""
    sc=L/1344;hz=HZ['castle'];w=cut('castle_1벽.webp',sc,(0,0,1344,756),110)
    w[170:194,336:364]=w[170:194,16:44]   # 오른쪽 아래 별 마크를 같은 자리의 기둥으로 덮는다
    c=cut('castle_2회랑.webp',sc,(0,0,1344,580),110,[(575,230,636,336),(1112,178,1166,284),(1250,158,1306,264),(690,110,1036,374)]);d=cut('castle_3무너진회랑.webp',sc,(0,127,1344,573),100)
    d[:20,:,3]=d[:20,:,3]*(np.arange(20)//2/10)[:,None]   # 위가 반듯하게 잘려 있어 뒤 회랑으로 스며들게 한다
    sh=cv2.blur(np.tile(d[-1:,:,3].astype(np.float32),(1,3)),(9,1))[:,L:2*L];d=np.concatenate([d]+[np.dstack([np.zeros((1,L,3)),sh*k]).astype(np.uint8) for k in (.6,.45,.3,.15)])   # 밑동 그림자
    f=(c[...,:3]/255.)**2.2;f=np.tile(f[:158][::-1]*(c[:158,:,3:]>0),(1,3,1));f=cv2.GaussianBlur(f,(0,0),sigmaX=1.6,sigmaY=11)[:110,L:2*L].max(2)   # 회랑의 불빛이 바닥에 비친다
    air=np.array([112,34,58]);w[...,:3]=np.minimum(w[...,:3]*1.3,255)*.48+air*1.4*.52;c[...,:3]=(c[...,:3]*.68+air*.32)*(c[...,3:]>0)   # 대기 원근(사용자가 정함): 맨 뒤 벽이 가장 세고 회랑이 그다음, 무너진 회랑과 바닥은 없음
    al=np.round(((f/f.max())**.7*.5*np.linspace(1.6,0,110)[:,None].clip(0,1))*16)/16;g=np.dstack([np.full(al.shape,v) for v in (214,48,70)]+[al*255]).astype(np.uint8);g[al==0]=0
    return w[31:31+hz,:,:3],g,[(c,dict(y=-157,s=.4)),(d,dict(y=12-len(d)+4,s=.52))]
only=sys.argv[1:]
ART=G/'site/art/art.json';art=json.loads(ART.read_text())
if only: meta=art['bg']
for n,f in SRC.items():
    if only and n not in only: continue
    hz=HZ[n];GH=134;mid=[]
    fl=None
    if n in ROWS: fl,glow,o=tiles(n)
    if n=='castle': far,glow,mid=castle();gr=loop(quant(small(f),110)[hz:])
    elif n in ROWS: q=quant(small(f),110);z=loop(np.concatenate([np.dstack([q[:hz],np.full((hz,W),255,np.uint8)]),glow]));far,glow=z[:hz,:,:3],z[hz:];gr=loop(q[hz:])
    elif f: q=quant(small(f),110);far=loop(q[:hz]);gr=loop(q[hz:])
    else: far,gr,mid=abyss();assert len(far)==hz;GH=len(gr)   # 땅이 짧다. 뒤집어 잇지 않고 view.js가 마지막 띠를 겹쳐 잇는다
    if (A/f'haze_{n}.png').exists(): far,gr=haze(far,gr,n)   # 막힌 방(던전)과 경기장은 먼 곳이 없다
    if len(gr)<GH:                                            # 원화의 땅이 모자라면 앞쪽을 옆으로 밀어 같은 방향으로 잇는다(뒤집으면 돌과 풀이 거꾸로 선다). 이음새는 들쭉날쭉하게
        e=len(gr);z=np.roll(gr[2*e-GH-J:],149,1);k=np.random.default_rng(8).random(L)*J;gr=np.concatenate([gr,z[J:]])
        for x in range(L): gr[e-J+int(k[x]):e,x]=z[int(k[x]):J,x]
    gh=GH
    # 땅을 다섯 띠로: 멀수록 느리게
    edges=[0,8,20,38,(83 if n=='grass' else 58 if n=='abyss' else 72),gh];sp=[.40,.56,.76,1.0,1.3]
    rng=np.random.default_rng(7);rows=[np.dstack([far,np.full(far.shape[:2],255,np.uint8)])];bands=[];y=hz
    for i in range(5):
        t,b=edges[i],edges[i+1];t0=max(0,t-(J if i else 0));img=np.dstack([gr[t0:b],np.full((b-t0,L),255,np.uint8)])
        if i:
            k=rng.random(L)*J;k=np.array([k[(np.arange(-1,2)+x)%L].mean() for x in range(L)]);k=(k-k.min())/(k.max()-k.min())*(J+.9)
            for x in range(L): img[:int(k[x]),x,3]=0
        bands.append(dict(sy=y,h=b-t0,dy=t0,s=sp[i]));rows.append(img);y+=b-t0
    if fl is not None:
        o.update(sy=y,gy=y+len(fl),gh=len(glow));rows+=[np.dstack([fl,np.full(fl.shape[:2],255,np.uint8)]),glow];y+=len(fl)+len(glow);meta_f=dict(floor=o,**(dict(wall=.24) if n=='castle' else {}))
        for b in bands: b['s']=round(o['k']+o['b']*b['dy'],3)   # 소품 줄이 이 값으로 흐른다
    else: meta_f={}
    for z,o in mid: o.update(sy=y,h=len(z));rows.append(z);y+=len(z)
    im=np.concatenate(rows);im[im[...,3]==0]=0
    P=Image.fromarray(im);P.save(O/f'{n}.webp',lossless=True,quality=100,method=6)
    mean=lambda z:[int(v) for v in z.reshape(-1,3).mean(0)]
    meta[n]=dict(w=L,h=im.shape[0],hz=hz,bands=bands,skyTop=mean(far[:12]),skyLow=mean(far[hz-50:hz-25]),ground=mean(gr),**meta_f,**(dict(mid=[o for _,o in mid]) if mid else {}))
    print(n,hz,im.shape,(O/f'{n}.webp').stat().st_size//1024,'KB')
json.dump(meta,open(BUILD/'bg.json','w'));art['bg']=meta;ART.write_text(json.dumps(art,ensure_ascii=False,separators=(',',':')))
