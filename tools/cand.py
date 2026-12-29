"""스킬 연출 후보를 스킬 보기 페이지용으로 묶는다: 계열마다 몇 장(skills/cand/계열번호.webp)과 skills/cand.json. 게임은 쓰지 않는다.
출처 둘: art/drafts/effects/스킬후보/pvfx/ (453종), pixelfx 저장소를 구운 것(245종, 이름 앞에 px-).
pixelfx 준비: git clone https://github.com/patch-gg/pixelfx 한 뒤 계열마다 node tools/render.mjs <계열> --sheet (모두 약 3분).
  저장소에 없는 arcane/spiral-impact-study 는 https://pixelfx.io/assets/effects/arcane/spiral-impact-study/sheet.{png,json}. 위치는 PIXELFX=경로"""
import json,os,re,sys
from multiprocessing import Pool
from pathlib import Path
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None
G=Path(__file__).resolve().parents[1]; D=G/'art/drafts/effects/스킬후보'; X=Path(os.environ.get('PIXELFX','/root/pixelfx'))/'records'; sys.path.insert(0,str(D)); from cand import C
SZ=2048; IX={e['id']:e['name'] for e in json.loads((D/'index.json').read_text())['effects']}; PX=json.loads((D/'pixelfx_ids.json').read_text()); old={x for v in C.values() for x in v}
UP={*'heavy-cleave blood-slash axe-smear flurry-strikes dual-claw-rend wind-blade x-slash crit-hit thorn-shot-impact shadow-claw holy-lance-impact ice-shard-impact water-bolt-impact glacial-lance-burst weapon-charge-glint knockout-blast hit-spark sword-combo greatsword-sweep rapier-flurry wind-slash-wave backstab-flash quickdraw-slash spear-thrust arcane-burst hex-sigil void-implosion time-stop gravity-well radiant-burst aegis-ward shadow-explosion fairy-motes petal-gust fireball-impact lance-charge-cone shock-cone air-burst spin-slash haste holy-nova water-whip ghost-wisp water-jet leaf-storm power-up-aura'.split()} - {'power-up-aura'}
FLOOR={*'frozen-ground quicksand consecrated-ground healing-circle paladin-aura sanctuary whirlpool lotus-bloom acid-splash'.split()}
NOT=re.compile('ring|floor|ground|circle|pool|pad|ripple|dust|puff|slam|trap|trail|wave$|nova|shock')   # 가운데가 기준점이어도 바닥에 까는 것
def pvfx(k):
    M=json.loads((D/'pvfx'/k/'manifest.json').read_text()); S=Image.open(D/'pvfx'/k/'sprite-sheet.png').convert('RGBA'); w,h=M['source_size']; px,py=M['pivot']; q=M['frames'][0]['duration']
    s=k.split('/')[1]
    if px<w*.2 and s!='fire-breath': px=w//2
    if py==0: py=h//2
    up=11 if (s in UP if k in old else py<=h*.62 and not NOT.search(s) and not k.startswith('telegraphs/aoe')) else 0
    fl=s in FLOOR or re.search('^telegraphs/(aoe|ground|meteor)|(pool-bubble|floor-rune|floor-pad|slick-shimmer|pit-bubble|plate-click|water-surface-ripples|water/ripple)$',k)
    return IX[k],[S.crop((q['x'],q['y'],q['x']+w,q['y']+h)) for q in (f['sheet'] for f in M['frames'])],round(q['numerator_ms']/q['denominator']),M['loop_mode']=='loop',px,py,26 if s=='halo-crown' else up,int(bool(fl)),py>h*.75
def pixelfx(k):
    k=k[3:]; n=k.split('/')[1]; J=json.loads((X/k/f'{n}.json').read_text()); m=J['meta']['pixelfx']; S=Image.open(X/k/f'{n}.png').convert('RGBA'); w,h=m['frameSize']; px,py=m['pivot']; F=[]
    for f in J['frames'][:150]:   # 길어도 5초
        q=f['frame']; a=np.array(S.crop((q['x'],q['y'],q['x']+w,q['y']+h))); g=a[...,3]<255; a[g]=a[g]//12*12; a[a[...,3]<12]=0; F.append(Image.fromarray(a))   # 옅은 빛은 단계를 줄여야 용량이 준다
    b=[f.getchannel('A').getbbox() for f in F]; b=[q for q in b if q]; ms=33.33
    if m['loop']: F=F[:48]
    size=lambda L:sum((q[2]-q[0]+1)*(q[3]-q[1]+1) for q in (f.getchannel('A').getbbox() for f in L) if q)
    if size(F)>3.4e6: F=F[::2]; ms=66.67   # 2048 한 장에 안 들어가는 큰 것만 초당 15장
    while size(F)>3.4e6: F=F[:-3]
    x0,x1,y1=min(q[0] for q in b),max(q[2] for q in b),max(q[3] for q in b); y0=min(q[1] for q in b)
    if not x0+(x1-x0)*.2<px<x1-(x1-x0)*.2: px=(x0+x1)//2   # 한쪽으로 뻗는 것은 가운데를 맞춘다
    std=py>y0+(y1-y0)*.75; return m['name'],F,ms,m['loop'],px,py,0 if std else 11,0,std
def make(fam):
    ids=[k for k in IX if k.startswith(fam+'/')] if not fam.startswith('px-') else ['px-'+k for k in PX if k.startswith(fam[3:]+'/')]; FR,FX,ims={},{},[]
    for k in sorted(ids):
        name,F,ms,loop,px,py,up,fl,std=(pixelfx if k.startswith('px-') else pvfx)(k); n=len(F); cut=k.startswith('px-') and not loop and F[-1].getchannel('A').getbbox() is not None
        seq=[(i,min(1,(n-i)/6) if cut else 1) for i in range(n)]
        if loop: t=max(n,round(1400/ms)) if not k.startswith('px-') else min(n,48) if n*ms>1000 else round(1600/ms); seq=[(i%n,min(1,(i+1)/3,(t-i)/5)) for i in range(t)]   # 도는 그림은 1.5초쯤 틀고 서서히 끝낸다
        lit=[]
        for f in F: a=np.asarray(f).astype(int); lit.append(int((a[...,:3].min(-1)*a[...,3]>51000).sum()))
        pk=.2 if loop else round(min(int(np.argmax(lit))*ms/1000,.8),2); FR[k]=[]; memo={}; W=0
        for q in seq:
            if q not in memo:
                f=F[q[0]]; b=f.getchannel('A').getbbox()
                if not b: memo[q]=[1.5,0,0,1,1,0,0]
                else:
                    c=f.crop(b)
                    if q[1]<1: c.putalpha(c.getchannel('A').point(lambda v:round(v*q[1])))
                    memo[q]=r=[1.5,0,0,c.width,c.height,b[0]-px,b[1]-py]; ims.append((c,r,k)); W=max(W,c.width)
            FR[k].append(memo[q])
        FX[k]=dict(nm=name,ms=ms,w=W if k.startswith('px-') else F[0].width,pk=pk,up=up,fl=fl,std=int(std))
    for pages in range(1,20):   # 이펙트 하나는 한 장 안에 둔다: 화면은 한 번에 한 장만 그래픽 칸에 올린다
        out=pack(fam,pages,FX,ims)
        if out: break
    P=G/'skills/cand'; tot=0
    for i,o in enumerate(out): o.save(P/f'{fam}{i}.webp',lossless=True,quality=50,method=3); tot+=(P/f'{fam}{i}.webp').stat().st_size
    return FR,FX,len(out),tot,fam
def pack(fam,pages,FX,ims):
    size={k:0 for k in FX}
    for c,r,k in ims: size[k]+=(c.width+1)*(c.height+1)
    if sum(size.values())>pages*SZ*SZ: return None
    load=[0]*pages; at={}
    for k in sorted(size,key=size.get,reverse=True): p=load.index(min(load)); load[p]+=size[k]; at[k]=p; FX[k]['pg']=f'{fam}{p}'
    out=[]
    for p in range(pages):
        O=Image.new('RGBA',(SZ,SZ)); x=y=1; rh=0; seen={}
        for c,r,k in sorted((q for q in ims if at[q[2]]==p),key=lambda q:(-q[0].height,-q[0].width)):
            h=(c.size,c.tobytes())
            if h not in seen:
                if x+c.width+1>SZ: x=1; y+=rh+1; rh=0
                if y+c.height>=SZ: return None
                O.paste(c,(x,y)); seen[h]=(x,y); x+=c.width+1; rh=max(rh,c.height)
            r[1],r[2]=seen[h]
        out.append(O.crop((0,0,SZ,min(SZ,y+rh+1))))
    return out
if __name__=='__main__':
    (G/'skills/cand').mkdir(exist_ok=True)
    for f in (G/'skills/cand').glob('*.webp'): f.unlink()
    fams=sorted({'px-'+k.split('/')[0] for k in PX})+sorted({k.split('/')[0] for k in IX}); FR,FX={},{}
    with Pool(4) as pool:
        for fr,fx,n,tot,fam in pool.imap_unordered(make,fams,1): FR|=fr; FX|=fx; print(fam,len(fx),n,'장',tot//1024,'KB',flush=True)
    assert len(FX)==len(IX)+len(PX); (G/'skills/cand.json').write_text(json.dumps(dict(fr=FR,fx=FX,of=C),separators=(',',':'),ensure_ascii=False)); print(len(FX),'종',sum(f.stat().st_size for f in (G/'skills/cand').iterdir())//1024,'KB, 표',(G/'skills/cand.json').stat().st_size//1024,'KB')
