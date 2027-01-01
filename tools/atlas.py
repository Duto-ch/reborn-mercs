"""모든 스프라이트를 잘라 아틀라스로 묶는다. python3 tools/atlas.py"""
from PIL import Image, ImageFont, ImageDraw
from scipy import ndimage
import numpy as np, json, pathlib, glob, os
from paths import G,RTD,ET
CU=RTD/'public/assets/custom';FXD=RTD/'public/assets/fx'
D=json.load(open(G/'build/roster.json'));man=json.load(open(CU/'manifest.json'))['sprites']
NAMES=json.loads((G/'art/names.json').read_text())  # 이 게임에서 부르는 이름, 이명, 스킬명
NEW=json.loads((G/'art/fx/fx.json').read_text())  # 이 게임용으로 새로 만든 이펙트. 기준점은 발밑
pool={};names={}   # bytes -> image, name -> (key, ox, oy)
def add(name,im,px=0,py=0):
    """px,py = 기준점(원본 좌표). 투명 여백을 잘라내고 기준점 상대 위치로 저장"""
    a=np.array(im.convert('RGBA'));a[a[...,3]==0]=0
    ys,xs=np.where(a[...,3]>0)
    if not len(ys): names[name]=None;return
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;c=a[y0:y1,x0:x1]
    k=c.shape,c.tobytes();pool.setdefault(k,c);names[name]=(k,int(x0)-px,int(y0)-py)
def op(p): return Image.open(p).convert('RGBA')
# ── 용병 ──
chars={}
MC=G/'art/mercs';MJ=json.loads((MC/'mercs.json').read_text())   # 사용자가 고친 용병(tools/mercs.py가 PSD에서 만듦). 있으면 RTD 그림 대신 쓴다
WALK=json.loads((MC/'walk.json').read_text())
for c in D['ROSTER']:
    i=c['id'];m=man['char_'+i];s=op(CU/m['file']);an=m['animations'];rig=m.get('rig');px,py=m.get('pivotX',28),m.get('pivotY',20)
    H=s.height;f0=np.array(s.crop((0,0,56,H)))[...,3];foot=int(np.where(f0.any(1))[0].max())+1
    if rig: # 무기 뺀 몸의 발
        pass
    v=MJ.get(i,{})
    if 'px' in v: s=op(MC/f'{i}.png');H=s.height;px,foot=v['px'],v['foot']
    use=sorted(set(an['idle']['frames']+an['attack']['frames']));mp={}
    for f in use: add(f'c/{i}/{f}',s.crop((f*56,0,f*56+56,H)),px,foot);mp[f]=1
    nm=NAMES[i];e=dict(n=nm[0],t=nm[1],g=c['grade'],cls=c['cls'],org=c['origin'],st=c['style'],at=c['attr'],tr=c['trait'],
        idle=an['idle']['frames'],ims=an['idle'].get('ms') or [125],atk=an['attack']['frames'],ams=an['attack'].get('ms') or [60],hit=an['attack'].get('hit',len(an['attack']['frames'])//2))
    sk=c['skill'];e['sk']=dict(n=nm[2],id=sk['id'],cd=sk['cd'],area=sk.get('area'),fx=sk.get('fx'),buff=sk.get('buff'),sig=sk['id'] in D['FX_SIG'] or sk['id'] in NEW)
    if rig:
        add(f'w/{i}',op(MC/f'{i}_w.png' if 'wp' in v else CU/man[rig['weapon']]['file']),0,0)
        if 'wq' in v: add(f'w2/{i}',op(MC/f'{i}_w2.png'),0,0)   # 쌍무기
        if rig.get('hand'): add(f'h/{i}',op(CU/man[rig['hand']]['file']),0,0)
        e['wp']=v.get('wp',rig['pivot'])
        if 'wq' in v: e['wq']=v['wq']
        # 프레임별 [쥐는 점 x,y(기준점 상대), 각도, 뒤, 손들]
        e['rf']={str(f):[round(r[0]-px,1),round(r[1]-foot,1),round(r[2],1),int(bool(r[3])),[[round(h[0]-px,1),round(h[1]-foot,1)] for h in r[4]]] for f,r in enumerate(rig['frames']) if f in mp}
    if i in WALK:   # 걷는 여덟 칸(art/drafts/mercs_walk/). 없는 용병은 서 있는 그림으로 뛴다
        w=WALK[i];s=op(MC/f'{i}_walk.png');e['walk']=8
        for k in range(8): add(f'c/{i}/w{k}',s.crop((k*s.width//8,0,(k+1)*s.width//8,s.height)),*w['foot']);e['rf'][f'w{k}']=w['rf'][k]
    chars[i]=e
# ── 몬스터 ──
mons={}
for f in sorted(glob.glob(str(G/'build/mon/*.png'))):
    n=pathlib.Path(f).stem;im=op(f);add('m/'+n,im,im.width//2,im.height);mons[n]=[im.width,im.height]
    # 걷는 그림 여덟 칸(첫 칸은 원화). 칸 안에서 원화를 가운데 놓고 바닥에서 띄운 만큼이 기준점이다. _idle 은 서 있는 보스, _atk 는 공격(준비 넷, 타격 하나, 거두기 둘)
    for q,t in (('',''),('_idle','i'),('_atk','a')):
        p=G/f'art/walk/{n}{q}.png'
        if p.exists():
            s=op(p);c=s.height
            own=not t and s.crop((0,0,c,c)).crop(s.crop((0,0,c,c)).getbbox()).tobytes()!=im.crop(im.getbbox()).tobytes()  # 걷는 첫 칸을 따로 그린 것
            for i in range(0 if own else 1,8): add(f'm/{n}/{t}{i}',s.crop((i*c,0,i*c+c,c)),(c-im.width)//2+im.width//2,c-(8 if c>56 else 6))
# ── 이펙트 ──
fx={}
def sheet(key,path,w,h,n,ax,ay,ms,start=0,cols=None):
    s=op(path);cols=cols or s.width//w;fr=[]
    for k in range(start,n):
        x,y=(k%cols)*w,(k//cols)*h
        if y+h>s.height+0 or x+w>s.width: break
        add(f'f/{key}/{k-start}',s.crop((x,y,x+w,y+h)),int(ax),int(ay));fr.append(k)
    fx[key]=dict(n=len(fr),ms=ms if isinstance(ms,list) else [ms]*len(fr))
B=dict(buff=(54,62,12,10,.48,.81),debuff=(54,74,12,10,.48,.78),
  arrow_red=(28,16,4,12,.93,.5),arrow_blue=(28,16,4,12,.93,.5),arrow_green=(28,16,4,12,.93,.5),arrow_gold=(28,16,4,12,.93,.5))
for k,(w,h,n,fps,ox,oy) in B.items(): sheet(k,FXD/f'{k}.png',w,h,n,w*ox,h*oy,1000/fps)
for k,d in D['FX_SETS'].items():
    for b in ([False,True] if d.get('back') else [False]): sheet(k+('_back' if b else ''),FXD/'sets'/f"{k}{'_back' if b else ''}.png",d['w'],d['h'],d['n'],d['ax'],d['ay'],d['ms'])
for c in D['ROSTER']:
    k=c['skill']['id'];d=D['FX_SIG'].get(k)
    if d and k not in NEW:
        for b in ([False,True] if d.get('back') else [False]): sheet(k+('_back' if b else ''),FXD/'sig'/f"{k}{'_back' if b else ''}.png",d['w'],d['h'],d['n'],d['ax'],d['ay'],d['ms'])
        fx[k]['kind']=d['kind']
for k,d in NEW.items(): sheet(k,G/f'art/fx/{k}.png',d['w'],d['h'],d['n'],d['ax'],d['ay'],d['ms']);fx[k]['top']=1;fx.pop(k+'_back',0);fx[k].update({q:d[q] for q in ('kind','pk','up','gap','fl') if q in d})  # 옛 그림의 뒤쪽 장은 버린다
# ── 아이콘 ──
for f in sorted(glob.glob(str(CU/'relics/*.png'))): add('i/r_'+pathlib.Path(f).stem,op(f))
for f in sorted(glob.glob(str(CU/'items/*.png'))): add('i/'+pathlib.Path(f).stem,op(f))
for f in sorted(glob.glob(str(ET/'game/art/icons/*.png'))):
    n=pathlib.Path(f).stem
    if not n.startswith('relic_'): add('i/e_'+n,op(f))
# ── 지역 장식: 옆에서 본 그림만 쓴다 (art/props/지역/이름.png, 투명 여백 없음) ──
BG=json.load(open(G/'build/bg.json'));SWAY='birch oak fir maple willow cherry sapling bush grass'.split()
def plant(im,b,seed,bits=False):
    """밑동을 땅에 묻는다: 아래로 좁아지는 부분을 평평하게 자르고, 밑으로 갈수록 바닥색을 섞고, 그 바닥색으로 풀포기나 모래더미를 앞에 덮는다."""
    q=np.array(im).astype(float);lb,n=ndimage.label(q[...,3]>0,np.ones((3,3)))
    for i in range(1,n+1):
        if (lb==i).sum()<14 and not bits: q[lb==i]=0        # 허공에 박힌 낙엽, 불티. 움직이는 그림이면 날아가는 불티라 둔다
    h,w=q.shape[:2];span=[np.ptp(np.where(r)[0])+1 if r.any() else 0 for r in q[...,3]>0]
    lim=max(2,round(h*.14));top=max(span[-lim:]);q=q[:h-next(d for d in range(lim) if span[h-1-d]>=top*.92)];h=len(q)
    r=np.random.default_rng(seed);up=h-1-np.arange(h)[:,None]
    k=np.clip(1-up/(h*.45),0,1)**2*.42
    k=np.broadcast_to(k,q.shape[:2])*~(lit:=bits&(q[...,:3].max(2)>200))      # 움직이는 소품의 불씨는 흙빛으로 죽이지 않는다
    q[...,:3]=(q[...,:3]*(1-k[...,None])+np.array(BG[b]['ground'])*k[...,None])*np.where(lit,1,np.where(up<3,.72,np.where(up<5,.87,1)))[...,None]
    q=np.pad(q,((0,0),(6,6),(0,0)));W=w+12
    m=BG[b];g=np.array(Image.open(G/f'site/bg/{b}.webp').convert('RGB'))[m['bands'][2]['sy']+6:][:14].reshape(-1,3).astype(float)
    if b=='sky': g=g[(g[:,1]>g[:,0]+6)&(g[:,1]>g[:,2]+20)]   # 돌바닥 색은 뺀다
    g=g[g.sum(1).argsort()];tone=[g[int(len(g)*a):int(len(g)*(a+.06))].mean(0) for a in (.12,.38,.62,.86)]
    foot=np.convolve(q[-4:,:,3].any(0),np.ones(9),'same')>0
    if b in ('desert','snow','volcano'):                      # 모래, 눈, 굳은 땅: 물건 양 끝에서 가장 높다. 가운데가 높으면 다리 둘로 선 것처럼 보인다
        on=ndimage.binary_closing(np.pad(q[-4:,:,3].any(0),9),np.ones(7))[9:-9];o=ndimage.distance_transform_edt(~on);e=ndimage.distance_transform_edt(np.pad(on,1))[1:-1]
        c=np.where(on,2+(b=='snow')+(e<=4)+(e<=1),np.maximum(0,4+(b=='snow')-o)).astype(int)
        for x in np.where(c>0)[0]:
            q[h-c[x]:,x,:3]=tone[2 if x%5 else 1];q[h-c[x],x,:3]=tone[3];q[h-c[x]:,x,3]=255
    else:
        on=np.convolve(q[-4:,:,3].any(0),np.ones(3),'same')>0
        for x in np.where(foot)[0]:
            if not on[x] and r.random()<.55: continue        # 물건 바깥쪽은 듬성듬성
            n=int(r.choice([2,3,4,5,7],p=[.22,.32,.26,.14,.06]));lean=int(r.integers(-1,2))   # 맨 아래 두 줄은 빈틈없이 덮는다
            for y in range(n):
                i=min(W-1,max(0,x+(lean if y>n*.6 else 0)));q[h-1-y,i,:3]=tone[(2 if r.random()<.7 else 1) if y<2 else min(3,y-1+(5-n if n<5 else 0))];q[h-1-y,i,3]=255
    return Image.fromarray(q.clip(0,255).astype(np.uint8))
props={}
for b in ('grass','autumn','desert','snow','volcano','grave','sky'):
    props[b]={}
    for k,f in enumerate(sorted((G/'art/props'/b).glob('*.*'),key=lambda f:f.stem)):
        if f.suffix=='.gif':                                  # 움직이는 소품: 받은 GIF 그대로. 칸마다 같은 자리로 자르고 같은 씨앗으로 묻어 밑동이 떨리지 않는다
            g=Image.open(f);F=[]
            for i in range(g.n_frames): g.seek(i);F.append(g.convert('RGBA'))
            bb=[c.getbbox() for c in F];bb=[m(v) for m,v in zip((min,min,max,max),zip(*bb))];F=[plant(c.crop(bb),b,k,True) for c in F];o=F[0].crop((6,0,F[0].width-6,F[0].height));im=F[0]
            for i,c in enumerate(F): add(f'p/{b}/{f.stem}'+(f'/{i}' if i else ''),c,c.width//2,c.height)
        else: F=[0];o=op(f);im=plant(o,b,k);add(f'p/{b}/{f.stem}',im,im.width//2,im.height)
        x=np.where(np.array(im)[-6:,:,3].any(0))[0]
        props[b][f.stem]=[o.width,int(x[-1]+x[0])//2-im.width//2,int(x[-1]-x[0]+1),int(len(F)<2 and any(s in f.stem for s in SWAY))]+[len(F)]*(len(F)>1)  # 폭, 바닥에 닿는 곳의 가운데와 폭, 바람에 흔들리나(GIF는 스스로 흔들린다), 움직이면 칸 수
# ── 글자 (Galmuri11 Bold, 외곽선) ──
from fontTools.ttLib import TTFont
f=TTFont(RTD/'public/assets/fonts/Galmuri11-Bold.woff2');f.flavor=None;f.save(G/'build/galmuri.ttf')
ft=ImageFont.truetype(str(G/'build/galmuri.ttf'),12);glyph={}
for ch in '0123456789.,+-x!만억조경해자양구간정재극치명타회복막기빗나감연계총공격골드보스봉인':
    im=Image.new('L',(20,20));ImageDraw.Draw(im).text((3,3),ch,font=ft,fill=255);a=np.array(im)>110
    if not a.any(): continue
    w=int(round(ft.getlength(ch)));from scipy import ndimage as nd
    o=nd.binary_dilation(a,np.ones((3,3)));o|=np.roll(o,1,0);r=np.zeros((20,20,4),np.uint8);r[o]=(0x2b,0x1d,0x2f,255);r[a]=(255,255,255,255);add('g/'+ch,Image.fromarray(r),3,3);glyph[ch]=w
# ── 입자·빛 ──
def px(rows,pal): 
    h=len(rows);w=max(map(len,rows));im=Image.new('RGBA',(w,h))
    for y,r in enumerate(rows):
        for x,c in enumerate(r):
            if c in pal: im.putpixel((x,y),pal[c])
    return im
Wt=(255,255,255,255)
add('x/dot',Image.new('RGBA',(4,4),Wt),2,2)
add('x/px',Image.new('RGBA',(1,1),Wt),0,0)
def rad(n,fn):
    y,x=np.mgrid[0:n,0:n];r=np.hypot(x-(n-1)/2,y-(n-1)/2)/(n/2);v=np.clip(fn(r),0,1);a=np.zeros((n,n,4),np.uint8);a[...,:3]=255;a[...,3]=(v*255).astype(np.uint8);return Image.fromarray(a)
add('x/glow',rad(96,lambda r:(1-r).clip(0)**2.2),48,48)
add('x/ring',rad(96,lambda r:np.exp(-((r-.82)/.07)**2)),48,48)
add('x/shade',rad(48,lambda r:((1-r)*3).clip(0,1)),24,24)
add('x/star',px(['...#...','...#...','..###..','#######','..###..','...#...','...#...'],{'#':Wt}),3,3)
add('x/spark',px(['.#.','###','.#.'],{'#':Wt}),1,1)
add('x/leaf',px(['..##.','.###.','####.','.##..','#....'],{'#':Wt}),2,2)
add('x/petal',px(['.##','###','##.'],{'#':Wt}),1,1)
add('x/flake',px(['#.#','.#.','#.#'],{'#':Wt}),1,1)
cp={'k':(0x2b,0x1d,0x2f,255),'y':(255,205,64,255),'Y':(255,240,160,255),'o':(222,140,38,255)}
for i,r in enumerate([['..kkkk..','.kYYyyk.','kYyyyyok','kYyoyyok','kyyoyyok','kyyyyyok','.kyyook.','..kkkk..'],['..kkk..','.kYyyk.','.kYyok.','.kyyok.','.kyyok.','.kyyok.','.kyook.','..kkk..'],['..kk..','..Yk..','.kYok.','.kyok.','.kyok.','.kyok.','..ok..','..kk..'],['..kkk..','.kyyYk.','.koyYk.','.koyyk.','.koyyk.','.koyyk.','.kooyk.','..kkk..']]): add(f'x/coin{i}',px(r,cp),4,4)
gp={'k':(0x2b,0x1d,0x2f,255),'a':(96,214,255,255),'A':(214,248,255,255),'b':(48,132,224,255),'c':(32,84,176,255)}
add('x/gem',px(['..kkkkk..','.kAAaabk.','kAAaaabbk','kkkkkkkkk','kAaaabbck','.kAaabck.','..kAack..','...kbk...','....k....'],gp),4,4)
sp={'k':(0x2b,0x1d,0x2f,255),'a':(178,150,220,255),'A':(236,222,255,255),'b':(120,92,176,255),'c':(80,58,132,255)}
add('x/stone',px(['...kkk...','..kAAak..','.kAAaabk.','.kAaaabk.','kAaaabbck','kaaabbcck','.kabbcck.','..kkkkk..'],sp),4,4)
add('x/ticket',px(['kkkkkkkkkkk','kYYYYYYYYyk','kYkYyyyyyok','.kkyrryyok.','.kkyrryyok.','kYkyyyyyyok','kyyyyyyyook','kkkkkkkkkkk'],{**cp,'r':(214,74,66,255)}),5,4)
# ── 포장 ──
walk={v[0] for n,v in names.items() if v and (n[:2]=='m/' and n.count('/')>1 or n[:2]=='c/' and n.split('/')[2][0]=='w' or n[:2]=='f/' and n.split('/')[1] in NEW)} # 걷는 그림은 뒤로 미뤄 둘째 장에 모은다
ui={v[0] for n,v in names.items() if v and (n[:2] in ('c/','w/','h/','i/','x/') or n[:3]=='w2/' or n[:2]=='m/' and n.count('/')<2)}-walk # 메뉴(ui.js)는 첫 장만 본다: 먼저 넣는다
items=sorted(pool.items(),key=lambda t:(t[0] in walk,t[0] not in ui,-t[1].shape[0],-t[1].shape[1]));S=2048;pages=[];place={}
class Page:
    def __init__(s): s.im=np.zeros((S,S,4),np.uint8);s.sh=[]
    def put(s,w,h):
        best=None
        for q in s.sh:
            if q[1]>=h and S-q[2]>=w and (best is None or q[1]<best[1]): best=q
        if best and best[1]<=h*1.35+3: x=best[2];best[2]+=w;return x,best[0]
        y=s.sh[-1][0]+s.sh[-1][1] if s.sh else 0
        if y+h<=S: s.sh.append([y,h,w]);return 0,y
        if best: x=best[2];best[2]+=w;return x,best[0]
        return None
for k,c in items:
    h,w=c.shape[:2]
    for pi in range(len(pages)+1):
        if pi==len(pages): pages.append(Page())
        q=pages[pi].put(w+2,h+2)
        if q: break
    x,y=q;pages[pi].im[y+1:y+1+h,x+1:x+1+w]=c;place[k]=(pi,x+1,y+1,w,h)
assert all(place[k][0]==0 for k in ui),'메뉴가 쓰는 그림이 첫 장을 넘침'
O=G/'site/art';O.mkdir(parents=True,exist_ok=True)
for i,p in enumerate(pages):
    hh=min(S,p.sh[-1][0]+p.sh[-1][1]) if p.sh else S;print('page',i,hh,len(p.sh));Image.fromarray(p.im).save(O/f'a{i}.webp',lossless=True,quality=100,method=6,exact=False);print((O/f'a{i}.webp').stat().st_size//1024,'KB')
fr={n:([*place[v[0]],v[1],v[2]] if v else 0) for n,v in names.items()}
json.dump(dict(size=S,pages=len(pages),fr=fr,chars=chars,mons=mons,fx=fx,props=props,glyph=glyph,bg=BG),open(G/'site/art/art.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(names),'names',len(pool),'unique',(G/'site/art/art.json').stat().st_size//1024,'KB json')
