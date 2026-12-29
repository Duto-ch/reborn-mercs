"""타격음 고르기 페이지: 받은 두 묶음에서 때리는 소리만 골라 한 장(pack.mp3)과 목록(list.js)으로 만든다.
python3 tools/soundlist/make.py <400 Sounds Pack.zip> <96_Extra_SFX.zip>  → build/sounds/ (원본 재배포가 막혀 있어 저장소에는 넣지 않는다)"""
import io, json, os, shutil, subprocess, sys, zipfile, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = ROOT + '/build/sounds/'; SR = 44100
G = [('둔탁한 타격', 'impact_heavy_dull 묵직한 충격 1|impact_heavy_dull_2 묵직한 충격 2|harsh_thud 거친 쿵|punch 주먹 1|punch_2 주먹 2|punch_3 주먹 3|slap 찰싹|kick 발차기|hit_muffled 먹먹한 타격 1|hit_muffled_2 먹먹한 타격 2|drop_muffled 먹먹하게 떨어짐|football_kicked 공 차기 1|football_kicked_2 공 차기 2|football_kicked_3 공 차기 3|cardboard_hit 상자 치기|land_in_dirt 흙에 떨어짐'),
 ('칼과 쇠', 'sword_slice 칼로 베기|sword_light 가벼운 칼질|sword_clash 칼 부딪힘 1|sword_clash_2 칼 부딪힘 2|sword_drop 칼 떨어짐|weapon_drop 무기 떨어짐|metal_clang 쇠 깡|metal_blunt_tap 쇠 톡|velcro_fast 찍 뜯김'),
 ('딱딱한 타격', 'baseball_hit 딱 1|baseball_hit_2 딱 2|baseball_bat_on_wood 방망이로 나무 치기|wood_on_wood 나무끼리|wood_on_stone 나무로 돌 치기|brick_on_brick 벽돌끼리|stone_on_stone 돌끼리|bamboo_drop 대나무|cork_stabbed 푹 박힘|snap 탁 끊김|beach_ball_hit 통 튕김|pottery_clang 도자기|wooden_door_break 나무 문 부서짐'),
 ('부서지고 터짐', 'bone_snap 뼈 부러짐|crunch 으드득|crunch_quick 짧은 으득|crunch_splat 으깨짐 1|crunch_splat_2 으깨짐 2|splat_quick 철퍽|splat_double_quick 철퍽 두 번|squelching_1 질척 1|squelching_2 질척 2|impact_wet 젖은 충격|impact_wet_big 크게 젖은 충격'),
 ('폭발과 마법', 'explosion_quick 짧은 폭발|explosion_small 작은 폭발|explosion_medium 중간 폭발|air_burst 바람 터짐|fire_lighting 불붙음|light_match 성냥 긋기|glass_ping_small 유리 핑, 작게|glass_ping_big 유리 핑, 크게|ice_in_water 얼음 퐁당|water_drop_medium 물방울|splash_quick 물 튐|plop_quick 퐁'),
 ('옛날 게임기', 'retro_punch 전자음 주먹|hurt 맞음|throw 던짐|jump_short 짧은 점프|fall_quick 떨어짐|wobble 울렁|power_down 힘 빠짐|menu_blip 삑')]
SWING = ['sword_slice', 'sword_light', 'snap', 'shot_muffled', 'air_burst', 'water_drop_medium']   # 고른 타격음을 전투처럼 들을 때 앞에 나는 소리
raw = {}
for z in sys.argv[1:3]:
    f = zipfile.ZipFile(z)
    for n in f.namelist():
        b = os.path.basename(n)
        if b.endswith('.wav') and not b.startswith('._') and '__MACOSX' not in n: raw[('retro_' if os.path.dirname(n).endswith('Retro') and b == 'punch.wav' else '') + b[:-4]] = f.read(n)
os.makedirs(OUT, exist_ok=True); out, tab, t = [np.zeros(SR // 10, 'f4')], {}, .1; low = {}
for n in dict.fromkeys([x.split(' ', 1)[0] for _, l in G for x in l.split('|')] + SWING):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], input=raw[n], capture_output=True, check=True).stdout, '<f4')
    on = np.nonzero(abs(x) > abs(x).max() * .02)[0]; x = x[max(0, on[0] - 40):on[-1] + 400][:SR * 2].copy(); w = SR // 20
    x *= min(.16 / np.sqrt(np.convolve(x * x, np.ones(w) / w, 'same').max()), .9 / abs(x).max()); k = min(len(x), 1300); x[-k:] *= np.linspace(1, 0, k)
    S = abs(np.fft.rfft(x)) ** 2; low[n] = S[np.fft.rfftfreq(len(x), 1 / SR) < 250].sum() / S.sum() > .85
    tab[n] = [round(t, 4), round(len(x) / SR, 3)]; x = np.concatenate([x, np.zeros(int(SR * .08), 'f4')]); out.append(x); t += len(x) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', OUT + 'pack.mp3'], input=np.concatenate(out).tobytes(), check=True)
L = [dict(g=g, l=[dict(k=(q := x.split(' ', 1))[0], n=q[1], low=int(low[q[0]])) for x in l.split('|')]) for g, l in G]
open(OUT + 'list.js', 'w').write('export const LIST = ' + json.dumps(L, ensure_ascii=False) + ';\nexport const AT = ' + json.dumps(tab) + ';\n')
shutil.copy(HERE + '/index.html', OUT)
for a, d in (('site/font/sunflower-kr.woff2', 'font'), ('site/font/sunflower-la.woff2', 'font'), ('site/ui/sage.png', 'ui'), ('site/ui/honey.png', 'ui'), ('site/ui/grey.png', 'ui')): os.makedirs(OUT + d, exist_ok=True); shutil.copy(f'{ROOT}/{a}', OUT + d)
print(sum(len(g['l']) for g in L), '개', round(t, 1), '초', os.path.getsize(OUT + 'pack.mp3') // 1024, 'KB, 저음뿐:', [n for n in low if low[n]])
