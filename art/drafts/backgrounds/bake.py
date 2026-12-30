"""배경 시안을 게임 복사본에 넣는다(게임 파일은 그대로). python3 art/drafts/backgrounds/bake.py 만들폴더 심연원화 마왕성원화
8장과 9장이 시안 배경을 쓰는 site 복사본이 생긴다."""
import json,re,shutil,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'tools'))
HZ=dict(abyss_gpt=158,abyss_gemini=166,castle_gpt=149,castle_gemini=161)
out,a,c=Path(sys.argv[1]),sys.argv[2],sys.argv[3]
shutil.copytree(R/'site',out,dirs_exist_ok=True)
s=(R/'tools/backgrounds.py').read_text()
s=re.sub(r"^A=.*$",f"A=G/'art/drafts/backgrounds';O=Path({str(out/'bg')!r});BUILD=O",s,count=1,flags=re.M)
s=re.sub(r"^HZ=dict\(.*?\)\n",f"HZ=dict(abyss={HZ[a]},castle={HZ[c]})\n",s,count=1,flags=re.M|re.S)
s=re.sub(r"^SRC=dict\(.*$",f"SRC=dict(abyss='{a}.png',castle='{c}.png')",s,count=1,flags=re.M)
exec(compile(s,'backgrounds','exec'),{'__name__':'draft','Path':Path})
J=out/'art/art.json';j=json.loads(J.read_text());j['bg'].update(json.loads((out/'bg/bg.json').read_text()));J.write_text(json.dumps(j,ensure_ascii=False,separators=(',',':')))
D=out/'js/data.js';d=D.read_text()
for old,new,n in (('grave','abyss','심연의 균열'),('volcano','castle','마왕의 성')):
    q=f"id: '{old}', n: '{n}'";assert d.count(q)==1;d=d.replace(q,f"id: '{new}', n: '{n}'")
D.write_text(d)
