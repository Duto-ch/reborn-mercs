// 레온딘 걷기 여덟 칸. node walk.js → 걷기.gif(지금 게임 | 새 걷기), 칸.png. 손발 자리와 타이밍만 마네킹을 보고 옮겼고 도트는 모두 레온딘 것이다.
// 가까운 쪽(왼쪽)은 방패 팔, 먼 쪽(오른쪽)은 검 든 팔. 팔과 다리는 늘 반대로 간다.
const P = require(process.env.CODIXEL || '/root/.claude/skills/codixel/core/pixel.js'), at = (f) => __dirname + '/' + f;
const body = P.load(at('body.png')), shield = P.load(at('shield.png')), sword = P.load(at('sword.png'));
const hx6 = (s) => { const n = parseInt(s.slice(1), 16); return (255 << 24 | (n & 255) << 16 | (n & 0xff00) | n >> 16) >>> 0; };
const W = 34, H = 30, OX = 9, GY = 27, S = 8, [INK, Q, B, F, R, WALL, FLOOR] = ['#2b1d2f', '#4a3020', '#332116', '#8a97ad', '#862518', '#7fa065', '#6b8c55'].map(hx6);
//          0 1  2  3  4  5  6  7
const UP = [1, 0, 0, 1, 1, 0, 0, 1];       // 몸이 솟는 도트
const NEAR = [[0, 0], [-1, -1], [-1, 0], [1, 0], [2, 0], [2, 0], [2, 0], [1, 0]];   // 방패 팔
const FAR = [[0, 0], [1, -1], [1, 0], [0, 0], [-1, 0], [-2, 0], [-1, 0], [0, 0]];    // 검 든 팔
const DEG = [0, -8, -5, 0, 8, 14, 10, 4], TURN = [0, 0, 0, 1, 1, 1, 1, 0];
// 다리: [발 왼쪽 칸, 발이 뜬 도트]. 몸통은 3~9칸
const NL = [[6, 1], [8, 0], [8, 0], [5, 0], [3, 0], [0, 0], [1, 0], [3, 1]], FL = [[4, 0], [3, 0], [3, 0], [4, 1], [6, 1], [8, 0], [8, 0], [6, 0]];
const px = (b, x, y, c) => b.pset(x + OX, y + GY - 17, c);
function leg(b, [x, z], up, near) { const hip = near ? 5 : 6; for (let y = 16 - up; y <= 16 - z; y++) { const k = (y - 15 + up) / (2 + up - z), hx = Math.round(hip + (x - hip) * k); for (const i of [0, 1]) px(b, hx + i, y, near ? (i ? F : Q) : B); } for (const i of [0, 1]) px(b, x + i, 17 - z, near ? B : INK); }
function arm(b, x, y) { for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) if ((i + j) % 2 || i === 1) px(b, x + i, y + j, i === 1 && j === 1 ? R : INK); }
function head(b, dy, turn) {
  const g = []; for (let y = 0; y < 12; y++) g.push(Array.from({ length: 13 }, (_, x) => body.get(x, y)));
  if (turn) { const mv = (y, a, z, fill) => { const r = g[y].slice(); for (let x = a; x <= z; x++) g[y][x + 1] = r[x]; g[y][a] = fill ?? r[a]; }; mv(6, 5, 7, body.get(4, 6)); mv(7, 6, 6, body.get(5, 7)); mv(8, 6, 6, body.get(5, 8)); mv(9, 3, 9, body.get(2, 9)); mv(10, 3, 9, body.get(2, 10)); mv(11, 3, 9, INK); }
  g.forEach((r, y) => r.forEach((c, x) => c && px(b, x, y + dy, c)));
}
/** 한 칸: 몸(방패까지)과, 손에 쥔 검의 자리 */
function cell(i) {
  const b = new P.Buf(W, H), u = UP[i], [nx, ny] = NEAR[i], [fx, fy] = FAR[i];
  leg(b, FL[i], u, 0); arm(b, 9 + fx, 14 - u + fy); leg(b, NL[i], u, 1);
  for (let y = 12; y < 16; y++) for (let x = 3; x < 10; x++) { const c = body.get(x, y); if (c) px(b, x, y - u, c); }
  head(b, -u, TURN[i]); arm(b, 1 + nx, 14 - u + ny);
  for (let y = 0; y < 8; y++) for (let x = 0; x < 7; x++) { const c = shield.get(x, y); if (c) px(b, x - 2 + nx, 11 + y - u + ny, c); }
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
  const bg = (o) => { o.rect(0, 0, o.w, o.h, WALL); o.rect(0, (GY + 1) * S, o.w, o.h, FLOOR); };
  P.save(P.sheet(cells.map((c, i) => ({ buf: big(c, bg), label: String(i + 1), scale: 1 })), { cols: 4 }), at('칸.png'));
  const fr = cells.map((c, i) => { const a = now(i / 8 * 2 * Math.PI / 11, bg), d = big(c, bg), o = new P.Buf(a.w * 2 + 8, a.h); o.rect(0, 0, o.w, o.h, INK); for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) { o.pset(x, y, a.get(x, y)); o.pset(x + a.w + 8, y, d.get(x, y)); } return o; });
  require('fs').writeFileSync(at('걷기.gif'), P.gif(fr, { delay: 80 }));
}
