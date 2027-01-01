// 레온딘 걷기 여덟 칸(2차). node walk.js → 걷기.gif(지금 게임 | 1차 walk1.js | 2차), 칸.png. 손발 자리와 타이밍만 마네킹을 보고 옮겼고 도트는 모두 레온딘 것이다.
// 가까운 쪽(왼쪽)은 방패 팔, 먼 쪽(오른쪽)은 검 든 팔. 팔과 다리는 늘 반대로 간다.
const P = require(process.env.CODIXEL || '/root/.claude/skills/codixel/core/pixel.js'), at = (f) => __dirname + '/' + f;
const body = P.load(at('body.png')), shield = P.load(at('shield.png')), sword = P.load(at('sword.png'));
const hx6 = (s) => { const n = parseInt(s.slice(1), 16); return (255 << 24 | (n & 255) << 16 | (n & 0xff00) | n >> 16) >>> 0; };
const W = 34, H = 30, OX = 9, GY = 27, S = 8, [INK, Q, B, F, R, WALL, FLOOR] = ['#2b1d2f', '#4a3020', '#332116', '#8a97ad', '#862518', '#7fa065', '#6b8c55'].map(hx6);
//          0 1  2  3  4  5  6  7
const UP = [1, 0, 0, 1, 1, 0, 0, 1];       // 몸이 솟는 도트
const NEAR = [[0, 0], [-1, -1], [-1, 0], [1, 0], [2, 0], [2, 0], [2, 0], [1, 0]];   // 방패 팔
const FAR = [[0, 0], [1, -1], [1, 0], [0, 0], [-1, 0], [-1, -1], [-1, -1], [0, 0]];    // 검 든 팔
const DEG = [-3, -9, -7, -1, 5, 11, 9, 3], TURN = [0, 0, 0, 1, 1, 1, 1, 0], HIP = [0, 1, 1, 0, 0, 0, 0, 0];
// 다리: [발 왼쪽 칸, 발이 뜬 도트]. 몸통은 3~9칸
const NL = [[7, 1], [8, 0], [7, 0], [5, 0], [3, 0], [0, 0], [1, 1], [4, 1]], FL = [[3, 0], [2, 0], [3, 1], [5, 1], [7, 1], [8, 0], [7, 0], [5, 0]];   // 디딘 발은 고르게 뒤로 밀리고, 뜬 발은 1도트 들려 앞으로
// 방패와 다리 사이로 땅이 비치던 곳을 바지 색으로 메운다(사용자 지적): [x, y]
const FILL = [[[4, 15], [3, 16]], [[2, 16], [3, 16]], [], [], [[6, 15]], [[6, 16]], [[6, 16]], []];
const px = (b, x, y, c) => b.pset(x + OX, y + GY - 17, c);
function leg(b, [x, z], up, near) { const hip = near ? 5 : 6; for (let y = 16 - up; y <= 16 - z; y++) { const k = (y - 15 + up) / (2 + up - z), hx = Math.round(hip + (x - hip) * k); for (const i of [0, 1]) px(b, hx + i, y, near ? (i ? F : Q) : B); } for (const i of [0, 1]) px(b, x + i, 17 - z, near ? B : INK); }
function arm(b, x, y) { for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) if ((i + j) % 2 || i === 1) px(b, x + i, y + j, i === 1 && j === 1 ? R : INK); }
/** 몸통 한 줄. 윤곽은 두고 안쪽 무늬만 한 도트 돌린다 */
const row = (y, turn) => { const r = Array.from({ length: 7 }, (_, x) => body.get(x + 3, y)), a = r.findIndex((c) => c && c !== INK), z = 6 - a; return turn && a >= 0 ? r.map((c, x) => x > a && x <= z ? r[x - 1] : c) : r; };
function head(b, dy, turn, mane) {
  const g = []; for (let y = 0; y < 12; y++) g.push(Array.from({ length: 13 }, (_, x) => body.get(x, y)));
  if (turn) { const mv = (y, a, z, fill) => { const r = g[y].slice(); for (let x = a; x <= z; x++) g[y][x + 1] = r[x]; g[y][a] = fill ?? r[a]; }; mv(6, 5, 7, body.get(4, 6)); mv(7, 6, 6, body.get(5, 7)); mv(8, 6, 6, body.get(5, 8)); mv(9, 3, 9, body.get(2, 9)); mv(10, 3, 9, body.get(2, 10)); mv(11, 3, 9, INK); }
  const line = (y, Y) => g[y].forEach((c, x) => c && px(b, x, Y, c));
  for (let y = 0; y < 5; y++) line(y, y + mane); if (mane < dy) line(4, 4 + dy);   // 갈기는 머리보다 한 칸 늦게 따라온다
  for (let y = 5; y < 12; y++) line(y, y + dy);
}
/** 한 칸: 몸(방패까지)과, 손에 쥔 검의 자리 */
function cell(i) {
  const b = new P.Buf(W, H), u = UP[i], [nx, ny] = NEAR[i], [fx, fy] = FAR[i];
  leg(b, FL[i], u, 0); arm(b, 9 + fx, 14 - u + fy); leg(b, NL[i], u, 1);
  for (let y = 12; y < 16; y++) row(y, y < 14 ? TURN[i] : HIP[i]).forEach((c, x) => c && px(b, x + 3, y - u, c));   // 어깨와 골반은 반대로 돈다
  head(b, -u, TURN[i], -UP[(i + 7) % 8]); arm(b, 1 + nx, 14 - u + ny);
  for (let y = 0; y < 8; y++) for (let x = 0; x < 7; x++) { const c = shield.get(x, y); if (c) px(b, x - 2 + nx, 11 + y - u + ny, c); }
  for (const [x, y] of FILL[i]) px(b, x, y, B);
  return { b, hand: [10.5 + fx + OX, 15.5 - u + fy + GY - 17], back: i > 3 && i < 7, deg: DEG[i] };
}
/** 게임처럼 큰 화면 픽셀로 돌려 그린다 */
function put(o, s, ox, oy, pv, deg) { const a = deg * Math.PI / 180, c = Math.cos(a), n = Math.sin(a), r = 24 * S; for (let y = -r; y < r; y++) for (let x = -r; x < r; x++) { const u = Math.floor((x * c + y * n) / S + pv[0]), v = Math.floor((-x * n + y * c) / S + pv[1]); if (u < 0 || v < 0 || u >= s.w || v >= s.h) continue; const q = s.get(u, v); if (q) o.pset(Math.round(ox) + x, Math.round(oy) + y, q); } }
const PV = [2.5, 8.5];
function big(c, bg) { const o = new P.Buf(W * S, H * S); if (bg) bg(o); const sw = () => put(o, sword, c.hand[0] * S, c.hand[1] * S, PV, c.deg); if (c.back) sw(); put(o, c.b, W / 2 * S, H / 2 * S, [W / 2, H / 2], 0); if (!c.back) sw(); return o; }
/** 지금 게임: 통째로 뛰고 기운다 (view.js의 hero) */
function now(t, bg) { const b = new P.Buf(W, H); for (let y = 0; y < 18; y++) for (let x = 0; x < 13; x++) { const c = body.get(x, y); if (c) px(b, x, y, c); } for (let y = 0; y < 8; y++) for (let x = 0; x < 7; x++) { const c = shield.get(x, y); if (c) px(b, x - 2, 11 + y, c); } for (let y = 0; y < 11; y++) for (let x = 0; x < 11; x++) { const c = sword.get(x, y); if (c) px(b, x + 8, y + 7, c); } const o = new P.Buf(W * S, H * S); if (bg) bg(o); put(o, b, (OX + 6.5) * S, (GY + 1 - Math.abs(Math.sin(t * 11)) * 3.4) * S, [OX + 6.5, GY + 1], (.07 + Math.sin(t * 11) * .04) * 57.3); return o; }
const cells = [...Array(8).keys()].map(cell); module.exports = { cells, big, now, P, W, H, S };
if (require.main === module) {
  for (const [i, { b }] of cells.entries()) {   // 사방이 막힌 빈 도트가 남으면 멈춘다
    const seen = new Set(), q = [[0, 0]]; while (q.length) { const [x, y] = q.pop(), k = y * W + x; if (x < 0 || y < 0 || x >= W || y >= H || seen.has(k) || b.get(x, y)) continue; seen.add(k); q.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]); }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (!b.get(x, y) && !seen.has(y * W + x)) throw Error(`${i + 1}번 칸에 구멍 ${x - OX},${y - GY + 17}`);
  }
  // 게임에 넣는 것: 검을 뺀 몸(왼쪽을 봄)과 쥐는 자리 → art/mercs/. 그다음 python3 tools/atlas.py
  const o = new P.Buf(W * 8, H), rf = cells.map((c, i) => { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const q = c.b.get(x, y); if (q) o.pset(i * W + W - 1 - x, y, q); } const x = W / 2 - c.hand[0], y = c.hand[1] - H + 1; return [x, y, -c.deg, +c.back, [[x - 1.5, y - 2.5]]]; });
  P.save(o, at('../../../mercs/leo_walk.png')); const J = at('../../../mercs/walk.json'), fs = require('fs'), all = fs.existsSync(J) ? JSON.parse(fs.readFileSync(J)) : {}; all.leo = { foot: [W / 2, H - 1], rf }; fs.writeFileSync(J, JSON.stringify(all));
  const bg = (o) => { o.rect(0, 0, o.w, o.h, WALL); o.rect(0, (GY + 1) * S, o.w, o.h, FLOOR); };
  const go = (i) => (o) => { bg(o); for (const [x, y, w] of [[0, 0, 5], [19, 1, 3], [37, 0, 2]]) { const X = Math.round((((x - i * 6.75) % 54 + 54) % 54 - 8) * S); for (let v = 0; v < S; v++) for (let u = 0; u < w * S; u++) o.pset(X + u, (GY + 1 + y) * S + v, B); }; };   // 게임의 행군 속도: 한 칸 0.08초에 6.75도트
  P.save(P.sheet(cells.map((c, i) => ({ buf: big(c, bg), label: String(i + 1), scale: 1 })), { cols: 4 }), at('칸.png'));
  const one = require('./walk1.js'), fr = cells.map((c, i) => { const A = [now(i / 8 * 2 * Math.PI / 11, go(i)), big(one.cells[i], go(i)), big(c, go(i))], o = new P.Buf((W * S + 8) * 3 - 8, H * S); o.rect(0, 0, o.w, o.h, INK); A.forEach((a, k) => { for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) o.pset(x + k * (a.w + 8), y, a.get(x, y)); }); return o; });
  require('fs').writeFileSync(at('걷기.gif'), P.gif(fr, { delay: 80 }));
}
