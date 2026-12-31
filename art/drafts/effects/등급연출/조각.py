"""라크노·오벨린(전설), 그레치아·에이델(언커먼) 스킬 시안의 이펙트를 Pixel VFX Studio(CC0)에서 띠로 모은다: python3 조각.py. 셋째 값은 밝기에 맞춰 바꾸는 색"""
import json,os
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../스킬후보/pvfx/'; M={}
PINK=[[74,24,62],[138,40,92],[206,76,128],[244,132,168],[255,190,206],[255,240,236]]; EMBER=[[40,26,34],[92,34,36],[170,52,34],[232,96,40],[255,170,70],[255,238,180]]
for n,k,ramp in [('lava','fire/lava-burst',0),('ring','fire/flame-ring',0),('meteor','fire/meteor-strike',0),('twist','fire/fire-tornado',0),
    ('torn','wind/whirlwind',PINK),('petals','ambient/cherry-petals',0),('gust','wind/petal-gust',0),('lotus','nature/lotus-bloom',0),('sigil','arcane/magic-circle',PINK),('leaf','nature/leaf-storm',PINK),
    ('ash','fire/incinerate',0),('soot','smoke/soot-burst',0),('grave','shadow/grave-rise',EMBER),('wisp','shadow/ghost-wisp',EMBER),
    ('claw','melee/dual-claw-rend',0),('gore','shadow/blood-slash',0),('flare','telegraphs/enrage-flare',0),('smash','melee/hammer-smash',0)]:
    m=json.load(open(S+k+'/manifest.json')); w,h=m['source_size']; T=Image.open(S+k+'/sprite-sheet.png').convert('RGBA'); F=m['frames']; o=Image.new('RGBA',(w*len(F),h))
    for i,f in enumerate(F): q=f['sheet']; o.paste(T.crop((q['x'],q['y'],q['x']+w,q['y']+h)),(i*w,0))
    if ramp: R=np.array(ramp,float); a=np.array(o); l=a[...,:3].max(2)/255*(len(R)-1); a[...,:3]=R[np.round(l).astype(int)]; o=Image.fromarray(a)
    o.save(f'{D}/조각/{n}.png'); d=F[0]['duration']; M[n]=dict(w=w,h=h,ax=m['pivot'][0] or w//2,ay=m['pivot'][1] or h//2,n=len(F),ms=round(d['numerator_ms']/d['denominator']))
json.dump(M,open(D+'/조각/meta.json','w')); print({k:(v['n'],v['ms'],v['ax'],v['ay']) for k,v in M.items()})
