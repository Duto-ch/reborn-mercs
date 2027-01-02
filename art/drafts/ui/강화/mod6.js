// 대장간 강화 연출 시안. 장비 그림은 칸(#fitem) 안의 도트 캔버스에, 불꽃과 망치는 대장간 카드 위에 겹친 캔버스에 그린다. 1칸 = 2px
// make(k, kind, lv, swap) → { dur, draw(t), end() }. draw 는 누른 뒤의 시각 t(초)만 보고 그린다. kind: ok 성공, ng 실패, up 다섯 단계째 성공. swap 은 수치를 바꾸는 함수(맞는 순간 한 번)
// 6차: 5차 B(칸이 딱딱 차오르고 숫자가 굴러 바뀜)를 기준으로 채우는 모양과 다섯 단계째의 테만 바꾼다. a 는 5차 B 그대로라 다시 찍지 않는다
// b 타일이 대각선으로 뒤집힘, c 네모가 바깥에서 안으로 조여 옴, d 테두리만 한 바퀴 차오름, e 단마다 구리 → 은 → 금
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
  // 네모 테: 반지름 r, 굵기 w
  const box4 = (r, w, c, v = 1) => { r = round(r); for (let j = -r; j < r; j++) for (let i = -r; i < r; i++) if (max(abs(i + .5), abs(j + .5)) > r - w && dit(i + 128, j + 128, v)) px(X + i, Y + j, 1, 1, c); };
  const behind = (f) => { g = bg; f(); g = fg; };
  // 숫자가 계기판처럼 아래에서 굴러 올라온다
  const roll = (u) => { const h = 20, d = u < -.08 ? 0 : u < 0 ? -h * inn(sg(u, -.08, 0)) : h * (1 - back(sg(u, 0, .2))); num.style.translate = `0 ${d}px`; num.style.clipPath = `inset(${max(0, -d)}px -4px ${max(0, d)}px -4px)`; };
  const fill = (c) => behind(() => { for (let j = -24; j < 24; j++) for (let i = -24; i < 24; i++) { const v = c(i, j); if (v) px(X + i, Y + j, 1, 1, v); } });
  const hz = (i, j) => ((i + j + 200) >> 2) & 1, WARM = ['#96622f', '#a8743a'], gold = (i, j) => LEAF[hz(i, j) ? 2 : 1], grey = (i, j) => ASH[hz(i, j) ? 3 : 2];
  // 장비: 눈금마다 살짝 튀고, 다 차면 번쩍이며 커졌다 돌아온다. 실패하면 잿빛으로 움찔한다
  const body = (u, p, hot) => { let sx = 1, sy = 1, dy = u < 0 ? -2 * max(0, 1 - (p % 1) * 3) : 0, tn = 0; if (u >= 0) { if (OK) { const w = wob(u, 24, 8); sx = sy = 1 + .22 * w; tn = u < .06 ? flat(hot) : shine(sg(u, .1, .36), ['#ffffff', '#fff6c8']); } else { const w = wob(u, 30, 9); sx = 1 + .1 * w; sy = 1 - .16 * w; dy = 2 * abs(w); tn = u < .4 ? dull(.85 * (1 - sg(u, .2, .4))) : 0; } } item(0, dy, sx, sy, 0, tn); };
  // 다섯 단계째의 금테. R 은 바깥 반지름, v 로 마지막에 사라진다
  const gilt = (R, w, v = 1) => { if (v <= 0) return; box4(R + 1, 1, INK, v); box4(R, w, LEAF[2], v); box4(R, 1, LEAF[1], v); box4(R - w + 1, 1, LEAF[3], v); };
  const stud = (x, y, e) => { e = round(e); if (e < 1) return; for (let j = -e - 1; j <= e + 1; j++) for (let i = -e - 1; i <= e + 1; i++) { const d = abs(i) + abs(j); if (d <= e + 1) px(x + i, y + j, 1, 1, d > e ? INK : i + j < -1 ? LEAF[0] : d < 2 ? LEAF[3] : LEAF[1]); } };   // 마름모 징
  const run = (u, R, w) => { const L = R * 2, b = sg(u, .3, .75) * (L * 2 + 20) - 14; for (let q = 0; q < 14; q++) { const c = b + q; if (c < 0 || c >= L * 2) continue; for (const s of [0, 1]) for (let k = 0; k < w; k++) { const x = c < L ? k : c - L, y = c < L ? L - 1 - c : k; px(s ? X + R - 1 - x : X - R + x, Y - R + y, 1, 1, '#ffffff'); } } };   // 아래에서 양옆을 타고 위에서 만나는 빛
  const waves = (u, n, w) => { for (let i = 0; i < n; i++) { const q = sg(u, i * .09, .38 + i * .09); if (q > 0 && q < 1) box4(26 + out(q) * 26, w - q * (w - 1), LEAF[i % 3]); } };
  const stars = (u) => glint(u - .14, X, Y, UP ? 7 : 3, ['#ffffff', '#fffbe0', LEAF[0], LEAF[1]]);
  const T = UP ? .72 : .36, n = UP ? 5 : 3, E0 = UP ? .55 : .12, E1 = UP ? .9 : .42;
  const scene = (f) => [UP ? 2.1 : .95, (t) => { const u = t - T, p = cl(t / (T - .02)) * n, st5 = min(n, floor(p) + back(cl((p % 1) / .5))); if (UP) dark(.4 * sg(t, .1, .5) * (1 - sg(u, .95, 1.3))); turn(t, T); roll(OK ? u : -1); f(t, u, p, st5, 1 - sg(u, 1, 1.25)); if (u >= 0) OK ? stars(u) : pity(u - .1); if (UP) shake(u, 2); }];
  const D = {
    b: scene((t, u, p, s, v) => {
      // 여덟 도트 타일 서른여섯 장. 왼쪽 아래에서 오른쪽 위로 대각선 줄마다 뒤집히고, 실패하면 잿빛이 되어 아래로 떨어진다
      const q = (a, b) => { const o = a + 5 - b, c = OK ? T - .1 : T * 1.35; const in0 = cl((t - o / 10 * (c - .04)) / .1), g0 = OK && u >= 0 ? cl((u - E0 - o / 10 * (E1 - E0 - .08)) / .1) : 0; return [in0 * (1 - g0), o]; };
      if (!OK && u >= 0) behind(() => { for (let b = 0; b < 6; b++) for (let a = 0; a < 6; a++) { if (a + 5 - b > 7) continue; const w = u - .04 - rnd(a * 7 + b) * .12, y = w > 0 ? 260 * w * w : 0; if (Y - 24 + b * 8 + y > Y + 24) continue; px(X - 24 + a * 8, Y - 24 + b * 8 + y, 8, 8, ASH[3]); px(X - 24 + a * 8, Y - 24 + b * 8 + y, 7, 7, ASH[2]); px(X - 24 + a * 8, Y - 24 + b * 8 + y, 7, 1, ASH[1]); } });
      else fill((i, j) => { const a = (i + 24) >> 3, b = (j + 24) >> 3, [k] = q(a, b), x = (i + 24) & 7, y = (j + 24) & 7; if (k <= 0 || abs(x - 3.5) > 4 * k) return 0; if (OK && u >= 0 && u < .06) return '#fffbe0'; const lit = OK && u >= 0; return k < .9 ? LEAF[0] : x === 7 || y === 7 ? (lit ? LEAF[2] : '#7a4c26') : y === 0 || x === 0 ? (lit ? LEAF[0] : '#c08a48') : lit ? LEAF[1] : WARM[1]; });
      body(u, p, '#8a4a1c');
      if (UP && u >= 0) { waves(u, 2, 4); const N = 28; for (let i = 0; i < N; i++) { const k = back(cl((u - .08 - i * .014) / .12)) * v, c = i < 7 ? [-28 + i * 8, -28] : i < 14 ? [28, -28 + (i - 7) * 8] : i < 21 ? [28 - (i - 14) * 8, 28] : [-28, 28 - (i - 21) * 8], e = 4 * min(1.15, k), x = X + c[0], y = Y + c[1], hot = abs(u - .5 - i * .012) < .04; if (e < 1) continue; px(x - e - 1, y - e - 1, e * 2 + 2, e * 2 + 2, INK); px(x - e, y - e, e * 2, e * 2, hot ? '#ffffff' : LEAF[i & 1 ? 2 : 1]); if (!hot) { px(x - e, y - e, e * 2, 1, LEAF[0]); px(x - e, y + e - 1, e * 2, 1, LEAF[3]); } } }
    }),
    c: scene((t, u, p, s, v) => {
      // 네모 테가 한 겹씩 안으로 조여 온다. 다 차면 안에서부터 다시 열린다. 실패하면 마지막 겹을 못 닫고 튕겨 나간다
      const k = OK ? (u < 0 ? s / n : 1) : u < 0 ? min(.7, s / n) + (t > T * .66 ? sin(t * 80) * .015 : 0) : .7 * (1 - back(sg(u, .04, .24))), inr = 24 * (1 - k), hole = OK ? 26 * inn(sg(u, E0, E1)) : 0;
      fill((i, j) => { const d = max(abs(i + .5), abs(j + .5)); if (d < inr || d < hole) return 0; if (OK && u >= 0) return u < .06 ? '#fffbe0' : hole > 0 && d < hole + 2 ? '#ffffff' : LEAF[(d >> 2) & 1 ? 2 : 1]; if (!OK && u >= 0) return ASH[(d >> 2) & 1 ? 3 : 2]; return d < inr + 2 ? LEAF[0] : WARM[(d >> 2) & 1]; });
      body(u, p, '#8a4a1c');
      if (UP && u >= 0) { waves(u, 4, 5); const a = back(sg(u, .1, .28)), b = back(sg(u, .2, .38)); if (b > 0) gilt(round(26 + 7 * b), 3, v); if (a > 0) gilt(round(25 + 3 * a), 3, v); run(u, 33, 3); if (v > .5) for (const [x, y] of [[0, -32], [0, 32], [-32, 0], [32, 0]]) stud(X + x, Y + y, 5 * back(sg(u, .3, .46))); }
    }),
    d: scene((t, u, p, s, v) => {
      // 칸의 테두리만 위 가운데에서 시계 방향으로 찬다. 장비가 끝까지 가려지지 않는다
      const k = OK ? (u < 0 ? s / n : 1) : u < 0 ? min(.74, s / n) + (t > T * .66 ? sin(t * 80) * .008 : 0) : .74 * (1 - inn(sg(u, .06, .32))), gone = OK && !UP ? sg(u, .3, .5) : 0, w = 6 * (1 - gone) + (OK && u >= 0 ? 3 * max(0, wob(u, 18, 9)) : 0), sheet = OK && u >= 0 ? sg(u, 0, UP ? .5 : .3) : 1;
      fill((i, j) => { const x = i + .5, y = j + .5, d = max(abs(x), abs(y)), e = 24 - d; if (e > w) return sheet < 1 && abs((x - y) * .7 - (sheet * 90 - 45)) < 3 ? LEAF[0] : 0; if (!OK && u > .32) return 0; const a = y === -d && x >= 0 ? x / d : x === d ? 2 + y / d : y === d ? 4 - x / d : x === -d ? 6 - y / d : 8 + x / d, f = a / 8; if (f > k) return e > w - 1 || e < 1 ? '#3b2b46' : '#4a3658'; if (OK && u >= 0) return u < .06 ? '#fffbe0' : e < 1 ? LEAF[0] : e > w - 1 ? LEAF[3] : gold(i, j); if (!OK && u >= 0) return grey(i, j); return f > k - .03 ? '#ffffff' : e < 1 || e > w - 1 ? '#c08a48' : WARM[hz(i, j)]; });
      body(u, p, LEAF[0]);
      if (UP && u >= 0) { waves(u, 3, 4); const a = back(sg(u, .08, .26)); if (a > 0) gilt(round(25 + 7 * a), 6, v); run(u, 31, 4); const c = back(sg(u, .3, .48)) * (v > .5 ? 1 : 0); if (c > .1) { const y = Y - 31, H = (m) => round((3 + 8 * (1 - abs(((m + 12) % 8) - 3.5) / 3.5)) * c); for (let m = -13; m <= 12; m++) { const h = H(cl(m, -12, 11)); px(X + m, y - h - 1, 1, h + 4, INK); } for (let m = -12; m <= 11; m++) px(X + m, y - H(m), 1, H(m) + 2, LEAF[((m + 12) % 8) < 3 ? 0 : ((m + 12) % 8) < 5 ? 1 : 2]); px(X - 12, y, 24, 2, LEAF[3]); for (const m of [-8, 0, 7]) px(X + m - 1, y - 3, 2, 2, '#fff'); } }
    }),
    e: scene((t, u, p, s, v) => {
      // 한 단 오를 때마다 칸 전체의 쇠가 바뀐다. 실패하면 은에서 멈췄다가 내려간다. 끝나면 위로 빠져나간다
      const M = [['#c8824c', '#9a5a34', '#f4c090'], ['#b8c0d4', '#8a92ac', '#ffffff'], ['#ffd858', '#e8a02c', '#fffbe0']], Q = UP ? [0, 1, 1, 2, 2] : [0, 1, 2], lvl = OK ? (u < 0 ? s : n) : u < 0 ? min(1.85, s) + (t > T * .7 ? sin(t * 80) * .03 : 0) : 1.85 * (1 - inn(sg(u, .04, .26))), i0 = min(n - 1, floor(min(p, OK ? n : 1.85))), h = 48 / n, low = OK ? 48 * inn(sg(u, E0, E1)) : 0;
      fill((i, j) => { const y = 24 - j - .5; if (y > lvl * h || y < low) return 0; if (OK && u >= 0) return u < .06 ? '#fffbe0' : low > 0 && y < low + 2 ? '#ffffff' : gold(i, j); if (!OK && u >= 0) return grey(i, j); const m = M[Q[i0]], r = y % h; return y > lvl * h - 2 ? m[2] : r > h - 1 ? '#3b2b46' : r > h - 2 ? m[2] : m[hz(i, j)]; });
      body(u, p, '#8a4a1c');
      if (UP && u >= 0) { waves(u, 3, 6); for (let i = 0; i < 3; i++) { const a = back(sg(u, .06 + i * .1, .2 + i * .1)); if (a <= 0 || v <= 0) continue; const R = round(26 + (i * 2 + 2) * a), m = M[i]; box4(R + 1, 1, INK, v); box4(R, 2, m[0], v); } const b = back(sg(u, .36, .5)) * (v > .5 ? 1 : 0); for (const a of [-1, 1]) for (const c of [-1, 1]) stud(X + a * 29, Y + c * 29, 6 * b); run(u, 32, 2); }
    }),
  };
  const [dur, f] = D[k];
  return { dur, draw(t) { bg.clearRect(X - BW / 2, Y - BW / 2, BW, BW); g = fg; fg.clearRect(0, 0, W, H); press(t); for (const [c, x, y] of [[bg, X, Y], [fg, X, Y], [ig, IC / 2, IC / 2]]) { c.save(); if (!UP) { c.beginPath(); c.rect(x - 24, y - 24, 48, 48); c.clip(); } } f(t); for (const c of [bg, fg, ig]) c.restore(); }, end() { ic.remove(); bc.remove(); fc.remove(); img.style.visibility = ''; for (const e of [num, pityB, btn, card]) e.style.scale = e.style.translate = e.style.clipPath = e.style.color = ''; } };
}
