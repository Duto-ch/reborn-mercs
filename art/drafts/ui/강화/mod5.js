// 대장간 강화 연출 시안. 장비 그림은 칸(#fitem) 안의 도트 캔버스에, 불꽃과 망치는 대장간 카드 위에 겹친 캔버스에 그린다. 1칸 = 2px
// make(k, kind, lv, swap) → { dur, draw(t), end() }. draw 는 누른 뒤의 시각 t(초)만 보고 그린다. kind: ok 성공, ng 실패, up 다섯 단계째 성공. swap 은 수치를 바꾸는 함수(맞는 순간 한 번)
// 5차: 도구를 칸에 넣지 않는다. 칸이 작아 장비가 가려졌다. 성공과 실패는 칸 안쪽 48칸에서만 그린다(clip)
// a 장비가 직접 뛰고 돈다, b 칸이 아래부터 차오른다(숫자는 굴러 바뀜), c 장비 모양의 밝은 판이 겹겹이(금빛은 불꽃처럼 보여 연보라로) 모여 하나가 된다
const { PI, sin, cos, floor, round, min, max, abs, hypot } = Math, TAU = PI * 2, cl = (v, a = 0, b = 1) => min(b, max(a, v)), sg = (t, a, b) => cl((t - a) / (b - a));
const out = (k) => 1 - (1 - k) ** 3, inn = (k) => k * k * k, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, rnd = (i) => { const v = sin(i * 127.1 + 3.7) * 43758.5; return v - floor(v); };
const wob = (t, f = 26, d = 7) => t < 0 ? 0 : Math.exp(-t * d) * cos(t * f);                    // 맞은 뒤 출렁임 1 → 0
const B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], dit = (x, y, v) => v * 16 > B4[(y & 3) * 4 + (x & 3)] + .5;
const GOLD = ['#fffbe0', '#fff0a0', '#ffd23a', '#f59a22', '#b4521c'], HOT = ['#fffbe0', '#ffe27a', '#ff9a2a', '#e8481c', '#8a1f24'], BLUE = ['#f4fdff', '#a8ecff', '#4ab4ff', '#2a62e0', '#2a2a86'], VIO = ['#fbf0ff', '#d9b4ff', '#a56cf0', '#6a3cc0', '#3a2272'], GREY = ['#d8d4dc', '#a49eae', '#766f84', '#4c465c'], INK = '#2b1d2f';
export const load = () => 0;
export async function make(k, kind, swap) {
  const q = (s) => document.querySelector(s), card = q('.anv'), slot = q('#fitem'), img = slot.querySelector('img'), num = slot.querySelector('b'), btn = q('#fbtn'), box = (e) => e.getBoundingClientRect(), top = box(q('.gtabs')).top - 12;
  const W = 195, H = floor((box(btn).bottom + 10 - top) / 2), at = (e, fx = .5, fy = .5) => { const r = box(e); return [(r.x + r.width * fx) / 2, (r.y + r.height * fy - top) / 2]; };
  const mk = (w, h, css) => { const c = document.createElement('canvas'); c.width = w; c.height = h; c.style.cssText = `position:absolute;width:${w * 2}px;height:${h * 2}px;image-rendering:pixelated;pointer-events:none;${css}`; return c; };
  const IC = 96, BW = 400, bc = mk(BW, BW, 'left:50%;top:50%;margin:-400px'), ic = mk(IC, IC, 'left:50%;top:50%;margin:-96px'), fc = mk(W, H, `position:fixed;left:0;top:${top}px;z-index:50`); num.before(bc, ic); document.body.append(fc); img.style.visibility = 'hidden'; await img.decode();
  const ig = ic.getContext('2d'), fg = fc.getContext('2d'); let g = fg;
  const [X, Y] = at(slot).map(round), bg = bc.getContext('2d'); bg.setTransform(1, 0, 0, 1, BW / 2 - X, BW / 2 - Y); const [BX, BY] = at(btn), FL = at(q('.gauge'), .5, 0)[1] + 7, pityB = [...card.querySelectorAll('.kv b')].at(-1), [PX, PY] = at(pityB, .86);
  const N = img.naturalWidth, src = mk(N, N, ''), sc = 32 / N; src.getContext('2d').drawImage(img, 0, 0); const SD = src.getContext('2d').getImageData(0, 0, N, N).data;
  const OK = kind !== 'ng', UP = kind === 'up';
  const px = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(round(x), round(y), w, h); };
  // 장비 그림: 도트 칸을 거꾸로 짚어 옮기므로 눌리고 돌아도 칸이 깨지지 않는다. tint(가로, 세로, 밝기) 는 덧칠할 색이나 0
  const item = (dx, dy, sx, sy, r = 0, tint) => { ig.clearRect(0, 0, IC, IC); const c = cos(r), s = sin(r), E = 30, a = []; for (let j = -E; j < E; j++) for (let i = -E; i < E; i++) { const x = i + .5, y = j + .5, u = (x * c + y * s) / sx / sc + N / 2, v = (-x * s + y * c) / sy / sc + N / 2; if (u < 0 || v < 0 || u >= N || v >= N) continue; const o = (floor(v) * N + floor(u)) * 4; if (SD[o + 3] < 128) continue; const l = (SD[o] + SD[o + 1] * 1.4 + SD[o + 2] * .6) / 765; ig.fillStyle = (tint && tint(i, j, l)) || `rgb(${SD[o]},${SD[o + 1]},${SD[o + 2]})`; ig.fillRect(round(IC / 2 + dx) + i, round(IC / 2 + dy) + j, 1, 1); } };
  const heat = (v, P = HOT) => (i, j, l) => { const e = v * 1.5 - .25 + (j + 16) / 32 * .5 * (v < 1 ? 1 : 0) - .12; return e > 0 && dit(i + 64, j + 64, e) ? P[cl(floor((1 - l) * 2.6 + (1 - v) * 2.2), 0, 3)] : 0; };   // 아래부터 달아오른다
  const dull = (v) => (i, j, l) => dit(i + 64, j + 64, v) ? GREY[cl(floor((1 - l) * 4), 0, 3)] : 0, shine = (p, P = GOLD) => (i, j) => { const d = i + j * .7 - (p * 84 - 42); return abs(d) < 5 ? P[abs(d) < 2.5 ? 0 : 1] : 0; }, flat = (c) => () => c;
  const twk = (x, y, s, c = GOLD[0]) => { s = floor(s); if (s < 0) return; x = round(x); y = round(y); px(x - s, y, s * 2 + 1, 1, c); px(x, y - s, 1, s * 2 + 1, c); if (s > 2) px(x - 1, y - 1, 3, 3, c); };
  const ring = (x, y, r, w, c, sq = 1, v = 1) => { if (w < 1 || v <= 0) return; for (let j = floor(-r * sq - 1); j <= r * sq + 1; j++) for (let i = floor(-r - 1); i <= r + 1; i++) { const d = hypot(i, j / sq); if (d <= r && d > r - w && dit(i + 128, j + 128, v)) px(x + i, y + j, 1, 1, c); } };
  // 쇳불똥: 포물선으로 날다가 계기판 위에서 한 번 튄다. 날아가는 쪽으로 길쭉하다
  const spark = (x, y, t, n, P, v0 = 95, sd = 0) => { if (t < 0) return; const pos = (i, t) => { const a = -PI * (.06 + .88 * rnd(i + sd)), v = v0 * (.45 + .75 * rnd(i * 3 + sd)), G = 300; let vy = sin(a) * v, yy = vy * t + G / 2 * t * t, xx = cos(a) * v * t; const f = FL - y, th = (-vy + Math.sqrt(vy * vy + 2 * G * f)) / G; if (t > th) { const u = t - th, w = -(vy + G * th) * .34; yy = min(f, f + w * u + G / 2 * u * u); xx = cos(a) * v * (th + u * .5); } return [x + xx, y + yy]; }; for (let i = 0; i < n; i++) { const L = .3 + .5 * rnd(i * 7 + sd), q = t / L; if (q >= 1) continue; const [a, b] = pos(i, t), [c, d] = pos(i, max(0, t - .028)), m = max(1, round(max(abs(a - c), abs(b - d)))); for (let j = 0; j <= m; j++) px(a + (c - a) * j / m, b + (d - b) * j / m, 1, 1, P[min(4, floor(q * 3.4 + j / m * 1.6))]); if (q < .35 && i % 3 === 0) px(a, b, 2, 2, P[0]); } };
  // 대장장이 망치. (x, y) 는 쥔 손, r 은 머리가 향하는 각. 밝기는 왼쪽 위의 빛을 기준으로 면마다 끊는다
  // 휘두른 자국: 가운데가 굵고 끝이 뾰족한 초승달
  const shard = (x, y, r, z = 1) => { const S = ['..kkk..', '.kabck.', 'kabbcdk', 'kbbccdk', 'kbccddk', '.kcddk.', '..kkk..'], K = { k: '#33205e', a: '#fbf0ff', b: '#d9b4ff', c: '#a56cf0', d: '#6a3cc0' }, c = cos(r), s = sin(r), R = ceil5(4 * z); for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = round((i * c + j * s) / z) + 3, v = round((-i * s + j * c) / z) + 3, p = S[v] && S[v][u]; if (p && p !== '.') px(x + i, y + j, 1, 1, K[p]); } }, ceil5 = (v) => Math.ceil(v) + 1;
  const pop = (t, big = 1) => { const q = sg(t, 0, .3); num.style.scale = t < 0 ? 1 : 1 + 1.5 * big * (1 - back(q)) ; num.style.transformOrigin = '100% 100%'; num.style.color = t >= 0 && t < .1 ? '#fff' : ''; };
  // 실패하면 쌓인 기운의 수치만 튄다
  const pity = (u) => { pityB.style.scale = u < 0 ? 1 : 1 + .4 * (1 - back(sg(u, 0, .28))); pityB.style.transformOrigin = '100% 50%'; pityB.style.color = u > 0 && u < .35 ? '#d8571c' : ''; };
  const shake = (t, a) => { card.style.translate = t < 0 || t > .3 ? '' : `${round(sin(t * 95) * a * (1 - t / .3)) * 2}px ${round(cos(t * 78) * a * .7 * (1 - t / .3)) * 2}px`; };
  const wash = (v, c = '255,240,190') => { if (v > 0) { const r = box(card); g.fillStyle = `rgba(${c},${v})`; g.fillRect(round(r.x / 2) + 1, round((r.y - top) / 2) + 1, round(r.width / 2) - 2, round(r.height / 2) - 2); } };
  const press = (t) => { btn.style.scale = t < .07 ? '.96 .9' : t < .2 ? 1 + .05 * (1 - sg(t, .07, .2)) : ''; }; let did = 0; const turn = (t, T) => { if (t >= T + (OK ? 0 : .28) && !did) { did = 1; swap(); } };
  const dark = (v) => { if (v > 0) { bg.fillStyle = `rgba(24,12,34,${v})`; bg.fillRect(X - BW / 2, Y - BW / 2, BW, BW); bg.clearRect(X - 26, Y - 26, 52, 52); } };   // 카드만 어둡게. 장비 칸은 밝게 남긴다
  const HX = X + 31, HY = Y - 12, A0 = PI * 1.47, A1 = PI;                                         // 망치를 쥔 자리, 든 각, 때리는 각
  // ── 새로 그린 이펙트 ──
  const ASH = ['#e6e2ea', '#b8b2c2', '#8a8398', '#5f586e', '#443c52'], LEAF = ['#fffbe0', '#ffe27a', '#f0b030', '#c0741c'], STEEL = ['#ffffff', '#d4dcea', '#98a3ba', '#626a86', '#3d4060'], BRASS = ['#fff0a8', '#e8b048', '#b87a2c', '#7a4a24', '#4e2e22'], RED = ['#ffb0a0', '#e0483c', '#b02a34', '#741c30'];
  // 다섯 단계째에 칸을 넘는 것은 두 번 그린다: 칸 안은 장비 뒤에, 칸 밖은 카드와 계기판 위에(카드 가장자리에서 잘리지 않게)
  let TO = bg; const over = (f) => { f(); TO = fg; fg.save(); fg.beginPath(); fg.rect(0, 0, W, H); fg.rect(X - 26, Y - 26, 52, 52); fg.clip('evenodd'); f(); fg.restore(); TO = bg; };
  const st = (t) => floor(t * 15 + .01) / 15;                                                    // 손그림 박자
  // 한 겹: 그린 칸을 모았다가 둘레에 먹선을 두르고 한꺼번에 찍는다
  let Q; const set = (x, y, c) => Q.set(round(x) * 4096 + round(y), c), lay = (f, line = INK, to = fg) => { Q = new Map(); f(); const at = (p) => { const x = round(p / 4096); return [x, p - x * 4096]; }; g = to; if (line) { const e = new Set(); for (const p of Q.keys()) for (const d of [4096, -4096, 1, -1]) if (!Q.has(p + d)) e.add(p + d); for (const p of e) { const [x, y] = at(p); px(x, y, 1, 1, line); } } for (const [p, c] of Q) { const [x, y] = at(p); px(x, y, 1, 1, c); } g = fg; };
  const disc = (x, y, r, f) => { for (let j = floor(y - r); j <= y + r; j++) for (let i = floor(x - r); i <= x + r; i++) { const d = hypot(i - x, j - y); if (d <= r + .2) { const c = f((i - x) / max(r, 1), (j - y) / max(r, 1)); if (c) set(i, j, c); } } };
  // 눌린 공기: 맞은 자리에서 양옆으로 밀려나는 초승달 한 쌍
  const crescent = (u, x, y, R, P) => { if (u < 0 || u > .3) return; u = st(u); const k = out(u / .3), r = 9 + R * .5 * k, w = 6 * (1 - k) + .6; for (const s of [-1, 1]) lay(() => { for (let j = -r; j <= r; j++) for (let i = 0; i <= r + 1; i++) { const d = hypot(i, j), e = hypot(i + w, j); if (d <= r && e > r && abs(j) < r * .82) set(x + s * (i + R * .45 * k), y + j, P[i > r * .82 ? 0 : 1]); } }, null); };
  // 잎과 꽃잎: 밑동에서 a 쪽으로 뻗는 뾰족한 타원. 한쪽은 밝고 한쪽은 어둡다
  const leaf = (x, y, a, L, w, P) => { const c = cos(a), s = sin(a), R = Math.ceil(L) + 2; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = (i * c + j * s) / L, v = -i * s + j * c; if (u < 0 || u > 1) continue; const h = w * sin(PI * u ** .8) ** .9; if (abs(v) <= h) set(x + i, y + j, abs(v) < .6 && u < .75 ? P[2] : (v * (c >= 0 ? 1 : -1) < 0) ? P[u > .6 ? 0 : 1] : P[u > .6 ? 2 : 3]); } };
  // 월계수: 아래 가운데에서 양쪽으로 잎이 한 장씩 돋고, 빛이 훑고, 끝에는 한 장씩 떨어진다
  // 수정: 모난 기둥. 왼쪽 면은 밝고 오른쪽은 어둡고, 모서리에 흰 금이 선다
  const spike = (x, y, a, L, w, P) => { if (L < 2) return; const c = cos(a), s = sin(a), R = Math.ceil(L) + 2; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { const u = i * c + j * s, v = -i * s + j * c; if (u < 0 || u > L) continue; const tip = L - w * 1.9, h = u > tip ? w * (L - u) / (L - tip) : w * (.72 + .28 * u / tip); if (abs(v) > h) continue; const m = -w * .15; set(x + i, y + j, abs(v - m) < .55 ? P[0] : v < m ? (u > tip ? P[0] : P[1]) : u > tip ? P[2] : v > h - 1.3 ? P[4] : P[3]); } };
  // 깨진 조각: 세모난 파편이 돌며 떨어져 계기판 위에서 한 번 튄다
  const chips = (u, n, P, v0 = 80, sd = 0) => { if (u < 0 || u > .85) return; u = st(u); for (let i = 0; i < n; i++) { const a = -PI * (.08 + .84 * (i + .5) / n), v = v0 * (.5 + .7 * rnd(i * 3 + sd)), x0 = X + cos(a) * 12, y0 = Y + 4 - 14 * rnd(i + sd), G = 340, f = FL - 2 - y0; let vy = sin(a) * v, yy = vy * u + G / 2 * u * u; const th = (-vy + Math.sqrt(vy * vy + 2 * G * f)) / G, w = u - th; if (w > 0) yy = min(f, f - (vy + G * th) * .32 * w + G / 2 * w * w); const z = (2.2 + 2 * rnd(i * 7 + sd)) * (1 - sg(u, .5, .85)); if (z < 1) continue; lay(() => spike(x0 + cos(a) * v * u, y0 + yy, a + u * 9 * (i % 2 ? 1 : -1), z * 2, z * .8, P)); } };
  const glint = (u, x, y, n, P) => { for (let i = 0; i < n; i++) { const k = sg(u, i * .07, i * .07 + .3); if (k > 0 && k < 1) twk(x + (rnd(i + 3) - .5) * 44, y + (rnd(i * 5 + 1) - .5) * 40, 3.4 * sin(k * PI), P[0]); } };
  // 쇳가루: 짧은 은빛 금. 불꽃이 아니라 갈려 나온 가루라 빨리 식고 아래로 처진다
  // 칸 안쪽 테두리를 따라 아래 가운데에서 위로 만나는 빛
  const edge = (u, P = LEAF) => { if (u < 0 || u > .5) return; const h = out(sg(u, 0, .22)) * 88, e = inn(sg(u, .14, .5)) * 88; for (let q = floor(e); q < h; q++) { const [x, y] = q < 22 ? [q, 22] : q < 66 ? [22, 22 - (q - 22)] : [22 - (q - 66), -22]; for (const s of [-1, 1]) px(X + s * x, Y + y, 1, 1, P[h - q < 8 ? 0 : 1]); } };
  // 톱니바퀴: 이는 네모나고 테는 왼쪽 위가 밝다. 살 넷 사이는 뚫려 있다
  // 숫돌: 거친 돌바퀴. 쇠 축이 박혀 있고 도는 만큼 결이 흐른다
  // 훈장 리본: 주름 잡힌 천이 칸 둘레로 돌아가며 펴지고 두 갈래 꼬리가 내려온다
  // 장비 모양 안쪽인지. z 배로 키웠을 때
  const solid = (i, j, z) => { const u = floor((i + .5) / z / sc + N / 2), v = floor((j + .5) / z / sc + N / 2); return u >= 0 && v >= 0 && u < N && v < N && SD[(v * N + u) * 4 + 3] >= 128; };
  // 장비 모양을 통으로 칠한 판. 장비 뒤에 큰 것부터 깐다
  const aura = (x, y, z, c) => { const E = Math.ceil(17 * z); for (let j = -E; j <= E; j++) for (let i = -E; i <= E; i++) if (solid(i, j, z)) { TO.fillStyle = c; TO.fillRect(round(x) + i, round(y) + j, 1, 1); } };
  // 네모 테: 반지름 r, 굵기 w
  const box4 = (r, w, c, v = 1) => { r = round(r); for (let j = -r; j < r; j++) for (let i = -r; i < r; i++) if (max(abs(i + .5), abs(j + .5)) > r - w && dit(i + 128, j + 128, v)) px(X + i, Y + j, 1, 1, c); };
  const behind = (f) => { g = bg; f(); g = fg; };
  // 숫자가 계기판처럼 아래에서 굴러 올라온다
  const roll = (u) => { const h = 20, d = u < -.08 ? 0 : u < 0 ? -h * inn(sg(u, -.08, 0)) : h * (1 - back(sg(u, 0, .2))); num.style.translate = `0 ${d}px`; num.style.clipPath = `inset(${max(0, -d)}px -4px ${max(0, d)}px -4px)`; };
  const fall = (u, n) => { for (let i = 0; i < n; i++) { const v = u - rnd(i) * .25; if (v < 0 || v > .9) continue; const a = -PI * (.1 + .8 * rnd(i * 5 + 1)), V = 50 + 45 * rnd(i * 3 + 2), x = X + cos(a) * V * v, y = Y + sin(a) * V * v + 75 * v * v, w = abs(cos(v * 13 + i)); px(x - w * 2, y, 1 + w * 4, 3, LEAF[w > .6 ? 0 : w > .3 ? 1 : 2]); } };   // 팔랑이는 금박
  const turnTint = (sx) => abs(sx) < .35 ? flat(LEAF[0]) : 0;
  const D = {
    a: [UP ? 1.9 : .85, (t) => {
      const T = UP ? .74 : .36, u = t - T, c0 = sg(t, 0, .1), air = cl((t - .1) / (T - .1)), h = sin(air * PI); if (UP) dark(.4 * sg(t, .1, .3) * (1 - sg(u, .7, 1.05))); turn(t, T);
      let dy = 0, sx = 1, sy = 1, r = 0, tn = 0;
      if (t < .1) { sy = 1 - .28 * sin(c0 * PI * .5); sx = 1 + .2 * sin(c0 * PI * .5); dy = 4 * c0; }
      else if (u < 0) { const z = UP ? 1 + 1.05 * h : 1 - .06 * h, tw = cos(air * TAU * (UP ? 3 : OK ? 1 : .5)); dy = -(UP ? 7 : 6) * h; if (OK) { sx = (abs(tw) < .1 ? .1 : abs(tw)) * z; sy = z; tn = turnTint(tw); } else { r = -.5 * h; dy = -4 * h; } }
      else if (OK) { const w = wob(u, 24, 8); sy = 1 - .32 * w; sx = 1 + .24 * w; dy = 4 * max(0, w); tn = u < .05 ? flat(LEAF[0]) : shine(sg(u, .08, UP ? .4 : .32)); }
      else { const k = back(sg(u, 0, .16)) * (1 - inn(sg(u, .26, .42))); r = .62 * k; dy = 5 * k; tn = u < .42 ? dull(.9 * sg(u, 0, .05) * (1 - sg(u, .28, .42))) : 0; }   // 헛디뎌 풀썩 기울었다가 바로 선다
      behind(() => { const w = round(13 - 6 * (u < 0 ? h : 0)); px(X - w, Y + 19, w * 2, 1, '#33233f'); px(X - w + 2, Y + 20, w * 2 - 4, 1, '#33233f'); });
      item(0, dy, sx, sy, r, tn);
      if (UP && t > .16 && u < 0) fg.drawImage(ic, round(X - IC / 2), round(Y - IC / 2));
      if (u >= 0) { for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const q = out(sg(u, 0, .22)), e = (1 - sg(u, .1, .26)) * 3; if (e > .4) px(X + s * (12 + i * 3 + q * (UP ? 18 : 6)), Y + 18 - i * 2 - q * i, e, e, OK ? '#fff' : ASH[1]); } if (OK) { glint(u - .16, X, Y, UP ? 7 : 3, GOLD); if (UP) { fall(u, 26); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU + .13, q = out(sg(u, 0, .3)), e = sg(u, .08, .36); for (let d = 28 + 14 * e; d < 28 + 16 * q; d++) px(X + cos(a) * d * 1.05, Y + sin(a) * d, 2, 2, LEAF[i & 1]); } } } else pity(u - .12); }
      pop(OK ? u : -1, UP ? .8 : .5); if (UP) shake(u, 2);
    }],
    b: [UP ? 2.1 : .95, (t) => {
      const T = UP ? .72 : .36, u = t - T; if (UP) dark(.4 * sg(t, .1, .5) * (1 - sg(u, .95, 1.3))); turn(t, T); roll(OK ? u : -1);
      // 세 번에 나눠 눈금처럼 딱딱 차오른다. 실패는 셋째 눈금 앞에서 멈칫하다 쏟아져 내려간다
      const n = UP ? 5 : 3, p = cl(t / (T - .02)) * n, step = min(n, floor(p) + back(cl((p % 1) / .5))), lv = OK ? (u < 0 ? step / n : 1) : u < 0 ? min(.72, step / n) + (t > T * .66 ? sin(t * 80) * .015 : 0) : .72 * (1 - inn(sg(u, .04, .26))), yy = round(24 - 48 * cl(lv)), gone = OK ? sg(u, UP ? .5 : .1, UP ? .85 : .42) : 0;
      behind(() => { for (let j = max(-24, yy); j < 24; j++) for (let i = -24; i < 24; i++) { if (gone > 0 && !dit(i + 64, j + 64, 1 - gone)) continue; const top = j - yy < 2, hz = ((i + j + 200) >> 2) & 1; px(X + i, Y + j, 1, 1, OK && u >= 0 ? u < .06 ? '#fffbe0' : LEAF[hz ? 2 : 1] : !OK && u >= 0 ? ASH[hz ? 3 : 2] : top ? LEAF[0] : hz ? '#a8743a' : '#96622f'); } });
      let sx = 1, sy = 1, dy = 0, tn = 0; const kick = u < 0 ? max(0, 1 - (p % 1) * 3) : 0; dy = -2 * kick; if (u >= 0) { if (OK) { const w = wob(u, 24, 8); sx = sy = 1 + .22 * w; tn = u < .06 ? flat('#8a4a1c') : shine(sg(u, .1, .36), ['#ffffff', '#fff6c8']); } else { const w = wob(u, 30, 9); sx = 1 + .1 * w; sy = 1 - .16 * w; dy = 2 * abs(w); tn = u < .4 ? dull(.85 * (1 - sg(u, .2, .4))) : 0; } } item(0, dy, sx, sy, 0, tn);
      if (u >= 0) { if (OK) { if (UP) { for (let i = 0; i < 3; i++) { const q = sg(u, i * .09, .4 + i * .09); if (q > 0 && q < 1) box4(26 + out(q) * 26, 4 - q * 3, LEAF[i]); } const k = back(sg(u, .12, .3)), v = 1 - sg(u, 1, 1.25); if (k > 0 && v > 0) { box4(26 + 6 * k, 1, INK, v); box4(25 + 6 * k, 4, LEAF[2], v); box4(25 + 6 * k, 1, LEAF[1], v); box4(21 + 6 * k, 1, LEAF[3], v); const b = sg(u, .3, .7) * 200 - 10; for (let q = 0; q < 12; q++) { const c = b + q, R = 23 + 6 * k, L = R * 2; if (c < 0 || c > L * 2) continue; for (const s of [-1, 1]) px(X + s * (c < L ? R : R - (c - L)) - (s > 0 ? 1 : 0), Y + (c < L ? R - c : -R), 2, 2, '#ffffff'); } for (const a of [-1, 1]) for (const c of [-1, 1]) { const e = 4 * back(sg(u, .24, .4)) * v; if (e > 1) { px(X + a * (23 + 6 * k) - e - 1, Y + c * (23 + 6 * k) - e - 1, e * 2 + 2, e * 2 + 2, INK); px(X + a * (23 + 6 * k) - e, Y + c * (23 + 6 * k) - e, e * 2, e * 2, LEAF[1]); px(X + a * (23 + 6 * k) - e, Y + c * (23 + 6 * k) - e, e * 2 - 1, 1, LEAF[0]); px(X + a * (23 + 6 * k) - 1, Y + c * (23 + 6 * k) - 1, 2, 2, LEAF[3]); } } } } glint(u - .14, X, Y, UP ? 7 : 3, ['#ffffff', '#fffbe0', LEAF[0], LEAF[1]]); } else pity(u - .1); }
      if (UP) shake(u, 2);
    }],
    c: [UP ? 1.9 : .9, (t) => {
      const T = UP ? .66 : .34, u = t - T, n = UP ? 6 : 3; if (UP) dark(.45 * sg(t, 0, .3) * (1 - sg(u, .7, 1.05))); turn(t, T);
      let s = 1, r = 0, tn = 0, dx = 0;
      if (u < 0) { let hit = 0; for (let i = 0; i < n - 1; i++) { const v = t - (.14 + i * (T - .16) / (n - 1)); if (v > 0) hit = max(hit, 1 - v / .09); } s = 1 + .07 * hit; tn = hit > .5 ? flat(LEAF[0]) : 0; }
      else if (OK) { const w = wob(u, 22, 7); s = 1 + (UP ? .34 : .24) * w; tn = u < .07 ? flat('#ffffff') : shine(sg(u, .12, .4)); }
      else { dx = round(3 * wob(u, 60, 9)); tn = u < .45 ? dull(.9 * (1 - sg(u, .24, .45))) : 0; } item(dx, 0, s, s, r, tn);
      const P = ['#fffaf2', '#dccae6', '#ab92bd', '#80689a'], A = [];   // [크기, 색, 옆, 아래]
      if (u < 0) for (let i = 0; i < n; i++) { const q = (t - .02 - i * (T - .16) / (n - 1)) / .15; if (q > 0 && q < 1) A.push([1.08 + (UP ? 1.1 : .42) * (1 - q * q), P[q > .75 ? 0 : q > .45 ? 1 : q > .2 ? 2 : 3], 0, 0]); }
      else if (OK) for (let i = 0; i < 3; i++) { const e = inn(sg(u, (UP ? .5 : .14) + (2 - i) * .05, (UP ? .78 : .34) + (2 - i) * .05)), k = back(sg(u, i * .03, .14 + i * .05)) * (1 - e); if (k > .05) A.push([1 + (UP ? .4 : .15) * (i + 1) * k, P[i], 0, 0]); }
      else if (u < .34) for (const k of [-1, 1]) A.push([1.06, u < .1 ? ASH[2] : u < .22 ? ASH[3] : ASH[4], k * (2 + 15 * out(sg(u, 0, .34))), 60 * u * u]);   // 판이 겹치지 못하고 양옆으로 어긋난다
      A.sort((a, b) => b[0] - a[0]); const lay5 = () => { for (const [z, c, x, y] of A) aura(X + x, Y + y, z, c); }; UP ? over(lay5) : lay5();
      if (OK && u >= 0) { if (UP) for (let i = 0; i < 8; i++) { const a = i / 8 * TAU + u * .9, v = u - .06 - i * .02, R = 22 + 14 * out(cl(v / .3)); if (v > 0) twk(X + cos(a) * R, Y + sin(a) * R * .95, 4.5 * sin(cl(v / .85) * PI), '#ffffff'); } glint(u - .2, X, Y, UP ? 5 : 2, GOLD); } else if (!OK) pity(u - .12);
      pop(OK ? u : -1, UP ? .8 : .5); if (UP) shake(u, 1.5);
    }],
  };
  const [dur, f] = D[k];
  return { dur, draw(t) { bg.clearRect(X - BW / 2, Y - BW / 2, BW, BW); g = fg; fg.clearRect(0, 0, W, H); press(t); for (const [c, x, y] of [[bg, X, Y], [fg, X, Y], [ig, IC / 2, IC / 2]]) { c.save(); if (!UP) { c.beginPath(); c.rect(x - 24, y - 24, 48, 48); c.clip(); } } f(t); for (const c of [bg, fg, ig]) c.restore(); }, end() { ic.remove(); bc.remove(); fc.remove(); img.style.visibility = ''; for (const e of [num, pityB, btn, card]) e.style.scale = e.style.translate = e.style.clipPath = e.style.color = ''; } };
}
