"""타격음 고르기 페이지: 받은 세 묶음에서 공격음과 타격음으로 쓸 소리만 골라 한 장(pack.mp3)과 목록(list.js)으로 만든다.
python3 tools/soundlist/make.py <400 Sounds Pack.zip> <96_Extra_SFX.zip> <Free Fantasy SFX Pack By TomMusic.zip>  → build/sounds/ (원본 재배포가 막혀 있어 저장소에는 넣지 않는다)"""
import io, json, os, shutil, subprocess, sys, zipfile, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); OUT = ROOT + '/build/sounds/'; SR = 44100
H = [('판타지 묶음: 맞는 소리', 'tm_sword_impact_hit_1 검에 맞음 1|tm_sword_impact_hit_2 검에 맞음 2|tm_sword_impact_hit_3 검에 맞음 3|tm_bow_impact_hit_1 화살에 맞음 1|tm_bow_impact_hit_2 화살에 맞음 2|tm_bow_impact_hit_3 화살에 맞음 3|tm_spell_impact_1 마법에 맞음 1|tm_spell_impact_2 마법에 맞음 2|tm_spell_impact_3 마법에 맞음 3'),
 ('판타지 묶음: 막고 찍는 소리', 'tm_sword_parry_1 검 쳐내기 1|tm_sword_parry_2 검 쳐내기 2|tm_sword_parry_3 검 쳐내기 3|tm_sword_blocked_1 검 막힘 1|tm_sword_blocked_2 검 막힘 2|tm_sword_blocked_3 검 막힘 3|tm_bow_blocked_1 화살 막힘 1|tm_bow_blocked_2 화살 막힘 2|tm_bow_blocked_3 화살 막힘 3|tm_chop_1 도끼로 나무 찍기 1|tm_chop_2 도끼로 나무 찍기 2|tm_chop_3 도끼로 나무 찍기 3|tm_chop_4 도끼로 나무 찍기 4|tm_mine_1 곡괭이로 돌 캐기 1|tm_mine_2 곡괭이로 돌 캐기 2|tm_mine_3 곡괭이로 돌 캐기 3|tm_mine_4 곡괭이로 돌 캐기 4|tm_mine_5 곡괭이로 돌 캐기 5'),
 ('판타지 묶음: 마법', 'tm_fireball_1 화염구 1|tm_fireball_2 화염구 2|tm_fireball_3 화염구 3|tm_ice_throw_1 얼음 던지기 1|tm_ice_throw_2 얼음 던지기 2|tm_ice_freeze_1 얼리기 1|tm_ice_freeze_2 얼리기 2'),
 ('둔탁한 타격', 'impact_heavy_dull 묵직한 충격 1|impact_heavy_dull_2 묵직한 충격 2|harsh_thud 거친 쿵|punch 주먹 1|punch_2 주먹 2|punch_3 주먹 3|slap 찰싹|kick 발차기|hit_muffled 먹먹한 타격 1|hit_muffled_2 먹먹한 타격 2|drop_muffled 먹먹하게 떨어짐|football_kicked 공 차기 1|football_kicked_2 공 차기 2|football_kicked_3 공 차기 3|cardboard_hit 상자 치기|land_in_dirt 흙에 떨어짐'),
 ('칼과 쇠', 'sword_slice 칼로 베기|sword_light 가벼운 칼질|sword_clash 칼 부딪힘 1|sword_clash_2 칼 부딪힘 2|sword_drop 칼 떨어짐|weapon_drop 무기 떨어짐|metal_clang 쇠 깡|metal_blunt_tap 쇠 톡|velcro_fast 찍 뜯김'),
 ('딱딱한 타격', 'baseball_hit 딱 1|baseball_hit_2 딱 2|baseball_bat_on_wood 방망이로 나무 치기|wood_on_wood 나무끼리|wood_on_stone 나무로 돌 치기|brick_on_brick 벽돌끼리|stone_on_stone 돌끼리|bamboo_drop 대나무|cork_stabbed 푹 박힘|snap 탁 끊김|beach_ball_hit 통 튕김|pottery_clang 도자기|wooden_door_break 나무 문 부서짐'),
 ('부서지고 터짐', 'bone_snap 뼈 부러짐|crunch 으드득|crunch_quick 짧은 으득|crunch_splat 으깨짐 1|crunch_splat_2 으깨짐 2|splat_quick 철퍽|splat_double_quick 철퍽 두 번|squelching_1 질척 1|squelching_2 질척 2|impact_wet 젖은 충격|impact_wet_big 크게 젖은 충격'),
 ('폭발과 마법', 'explosion_quick 짧은 폭발|explosion_small 작은 폭발|explosion_medium 중간 폭발|air_burst 바람 터짐|fire_lighting 불붙음|light_match 성냥 긋기|glass_ping_small 유리 핑, 작게|glass_ping_big 유리 핑, 크게|ice_in_water 얼음 퐁당|water_drop_medium 물방울|splash_quick 물 튐|plop_quick 퐁'),
 ('옛날 게임기', 'retro_punch 전자음 주먹|hurt 맞음|throw 던짐|jump_short 짧은 점프|fall_quick 떨어짐|wobble 울렁|power_down 힘 빠짐|menu_blip 삑')]
S = [('판타지 묶음: 검과 활', 'tm_sword_attack_1 검 휘두르기 1|tm_sword_attack_2 검 휘두르기 2|tm_sword_attack_3 검 휘두르기 3|tm_sword_unsheath_1 검 뽑기 1|tm_sword_unsheath_2 검 뽑기 2|tm_bow_attack_1 활 쏘기 1|tm_bow_attack_2 활 쏘기 2|tm_torch_attack_strike_1 횃불 휘두르기 1|tm_torch_attack_strike_2 횃불 휘두르기 2'),
 ('판타지 묶음: 마법', 'tm_fireball_1 화염구 1|tm_fireball_2 화염구 2|tm_fireball_3 화염구 3|tm_firebuff_2 불길 일기|tm_ice_throw_1 얼음 던지기 1|tm_ice_throw_2 얼음 던지기 2|tm_ice_freeze_1 얼리기 1|tm_ice_freeze_2 얼리기 2|tm_rock_meteor_throw_1 바위 던지기 1|tm_rock_meteor_throw_2 바위 던지기 2'),
 ('휘두르기', 'sword_slice 칼로 베기|sword_light 가벼운 칼질|swipe 낮은 휙|sweep_quick_1 빠르게 쓸기 1|sweep_quick_2 빠르게 쓸기 2|sweep_quick_3 빠르게 쓸기 3|broom_sweep_1 빗자루 쓸기 1|broom_sweep_2 빗자루 쓸기 2|whoosh_1 바람 가르기 1|whoosh_2 바람 가르기 2|sword_unsheath 칼 뽑기'),
 ('쏘기', 'snap 탁 끊김|elastic_twang 고무줄 팅|velcro_fast 찍 뜯김|finger_click 손가락 딱|shot_muffled 먹먹한 총소리|air_burst 바람 터짐|throw 전자음 던짐|jump_short 전자음 짧은 점프'),
 ('마법', 'fire_lighting 불붙음|light_match 성냥 긋기|explosion_quick 짧은 폭발|water_drop_medium 물방울|water_drop_synthetic 전자음 물방울|splash_quick 물 튐|plop_quick 퐁|ice_in_water 얼음 퐁당|glass_ping_small 유리 핑, 작게|glass_ping_big 유리 핑, 크게|wobble 전자음 울렁')]   # 공격음(휘두르거나 쏘는 순간)
S2 = [('불과 폭발', 'tm_fireball_1 화염구 1|tm_fireball_2 화염구 2|tm_fireball_3 화염구 3|tm_firebuff_1 불길 일기 1|tm_firebuff_2 불길 일기 2|tm_firespray_1 불 뿜기 1|tm_firespray_2 불 뿜기 2|tm_torch_attack_strike_1 횃불 휘두르기 1|tm_torch_attack_strike_2 횃불 휘두르기 2|explosion_quick 짧은 폭발|explosion_small 작은 폭발|explosion_medium 중간 폭발|explosion_large 큰 폭발|fire_lighting 불붙음'),
 ('얼음과 물', 'tm_ice_barrage_1 얼음 세례 1|tm_ice_barrage_2 얼음 세례 2|tm_ice_wall_1 얼음 벽 1|tm_ice_wall_2 얼음 벽 2|tm_ice_freeze_1 얼리기 1|tm_ice_freeze_2 얼리기 2|tm_ice_throw_1 얼음 던지기 1|tm_ice_throw_2 얼음 던지기 2|tm_waterspray_1 물 뿜기 1|tm_waterspray_2 물 뿜기 2|tm_wave_attack_1 파도 1|tm_wave_attack_2 파도 2|glass_ping_big 유리 핑, 크게|ice_in_water 얼음 퐁당|water_splashing 물 첨벙|splash_quick 물 튐|gurgling 꼬르륵'),
 ('땅과 바위', 'tm_rock_meteor_swarm_1 바위 비 1|tm_rock_meteor_swarm_2 바위 비 2|tm_rock_wall_1 바위 벽 1|tm_rock_wall_2 바위 벽 2|tm_rock_meteor_throw_1 바위 던지기 1|tm_rock_meteor_throw_2 바위 던지기 2|stone_rumble 돌 우르르|shovel_dig 땅 파기'),
 ('바람과 잎', 'whoosh_1 바람 가르기 1|whoosh_2 바람 가르기 2|air_burst 바람 터짐|leaves_chop 잎 베기|sweep_slow_1 느리게 쓸기 1|sweep_slow_2 느리게 쓸기 2|sweep_quick_3 빠르게 쓸기|broom_sweep_2 빗자루 쓸기'),
 ('검과 활', 'tm_sword_attack_1 검 휘두르기 1|tm_sword_attack_2 검 휘두르기 2|tm_sword_attack_3 검 휘두르기 3|tm_sword_unsheath_1 검 뽑기 1|tm_sword_unsheath_2 검 뽑기 2|sword_slice 칼로 베기|sword_sharpen 칼 갈기|tm_bow_attack_1 활 쏘기 1|tm_bow_attack_2 활 쏘기 2|shot_muffled 먹먹한 총소리'),
 ('회복과 신호', 'heart_collect 하트 얻기|gem_collect 보석 얻기|jingle_bells_1 방울|music_box_chime_quick 오르골, 짧게|music_box_chime_positive 오르골, 밝게|harpsichord_chime_quick 하프시코드, 짧게|harpsichord_chime_positive 하프시코드, 밝게|vibraphone_chime_quick 비브라폰, 짧게|vibraphone_chime_positive 비브라폰, 밝게|brass_chime_quick 나팔, 짧게|brass_chime_positive 나팔, 밝게|brass_level_start 나팔, 시작'),
 ('저주와 신비', 'music_box_mystery 오르골, 신비|brass_mystery 나팔, 신비|harpsichord_mystery 하프시코드, 신비|horror_sting 섬뜩함|power_down 힘 빠짐|wobble 전자음 울렁|squelching_1 질척 1|squelching_2 질척 2|glass_ping_small 유리 핑, 작게')]   # 스킬을 쓰는 순간
H2 = [('크게 맞는 소리', 'explosion_large 큰 폭발|stone_rumble 돌 우르르|water_splashing 물 첨벙|tm_rock_meteor_throw_1 바위 던지기 1|tm_rock_meteor_throw_2 바위 던지기 2|tm_rock_wall_1 바위 벽 1|tm_rock_wall_2 바위 벽 2|tm_torch_attack_strike_1 횃불 휘두르기 1|tm_torch_attack_strike_2 횃불 휘두르기 2|tm_wave_attack_1 파도 1')] + H   # 스킬이 맞는 순간
U = [('바람을 가르며 솟구침', 'whoosh_1 바람 가르기 1|whoosh_2 바람 가르기 2|air_burst 바람 터짐|sweep_slow_1 느리게 쓸기 1|sweep_slow_2 느리게 쓸기 2|sweep_quick_1 빠르게 쓸기 1|sweep_quick_2 빠르게 쓸기 2|sweep_quick_3 빠르게 쓸기 3|swipe 낮은 휙|tm_sword_attack_1 검 휘두르기 1|tm_sword_attack_2 검 휘두르기 2|tm_sword_attack_3 검 휘두르기 3'),
 ('땅을 박차고 뜀', 'tm_dirt_jump 흙에서 점프|tm_dirt_chain_jump 흙에서 점프, 갑옷|tm_stone_jump 돌에서 점프|tm_stone_chain_jump 돌에서 점프, 갑옷|tm_wood_jump 나무에서 점프|tm_wood_chain_jump 나무에서 점프, 갑옷|tm_water_jump 물에서 점프|tm_water_chain_jump 물에서 점프, 갑옷'),
 ('불을 뿜으며 솟구침', 'tm_firebuff_1 불길 일기 1|tm_firebuff_2 불길 일기 2|tm_firespray_1 불 뿜기 1|tm_firespray_2 불 뿜기 2|tm_fireball_1 화염구 1|tm_fireball_2 화염구 2|tm_fireball_3 화염구 3|tm_torch_attack_strike_1 횃불 휘두르기 1|tm_torch_attack_strike_2 횃불 휘두르기 2|fire_lighting 불붙음|explosion_quick 짧은 폭발|explosion_small 작은 폭발'),
 ('파도, 바위, 얼음', 'tm_wave_attack_1 파도 1|tm_wave_attack_2 파도 2|tm_waterspray_1 물 뿜기 1|tm_waterspray_2 물 뿜기 2|tm_rock_meteor_throw_1 바위 던지기 1|tm_rock_meteor_throw_2 바위 던지기 2|tm_rock_wall_1 바위 벽 1|tm_rock_wall_2 바위 벽 2|tm_ice_throw_1 얼음 던지기 1|tm_ice_throw_2 얼음 던지기 2'),
 ('기계와 전자음', 'hydraulic_up 유압 장치 올라감|zipper_up 지퍼 올리기|power_up 힘 오름 1|power_up_2 힘 오름 2|jump 전자음 점프|jump_square 전자음 점프, 각진 소리|jump_short 전자음 짧은 점프|throw 전자음 던짐')]   # 총공격에서 다 함께 솟구치는 순간
E = [('폭발', 'explosion_large 큰 폭발|explosion_medium 중간 폭발|explosion_small 작은 폭발|explosion_quick 짧은 폭발|air_burst 바람 터짐|shot_muffled 먹먹한 총소리'),
 ('무너지고 부서짐', 'stone_rumble 돌 우르르|tm_rock_meteor_swarm_1 바위 비 1|tm_rock_meteor_swarm_2 바위 비 2|tm_rock_wall_1 바위 벽 1|tm_rock_wall_2 바위 벽 2|tm_rock_meteor_throw_1 바위 던지기 1|tm_rock_meteor_throw_2 바위 던지기 2|wooden_door_break 나무 문 부서짐|industrial_door_close 철문 닫힘|crunch_splat 으깨짐 1|crunch_splat_2 으깨짐 2'),
 ('묵직하게 꽂힘', 'impact_heavy_dull 묵직한 충격 1|impact_heavy_dull_2 묵직한 충격 2|harsh_thud 거친 쿵|impact_wet_big 크게 젖은 충격|metal_clang 쇠 깡|tm_sword_impact_hit_1 검에 맞음 1|tm_sword_impact_hit_2 검에 맞음 2|tm_sword_impact_hit_3 검에 맞음 3|tm_sword_blocked_1 검 막힘 1|tm_sword_blocked_2 검 막힘 2|tm_sword_blocked_3 검 막힘 3'),
 ('마법과 불', 'tm_fireball_1 화염구 1|tm_fireball_2 화염구 2|tm_fireball_3 화염구 3|tm_torch_impact_1 횃불로 치기 1|tm_torch_impact_2 횃불로 치기 2|tm_torch_attack_strike_1 횃불 휘두르기 1|tm_torch_attack_strike_2 횃불 휘두르기 2|tm_spell_impact_1 마법에 맞음 1|tm_spell_impact_2 마법에 맞음 2|tm_spell_impact_3 마법에 맞음 3|tm_ice_freeze_1 얼리기 1|tm_ice_freeze_2 얼리기 2|tm_wave_attack_1 파도 1|tm_wave_attack_2 파도 2|water_splashing 물 첨벙')]   # 총공격의 대폭발
# 스킬 종류는 게임의 data.js SKILL_KIND 를 그대로 쓴다. 70명이 빠짐없이 한 번씩 들어간다
KIND = json.loads(subprocess.run(['node', '--input-type=module', '-e', f"import('{ROOT}/site/js/data.js').then((d) => console.log(JSON.stringify(d.SKILL_KIND)))"], capture_output=True, check=True).stdout)
C = {c['sk']['id'].split('_')[0]: c for c in json.load(open(ROOT + '/site/art/art.json'))['chars'].values()}
assert sorted(' '.join(KIND.values()).split()) == sorted(C), set(' '.join(KIND.values()).split()) ^ set(C)
KIND['top'] = ' '.join(k for k in C if C[k]['g'] == 4)
raw = {}
for z in sys.argv[1:4]:
    f = zipfile.ZipFile(z); tm = 'TomMusic' in z   # 이 묶음은 이름이 겹치지 않게 tm_ 을 붙인다
    for n in f.namelist():
        b = os.path.basename(n)
        if b.endswith('.wav') and not b.startswith('._') and '__MACOSX' not in n and not (tm and '/SFX/' not in n): raw['tm_' + b[:-4].lower().replace(' ', '_') if tm else ('retro_' if os.path.dirname(n).endswith('Retro') and b == 'punch.wav' else '') + b[:-4]] = f.read(n)
os.makedirs(OUT, exist_ok=True); out, tab, t = [np.zeros(SR // 10, 'f4')], {}, .1; low = {}; late = {}
for n in dict.fromkeys([x.split(' ', 1)[0] for _, l in S + H + S2 + H2 + U + E for x in l.split('|')]):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], input=raw[n], capture_output=True, check=True).stdout, '<f4')
    on = np.nonzero(abs(x) > abs(x).max() * .02)[0]; x = x[max(0, on[0] - 40):on[-1] + 400][:SR * 4].copy(); w = SR // 20
    x *= min(.16 / np.sqrt(np.convolve(x * x, np.ones(w) / w, 'same').max()), .9 / abs(x).max()); k = min(len(x), 1300); x[-k:] *= np.linspace(1, 0, k)
    F = abs(np.fft.rfft(x)) ** 2; low[n] = F[np.fft.rfftfreq(len(x), 1 / SR) < 250].sum() / F.sum() > .85; late[n] = np.argmax(abs(x)) / SR > .2
    tab[n] = [round(t, 4), round(len(x) / SR, 3)]; x = np.concatenate([x, np.zeros(int(SR * .08), 'f4')]); out.append(x); t += len(x) / SR
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '128k', OUT + 'pack.mp3'], input=np.concatenate(out).tobytes(), check=True)
lst = lambda T: json.dumps([dict(g=g, l=[dict(k=(q := x.split(' ', 1))[0], n=q[1], low=int(low[q[0]]), late=int(late[q[0]])) for x in l.split('|')]) for g, l in T], ensure_ascii=False)
open(OUT + 'list.js', 'w').write(f'export const LIST = {{ s: {lst(S)}, h: {lst(H)}, S: {lst(S2)}, H: {lst(H2)}, U: {lst(U)}, E: {lst(E)} }};\nexport const WHO = {json.dumps({k: [[C[i]['n'], C[i]['at']] for i in v.split()] for k, v in KIND.items()}, ensure_ascii=False)};\nexport const AT = {json.dumps(tab)};\n')
shutil.copy(HERE + '/index.html', OUT)
for a, d in (('site/font/sunflower-kr.woff2', 'font'), ('site/font/sunflower-la.woff2', 'font'), ('site/ui/sage.png', 'ui'), ('site/ui/honey.png', 'ui'), ('site/ui/grey.png', 'ui'), ('site/ui/sky.png', 'ui')): os.makedirs(OUT + d, exist_ok=True); shutil.copy(f'{ROOT}/{a}', OUT + d)
print(*[sum(l.count('|') + 1 for _, l in T) for T in (S, H, S2, H2, U, E)], '개', round(t, 1), '초', os.path.getsize(OUT + 'pack.mp3') // 1024, 'KB, 저음뿐:', [n for n in low if low[n]], '늦음:', [n for n in late if late[n]])
