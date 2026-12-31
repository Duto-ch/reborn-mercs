// 스테이지 넘어가기 조각을 codixel 로 그린다: node draw.js → <이름>.png(가로로 이은 칸), meta.json, 확인용 sheet.png
const P = require(process.env.CODIXEL || '/root/.claude/skills/codixel/core/pixel.js'), fs = require('fs'), O = __dirname + '/', META = {}, SHOW = [];
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3, hex = (s) => s.split(' ').map((h) => P.col([1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16))));
const INK = hex('#2b1d2f')[0], RED = hex('#5e1426 #8c1f2e #b8323a #d9534a'), GOLD = hex('#7a4418 #b8722a #e8ac3c #ffd968 #fff4b8'), WOOD = hex('#4a2a22 #7a4a30 #a8714a'), CLOUD = hex('#8fa6d2 #b4c8e8 #d8e6f6 #f2f8fe #ffffff'), PAPER = hex('#8a5c38 #b98a56 #d8b078 #ecce9a #f7e2b8');
function strip(name, w, h, ax, ay, ms, n, draw) { const F = []; for (let i = 0; i < n; i++) { const b = new P.Buf(w, h); b.ox = -ax; b.oy = -ay; draw(b, i, n > 1 ? i / (n - 1) : 0); F.push(b); } const S = new P.Buf(w * n, h); F.forEach((f, i) => { for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) S.px[y * w * n + i * w + x] = f.px[y * w + x]; }); P.save(S, O + name + '.png'); META[name] = { w, h, n, ax, ay, ms }; F.forEach((f, i) => SHOW.push({ buf: f, label: name.toUpperCase() + i })); }
const box = (b, x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) b.pset(Math.round(x) + i, Math.round(y) + j, c); };
/** 색칠한 곳 바깥에 외곽선 한 도트 */
const line = (b) => { const s = b.px.slice(), W = b.w, H = b.h; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (!s[y * W + x] && ((x && s[y * W + x - 1]) || (x < W - 1 && s[y * W + x + 1]) || (y && s[(y - 1) * W + x]) || (y < H - 1 && s[(y + 1) * W + x]))) b.px[y * W + x] = INK; };
// 1. 깃발: 앞 다섯 칸은 감긴 천이 펴지고, 뒤 여섯 칸은 펄럭임이 되풀이된다. 기준점은 땅에 박힌 밑동
strip('flag', 70, 84, 12, 80, 60, 11, (b, i) => {
  const open = i < 5 ? out((i + 1) / 5) : 1, L = Math.round(48 * open), ph = i < 5 ? i * .9 : (i - 5) / 6 * Math.PI * 2;
  for (let x = 0; x < L; x++) { const u = x / 48, w = Math.sin(u * 6.2 - ph) * 3 * u * (i < 5 ? 1.5 : 1), s = Math.cos(u * 6.2 - ph) * u, top = Math.round(-70 + w), H = 30, cut = x > 40 ? (x - 40) * 1.5 : 0; // 제비꼬리
    for (let y = 0; y < H; y++) { if (cut && Math.abs(y - H / 2 + .5) < cut) continue; const e = y < 2 || y >= H - 2, t = s > .35 ? 3 : s > -.3 ? 2 : 1; b.pset(3 + x, top + y, e ? GOLD[Math.min(4, t + 1)] : y === 2 || y === H - 3 ? RED[0] : RED[t]); } }
  box(b, -1, -74, 3, 74, WOOD[1]); box(b, -1, -74, 1, 74, WOOD[2]); box(b, 1, -74, 1, 74, WOOD[0]); box(b, -2, -78, 5, 4, GOLD[2]); box(b, -1, -79, 3, 1, GOLD[3]); box(b, -2, -78, 2, 2, GOLD[4]); line(b);
});
// 2. 문장: 금테 두른 붉은 원판에 엇갈린 칼 두 자루. 뒤 네 칸은 빛이 훑고 지나간다
const sword = (b, s) => { for (let k = -19; k < 13; k++) { const x = s * k, y = k; const t = k < -16 ? 1 : 2; box(b, x - t - 1, y, t * 2 + 3, 1, INK); box(b, x - t, y, t * 2 + 1, 1, CLOUD[1]); box(b, x - t, y, t + 1, 1, CLOUD[4]); } for (let q = -5; q <= 5; q++) box(b, s * 13 - s * q, 13 + q * -1, 2, 2, GOLD[q < 0 ? 2 : 3]); for (let k = 14; k < 19; k++) box(b, s * k, k, 2, 2, WOOD[1]); box(b, s * 19, 19, 3, 3, GOLD[3]); };
strip('seal', 64, 64, 32, 32, 45, 5, (b, i) => {
  for (let y = -30; y <= 30; y++) for (let x = -30; x <= 30; x++) { const d = Math.hypot(x, y), a = Math.atan2(y, x), R = 28.6 + 1.3 * Math.cos(a * 16), l = (-x - y) / (d || 1); if (d > R) continue; b.pset(x, y, d > 23.5 ? GOLD[l > .75 ? 4 : l > .1 ? 3 : l > -.8 ? 2 : 1] : d > 22 ? INK : d > 20.5 ? RED[0] : RED[l * d > 9 ? 3 : l * d > -12 ? 2 : 1]); }
  sword(b, 1); sword(b, -1); line(b); if (i) for (let y = -30; y <= 30; y++) for (let x = -30; x <= 30; x++) { const q = x + y * .5 - (i * 18 - 45); if (q > 0 && q < 7 && Math.hypot(x, y) < 28) b.pset(x, y, q < 2 || q > 5 ? GOLD[4] : CLOUD[4]); }
});
// 3. 번호가 적히는 띠
strip('ribbon', 104, 30, 52, 15, 60, 1, (b) => { for (const s of [1, -1]) for (let x = 34; x < 50; x++) for (let y = -4; y < 10; y++) { if (x > 43 && Math.abs(y - 3) < (x - 43) * .9) continue; b.pset(s * x - (s < 0), y, RED[x < 38 ? 0 : 1]); } box(b, -39, -10, 78, 18, RED[2]); box(b, -39, -10, 78, 1, GOLD[4]); box(b, -39, -9, 78, 1, GOLD[2]); box(b, -39, 6, 78, 1, GOLD[2]); box(b, -39, 7, 78, 1, GOLD[1]); box(b, -39, -8, 78, 2, RED[3]); line(b); });
// 4. 구름 셋: 봉긋한 덩어리를 겹치고 밑은 평평하게
strip('cloud', 150, 74, 75, 40, 60, 3, (b, i) => { const R = P.rng(40 + i), Q = Array.from({ length: 9 }, (_, k) => { const u = (k - 4) / 4; return [u * 52 + (R() - .5) * 8, 10 - (1 - u * u) * 16 + R() * 5, 11 + (1 - u * u) * 13 + R() * 4]; }).sort((p, q) => p[1] - q[1]); for (const [cx, cy, r] of Q) for (let y = Math.floor(cy - r); y <= Math.min(26, cy + r); y++) for (let x = Math.floor(cx - r); x <= cx + r; x++) { const dx = (x - cx) / r, dy = (y - cy) / r; if (dx * dx + dy * dy > 1) continue; b.pset(x, y, CLOUD[P.band(cl(.62 - dx * .28 - dy * .5 - Math.max(0, y - 8) * .02), 5, x, y, .12)]); } });
// 5. 지도 양쪽의 말린 끝
strip('roll', 20, 190, 10, 95, 60, 1, (b) => { for (let y = -88; y < 88; y++) for (let x = -6; x < 6; x++) b.pset(x, y, PAPER[[1, 2, 3, 4, 4, 3, 3, 2, 2, 1, 1, 0][x + 6]]); for (const s of [-93, 88]) { box(b, -4, s, 8, 5, WOOD[1]); box(b, -4, s, 3, 5, WOOD[2]); } line(b); });
// 6. 땅 그림을 두르는 금테 (안은 비어 있음)
strip('ringmap', 48, 48, 24, 24, 60, 1, (b) => { for (let y = -23; y < 24; y++) for (let x = -23; x < 24; x++) { const d = Math.hypot(x, y), l = (-x - y) / (d || 1); if (d <= 22.4 && d > 17.6) b.pset(x, y, d > 21.4 || d < 18.6 ? INK : GOLD[l > .6 ? 4 : l > -.3 ? 3 : 1]); } });
// 7. 지도에 먹으로 그린 것: 산, 숲, 물결, 나침반
strip('ink', 40, 40, 20, 20, 60, 4, (b, i) => { const C = PAPER[1], D = PAPER[0];
  if (i === 0) for (const [x, y, h] of [[-9, 8, 14], [7, 10, 19]]) { for (let k = 0; k < h; k++) { const w = Math.round(k * .62); b.pset(x - w, y - h + k, D); b.pset(x + w, y - h + k, D); if (k > 2) for (let q = 1; q < w; q += 1) if ((q + k) % 4 === 0) b.pset(x + q, y - h + k, C); } box(b, x - Math.round(h * .62), y, Math.round(h * 1.24) + 1, 1, C); }
  if (i === 1) for (const [x, y] of [[-11, 4], [0, -2], [10, 5], [-3, 10]]) { for (let k = 0; k < 10; k++) { const w = Math.round((k % 5) * .9 + (k > 4) + .4); b.pset(x - w, y - 10 + k, D); b.pset(x + w, y - 10 + k, D); if (k % 2) for (let q = 1; q < w; q++) b.pset(x + q, y - 10 + k, C); } box(b, x, y, 1, 3, D); }
  if (i === 2) for (let k = 0; k < 3; k++) for (let x = -14; x < 14; x++) b.pset(x + k * 3 - 3, k * 6 - 5 + Math.round(Math.sin(x * .8) * 1.4), k & 1 ? C : D);
  if (i === 3) { for (let a = 0; a < 8; a++) { const L = a & 1 ? 8 : 16, c = Math.cos(a * Math.PI / 4), n = Math.sin(a * Math.PI / 4); for (let k = 2; k < L; k += .5) { const w = (1 - k / L) * 3; for (let q = -w; q <= w; q += .5) b.pset(Math.round(c * k - n * q), Math.round(n * k + c * q), q > 0 ? D : C); } } for (let a = 0; a < 80; a++) b.pset(Math.round(Math.cos(a / 80 * 6.283) * 11), Math.round(Math.sin(a / 80 * 6.283) * 11), D); }
});
// 8. 작은 흙먼지: 발밑에서 옆으로 퍼지는 덩이
strip('dust', 46, 20, 23, 16, 45, 7, (b, i, k) => { const R = P.rng(5), C = hex('#9a8aa0 #c4b6c0 #e6dcd8 #fffaf0'); for (let q = 0; q < 9; q++) { const s = q & 1 ? 1 : -1, u = R(), X = s * (3 + out(k) * (6 + u * 11)), Y = -1 - R() * 6 * out(k), r = (2.2 + R() * 2.6) * (k < .25 ? .7 + k * 1.2 : 1.1 - k * 1.05); for (let y = -5; y < 6; y++) for (let x = -5; x < 6; x++) if (x * x + y * y < r * r && Y + y < 2) b.pset(Math.round(X + x), Math.round(Y + y), C[cl(Math.round(1.8 - (x + y * 1.4) / r), 0, 3)]); } });
fs.writeFileSync(O + 'meta.json', JSON.stringify(META)); P.save(P.sheet(SHOW, { cols: 6, scale: 2 }), O + 'sheet.png'); console.log(Object.keys(META).join(' '));
