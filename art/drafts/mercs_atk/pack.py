"""스프라이트 젠 실행 폴더(runs/<이름>)의 여덟 칸을 raw/<id>.png 한 줄로: python3 pack.py <runs 폴더>. 글자 격자 원본 grid.txt 도 옆에 둔다"""
import json, os, shutil, sys
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); N = {v[0]: k for k, v in json.load(open(D + '/../../names.json')).items()}
for n in os.listdir(sys.argv[1]):
    i = 'arthur' if n == 'arthur' else N[n]; P = f'{sys.argv[1]}/{n}'
    if not os.path.exists(P + '/grid.txt'): print('아직', n); continue
    o = Image.new('RGBA', (384, 48)); [o.paste(Image.open(f'{P}/frame-a{k + 1}.png'), (k * 48, 0)) for k in range(8)]; o.save(f'{D}/raw/{i}.png'); shutil.copy(P + '/grid.txt', f'{D}/raw/{i}.txt'); print(n, i)
