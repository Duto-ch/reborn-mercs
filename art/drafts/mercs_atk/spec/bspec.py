"""몸만 그리는 지시문: 무기는 말하지도 그리지도 않는다. 아르젠의 몸 동작 다섯 칸을 본보기로 준다"""
import json, numpy as np
from PIL import Image
S='/home/user/reborn-mercs/site/art/'; A=json.load(open(S+'art.json')); P=Image.open(S+'a0.webp').convert('RGBA')
def spr(k): b=A['fr'][k]; return P.crop((b[1],b[2],b[1]+b[3],b[2]+b[4]))
K='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
def grid(im,m,skip=()):
    R=[]
    for r in np.array(im):
        s=''
        for p in r: h='#%02X%02X%02X'%tuple(p[:3]); s+='.' if p[3]<128 or h in skip else m.setdefault(h,K[len(m)])
        R.append(s)
    while R and not R[0].strip('.'): R.pop(0)
    while R and not R[-1].strip('.'): R.pop()
    l=min(len(r)-len(r.lstrip('.')) for r in R if r.strip('.')); q=max(len(r.rstrip('.')) for r in R); return '\n'.join(r[l:q] for r in R)
m={}; ex=''
from collections import Counter
a15=np.array(spr('c/arthur/15')); idc={tuple(p[:3]) for f in (8,16,17) for p in np.array(spr(f'c/arthur/{f}')).reshape(-1,4) if p[3]}; skip={'#%02X%02X%02X'%tuple(p[:3]) for p in a15.reshape(-1,4) if p[3] and tuple(p[:3]) not in idc}
for f,t in ((8,'ready, facing the viewer'),(12,'coiled wind-up: head turned back to the right, cape gathered'),(16,'strike: whole body thrown to the left, face now in profile looking left, cape streaming back to the right, one foot kicked out'),(18,'follow-through: still low and in profile, cape falling'),(21,'returning')): ex+=f'\n[{t}]\n'+grid(spr(f'c/arthur/{f}'),m,skip)+'\n'
EX='REFERENCE - how another character of this same game moves its body in its attack (match this level of body acting, NOT its design). Keys: '+', '.join(f'{v}={k}' for k,v in m.items())+ex
G='No weapon, no staff, no bow, no hands and no effect anywhere: they are added later by the game. Draw the body only. '
end='exactly the first frame again'
ME=['ready: exactly the given sprite','twisting back: head and shoulders turned to the right (away from the enemy), body leaning 1 px back, hair and cloth starting to wrap','full coil: body crouched 1 px and wound up to the right, looking back over the shoulder, cloth and hair gathered behind; tension','STRIKE: the whole body thrown to the left into a low lunge, face in profile looking left, hair, cape and cloth streaming far behind to the right (8-14 px), one small dark foot kicked out behind','impact settle: still low and lunged in profile, 1 px lower, cloth beginning to drop','recovering: rising, face turning back to the viewer, cloth swinging the other way a little',end]
CA=['ready: exactly the given sprite','gathering power: body squashed 1 px, head bowed, eyes closed, hair and cloth pulled in','charging: body stretched 1 px up and rising 1 px off the ground, chin up, hair, cape and ribbons lifting and floating upward on both sides','peak: leaning back to the right with hair and cloth at their highest, spread wide, eyes open','RELEASE: body thrust forward to the left, face turned in three-quarter profile to the left, hair and cloth blown far back to the right (6-12 px)','aftermath: still leaning left, hair and cloth falling down',end]
BO=['ready: exactly the given sprite','setting the stance: body turned side-on, face in profile looking left, lowered 1 px','drawing: leaning back to the right, chest open, face in profile looking left, cloak tightening','full draw hold: leaned back 1 px further, one eye narrowed, cloth drawn tight; tension','RELEASE: body kicked 2 px back to the right by the recoil, still in profile looking left, hair and cloak blown up and back to the right (6-10 px)','the cloth and hair settling, body straightening',end]
for i,(w,d,mo) in dict(ragnar=(ME,'A viking with a horned winged helmet and beard; cape red.','a brutal overhead axe chop'),ivar=(ME,'A blond ponytail assassin in black; the long ponytail and a dark scarf trail behind.','a lightning-fast dashing stab'),richard=(ME,'A crowned long-haired golden hunter in crimson; long blond hair and a crimson cape.','a heavy greatsword swing'),
 william=(BO,'A brown-haired princess archer with a crown.','a full-draw bow shot'),bjorn=(BO,'A black-haired archer in a dark feather cloak.','a full-draw bow shot'),isolde=(CA,'An orange-haired fire sorceress with a crown and dark robe.','charging and hurling a spell'),solveig=(CA,'A white-haired ice mage with blue bows.','charging and hurling a spell'),
 oberon=(CA,'A white-haired flower fairy with butterfly wings; the wings open wide while charging.','charging and hurling a spell'),asta=(CA,'A twin-tailed witch, one tail pink and one blue.','charging and hurling a hex'),eleanor=(CA,'A priestess with a tall blue hat and long white side hair.','a prayer that releases light'),freydis=(CA,'A blond maiden with two big golden twin tails and green dress; the tails swing widely.','charging and hurling a spell')).items():
    c=A['chars'][i]; q={}; R=grid(spr(f"c/{i}/{c['idle'][0]}"),q)
    json.dump(dict(subject=f'{d} Keep this exact chibi character in every frame: same pixel size (do not enlarge), same head size, face, hair, clothes and colours. {G}Redraw head direction, hair and cloth by hand for each pose; do not merely shift the sprite. The enemy is on the LEFT.\nTHE CHARACTER, {len(R.splitlines()[0])} wide x {len(R.splitlines())} high, the feet are the last row. Keys: '+', '.join(f'{v}={k}' for k,v in q.items())+', .=transparent\n'+R+'\n\n'+EX,size=48,motion='Body acting for '+mo+'. '+G,style='Same pixel style as the given sprite: 1 px dark outline, flat 2-3 tone shading, no anti-aliasing, no glow, no smear.',duration_ms=90,palette='free:28',frames=[dict(name=f'b{n+1}',pose=x) for n,x in enumerate(w)]),open(i+'.json','w'),ensure_ascii=False,indent=1)
