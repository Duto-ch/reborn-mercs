"""고른 것(둘 다 A)을 게임에 굽는다: 아르젠은 splash가 arthur_3, 토르칸은 붉은 cone이 thorsten_3, 나머지는 곁들이는 것. 다음에 tools/atlas.py. 트는 곳은 view.js 의 castOwn"""
import json,os,shutil
D=os.path.dirname(os.path.abspath(__file__)); O=D+'/../../../fx'; M=json.load(open(D+'/조각/meta.json')); J=json.load(open(O+'/fx.json'))
for a,b in dict(splash='arthur_3',wcast='lake_cast',ripple='lake_ripple',cone='thorsten_3',lines='roar_lines',wave='roar_wave').items():
    shutil.copy(f'{D}/조각/{a}.png',f'{O}/{b}.png'); J[b]={k:M[a][k] for k in ('w','h','n','ax','ay','ms')}
    if b.endswith('_3'): J[b]['pk']=0   # pk 가 있으면 공용 타격을 겹치지 않는다
json.dump(J,open(O+'/fx.json','w'),ensure_ascii=False,indent=1)
