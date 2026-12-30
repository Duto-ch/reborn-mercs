// 필드 소품 배치. 소품을 하나씩 흩뿌리지 않고, 거기 있을 이유가 있는 장면으로 묶는다.
// "이름 x 깊이 *개수 간격", 이름 앞 ~는 좌우 뒤집기. x는 장면 왼쪽에서 물건 가운데까지, 깊이 0~6은 클수록 앞.
// far 는 지평선 줄, near 는 용병 바로 뒷줄(자연물만). 두 줄은 흐르는 속도가 달라서 한 장면이 두 줄에 걸치면 안 된다.
// field 는 그 앞, 용병이 싸우는 곳부터 화면 맨 앞까지. 장면으로 나누지 않은 글 하나이고 깊이는 지평선에서 밑동까지의 도트(38부터)다. 예: field: 's_rock 300 60, ~s_log 700 96'
const SCENE = {
  grass: { far: [
    's_fence 20 0 *7 28, oak 80 3, s_bush_flower 30 4, s_sign 210 5, cart 264 3, s_barrel 300 4, s_wood 340 2', // 농장 길: 울타리 끝에 갈림길 표지와 수레, 나무통, 장작더미
    's_bush_berry 30 3, birch2 72 1, birch1 106 4, ~birch2 142 0, s_log 186 4, s_stump 246 2, s_stones 284 5', // 자작나무 숲 끝에 베어 넘긴 나무와 그루터기
    '~wall 31 0, wall 90 0, birch1 60 3, s_bush_berry 108 4, s_stones 152 5'], // 무너진 돌담, 굴러 나온 돌, 그 앞에 자란 나무(이음매를 가린다)
  near: ['s_rock 19 1, s_stones 50 5', 's_bush_flower 30 0', 's_grass 29 0, s_stones 72 4'] },
  desert: { far: [
    'column 13 0, wall 60 2, s_jar 36 6, column 107 0, s_pots 88 5, s_fallen 152 3, column 196 0', // 신전 터: 쓰러진 기둥, 담 밑에 묻힌 항아리
    'cactus 20 0, s_cactus 50 5, ~cactus 100 2, s_grass 74 3, s_rock 146 4, s_cactus 180 5', // 선인장밭
    's_stones 29 1, s_shrub 80 0, s_skull 112 5, ~s_grass 146 1'], // 마른 덤불 밑의 소뼈
  near: ['s_rock 28 0, s_cactus 66 4', 's_stones 29 0', 's_cactus 16 1, s_grass 46 3'] },
  autumn: { far: [
    'maple 55 0, s_leaves 48 5, shrine 108 3, s_bush_red 154 4, s_fence 196 0 *4 29', // 단풍나무 아래 길가 사당
    's_fence 20 0 *6 29, s_pumpkin 30 5, ~s_pumpkin 76 6, s_pumpkin 122 5, s_crate 164 5, oak 226 3', // 호박밭 끝에 거둔 사과 상자
    'birch 25 1, ~birch 62 3, birch 96 0, s_mushroom 42 6, s_log 142 4, s_grass 196 2', // 자작나무 숲과 버섯, 쓰러진 나무
    '~wall 31 0, wall 91 0, birch 60 3, s_bush_orange 136 3, s_stones 188 5'],
  near: ['s_bush_orange 30 0', 's_rock 29 0, s_leaves 84 5', 's_grass 28 0, s_stones 80 5'] },
  snow: { far: [
    'fir1 30 1, fir2 86 0, ~fir3 134 2, s_drift 56 6, s_stones 112 6', // 전나무 숲
    's_bush 12 5, s_fence 22 0 *6 28, snowman 92 5, s_sign 184 4, fir3 216 2', // 농가 울타리와 눈사람
    'ice 30 0, s_ice 66 4, s_shards 94 5, ~s_shards 6 5', // 얼음 수정
    '~wall 31 0, wall 91 0, fir1 62 3, s_stones 134 5, s_drift 104 5'],
  near: ['s_drift 19 0, s_stones 50 4', 's_rock 19 0, s_bush 50 3', 's_shrub 17 0, s_drift 42 5'] },
  volcano: { far: [
    'dead1 34 0, dead3 86 3, ~dead2 146 0, s_shrub 60 5, s_rock 116 5, s_log 200 4, s_stones 246 5', // 타 죽은 숲. 쓰러진 통나무에 불씨가 남았다
    'column 16 1, brazier 56 4, column 96 1, wall 142 0, s_stones 184 5', // 불 제단
    'pillar 30 0, s_ridge 66 3, s_obsidian 94 4, s_crystal 122 2', // 흑요석 바위
    'skull 30 2, s_ribs 74 4, s_ribs 98 4, s_stones 126 5'], // 거대한 짐승의 뼈
  near: ['s_rock 19 0, s_stones 50 4', 's_obsidian 18 0, s_ridge 50 3', 's_shrub 16 1, s_stones 42 5'] },
  grave: { far: [
    'fence 31 0 *4 54, s_tomb1 32 5, s_cross 74 4, s_tomb3 114 5, s_tomb2 152 6, s_crosses 190 5, lantern 236 2', // 울타리 친 묘역
    'urn 16 2, angel 62 1, urn 108 2, ~dead2 168 0', // 천사상
    'willow 40 0, s_mushroom 16 6, s_tomb1 92 4, s_tomb3 132 5',
    'column 16 0, wall 62 2, column 108 0, s_skulls 82 6, dead3 156 1, s_rock 202 4'], // 예배당 터
  near: ['s_rock 30 0', 's_mushroom 18 0, s_grass 60 4', 's_shrub 26 0, s_grass 72 4'] },
  sky: { rail: 's_balustrade', far: [ // 난간은 끊기지 않고 끝까지 이어진다. 나머지는 모두 그 앞(깊이 1부터)에 선다
    's_urn 14 1, s_bush_pink 56 5, s_urn 98 1, arch 161 1, s_bush_green 194 5, s_urn 224 1, s_bush_pink 266 5, s_urn 308 1', // 구름바다를 내려다보는 테라스
    'cherry 62 1, birch1 132 3, birch2 166 1, s_bush_pink 106 5, s_bush_green 22 5, s_grass 150 5', // 벚꽃 동산
    'column 17 1, wall 66 2, s_fallen 126 4, column 176 1, s_rock 214 4', // 유적: 부러진 기둥 옆에 쓰러진 윗동
    's_crystal 18 1, ~s_crystal 46 4, s_rock 89 3'],
  near: ['s_bush_green 18 0, s_bush_pink 46 4', 's_rock 28 0, s_stones 78 4', 's_grass 30 0, s_stones 76 5'] } };
const item = (id, k, flip, p, x, dy) => { if (!p) throw Error(`소품 없음: ${id}/${k}`); return { n: `p/${id}/${k}`, x, dy, flip, bx: flip ? -p[1] : p[1], b: p[2], sway: p[3], fr: p[4] }; };
/** 지평선에서 y 도트 아래 땅이 흐르는 속도. view.js 의 back 이 바닥 띠를 까는 순서와 같다 */
export function speed(M, y) { const g = M.bands.at(-1), h = g.h - 14, i = Math.floor((y - 5 - g.dy) / h); return i > 0 ? g.s + i * .25 : M.bands.filter((d) => d.dy <= y - 5).at(-1).s; }
export const lap = (s) => Math.round(1200 * s);   // 필드 소품의 한 바퀴. 속도가 달라도 같은 때에 돌아온다
export const field = (id, M, props) => (SCENE[id]?.field || '').split(',').filter(Boolean).map((t) => { const [k, x, y] = t.trim().split(/\s+/), f = k[0] === '~', n = f ? k.slice(1) : k, s = speed(M, +y); return { ...item(id, n, f, props[n], +x, +y), s, P: lap(s) }; });
/** 장면을 gap 만큼 띄워 한 줄로 잇는다. P 는 한 바퀴 길이 */
export function lay(id, row, props, gap) {
  if (!SCENE[id]) return { P: 1e6, list: [] };   // 던전과 경기장에는 소품이 없다
  const out = []; let P = 0;
  for (const sc of SCENE[id][row]) {
    let end = 0;
    for (const s of sc.split(',')) {
      const [name, x, dy, n = '*1', step = 0] = s.trim().split(/\s+/), flip = name[0] === '~', k = flip ? name.slice(1) : name, p = props[k];
      for (let i = 0; i < +n.slice(1); i++) { const at = +x + i * step; out.push(item(id, k, flip, p, P + at, +dy)); end = Math.max(end, at + p[0] / 2); }
    }
    P += Math.ceil(end) + gap;
  }
  const k = row === 'far' && SCENE[id].rail, p = props[k];
  if (k) { P = Math.ceil(P / p[0]) * p[0]; for (let x = 0; x < P; x += p[0]) out.unshift({ n: `p/${id}/${k}`, x: x + p[0] / 2, dy: 0, bx: p[1], b: p[2], sway: 0 }); }   // 한 바퀴 길이를 난간 폭의 배수로 맞춰 이음매가 없다
  return { P, list: out.sort((a, b) => a.dy - b.dy) };
}
