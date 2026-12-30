"""배경 원화 -> 480x270 도트 -> 가로로 이어지는 원경 + 시차 띠로 나눈 땅. python3 tools/backgrounds.py"""
from PIL import Image
import numpy as np, cv2, json
from paths import G,RTD,BUILD
A=G/'art/figma';O=G/'site/bg';O.mkdir(parents=True,exist_ok=True)
W,H,OV=480,270,96;L=W-OV;J=5
HZ=dict(grass=187,desert=140,autumn=144,snow=141,volcano=145,grave=142,sky=153,
    dungeon1=148,dungeon2=145,dungeon3=135,dungeon4=142,dungeon5=143,arena=154,abyss=158,castle=149)
SRC=dict(grass=RTD/'public/assets/lobby/lobby_key.webp',desert='bg_desert.png',autumn='bg_autumn.png',snow='bg_snow.png',volcano='bg_volcano.png',grave='bg_grave.png',sky='bg_sky.png',**{k:f'bg_{k}.png' for k in ['dungeon1','dungeon2','dungeon3','dungeon4','dungeon5','arena','abyss','castle']})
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
    return pal[idx].reshape(H,W,3)
def loop(p):
    """오른쪽 OV 픽셀을 왼쪽 위에 겹치고 차이가 가장 작은 길로 잘라 이음매를 없앤다"""
    a=p[:,L:].astype(np.float32);b=p[:,:OV].astype(np.float32);e=((a-b)**2).sum(2);h=len(p)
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
def haze(far,gr,n):
    """대기 원근: 먼 것일수록 같은 높이의 하늘색에 묻는다. 세기는 art/figma/haze_지역.png (0=그대로, 255=하늘색)"""
    a=np.array(Image.open(A/f'haze_{n}.png')).astype(np.float32)/255;sky=[];c=None
    for y in range(len(far)):
        p=far[y][a[y]==0]
        if len(p)>=60 and y<len(far)*.72: c=np.median(p,0)
        sky.append(c)
    sky=cv2.GaussianBlur(np.array(sky,np.float32)[:,None],(1,31),0).reshape(-1,1,3)
    if n in MIST: sky=np.full_like(sky,MIST[n])
    a=np.round(a*32)[...,None]/32;far=far*(1-a)+sky*a
    k=(.16*(1-np.arange(len(gr))/20).clip(0,1))[:,None,None]   # 지평선 가까운 땅도 조금
    return far.round().astype(np.uint8),(gr*(1-k)+sky[-1]*k).round().astype(np.uint8)
meta={}
for n,f in SRC.items():
    s=small(f);hz=HZ[n]
    q=quant(s,110)
    far=loop(q[:hz]);gr=loop(q[hz:]);GH=134
    if (A/f'haze_{n}.png').exists(): far,gr=haze(far,gr,n)   # 막힌 방(던전)과 경기장은 먼 곳이 없다
    if len(gr)<GH: gr=np.concatenate([gr,gr[::-1][1:GH-len(gr)+1]])
    gh=GH
    # 땅을 다섯 띠로: 멀수록 느리게
    edges=[0,8,20,38,(83 if n=='grass' else 72),gh];sp=[.40,.56,.76,1.0,1.3]
    rng=np.random.default_rng(7);rows=[np.dstack([far,np.full(far.shape[:2],255,np.uint8)])];bands=[];y=hz
    for i in range(5):
        t,b=edges[i],edges[i+1];t0=max(0,t-(J if i else 0));img=np.dstack([gr[t0:b],np.full((b-t0,L),255,np.uint8)])
        if i:
            k=rng.random(L)*J;k=np.array([k[(np.arange(-1,2)+x)%L].mean() for x in range(L)]);k=(k-k.min())/(k.max()-k.min())*(J+.9)
            for x in range(L): img[:int(k[x]),x,3]=0
        bands.append(dict(sy=y,h=b-t0,dy=t0,s=sp[i]));rows.append(img);y+=b-t0
    im=np.concatenate(rows);im[im[...,3]==0]=0
    P=Image.fromarray(im);P.save(O/f'{n}.webp',lossless=True,quality=100,method=6)
    mean=lambda z:[int(v) for v in z.reshape(-1,3).mean(0)]
    meta[n]=dict(w=L,h=im.shape[0],hz=hz,bands=bands,skyTop=mean(far[:12]),skyLow=mean(far[hz-50:hz-25]),ground=mean(gr))
    print(n,hz,im.shape,(O/f'{n}.webp').stat().st_size//1024,'KB')
json.dump(meta,open(BUILD/'bg.json','w'))
