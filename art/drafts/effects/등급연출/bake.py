"""고른 것(라크노 A, 오벨린 A, 그레치아 B, 에이델 A)을 게임에 굽는다. _3 은 그 스킬의 그림(라크노는 예전 불기둥 그대로), 나머지는 곁들이는 것. 다음에 tools/atlas.py. 트는 곳은 view.js 의 castOwn"""
import json,os,shutil
D=os.path.dirname(os.path.abspath(__file__)); O=D+'/../../../fx'; M=json.load(open(D+'/조각/meta.json')); J=json.load(open(O+'/fx.json'))
for a,b in dict(torn='oberon_3',grave='greta_3',claw='einar_3',flare='rage_flare',lava='lava_step',ring='flame_ring',petals='petal_fly',gust='petal_gust',sigil='petal_sigil').items():
    shutil.copy(f'{D}/조각/{a}.png',f'{O}/{b}.png'); J[b]={k:M[a][k] for k in ('w','h','n','ax','ay','ms')}
    if b.endswith('_3'): J[b]['pk']=0   # pk 가 있으면 공용 타격을 겹치지 않는다
json.dump(J,open(O+'/fx.json','w'),ensure_ascii=False,indent=1)
