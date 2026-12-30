"""소품과 장면을 코드에 끼운다. python3 scene.py 저장소폴더 a|b   (시안용 복사본에 쓰고, 고르면 진짜 저장소에 한 번 쓴다)"""
import shutil,sys
from pathlib import Path
D=Path(__file__).resolve().parent;R=Path(sys.argv[1]);k=sys.argv[2:]
k=dict(abyss=k[0],castle=k[-1])
for t in k: shutil.copytree(D/f'{t}_{k[t]}',R/f'art/props/{t}',dirs_exist_ok=True)
def ed(p,a,b):
    s=(R/p).read_text();assert s.count(a)==1,(p,a);(R/p).write_text(s.replace(a,b))
ed('tools/atlas.py',"'grave','sky'):","'grave','sky','abyss','castle'):")
ed('tools/atlas.py',"    if b in ('desert','snow','volcano'):","    if b=='castle': pass                                      # 매끈한 돌바닥에는 아무것도 안 쌓인다\n    elif b in ('desert','snow','volcano','abyss'):")
ed('site/js/scene.js',"'s_grass 18 0, s_stones 46 5'] } };","""'s_grass 18 0, s_stones 46 5'] },
  abyss: { far: [
    'column 18 0, arch 76 0, s_stones 128 5, wall 176 2, s_crack 222 5', // 무너진 신전
    'crystal 26 1, s_crystal 62 5, ~crystal 112 0, s_crack 152 5', // 수정 군락
    'obelisk 16 0, obelisk 66 0, s_stones 42 6, ~obelisk 116 0, s_crystal 148 5', // 선돌
    '~wall 30 1, ~column 78 0, s_stones 106 5'],
  near: ['s_crystal 14 0, s_stones 42 4', 's_crack 16 0, s_stones 44 4', 's_stones 18 0'] },
  castle: { far: [
    'gargoyle 24 0, candle 62 2, ~gargoyle 100 0', // 문지기 석상
    'rack 22 1, rack 64 1, brazier 104 2, s_stones 138 5', // 무기고
    'fence 24 0 *4 42, s_skulls 90 6, candle 184 1', // 감옥
    'column 20 0, s_stones 54 5, brazier 90 1, ~column 130 0'],
  near: ['s_skulls 18 0, s_stones 48 4', 's_stones 18 0'] } };""")
