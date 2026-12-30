"""배경 확인 페이지(bgview/index.html)에 쓸 파일을 build/bgview 에 모은다. python3 tools/bgview.py <고치기 전 커밋>
고친 뒤는 지금 site/, 고치기 전은 그 커밋의 것. 나온 폴더를 같은 경로로 올린다."""
import subprocess, shutil, sys, json
from paths import G
O = G / 'build/bgview'; shutil.rmtree(O, ignore_errors=True)
def put(p, data): f = O / p; f.parent.mkdir(parents=True, exist_ok=True); f.write_bytes(data)
old = lambda p: subprocess.check_output(['git', 'show', f'{sys.argv[1]}:site/{p}'], cwd=G)
put('index.html', (G / 'bgview/index.html').read_bytes())
B = 'grass desert autumn snow volcano grave sky abyss castle'.split()
for p in [*(f'js/{k}.js' for k in 'data battle view gl scene'.split()), 'art/art.json', 'art/a0.webp', *(f'bg/{k}.webp' for k in B + ['leaves', 'snowfall']), 'font/sunflower-kr.woff2', 'font/sunflower-la.woff2', 'ui/sky.png', 'ui/honey.png']: put(p, (G / 'site' / p).read_bytes())
put('bg/sky_water.webp', (G / 'bgview/sky_water.webp').read_bytes()); put('old/scene.js', old('js/scene.js')); put('old/art.json', old('art/art.json')); put('old/a0.webp', old('art/a0.webp'))
for k in B + ['leaves', 'snowfall']: put(f'old/bg/{k}.webp', old(f'bg/{k}.webp'))
print(sum(f.stat().st_size for f in O.rglob('*') if f.is_file()) // 1024, 'KB'); print(json.dumps([str(f.relative_to(O)) for f in sorted(O.rglob('*')) if f.is_file()]))
