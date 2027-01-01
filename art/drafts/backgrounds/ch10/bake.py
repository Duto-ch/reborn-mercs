"""10장 배경 시안을 게임 복사본 셋에 넣는다(게임 파일은 그대로): python3 bake.py 폴더 [a b c] → 폴더/{a,b,c}"""
import json,re,shutil,sys
from pathlib import Path
import numpy as np
from PIL import Image
H=Path(__file__).resolve().parent;R=H.parents[3];sys.path.insert(0,str(R/'tools'))
# 원화, 지평선(270줄에서), 이름, 몬스터, 빛
V=dict(a=('a_카니발_gpt.png',128,'한밤의 태엽 축제',['clockwork','skeleton','flame','bat'],"amb: [.84, .86, 1.0], rim: [1, .8, .5], pt: 'fly', pc: ['#ffd27a', '#ff8ac0'], sh: .36, bloom: .8, vig: .6"),
       b=('b_장미정원_gemini.png',178,'붉은 장미 궁정',['clockwork','skeleton','eye','mandrake'],"amb: [1.02, .9, .94], rim: [1, .75, .8], pt: 'petal', pc: ['#e0405a', '#ff8aa0', '#b02040'], sh: .32, vig: .42"),
       c=('c_태엽성채_gpt.png',135,'멈춘 태엽 성채',['clockwork','skeleton','golem','beetle'],"amb: [1.0, .9, .82], rim: [1, .8, .5], pt: 'dust', pc: ['#ffd89a', '#7ae8d8'], sh: .36, heat: .0012"))
def site(out,k):
    f,hz,n,mons,light=V[k];shutil.copytree(R/'site',out,dirs_exist_ok=True,ignore=shutil.ignore_patterns('audio'));(out/'audio').symlink_to(R/'site/audio') if not (out/'audio').exists() else 0
    im=np.array(Image.open(H/f).convert('RGB'))
    if k=='c': im[427:432]=im[426]                       # 땅과 만나는 곳의 밝은 줄
    (out/'src').mkdir(exist_ok=True);Image.fromarray(im).save(out/'src/bg.png')
    s=(R/'tools/backgrounds.py').read_text()
    s=re.sub(r"^A=.*$",f"A=Path({str(out/'src')!r});O=Path({str(out/'bg')!r});BUILD=O",s,count=1,flags=re.M)
    s=re.sub(r"^HZ=dict\(.*?\)\n",f"HZ=dict(carnival={hz})\n",s,count=1,flags=re.M|re.S);s=re.sub(r"^SRC=dict\(.*$","SRC=dict(carnival='bg.png')",s,count=1,flags=re.M)
    s=s.replace("ART=G/'site/art/art.json'",f"ART=Path({str(out/'art/art.json')!r})");a=sys.argv;sys.argv=['x','carnival'];exec(compile(s,'backgrounds','exec'),{'__name__':'draft','Path':Path});sys.argv=a
    D=out/'js/data.js';d=D.read_text();i=d.index("\n];\nexport const MN")
    d=d[:i]+f",\n  P({{ id: 'carnival', n: '{n}', mons: {mons}, boss: 'b_succubus', bn: '서큐버스', {light} }})"+d[i:];d=d.replace('(n - 1) / 45)','(n - 1) / 50)');D.write_text(d)
if __name__=='__main__':
    for k in sys.argv[2:] or 'abc': site(Path(sys.argv[1])/k,k)
