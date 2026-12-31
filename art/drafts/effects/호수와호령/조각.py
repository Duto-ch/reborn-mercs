"""아르젠과 토르칸 시안의 이펙트를 Pixel VFX Studio(CC0) 원본에서 띠로 모은다: python3 조각.py. 셋째 값이 있으면 밝기에 맞춰 붉은 금색으로 바꾼다(호령)"""
import json,os
import numpy as np
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../스킬후보/pvfx/'; M={}; RAMP=np.array([[60,10,40],[120,14,44],[190,26,40],[232,52,40],[255,110,50],[255,232,170]],float)
for n,k,red in [('ripple','water/ripple',0),('wcast','water/water-cast',0),('splash','water/water-splash',0),('geyser','water/water-geyser',0),('bubble','water/bubble-shield',0),('burst','water/bubble-burst',0),('lines','emotes/shock-lines',0),('cone','wind/shock-cone',1),('wave','impacts/shockwave-ring',1),('slam','impacts/ground-slam',0),('crater','impacts/crater-impact',0),('bell','holy/sacred-bell-ring',0),('stars','status/stun-stars',0)]:
    m=json.load(open(S+k+'/manifest.json')); w,h=m['source_size']; T=Image.open(S+k+'/sprite-sheet.png').convert('RGBA'); F=m['frames']; o=Image.new('RGBA',(w*len(F),h))
    for i,f in enumerate(F): q=f['sheet']; o.paste(T.crop((q['x'],q['y'],q['x']+w,q['y']+h)),(i*w,0))
    if red: a=np.array(o); l=a[...,:3].max(2)/255*(len(RAMP)-1); a[...,:3]=RAMP[np.round(l).astype(int)]; o=Image.fromarray(a)
    o.save(f'{D}/조각/{n}.png'); d=F[0]['duration']; M[n]=dict(w=w,h=h,ax=m['pivot'][0],ay=m['pivot'][1],n=len(F),ms=round(d['numerator_ms']/d['denominator']))
json.dump(M,open(D+'/조각/meta.json','w'))
