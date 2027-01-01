// 게임 규칙 숫자와 이름표. 확률·스테이지 구성·방치 한도는 '방치형 게임 기획 데이터 테이블'을 따른다.
export const GRADES = { 1: { n: '커먼', c: '#9aa7a4', m: 1 }, 2: { n: '언커먼', c: '#4fb06a', m: 1.27 }, 3: { n: '레어', c: '#3f8fe0', m: 1.67 }, 4: { n: '유니크', c: '#f0a92a', m: 2.24 } };
// 등급 색(초록·파랑·금)과 겹치지 않는 세 속성: 짙은 빨강, 자청색, 늪색
export const ATTR = {
  red: { n: '잿불', c: '#d42a3c', l: [225, 40, 55], hx: '#a3152a' }, blue: { n: '서리', c: '#7d6bff', l: [112, 92, 255], hx: '#5340c4' }, green: { n: '이끼', c: '#7f9a3c', l: [120, 150, 55], hx: '#4b5f22' }
};
// 공격 방식: 피해, 초당 공격, 사거리(도트), 체력
/** 투사체가 나가는 높이(발밑에서 도트). 활은 가운데 손잡이, 낮게 든 둘은 따로 */
export const muzzle = (h) => h.c.st === 'bow' ? { winston: 4, colin: 5 }[h.id] ?? 7 : 11;
export const STYLES = {
  bow: { n: '연사', dmg: 0.8, rate: 1.4, rng: 112, hp: 9.2 }, rapid: { n: '속공', dmg: 0.64, rate: 2.2, rng: 19, hp: 11.8, melee: 1 }, heavy: { n: '저격', dmg: 2.7, rate: .48, rng: 124, hp: 9.2 },
  blast: { n: '폭발', dmg: 0.95, rate: .8, rng: 106, hp: 8.8, splash: 26 }, hex: { n: '주술', dmg: 0.8, rate: .7, rng: 106, hp: 9 }, brawl: { n: '근접', dmg: 1.3, rate: 1.1, rng: 21, hp: 17.5, melee: 1 }, aid: { n: '지원', dmg: 0.7, rate: 1, rng: 106, hp: 10.8 }
};
export const CLS = { warrior: ['전사', '#c0563c', 'emblem_warrior'], ranger: ['사수', '#5f8f3e', 'emblem_ranger'], assassin: ['암살자', '#6b4a8f', 'emblem_assassin'], gunner: ['포격수', '#d9822b', 'emblem_gunner'], hexer: ['주술사', '#3f7f86', 'emblem_hexer'], support: ['지원가', '#c9a227', 'emblem_support'] };
export const ORG = { north: ['북방 부족', '#a8432f', 'emblem_north'], knight: ['왕국 기사단', '#4a6fa8', 'emblem_knight'], tower: ['마탑', '#8a4fb5', 'emblem_tower'], grove: ['숲의 일족', '#3e8a50', 'emblem_grove'], lake: ['호수의 성역', '#3a8fb0', 'emblem_lake'], guild: ['황금 길드', '#9a7a3a', 'emblem_guild'] };
// 5인 편성용 시너지 (용병단 디펜스의 계열·출신을 2·3명 단계로 줄였다)
export const SYN = {
  warrior: [[2, '전사 공격력 +30%', { cd: .3 }], [3, '전사 공격력 +70%, 받는 피해 -15%', { cd: .7, guard: .15 }]],
  ranger: [[2, '보스 피해 +30%', { boss: .3 }], [3, '보스 피해 +75%', { boss: .75 }]],
  assassin: [[2, '치명 확률 +12%', { crit: .12 }], [3, '치명 확률 +20%, 치명 피해 +60%', { crit: .2, cdmg: .6 }]],
  gunner: [[2, '스킬 피해 +30%', { skill: .3 }], [3, '스킬 피해 +75%', { skill: .75 }]],
  hexer: [[2, '적이 받는 피해 +12%', { vuln: .12 }], [3, '적이 받는 피해 +28%', { vuln: .28 }]],
  support: [[2, '공격 속도 +15%', { rate: .15 }], [3, '공격 속도 +32%', { rate: .32 }]],
  north: [[2, '공격력 +18%', { atk: .18 }], [3, '공격력 +45%', { atk: .45 }]],
  knight: [[2, '체력 +35%', { hp: .35 }], [3, '체력 +80%, 받는 피해 -10%', { hp: .8, guard: .1 }]],
  tower: [[2, '재사용 시간 -12%', { cool: .12 }], [3, '재사용 시간 -25%', { cool: .25 }]],
  grove: [[2, '초당 체력 1.2% 회복', { regen: .012 }], [3, '초당 체력 2.5% 회복, 공격력 +20%', { regen: .025, atk: .2 }]],
  lake: [[2, '체력 +20%, 공격력 +10%', { hp: .2, atk: .1 }], [3, '체력 +45%, 공격력 +28%', { hp: .45, atk: .28 }]],
  guild: [[2, '골드 +30%', { gold: .3 }], [3, '골드 +80%, 강화석 +30%', { gold: .8, stone: .3 }]]
};
const P = (o) => ({ sat: 1.06, vig: .36, bloom: .55, tint: [1, 1, 1], ...o });
export const BIOMES = [
  P({ id: 'grass', n: '푸른 초원', mons: ['slime', 'mushroom', 'bat', 'goblin', 'boar', 'mandrake'], boss: 'b_slime', bn: '슬라임 대왕', amb: [1.02, 1, .96], rim: [1, .98, .8], pt: 'petal', pc: ['#ffffff', '#ffd0e0', '#fff3a8'], sh: .30 }),
  P({ id: 'desert', n: '노을 사막', mons: ['scorpion', 'cactus', 'beetle', 'mummy', 'goblin'], boss: 'b_bull', bn: '쇠뿔 족장 우르곤', amb: [1.02, .96, .90], rim: [1, .86, .55], pt: 'dust', pc: ['#ffe2a8', '#ffcf80'], sh: .32, heat: .0016 }),
  P({ id: 'autumn', n: '단풍 수도원', mons: ['mandrake', 'wolf', 'crow', 'boar', 'spider', 'mushroom'], boss: 'b_treant', bn: '천년 고목', amb: [1.0, .93, .88], rim: [1, .78, .5], pt: 'leaf', pc: ['#ff8a3a', '#ffbe4a', '#e2502c'], sh: .34 }),
  P({ id: 'snow', n: '오로라 설원', mons: ['frost', 'penguin', 'yeti', 'wolf'], boss: 'b_dragon', bn: '빙룡 글라키에스', amb: [.86, .93, 1.08], rim: [.75, .95, 1], pt: 'snow', pc: ['#ffffff', '#d8ecff'], sh: .26 }),
  P({ id: 'volcano', n: '잿불 화산', mons: ['imp', 'golem', 'flame', 'skeleton'], boss: 'b_lava', bn: '용암 군주', amb: [.92, .78, .74], rim: [1, .55, .28], pt: 'ember', pc: ['#ffb03a', '#ff6a2a'], sh: .36, heat: .0022, bloom: .8 }),
  P({ id: 'grave', n: '망자의 묘지', mons: ['ghost', 'wraith', 'skeleton', 'crow', 'spider', 'armor'], boss: 'b_lich', bn: '리치 왕', amb: [.72, .84, .98], rim: [.55, .95, .9], pt: 'fly', pc: ['#9affc8', '#7ad8ff'], sh: .34, bloom: .85, vig: .62 }),
  P({ id: 'sky', n: '천공 성소', mons: ['eye', 'frost', 'armor', 'bat', 'golem', 'hound'], boss: 'b_lion', bn: '구름사자 네펠로', amb: [.95, .93, .97], rim: [1, .95, 1], bloom: .36, pt: 'petal', pc: ['#ffc0dc', '#ffe2f0', '#ffffff'], sh: .26 }),
  P({ id: 'abyss', n: '심연의 균열', mons: ['void', 'eye', 'ghost', 'spider'], boss: 'b_abyss', bn: '심연의 군주', amb: [.86, .74, 1.04], rim: [.5, .35, .6], tint: [1.04, .95, 1.14], pt: 'fly', pc: ['#d08aff', '#8a7aff'], sh: .4, bloom: .6, vig: .7 }),
  P({ id: 'castle', wall: 1, n: '마왕의 성', mons: ['armor', 'imp', 'void', 'skeleton'], boss: 'b_demon', bn: '마왕 발가스', amb: [.90, .68, .84], rim: [1, .35, .45], tint: [1.06, .84, 1.06], pt: 'ember', pc: ['#ff4a5a', '#ff8a4a'], sh: .42, bloom: .95, vig: .7 })
];
export const MN = { slime: '새싹 슬라임', bat: '보라 박쥐', mushroom: '심술 버섯', goblin: '몽둥이 고블린', boar: '꼬마 멧돼지', mandrake: '성난 만드라고라', scorpion: '모래 전갈', cactus: '꽃선인장', mummy: '사막 미라', beetle: '청동 투구벌레', skeleton: '해골 병사', clockwork: '태엽 기사', wolf: '잿빛 늑대', imp: '불꽃 임프', golem: '바위 골렘', flame: '도깨비불', frost: '서리 요정', yeti: '새끼 설인', penguin: '고드름 기사', ghost: '떠도는 유령', wraith: '소복 귀신', crow: '두건 까마귀', spider: '보라 거미', eye: '날개 눈알', armor: '망령 갑옷', void: '공허 방울', hound: '대리석 수호견' };
export const FLY = { bat: 20, ghost: 8, wraith: 5, eye: 18, frost: 13, flame: 9, void: 7 }, HOP = { slime: 1, mandrake: 1, cactus: 1, mushroom: 1, penguin: 1 };
// 보스 특성: [이름, 설명]
export const TRAIT = { b_slime: ['분열', '체력이 줄면 새끼 슬라임을 소환합니다'], b_bull: ['출혈', '맞은 용병은 6초 동안 피를 흘립니다'], b_scorpion: ['맹독', '맞은 용병은 6초 동안 중독됩니다'], b_treant: ['재생', '계속 회복합니다. RUSH 중에는 멈춥니다'], b_dragon: ['빙결', '강공격에 맞으면 재사용 시간이 3초 늘어납니다'], b_lava: ['화염 지대', '가까이 선 용병이 불에 탑니다'], b_lich: ['소환', '해골 병사를 계속 부릅니다'], b_lion: ['보호막', 'RUSH에 부딪히면 깨집니다'], b_abyss: ['침묵', '용병 한 명의 스킬을 봉인합니다'], b_succubus: ['매혹', '용병 한 명의 스킬을 봉인합니다'], b_demon: ['광폭', '체력 40%부터 공격력이 1.7배가 됩니다'] };

export const BAL = { h0: 4.4, h: 1.22, a0: .75, a: 1.17, g: 1.215, f0: 12, f: 1.16, fk: 50, f2: 1.05, st: 1.27, ro: 1.0125, e: 2.6, e0: 8, e1: 28 }; // e 초반 일반 몬스터의 체력 배수: 한 방에 죽지 않게 첫 모집 뒤(1-3)부터 곱하고, e0 번째 칸부터 줄어 e1 에서 1. 앞의 두 칸은 1.5, f 명성이 스테이지마다 느는 배수, fk 번째 칸부터는 f2 (별이 곱해지는 힘이 적 체력 h 를 앞지르면 폭주한다). st 별 하나, ro 명부의 별 하나가 곱하는 힘
// ── 스테이지: 장마다 5칸, 5번째가 보스 ──
export const STG = {
  ch: (n) => Math.floor((n - 1) / 5) + 1, sub: (n) => (n - 1) % 5 + 1, boss: (n) => n % 5 === 0,
  bio: (n) => BIOMES[Math.floor((n - 1) / 5) % BIOMES.length], loop: (n) => Math.floor((n - 1) / 45),
  name: (n) => `${STG.ch(n)}-${STG.sub(n)}`,
  hp: (n) => BAL.h0 * BAL.h ** (n - 1), early: (n) => n < 3 ? 1.5 : 1 + (BAL.e - 1) * Math.min(1, Math.max(0, (BAL.e1 - n) / (BAL.e1 - BAL.e0))), atk: (n) => BAL.a0 * BAL.a ** (n - 1), gold: (n) => 5 * BAL.g ** (n - 1), exp: (n) => 4 * 1.09 ** (n - 1), stone: (n) => .5 + n * .07,
  count: (n, w) => 3 + w + Math.min(2, Math.floor(n / 12))
};
export const WAVES = 3, BOSS_TIME = 40;
// ── 돌격: 때린 횟수(콤보)를 모아 쓰면 용병 전원이 화면을 튕겨 다니며 들이받는다 ──
// need 단계별 콤보, dur 시간, dmg 한 번 부딪칠 때 공격력 배수, v 속도, top 튕기는 천장 높이, edge 되튕기기가 되는 왼쪽 폭
export const RAM = { need: [25, 60, 100], dur: [2.2, 2.8, 3.5], dmg: [1.6, 2.2, 3.6], v: [360, 410, 460], top: 78, edge: 64, more: .35, max: 2.5, keep: 3.5 };
// 피버: 게이지가 차면 잠시 공격 속도·골드·콤보가 오른다 (hit/ram/flip/skill 은 게이지가 차는 양)
export const FEVER = { dur: 9, rate: .6, gold: 2, hit: .0022, ram: .01, flip: .03, skill: .012 };
export const TRAIN = {
  atk: { n: '공격력', i: 'i/giant_sword', base: 8, g: 1.078, max: 1e9, txt: (l) => `×${fmt(trainPow(l), 2)}` },
  hp: { n: '체력', i: 'i/r_stone_heart', base: 8, g: 1.078, max: 1e9, txt: (l) => `×${fmt(trainPow(l), 2)}` },
  crit: { n: '치명 확률', i: 'i/eagle_scope', base: 150, g: 1.19, max: 90, txt: (l) => `${(5 + l * .5).toFixed(1)}%` },
  cdmg: { n: '치명 피해', i: 'i/whet', base: 110, g: 1.12, max: 300, txt: (l) => `${150 + l}%` },
  sc: { n: '초월 치명 확률', i: 'i/star_scope', base: 1e7, g: 1.4, max: 100, need: 30, txt: (l) => `${(l * .5).toFixed(1)}%` },
  sd: { n: '초월 치명 피해', i: 'i/rune_sword', base: 8e6, g: 1.38, max: 100, need: 30, txt: (l) => `×${(1.5 + l * .015).toFixed(2)}` },
  rate: { n: '공격 속도', i: 'i/gale_boots', base: 90, g: 1.15, max: 80, txt: (l) => `+${(l * .75).toFixed(1)}%` },
  skill: { n: '스킬 피해', i: 'i/mad_grimoire', base: 60, g: 1.095, max: 300, txt: (l) => `+${l}%` },
  gold: { n: '골드 획득', i: 'i/coin', base: 40, g: 1.115, max: 200, txt: (l) => `+${(l * 1.5).toFixed(1)}%` }
};
// 초월 치명: 치명타가 터졌을 때 한 번 더 굴린다. need 는 열리는 데 필요한 치명 확률 단계
export const MILE = 25; // 25단계마다 돌파 ×1.3
export const trainPow = (l) => ((1 + l * .09) * 1.7 ** Math.floor(l / MILE)) ** .5;
export const lvNeed = (l) => Math.floor(18 * 1.17 ** (l - 1) + l * 165);   // 165: 5분에 8레벨
export const starNeed = (s) => [0, 1, 2, 4, 7, 12, 20, 32, 50, 80][s] ?? 160;
export const starMul = (s) => BAL.st ** (s - 1);
/** 명부 보너스: 가진 용병 모두의 별을 더한 만큼 공격력과 체력에 곱한다. 출전하지 않는 용병도 뽑고 키울 값어치가 있다 */
export const rosterMul = (M) => BAL.ro ** Object.values(M).reduce((n, o) => n + o.s, 0);
export const MAX_STAR = 10;

// ── 대장간 (강화 상납의 강화 재미): 단계별 성공 확률, 실패하면 확률이 쌓인다 ──
export const GEAR = {
  weapon: { n: '용병단 무기', i: ['e_melee', 'e_melee_1', 'e_melee_2'], st: '공격력', per: 1.054 }, helmet: { n: '투구', i: ['e_helmet', 'e_helmet_1', 'e_helmet_2', 'e_helmet_3', 'e_helmet_4'], st: ['공격 속도', '체력'], per: 1.022 },
  armor: { n: '갑옷', i: ['e_armor', 'e_armor_1', 'e_armor_2'], st: '체력', per: 1.049 }, boots: { n: '장화', i: ['e_boots'], st: '골드', per: 1.055 },
  neck: { n: '목걸이', i: ['e_necklace', 'e_necklace_1', 'e_necklace_2'], st: '스킬 피해', per: 1.042 }, ring: { n: '반지', i: ['e_ring', 'e_ring_1', 'e_ring_2'], st: '치명 피해', per: 1.034 }
};
export const forgeRate = (p) => p < 3 ? 1 : p < 6 ? .85 : p < 9 ? .68 : p < 12 ? .5 : p < 15 ? .38 : p < 20 ? .27 : p < 25 ? .18 : .12;
export const forgeCost = (p) => Math.ceil(3 * 1.23 ** p + p * 2);
export const FORGE_PITY = .04;

// ── 원정 유물: 보스를 잡을 때마다 셋 중 하나 (환생하면 사라진다) ──
export const RELICS = {
  hero_sword: ['영웅의 검', '공격력 +25%', { atk: .25 }], war_drum: ['전쟁 북', '공격 속도 +10%', { rate: .1 }], hawk_eye: ['매의 눈', '치명 확률 +7%', { crit: .07 }], golden_grail: ['황금 성배', '골드 +35%', { gold: .35 }],
  mana_chalice: ['마나 성배', '재사용 시간 -9%', { cool: .09 }], stone_heart: ['돌심장', '체력 +35%', { hp: .35 }], royal_seal_box: ['왕실 인장함', '보스 피해 +35%', { boss: .35 }], star_dust: ['별가루', 'CHAIN 보너스 +15%', { chain: .15 }],
  assassin_mask: ['암살자 가면', '치명 피해 +45%', { cdmg: .45 }], gunner_keg: ['포격수 화약통', '스킬 피해 +35%', { skill: .35 }], hexer_doll: ['저주 인형', '적이 받는 피해 +12%', { vuln: .12 }], support_harp: ['축복의 하프', '초당 체력 1% 회복', { regen: .01 }],
  red_orb: ['붉은 보주', '붉은 용병 피해 +45%', { red: .45 }], blue_orb: ['푸른 보주', '푸른 용병 피해 +45%', { blue: .45 }], green_orb: ['초록 보주', '초록 용병 피해 +45%', { green: .45 }],
  lucky_coin: ['행운의 동전', '보물 고블린이 자주 나타납니다', { lucky: .35 }], north_horn: ['북방 뿔피리', '총공격 피해 +50%', { all: .5 }], lake_pearl: ['호수의 진주', '받는 피해 -10%', { guard: .1 }], anvil_charm: ['모루 부적', '강화석 +40%', { stone: .4 }], aegis: ['아이기스', '체력 +20%, 받는 피해 -6%', { hp: .2, guard: .06 }],
  // 문장: 넷째 값의 직업이나 소속 시너지만 두 배로. 지금 편성에 켜진 시너지의 것만 나온다(state.js 의 relicPool)
  ...Object.fromEntries(Object.entries({ ...CLS, ...ORG }).map(([k, [n]]) => ['syn_' + k, [n + '의 문장', '시너지 효과 +100%', {}, k]]))
};
export const relicImg = (k) => RELICS[k][3] ? 'i/emblem_' + RELICS[k][3] : 'i/r_' + k;
// ── 별자리 (환생 명성으로 여는 영구 성장) ──
// 열 갈래. 지금까지 별에 쓴 명성이 need 를 넘으면 열린다. 첫 갈래의 별은 이름이 옛 저장과 같아야 한다
const FIRST = [
  { id: 'atk', n: '검의 별', x: 50, y: 82, d: (l) => `공격력 ×${(1.162 ** l).toFixed(2)}`, c: (l) => Math.ceil(2 * 1.55 ** l), max: 40 },
  { id: 'gold', n: '황금 별', x: 24, y: 68, d: (l) => `골드 ×${(1.3 ** l).toFixed(2)}`, c: (l) => Math.ceil(2 * 1.5 ** l), max: 40, req: 'atk' },
  { id: 'hp', n: '방패 별', x: 77, y: 69, d: (l) => `체력 ×${(1.162 ** l).toFixed(2)}`, c: (l) => Math.ceil(2 * 1.5 ** l), max: 40, req: 'atk' },
  { id: 'start', n: '길잡이 별', x: 14, y: 45, d: (l) => `환생 뒤 ${1 + l * 5}번째 스테이지부터 시작합니다`, c: (l) => Math.ceil(5 * 1.8 ** l), max: 12, req: 'gold' },
  { id: 'chain', n: '연계의 별', x: 50, y: 52, d: (l) => `CHAIN 보너스 +${l * 10}%`, c: (l) => Math.ceil(4 * 1.6 ** l), max: 15, req: 'atk' },
  { id: 'idle', n: '모닥불 별', x: 85, y: 44, d: (l) => `방치 보상 +${l * 20}%`, c: (l) => Math.ceil(3 * 1.55 ** l), max: 20, req: 'hp' },
  { id: 'relic', n: '유물의 별', x: 32, y: 27, d: (l) => `시작할 때 유물 ${l}개를 받습니다`, c: (l) => Math.ceil(12 * 2.6 ** l), max: 5, req: 'chain' },
  { id: 'skill', n: '마도의 별', x: 68, y: 27, d: (l) => `스킬 피해 ×${(1.14 ** l).toFixed(2)}`, c: (l) => Math.ceil(6 * 1.6 ** l), max: 30, req: 'chain' },
  { id: 'luck', n: '왕관 별', x: 50, y: 10, d: (l) => `모집에서 유니크 확률 ${(2 + l * .25).toFixed(2)}%`, c: (l) => Math.ceil(20 * 2.2 ** l), max: 8, req: 'relic' }
];
export const TREES = [['용병단자리', 0, '#5a6ad0'], ['사냥꾼자리', 60, '#c0504a'], ['방패자리', 300, '#3f8fd0'], ['돌격자리', 1200, '#d8842a'], ['마도자리', 5000, '#8a4ad0'], ['상단자리', 2e4, '#c8a02a'], ['세빛자리', 8e4, '#3fa070'], ['폭풍자리', 3e5, '#3fb0c0'], ['용사냥자리', 1.2e6, '#b03a6a'], ['은하수자리', 5e6, '#8f9ae0']].map(([n, need, c]) => ({ n, need, c }));
const STX = { chain: (v) => `CHAIN 보너스 +${pc(v)}`, lucky: (v) => `황금 고블린이 ${pc(v)} 더 자주 나타납니다`, red: (v) => `붉은 용병 피해 +${pc(v)}`, blue: (v) => `푸른 용병 피해 +${pc(v)}`, green: (v) => `초록 용병 피해 +${pc(v)}` }, POW = { atk: '공격력', hp: '체력', gold: '골드', skill: '스킬 피해' };
// [이름, 효과, 한 단계, 최대, x, y, 앞 별]. 효과 앞의 * 는 단계마다 곱하는 것. 값은 갈래의 need 에서 나온다: 뿌리는 싸고 갈수록 비싸다
const MORE = [
  [['매의 별', 'crit', .01, 20, 50, 84], ['화살촉 별', 'cdmg', .04, 30, 30, 66, 0], ['발자국 별', 'first', .05, 15, 72, 68, 0], ['올가미 별', 'low', .05, 15, 84, 46, 2], ['사냥 별', '*atk', 1.072, 30, 50, 48, 0], ['깃털 별', 'sc', .01, 15, 20, 42, 1], ['달밤 별', 'sd', .03, 20, 38, 20, 5]],
  [['성문 별', '*hp', 1.095, 30, 50, 82], ['강철 별', 'guard', .01, 15, 22, 72, 0], ['가시 별', 'thorn', .1, 15, 78, 72, 0], ['샘물 별', 'regen', .002, 10, 18, 42, 1], ['성배 별', 'leech', .004, 10, 82, 42, 2], ['깃발 별', 'weak', .01, 15, 50, 52, 0], ['불씨 별', 'revive', .08, 5, 50, 18, 5]],
  [['뿔피리 별', 'ramx', .04, 25, 18, 80], ['박차 별', 'rate', .01, 20, 38, 66, 0], ['북소리 별', 'chain', .06, 15, 60, 74, 1], ['선봉 별', '*atk', 1.072, 30, 52, 46, 1], ['함성 별', 'all', .05, 25, 80, 56, 3], ['열기 별', 'fevx', .04, 15, 32, 30, 3], ['유성 별', 'ramx', .075, 20, 74, 22, 4]],
  [['촛불 별', '*skill', 1.072, 30, 50, 82], ['모래시계 별', 'cool', .01, 15, 28, 70, 0], ['두루마리 별', 'start', .06, 10, 72, 70, 0], ['저주 별', 'vuln', .01, 15, 20, 44, 1], ['독 별', 'dotx', .03, 15, 80, 44, 2], ['수정 별', 'skill', .04, 25, 50, 40, 0], ['심안 별', 'crit', .01, 15, 50, 14, 5]],
  [['금고 별', '*gold', 1.2, 40, 26, 80], ['저울 별', 'stone', .1, 25, 64, 82, 0], ['등짐 별', '*hp', 1.072, 30, 84, 60, 1], ['동전 별', 'lucky', .06, 10, 22, 50, 0], ['장부 별', 'gold', .15, 25, 52, 56, 0], ['금실 별', '*atk', 1.072, 30, 66, 30, 4], ['보물 별', 'stone', .2, 15, 34, 20, 3]],
  [['새벽 별', '*atk', 1.086, 30, 50, 60], ['붉은 별', 'red', .04, 30, 50, 82, 0], ['푸른 별', 'blue', .04, 30, 20, 44, 0], ['초록 별', 'green', .04, 30, 80, 44, 0], ['노을 별', 'boss', .03, 20, 80, 76, 1], ['물결 별', 'hp', .05, 20, 24, 18, 2], ['새싹 별', 'skill', .04, 20, 76, 18, 3]],
  [['바람 별', 'rate', .01, 25, 20, 84], ['번개 별', 'dbl', .01, 15, 46, 70, 0], ['천둥 별', 'stunp', .01, 10, 24, 52, 0], ['회오리 별', '*atk', 1.086, 30, 66, 52, 1], ['먹구름 별', 'weak', .01, 15, 40, 34, 2], ['번쩍 별', 'cdmg', .05, 30, 84, 32, 3], ['태풍 별', 'dbl', .015, 10, 62, 14, 5]],
  [['비늘 별', 'boss', .04, 30, 50, 82], ['송곳니 별', 'sd', .04, 25, 26, 70, 0], ['창끝 별', '*atk', 1.095, 30, 74, 70, 0], ['용혈 별', 'leech', .004, 10, 16, 44, 1], ['심장 별', '*hp', 1.095, 30, 84, 44, 2], ['역린 별', 'low', .06, 20, 50, 48, 0], ['용의 눈', 'sc', .012, 15, 50, 16, 5]],
  [['첫 별', '*atk', 1.118, 40, 12, 80], ['잔별', '*hp', 1.118, 40, 34, 68, 0], ['꼬리별', '*gold', 1.25, 40, 28, 40, 1], ['큰 별', '*skill', 1.095, 40, 56, 54, 1], ['쌍둥이별', 'all', .075, 30, 60, 26, 3], ['떠돌이별', 'boss', .05, 30, 80, 42, 3], ['마지막 별', 'vuln', .015, 20, 88, 14, 5]]
];
export const STARS = [...FIRST.map((n) => ({ ...n, t: 0 })), ...MORE.flatMap((T, k) => T.map(([n, e, v, max, x, y, q], i) => {
  const t = k + 1, key = e.replace('*', ''), pow = e !== key, c0 = Math.max(6, TREES[t].need / 14) * (1 + (q == null ? 0 : .6) + i * .12), up = pow ? 1.5 : max < 12 ? 1.9 : max < 18 ? 1.6 : 1.42;
  return { id: `${t}${'abcdefg'[i]}`, t, n, x, y, max, k: key, pow, v, req: q == null ? undefined : `${t}${'abcdefg'[q]}`, d: (l) => pow ? `${POW[key]} ×${(v ** l).toFixed(2)}` : (FXT[key] || STX[key])(v * l), c: (l) => Math.ceil(c0 * up ** l) };
}))];
/** 지금까지 별에 쓴 명성. 저장하지 않고 별의 단계에서 센다 */
export const starSpent = (s) => STARS.reduce((a, n) => { for (let l = 0; l < (s[n.id] || 0); l++) a += n.c(l); return a; }, 0);
export const treesOpen = (s) => { const f = starSpent(s); return TREES.filter((t) => f >= t.need).length; };
export const fameFor = (n) => n < 15 ? 0 : Math.floor(BAL.f0 * BAL.f ** (Math.min(n, BAL.fk) - 15) * BAL.f2 ** Math.max(0, n - BAL.fk));
// 출석: 이레치 다이아. 하루를 걸러도 이어서 센다
export const DAILY = [300, 300, 500, 300, 500, 500, 2700];
// 광고 보상: 하루 횟수. 광고 제거 상품이 있으면 광고 없이 바로 받는다
export const AD = { gem: 3, quick: 2, idle: 3 }, AD_GEM = 100, NOAD_WON = 9900;
// ── 모집: 기획표 07_Gacha 의 확률(2/18/80)과 비용 ──
export const GACHA = { one: 300, ten: 2700, first: 1350, u: .02, r: .18, pity: 200 };
export const IDLE_MAX = 12 * 3600; // 기획표 06_IdleReward 기본 12시간
export const START = ['helga', 'colin', 'stein'];
/** 편성 자리: 4, 5, 6번째는 이 스테이지의 보스를 잡으면 열린다 */
export const SLOTS = [10, 25, 40];
// ── 길잡이 임무 ──
/** 2026-12-30에 앞쪽 임무의 순서를 바꾸기 전 저장의 번호 → 지금 번호. 14번부터는 그대로 */
export const QOLD = [0, 3, 4, 5, 6, 7, 8, 9, 9, 10, 11, 12, 13, 14];
/** 처음에는 숨겨 두는 것: 이 스테이지를 돌파하면 열린다. quick 은 보물 상자. opt(AUTO와 배속)는 첫 임무로 스킬을 눌러 본 뒤 */
export const GATE = { opt: 0, merc: 2, gacha: 2, forge: 5, quick: 5, trip: 10 };
export const QUESTS = [
  ['skill', 3, '스킬을 직접 3번 쓰세요', { gem: 100 }], ['train', 5, '훈련을 5번 하세요', { gem: 100 }], ['ram', 1, 'RUSH 버튼을 누르세요', { gem: 200 }], ['flip', 1, '빛날 때 눌러 더 세게 튕기세요', { gem: 100 }], ['stage', 2, '1-3까지 가세요', { gem: 1200 }],
  ['pull', 10, '10회 모집을 하세요', { gem: 200 }], ['field', 1, '새 용병을 출전시키세요', { gem: 100 }], ['all', 2, '스킬을 이어 총공격 2번 하세요', { gem: 200 }], ['stage', 5, '슬라임 대왕을 잡으세요', { gem: 300, stone: 30 }], ['forge', 3, '대장간에서 3번 강화하세요', { stone: 40 }],
  ['train', 60, '훈련을 60번 하세요', { gem: 150 }], ['stage', 10, '쇠뿔 족장 우르곤을 잡으세요', { gem: 300, stone: 60 }], ['party', 4, '용병 4명을 편성하세요', { gem: 150 }], ['goblin', 1, '보물 고블린을 잡으세요', { gem: 200 }],
  ['star', 1, '용병의 별을 올리세요', { gem: 200 }], ['stage', 15, '천년 고목을 잡으세요', { gem: 500, stone: 100 }], ['forgelv', 7, '장비를 +7까지 강화하세요', { gem: 300 }],
  ['kill', 500, '몬스터 500마리를 잡으세요', { gem: 300 }], ['stage', 20, '빙룡 글라키에스를 잡으세요', { gem: 500, stone: 200 }], ['chain', 4, '4 CHAIN을 이으세요', { gem: 300 }], ['rebirth', 1, '환생을 하세요', { gem: 1000 }],
  ['stage', 25, '용암 군주를 잡으세요', { gem: 600, stone: 300 }], ['party', 5, '용병 5명을 편성하세요', { gem: 150 }], ['pull', 60, '용병 60명을 모집하세요', { gem: 600 }], ['forgelv', 12, '장비를 +12까지 강화하세요', { gem: 500 }], ['stage', 30, '리치 왕을 잡으세요', { gem: 800, stone: 500 }],
  ['stage', 35, '구름사자 네펠로를 잡으세요', { gem: 1000 }], ['stage', 40, '심연의 군주를 잡으세요', { gem: 1200 }], ['party', 6, '용병 6명을 편성하세요', { gem: 300 }], ['stage', 45, '마왕 발가스를 잡으세요', { gem: 3000 }]
];
/** 길잡이 임무를 다 마친 뒤 차례로 되풀이하는 임무. 받은 때부터 센다. 언제든 할 수 있는 것만(스테이지나 별 승급은 막히면 줄이 멈춘다) */
export const QLOOP = [
  ['kill', 500, '몬스터 500마리를 잡으세요', { gem: 100 }], ['all', 10, '총공격을 10번 하세요', { gem: 120 }], ['forge', 15, '대장간에서 15번 강화하세요', { stone: 120 }], ['ram', 10, 'RUSH를 10번 쓰세요', { gem: 100 }],
  ['goblin', 2, '보물 고블린을 2번 잡으세요', { gem: 120 }], ['flip', 15, 'RUSH 중 15번 튕기세요', { gem: 100 }], ['job', 3, '길드 의뢰를 3번 마치세요', { gem: 120 }]
];
const U = ['', '만', '억', '조', '경', '해', '자', '양', '구', '간', '정', '재', '극'];
export function fmt(n, d = 0) {
  if (!isFinite(n)) return '∞'; if (n < 0) return '-' + fmt(-n, d); if (n < 1e4) return d && n < 100 ? (+n.toFixed(d)).toString() : Math.floor(n).toString();
  let i = 0; while (n >= 1e4 && i < U.length - 1) { n /= 1e4; i++; }
  if (n >= 1e4) return n.toExponential(1).replace('+', ''); return +(n >= 1000 ? Math.floor(n) : n >= 100 ? n.toFixed(1) : n.toFixed(2)) + U[i];
}
export const AURA = (t) => { const a = {}; if (!t) return a; if (t.aura) { if (t.aura.dmg) a.atk = t.aura.dmg * 1.3; if (t.aura.rate) a.rate = t.aura.rate * 1.2; if (t.aura.range) a.crit = t.aura.range; } if (t.bounty) a.gold = t.bounty; return a; };
/** 스킬을 쓰고 나서 피해가 들어가기까지(초). 적지 않은 스킬은 .34. */
// 스킬 소리의 종류: 용병(스킬 id 앞부분). 소리는 audio.js 의 cast, castHit
export const SKILL_KIND = {
  fire: 'helga siri greta elva aidan isolde ragnar kaira bjorn',
  boom: 'bridget oscar verona cecilia winston',
  ice: 'ingrid nora stein solveig olaf emma',
  water: 'liv haakon william theodore arthur',
  rock: 'gareth atle thorn',
  wind: 'celeste marit ivar',
  leaf: 'freya oberon elias rowena halvard',
  cut: 'karsten leo ulf brynhild lucy sigurd nix',
  arrow: 'bern sigrid colin elin',
  shot: 'jonathan kristin fergus richard',
  hex: 'aud gilbert edda asta leif ylva',
  rush: 'einar thorsten henrik adel',
  aid: 'claire rosalind agnes eleanor vivian thea gwen freydis serena'
};
export const kindOf = Object.fromEntries(Object.entries(SKILL_KIND).flatMap(([k, v]) => v.split(' ').map((i) => [i, k])));
export const SKILL_HIT = { asta_3: 0.77, aud_3: 0.56, bridget_3: 0.36, edda_3: 0.39, eleanor_3: 0.7, elias_3: 0.39, fergus_3: 0.78, freya_3: 0.77, gareth_3: 0.77, gilbert_3: 0.66, haakon_3: 0.35, halvard_3: 0.5, isolde_3: 0.36, ivar_3: 0.43, karsten_3: 0.36, oberon_3: 0.7, olaf_3: 0.4, ragnar_3: 0.72, siri_3: 0.48, solveig_3: 0.5, theodore_3: 0.35, verona_3: 0.36 };
/** 전투력처럼 100만까지는 줄이지 않고 다 적는 숫자 */
export const full = (n) => n < 1e6 ? Math.floor(n).toLocaleString('en-US') : fmt(n);

// ══ 원정: 던전, 콜로세움, 탑, 길드 의뢰 ══
// e 는 본편 몇 번째 칸만큼 센가. wall 은 막힌 방이라 벽이 바닥과 같은 속도로 흐른다
export const DUN = [
  P({ id: 'dungeon1', wall: 1, n: '가라앉은 감옥', mons: ['skeleton', 'armor', 'ghost', 'spider'], boss: 'b_lich', bn: '옥지기 리치', amb: [.8, .92, 1], rim: [.5, .95, 1], pt: 'fly', pc: ['#7ae8ff', '#4aa8c0'], sh: .4, bloom: .8, vig: .72 }),
  P({ id: 'dungeon2', wall: 1, n: '뼈무덤 지하묘', mons: ['skeleton', 'mummy', 'ghost', 'bat'], boss: 'b_scorpion', bn: '묘혈의 전갈', amb: [.96, .86, .74], rim: [1, .75, .4], pt: 'dust', pc: ['#c8a878', '#8a7050'], sh: .4, bloom: .8, vig: .72 }),
  P({ id: 'dungeon3', wall: 1, n: '독안개 하수도', mons: ['slime', 'mushroom', 'spider', 'bat'], boss: 'b_slime', bn: '하수도를 메운 것', amb: [.84, .96, .72], rim: [.7, 1, .4], pt: 'fly', pc: ['#b8e84a', '#7aa83a'], sh: .4, bloom: .8, vig: .7 }),
  P({ id: 'dungeon4', wall: 1, n: '핏빛 용광로', mons: ['imp', 'flame', 'golem', 'armor'], boss: 'b_lava', bn: '용광로의 심장', amb: [1, .76, .72], rim: [1, .4, .25], pt: 'ember', pc: ['#ff6a3a', '#c0302a'], sh: .42, heat: .0014, bloom: .85, vig: .72 }),
  P({ id: 'dungeon5', wall: 1, n: '금지된 제단', mons: ['void', 'eye', 'ghost', 'imp'], boss: 'b_succubus', bn: '제단의 서큐버스', amb: [.86, .76, 1.04], rim: [.7, .4, 1], pt: 'fly', pc: ['#c07aff', '#7a4ae0'], sh: .42, bloom: .8, vig: .74 })
];
export const ARENA = P({ id: 'arena', wall: 1, n: '콜로세움', mons: ['armor', 'goblin', 'wolf', 'boar', 'golem', 'skeleton'], amb: [1.02, .98, .92], rim: [1, .88, .6], pt: 'dust', pc: ['#ffe2a8', '#ffcf80'], sh: .32 });
export const TOWER = ['red', 'blue', 'green'].map((ban, i) => P({ ...DUN[[3, 0, 2][i]], ban, n: ['잿불의 탑', '서리의 탑', '이끼의 탑'][i], mons: [['imp', 'flame', 'beetle', 'golem'], ['frost', 'penguin', 'ghost', 'armor'], ['mandrake', 'mushroom', 'spider', 'slime']][i], boss: ['b_demon', 'b_dragon', 'b_treant'][i], bn: ['불타는 문지기', '얼어붙은 문지기', '뿌리내린 문지기'][i] }));
export const OPEN = { dun: 20, col: 15, tow: 15, guild: 10 };   // 이 칸의 보스를 잡으면 열린다
export const dunE = (f) => 16 + f * 4, colE = (r) => 8 + r * 2, towE = (f) => 10 + f * 3;
export const COL_MAX = 50, TOW_MAX = 30;
export const colGem = (r) => 20 + r * 4 + (r % 10 ? 0 : 300);
export const towMat = (f) => (3 + f) * (f % 5 ? 1 : 2);
/** 월요일 0시(기기 시각)에 하나씩 오르는 주 번호 */
export const weekNo = (t = Date.now()) => Math.floor(((t - new Date(t).getTimezoneOffset() * 6e4) / 864e5 + 3) / 7);
const mix = (a) => { a = Math.imul(a ^ a >>> 15, 0x2c1b3c6d); a = Math.imul(a ^ a >>> 12, 0x297a2d39); return (a ^ a >>> 15) >>> 0; };
/** 콜로세움 보스와 약점. 약점은 다섯 판마다 바뀐다 */
export const colFoe = (r, w) => { const b = Math.floor((r - 1) / 5), S = Object.keys(SYN), k = mix(w * 977 + 5) % S.length; return { ...BIOMES[(r - 1 + mix(w * 31 + 7)) % BIOMES.length], weak: S[(k + b * 5) % S.length] }; };
export const WEAK = [1, 2, 3];   // 약점 시너지가 없을 때, 2명, 3명일 때 보스가 받는 피해 배수
export const PAIR = [['weapon', 'helmet'], ['armor', 'boots'], ['neck', 'ring']], MAT = ['벼림쇠', '비늘가죽', '마력 결정'];
export const pairOf = (k) => PAIR.findIndex((p) => p.includes(k));
/** 이번 주에 탑 i 가 주는 재료 번호 */
export const towPair = (i, w) => [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]][mix(w * 13 + 3) % 6][i];

// ── 장비 60종: 칸마다 10종. 앞의 다섯은 던전 다섯 곳에서 하나씩, 뒤의 다섯은 어디서나 나온다 ──
export const ITEM_G = [2, 2, 3, 3, 4, 1, 1, 3, 4, 4];
export const ITEMS = {
  weapon: [['간수의 녹슨 도살칼', { atk: .25, low: .2 }], ['뼈마디 단검', { rate: .1, crit: .06 }], ['독니 곡도', { atk: .25, dotx: .9 }], ['잿불 망치', { atk: .4, stunp: .06 }], ['속삭이는 수정 지팡이', { skill: .7, cool: .08 }], ['사슬 철퇴', { atk: .18 }], ['해골 지팡이', { skill: .2 }], ['서릿날 장검', { atk: .3, first: .4 }], ['황금갈기 도끼', { atk: .4, boss: .45 }], ['검은 초승달 낫', { sc: .08, sd: .6 }]],
  helmet: [['간수의 철가면', { hp: .2, guard: .05 }], ['해골 투구', { hp: .2, crit: .06 }], ['역병 부리 가면', { dotx: .6, regen: .008 }], ['불뿔 투구', { ramx: .5, rate: .08 }], ['외눈 두건', { cool: .12, start: .4 }], ['둥근 철모', { hp: .15 }], ['사슴뿔 머리쓰개', { regen: .006 }], ['서리 날개 투구', { rate: .14, weak: .06 }], ['황금갈기 투구', { hp: .6, revive: .3 }], ['핏빛 눈구멍 투구', { crit: .1, sd: .5 }]],
  armor: [['사슬 감은 조끼', { guard: .06, thorn: .4 }], ['갈비뼈 갑옷', { hp: .3, leech: .02 }], ['이끼비늘 갑옷', { hp: .25, regen: .012 }], ['용광로 앞치마', { atk: .2, guard: .08 }], ['의식의 로브', { skill: .4, hp: .4 }], ['징 박은 가죽옷', { hp: .15 }], ['돌거인 흉갑', { guard: .04 }], ['얼음 수정 흉갑', { hp: .35, weak: .1 }], ['황금갈기 흉갑', { hp: .7, guard: .08 }], ['가시 흑갑', { atk: .35, thorn: 1.2 }]],
  boots: [['끊어진 족쇄 장화', { rate: .08, start: .2 }], ['뼈 각반', { rate: .06, crit: .04 }], ['하수도 장화', { gold: .5, regen: .006 }], ['잉걸불 장화', { ramx: .6, atk: .2 }], ['뾰족코 마법 신발', { cool: .1, skill: .35 }], ['여행자 장화', { gold: .2 }], ['돌장화', { hp: .15 }], ['서리 장화', { rate: .12, weak: .06 }], ['황금 날개 장화', { gold: 1, rate: .14 }], ['가시 장화', { dbl: .12, thorn: .5 }]],
  neck: [['감옥 열쇠 목걸이', { stone: .3, start: .2 }], ['이빨 목걸이', { atk: .15, low: .2 }], ['독병 목걸이', { skill: .2, dotx: .9 }], ['잉걸 루비 목걸이', { skill: .4, fevx: .2 }], ['보라 눈 부적', { vuln: .1, cool: .08 }], ['나무 구슬 목걸이', { skill: .12 }], ['은화 목걸이', { gold: .2 }], ['눈물 수정 목걸이', { cool: .1, hp: .25 }], ['해무늬 목걸이', { fevx: .4, all: .8 }], ['붉은 눈 해골 목걸이', { leech: .04, sc: .06 }]],
  ring: [['쇠고랑 반지', { guard: .04, boss: .15 }], ['해골 반지', { low: .35 }], ['뱀 반지', { crit: .05, dotx: .75 }], ['불씨 반지', { cdmg: .5, ramx: .3 }], ['엿보는 눈 반지', { crit: .06, sc: .06 }], ['구리 반지', { cdmg: .15 }], ['돌무늬 반지', { boss: .1 }], ['서리 보석 반지', { cdmg: .4, first: .4 }], ['황금갈기 반지', { boss: .5, gold: .5 }], ['가시 반지', { dbl: .12, sd: .5 }]]
};
const pc = (v) => +(v * 100).toFixed(1) + '%';
export const FXT = {
  atk: (v) => `공격력 +${pc(v)}`, hp: (v) => `체력 +${pc(v)}`, rate: (v) => `공격 속도 +${pc(v)}`, crit: (v) => `치명 확률 +${pc(v)}`, cdmg: (v) => `치명 피해 +${pc(v)}`, sc: (v) => `초월 치명 확률 +${pc(v)}`, sd: (v) => `초월 치명 피해 +${pc(v)}`, skill: (v) => `스킬 피해 +${pc(v)}`, cool: (v) => `재사용 시간 -${pc(v)}`, boss: (v) => `보스 피해 +${pc(v)}`, gold: (v) => `골드 +${pc(v)}`, stone: (v) => `강화석 +${pc(v)}`, vuln: (v) => `적이 받는 피해 +${pc(v)}`, all: (v) => `총공격 피해 +${pc(v)}`, guard: (v) => `받는 피해 -${pc(v)}`, regen: (v) => `초당 체력 ${pc(v)} 회복`,
  low: (v) => `체력 30% 이하인 적에게 피해 +${pc(v)}`, first: (v) => `체력이 가득 찬 적에게 피해 +${pc(v)}`, dotx: (v) => `기본 공격이 3초 동안 초당 공격력 ${pc(v)} 피해를 줍니다`, stunp: (v) => `기본 공격이 ${pc(v)} 확률로 1초 기절시킵니다`, dbl: (v) => `기본 공격이 ${pc(v)} 확률로 한 번 더 맞습니다`, ramx: (v) => `RUSH 피해 +${pc(v)}`, start: (v) => `전투 시작 때 재사용 시간을 ${pc(v)} 채웁니다`, weak: (v) => `적 공격력 -${pc(v)}`, revive: (v) => `전투마다 한 번, 쓰러질 때 체력 ${pc(v)}로 버팁니다`, thorn: (v) => `맞으면 때린 적에게 공격력 ${pc(v)} 피해를 줍니다`, leech: (v) => `적 처치 때 모두 체력을 ${pc(v)} 회복합니다`, fevx: (v) => `FEVER 시간 +${pc(v)}`
};
export const ITEM_MAX = 20, itemCost = (l) => Math.ceil(5 * 1.2 ** l), itemMul = (l) => 1 + l * .05;
/** 던전 f층이 떨구는 장비 [칸, 번호]. 깊을수록 높은 등급이 잘 나온다 */
export function rollItem(f, R = Math.random) {
  const own = (f - 1) % 5, l = [own, own, 5, 6, 7, 8, 9].map((i) => [i, [0, 6, 5, 2 + f * .12, .5 + f * .08][ITEM_G[i]]]); let r = R() * l.reduce((a, q) => a + q[1], 0), i = own; for (const q of l) if ((r -= q[1]) <= 0) { i = q[0]; break; }
  const K = Object.keys(ITEMS); return [K[Math.floor(R() * K.length)], i];
}

// ── 길드 의뢰: [이름 둘], 걸리는 시간(시간), 다이아. 번호가 의뢰 레벨 ──
export const JOBS = [null, [['우물 청소', '밀밭 멧돼지 쫓기'], .5, 6], [['약초 캐기', '잃어버린 인장 찾기'], 1, 9], [['상단 호위', '국경 서신 전달'], 2, 15], [['산적 소굴 정찰', '등대 불침번'], 3, 21], [['폐광 수색', '귀족 연회 경호'], 4, 27], [['유령 저택 조사', '해적선 추적'], 5, 33], [['고대 지하도 측량', '봉인석 운반'], 6, 39], [['마탑 실험 보조', '사라진 마을 조사'], 8, 50], [['용 둥지 정찰', '심연의 문 감시'], 10, 62], [['용의 알 회수', '무너진 성채 탈환'], 12, 75]];
/** 의뢰 레벨마다 카드에 깔리는 배경 */
export const JOB_BG = [0, 'grass', 'autumn', 'desert', 'snow', 'dungeon2', 'grave', 'dungeon1', 'dungeon5', 'volcano', 'castle'];
export const JOB_MAX = 10, jobNeed = (L) => 3 + L * 3, jobSlots = (L) => L >= 8 ? 5 : L >= 4 ? 4 : 3, JOB_BONUS = 1.5, JOB_RUSH = 2;   // 바로 완료의 값: 받을 다이아의 배수(막 보냈을 때. 남은 시간만큼 준다). 1 아래면 보내고 끝내기를 되풀이해 다이아가 불어난다
/** 의뢰 레벨 L 에서 나오는 새 의뢰. L 이 오를수록 높은 레벨이 잘 나온다. n 명, 별 합 st, want 가 끼면 보상 1.5배 */
export function rollJob(L, R = Math.random) {
  const w = Array.from({ length: L }, (_, i) => (i + 1) ** (L / 5)); let r = R() * w.reduce((a, b) => a + b, 0), l = 1; for (; l < L && (r -= w[l - 1]) > 0; l++); const n = Math.min(4, 1 + Math.floor(R() * 1.5 + l / 3)), S = Object.keys(SYN);
  return { l, i: Math.floor(R() * 2), n, st: n + Math.floor((l - 1) * .9), want: S[Math.floor(R() * S.length)], t: 0, p: [] };
}
