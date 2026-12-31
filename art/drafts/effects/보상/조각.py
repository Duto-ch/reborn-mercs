"""보상 연출에 쓰는 이펙트를 Pixel VFX Studio(CC0) 원본에서 가로 띠로 모은다: python3 조각.py → 조각/*.png, 조각/meta.json(이름: [칸 너비, 높이, 기준 x, y, 장수, 한 장 ms])"""
import json,os
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__)); S=D+'/../스킬후보/pvfx/'; M={}
for n,k in dict(hit='ui/coin-pickup',rays='ui/chest-open',done='ui/quest-complete',fire='fire/campfire',glint='ui/treasure-glint').items():
    m=json.load(open(S+k+'/manifest.json')); w,h=m['source_size']; T=Image.open(S+k+'/sprite-sheet.png').convert('RGBA'); F=m['frames']; o=Image.new('RGBA',(w*len(F),h))
    for i,f in enumerate(F): q=f['sheet']; o.paste(T.crop((q['x'],q['y'],q['x']+w,q['y']+h)),(i*w,0))
    o.save(f'{D}/조각/{n}.png'); d=F[0]['duration']; M[n]=[w,h,*m['pivot'],len(F),round(d['numerator_ms']/d['denominator'])]
json.dump(M,open(D+'/조각/meta.json','w'))
