"""사용자가 스킬 연출 보기 페이지에서 고른 이펙트를 게임 그림으로 굽는다: art/fx/<스킬 id>.png 와 fx.json. 그다음 python3 tools/atlas.py.
마지막에 나오는 SKILL_HIT 표는 site/js/data.js 에 옮긴다. 먼저 python3 tools/cand.py 로 후보가 묶여 있어야 한다"""
import json
from pathlib import Path
import numpy as np
from PIL import Image
G=Path(__file__).resolve().parents[1]; O=G/'art/fx'; K=json.loads((G/'skills/cand.json').read_text()); AR={c['id']:c['skill'] for c in json.loads((G/'build/roster.json').read_text())['ROSTER']}
# 용병: 고른 이펙트[, 배율]. 배율은 사용자가 메모로 준 값
PICK={l.split()[0]:(l.split()[1],float((l.split()+['1'])[2])) for l in '''
adel ice/ice-wall|agnes px-holy/halo|aidan status/fortify-armor|arthur holy/paladin-aura|asta px-lightning/lightning-strike|atle impacts/ground-slam|aud shadow/hex-sigil|bern impacts/stagger-flash
bridget fire/meteor-strike|brynhild holy/holy-sword-fall|cecilia fire/phoenix-burst|celeste px-nature/leaf-storm|claire holy/radiant-burst|colin px-impacts/crit-hit|edda arcane/rune-trap|eleanor px-holy/heal-aoe
elias nature/leaf-storm|elin wind/wind-slash-wave|elva fire/fire-breath|emma crafting/fishing-bobber-splash|fergus telegraphs/meteor-shadow|freya nature/thorn-wall|freydis nature/lotus-bloom|gareth nature/thorn-wall
gilbert arcane/time-stop|haakon water/tidal-wave|halvard px-nature/boulder|helga fire/ground-flames|henrik lightning/lightning-dash|ingrid ice/frozen-ground|isolde fire/meteor-strike 1.5|ivar px-melee/dagger-flurry 1.5
jonathan projectiles/holy-lance-impact|kaira explosions/fire-nova|karsten ui/buff-arrow|kristin ice/glacial-lance-burst|leif explosions/toxic-explosion|leo melee/hammer-smash|liv water/whirlpool|lucy melee/quickdraw-slash
marit melee/whirlwind-cyclone-slash|nix melee/backstab-flash|nora impacts/perfect-parry-flash|oberon px-nature/healing-bloom|olaf ice/frost-nova|oscar scifi/mech-explosion|ragnar fire/fire-pillar|richard impacts/crit-hit 2.5
rosalind explosions/holy-explosion|rowena nature/poison-cloud|serena status/frozen-chill|sigrid ice/icicle-rain|sigurd impacts/knockout-blast|siri fire/fire-cast|stein explosions/frost-explosion|thea ui/checkpoint-lit
theodore water/water-whip|thorn nature/spore-burst|ulf melee/shadow-claw|verona fire/meteor-strike|vivian holy/blessing-beam|william water/whirlpool 1.5|winston water/water-splash|ylva px-nature/acid-splash|bjorn fire/phoenix-burst 1.75'''.replace('\n','|').split('|') if l.strip()}
PG={}; LEAD={'px-nature/healing-bloom':8}   # 피는 순간이 0.8초 안에 오게 앞을 건너뛴다
def frames(k):
    """잘린 조각을 기준점이 같은 칸으로 되돌린다: (칸들, 기준점)"""
    f=K['fx'][k]; R=K['fr'][k]; pg=PG.setdefault(f['pg'],Image.open(G/f"skills/cand/{f['pg']}.webp").convert('RGBA')) if f['pg'] not in PG else PG[f['pg']]
    if k.startswith('px-'):   # 휴대폰용: 초당 15장, 2.4초까지
        R=R[LEAD.get(k,0)::2]; cut=len(R)>36; R=R[:36]
    V=[r for r in R if r[3]>1 or r[4]>1]; x0,y0=min(r[5] for r in V),min(r[6] for r in V); w,h=max(r[5]+r[3] for r in V)-x0,max(r[6]+r[4] for r in V)-y0; L=[]
    for i,r in enumerate(R):
        c=Image.new('RGBA',(w,h)); q=pg.crop((r[1],r[2],r[1]+r[3],r[2]+r[4]))
        if k.startswith('px-') and cut and len(R)-i<6: q.putalpha(q.getchannel('A').point(lambda v:v*(len(R)-i)//6))
        if r in V: c.paste(q,(r[5]-x0,r[6]-y0))
        L.append(c)
    return L,(-x0,-y0),f['ms']*(2 if k.startswith('px-') else 1)
def epx(a):
    """도트를 뭉개지 않고 두 배로: 이웃 두 칸이 같을 때만 모서리를 채운다"""
    p=np.pad(a,((1,1),(1,1),(0,0)),'edge'); u,d,l,r=p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]; e=lambda x,y:(x==y).all(-1)
    o=a.repeat(2,0).repeat(2,1)
    for (i,j),x,y,z,w in (((0,0),l,u,d,r),((0,1),u,r,l,d),((1,0),d,l,r,u),((1,1),r,d,u,l)): m=e(x,y)&~e(x,z)&~e(y,w); o[i::2,j::2][m]=x[m]
    return o
def grow(im,s):
    if s==1: return im
    a=epx(epx(np.array(im))); W,H=round(im.width*s),round(im.height*s); return Image.fromarray(a[((np.arange(H)+.5)*4/s).astype(int).clip(0,a.shape[0]-1)][:,((np.arange(W)+.5)*4/s).astype(int).clip(0,a.shape[1]-1)])
def solveig():
    """사용자가 준 눈보라 하나를 두 배로"""
    D=G/'art/drafts/effects/솔베이그_받은것'; M=json.loads((D/'manifest.json').read_text()); S=Image.open(D/'sprite-sheet.png').convert('RGBA'); w,h=M['source_size']; F=[S.crop((q['x'],q['y'],q['x']+w,q['y']+h)) for q in (f['sheet'] for f in M['frames'])]; L=[]
    for i in range(26): c=grow(F[i%len(F)],2); a=min(1,(i+1)/4,(26-i)/6); c.putalpha(c.getchannel('A').point(lambda v:round(v*a))); L.append(c)
    return L,(M['pivot'][0]*2,M['pivot'][1]*2),70
def bjorn(L,p):
    """불새 하나로는 약하다는 메모: 발밑에 불 고리와 양옆 불기둥을 겹친다"""
    N,q,_=frames('explosions/fire-nova'); T,t,_=frames('fire/fire-pillar'); W,H=L[0].width+20,L[0].height+34; ax,ay=W//2,H-14; o=[]
    N=[grow(f,2) for f in N]
    for i in range(max(len(L)+2,26)):
        c=Image.new('RGBA',(W,H))
        def put(S,at,x,y):
            if 0<=at<len(S): z=Image.new('RGBA',(W,H)); z.paste(S[at],(x,y)); c.alpha_composite(z)
        put(N,i-5,ax-q[0]*2,ay-q[1]*2)
        for s,b in ((-58,4),(58,4),(-30,7),(30,7)): put(T,i-b,ax+s-t[0],ay-t[1])
        put(L,i,ax-p[0],32); o.append(c)
    return o,(ax,ay)
def tall(L,p):
    """기둥을 위로만 U배(폭과 바닥은 그대로). 떨어져 나온 불씨와 연기는 늘이지 않고 U배 높이로 옮긴다"""
    from scipy.ndimage import label,find_objects
    U=2.6; w,h=L[0].size; b=p[1]-8; B=round(b*U); o=[]; at=((np.arange(B)+.5)*4*b/B).astype(int)   # b: 여기부터 아래는 바닥
    for f in L:
        A=np.array(f); T=A[:b]; S=T.copy(); M=[]; n,_=label(T[...,3]>128,np.ones((3,3)))
        for i,(y,x) in enumerate(find_objects(n),1):
            if y.stop-y.start<30 and y.stop<b: m=n==i; M.append((y,m)); S[m]=0
        c=np.zeros((h+B-b,w,4),'uint8'); c[:B]=epx(epx(S))[at][:,::4]; c[B:]=A[b:]
        for y,m in M: d=round((y.start+y.stop)/2*(U-1)); ys,xs=np.nonzero(m); c[ys+d,xs]=T[ys,xs]
        o.append(Image.fromarray(c))
    return o,(p[0],p[1]+B-b)
if __name__=='__main__':
    J=json.loads((O/'fx.json').read_text()); hit={}
    def save(i,L,p,ms,**m):
        while not L[-1].getbbox(): L.pop()
        w,h=L[0].size; n=len(L); c=max(1,4000//w); s=Image.new('RGBA',(w*min(n,c),h*-(-n//c)))
        for j,f in enumerate(L): s.paste(f,(j%c*w,j//c*h))
        k=AR[i]['id']; s.save(O/f'{k}.png',optimize=True); J[k]=dict(w=w,h=h,n=n,ax=p[0],ay=p[1],ms=round(ms,2),**m)
        if m['pk']>.34: hit[k]=m['pk']
    for i,(k,s) in PICK.items():
        f=K['fx'][k]; a=(AR[i].get('area') or {}).get('type'); L,p,ms=frames(k); w=f['w']
        kind='cast' if k=='fire/fire-breath' else ('party' if w>=90 else 'ally') if AR[i].get('buff') or not a else 'target' if a in('single','multi') or w<92 else 'front' if f['std'] else 'area'   # skills/index.html 의 how 와 같다
        L=[grow(q,s) for q in L]; p=(round(p[0]*s),round(p[1]*s))
        if i=='bjorn': L,p=bjorn(L,p); save(i,L,p,ms,kind='front',pk=f['pk']); continue
        if i=='ragnar': L,p=tall(L,p)   # 사용자 메모: 불기둥을 위로 2배, 다시 30% 더(2.6배)
        save(i,L,p,ms,kind=kind,pk=f['pk'],up=round(f['up']*s),gap=0 if a=='single' else max(40,round(w*s*.6)),fl=f['fl'])
    L,p,ms=solveig(); save('solveig',L,p,ms,kind='front',pk=.5)
    (O/'fx.json').write_text(json.dumps(J,ensure_ascii=False,indent=1)); hit['thorsten_3']=.98; print(len(PICK)+1,'개'); print('SKILL_HIT = {',', '.join(f'{k}: {v}' for k,v in sorted(hit.items())),'}')
