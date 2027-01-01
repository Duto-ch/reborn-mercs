// 보스 등장(대각선으로 떨어져 쿵, 비스듬한 판에 크게 소개)과 처치(몸에서 빛이 새다가 폭발). 그림은 art/fx 의 slam crack leak trail rock (art/drafts/effects/보스/조각)
import { rgba, hexc } from './gl.js';
import { TRAIT } from './data.js';
const R = Math.random, W = 0xffffffff, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3;
const COL = { b_slime: '#7be05a', b_bull: '#ffa04a', b_scorpion: '#ffc23a', b_treant: '#9ae05a', b_dragon: '#7ad8ff', b_lava: '#ff7a2a', b_lich: '#5affa0', b_lion: '#a8d8ff', b_abyss: '#a06aff', b_demon: '#ff4a4a', b_succubus: '#ff5a9a' };
const SOIL = { grass: '#efe2c4', desert: '#ffe2ae', autumn: '#f0cfa6', volcano: '#c9a090', grave: '#b9aecb', sky: '#f6f2ff', abyss: '#a99ad8', castle: '#c0a8b8', carnival: '#d8b0c8' };
const FALL = .34, DUR = 1.05, stopX = (v, m) => v.vw - 78 + m.w / 2; // 싸우기 시작하는 자리(battle.js 의 march)
const cel = (v, Q, k, i, x, y, c = W, s = 1) => v.r.spr(Q, `f/${k}/${i}`, x, y, c, { sx: s, sy: s });
const rock = (v, o) => v.rk.push({ z: 0, t: 0, b: 0, ...o });
/** 땅을 치는 순간: 흙먼지 고리, 갈라진 금, 튀는 돌 */
function slam(v, x, y, s, crack) {
  v.pc.push({ k: 'slam', x, y, t: 0, s, c: hexc(SOIL[v.bio.id] || '#ffffff') }); if (crack) v.pc.push({ k: 'crack', x, y: y + 1, t: 0, hold: 1.6, c: W, s: 1 });
  for (let i = 0; i < 12; i++) { const d = R() < .5 ? -1 : 1; rock(v, { x: x + d * R() * 14, y: y - 4 + R() * 8, vx: d * (24 + R() * 90), vz: 90 + R() * 130, i: R() * 6 | 0 }); }
}
export function pieces(v, dt, ds) {
  v.pc = v.pc.filter((f) => { f.x -= ds; f.t += dt; const a = v.art.fx[f.k], i = Math.floor(f.t * 1000 / a.ms[0]); if (f.hold ? f.t > f.hold : i >= a.n) return false; cel(v, v.r.A, f.k, Math.min(a.n - 1, i), f.x, f.y, f.hold ? rgba(255, 255, 255, cl(2.4 * (1 - f.t / f.hold))) : f.c, f.s); return true; });
  v.rk = v.rk.filter((p) => { p.x += p.vx * dt - ds; p.vz -= 420 * dt; p.z += p.vz * dt; if (p.z < 0) { p.z = 0; p.vz *= -.4; p.vx *= .5; if (++p.b > 3) p.vz = 0; } if ((p.t += dt) > 1.5) return false; cel(v, v.r.A, 'rock', p.i, p.x, p.y - p.z - 3, rgba(255, 255, 255, cl((1.5 - p.t) * 3))); return true; });
}
/** full: 이름을 크게 소개한다. 되풀이하는 보스는 떨어지기만 한다 */
export function appear(v, ui, au, m, b, full) { v.en = { m, b, ui, au, full, t: 0, u: 0, st: 0, c: COL[m.k] || '#ffd23a' }; v.dimT = .45; ui.bossBar(0); }
export function enter(v, m, y, dt, b) {
  const e = v.en, r = v.r, tx = stopX(v, m), draw = (d) => { e.pass = 1; v.mon(m, y, d, b); e.pass = 0; }, go = (st) => { e.st = st; e.u = 0; }; e.t += v.rl; e.u += v.rl;
  if (e.st < 2) {
    const g = e.st ? 1 : Math.min(1, e.t); r.spr(r.A, 'x/shade', tx, y, rgba(10, 4, 22, .3 + .5 * g), { sx: m.w * .5 * g / 24, sy: m.w * .18 * g / 24, free: true }); v.sh = Math.max(v.sh, g * 1.1); if (R() < v.rl * 26 * g) rock(v, { x: tx + (R() - .5) * 90, y: y + (R() - .5) * 16, vx: 0, vz: 30 + R() * 50 * g, i: 4 + (R() * 2 | 0), t: 1.1, b: 2 });
    if (!e.st) { if (m.x <= tx + 26) go(1); return; }
    const k = Math.min(1, e.u / FALL), d = 210 * (1 - k * k), x0 = m.x, f = m.fly; m.x = tx + d * .625; m.fly = f + d * .78; m.born = 1; r.light(m.x, y - m.fly - m.h * .5, 110, hexc(e.c, .8)); cel(v, r.A, 'trail', Math.floor(v.rt * 22) % 8, m.x, y - m.fly - m.h * .4, hexc(e.c), Math.max(1, m.w / 62)); draw(0); m.x = x0; m.fly = f;
    if (k >= 1) { go(2); e.lt = 0; slam(v, tx, y, Math.max(1, m.w / 70), 1); v.stop(.08, 0); v.shake(9); v.kick(-4, -4); v.flash(.35, [1, .95, .85]); v.zoom = 1.13; v.ring(tx, y, 8, 150, hexc('#ffffff', .9), .45); v.dimT = 0; e.au.wallHit(true); for (const h of b.h) if (!h.dead) h.hop = 1; if (!e.full) e.ui.bossBar(1); }
    return;
  }
  e.lt += v.rl; m.sq = Math.exp(-e.lt * 9) * Math.cos(e.lt * 24); draw(dt);
  if (e.st === 2 && e.u > .42) { if (e.full) { v.slow(.05, 1.25); v.flash(.25); e.cut = 0; go(3); } else if (e.u > .8) { m.sq = 0; v.en = null; } }
  if (e.st === 3 && (e.cut += v.rl) > 1.31) { v.en = null; m.sq = 0; e.ui.bossBar(1); v.zoom = 1.1; v.flash(.4); v.shake(6); v.ring(m.x, y - m.h * .4, 10, 170, hexc(e.c), .5); }
}
/** 비스듬한 판에 두 배로 잡힌 보스와 이름 */
export function cutin(v) {
  const e = v.en, t = e.cut, r = v.r, Q = r.N, vw = v.vw, D = 1.15, i = cl(t / .16), o = cl((t - D) / .16), cy = v.hy + 6, H = 62 * out(i) * (1 - o), sl = 16, m = e.m; if (H < 1) return;
  if (!e.nm && t > .16) { e.nm = 1; e.ui.big(`<div class="bsn" style="--c:${e.c}"><b>${[...e.b.bn].map((c, j) => `<u style="--i:${j}">${c === ' ' ? '&nbsp;' : c}</u>`).join('')}</b><small>${TRAIT[e.b.boss][0]}</small></div>`, 1350); }
  const band = (h, c) => r.poly(Q, [-10, cy - h + sl, vw + 10, cy - h - sl, -10, cy + h + sl, vw + 10, cy + h - sl], c), s = -sl * 2 / (vw + 20); band(H + 5, rgba(24, 12, 30)); band(H + 2, hexc(e.c)); band(H, rgba(34, 18, 46));
  for (let k = 0; k < 16; k++) { const y = cy - H + ((k * 37.7) % (2 * H)), x = vw + 80 - ((t * 620 + k * 91) % (vw + 200)), L = 40 + k * 13 % 60, q = 1 + k % 3, Y = (a) => y + (a - vw / 2) * s; r.poly(Q, [x, Y(x), x + L, Y(x + L), x, Y(x) + q, x + L, Y(x + L) + q], hexc(e.c, .22 + .1 * (k % 3))); }
  const f = r.fr[v.step(m.k, v.rt * .5, '')], T = v.art.size, X = vw * .62 + (1 - i) * 90 - t * 7 - o * 80, Y = cy + m.h + 6; // 판 밖으로 나가는 곳은 두 도트 기둥마다 자른다
  for (let a = 0; a < f[3]; a += 2) { const x = X + (f[5] + a) * 2, w = Math.min(2, f[3] - a) * 2, c = cy + s * (x - vw / 2), y0 = Math.max(c - H, Y + f[6] * 2), y1 = Math.min(c + H, Y + (f[6] + f[4]) * 2), V = (q) => (f[2] + (q - Y) / 2 - f[6]) / T; if (y1 > y0) Q.quad(x, y0, x + w, y0, x, y1, x + w, y1, (f[1] + a) / T, V(y0), (f[1] + a + w / 2) / T, V(y1), W, f[0] * 2 << 8); }
}
/** 보스가 죽으면 빛이 새는 동안 전투를 늦추고, 다 새면 boom 이 터뜨린다. quick: 라운드마다 보스가 나오는 원정 */
export function dieStart(v, m, quick, boom) { if (v.dy?.on) v.dy.boom(v.dy.x); v.en = null; const len = quick ? .5 : DUR; v.dy = { m, boom, len, end: len + 1.3, t: 0, x: m.x, y: v.sy(m), n: m.fr || 'm/' + m.k, c: COL[m.k] || '#ffd23a', s: 0, on: 1 }; v.nums = []; v.dimT = 0; v.bk = v.rt; v.slow(.06, len + .1); v.stop(.16, 0); v.shake(6); v.flash(.5); }
export function dying(v, ds) {
  const d = v.dy; if (!d) return; d.x -= ds; d.t += v.rl; const { x, y, n, m } = d, cy = y - m.fly - m.h * .45, k = Math.min(1, d.t / d.len); if (!d.on) { if (d.t > d.end) v.dy = null; return; }
  v.sh = Math.max(v.sh, 1 + k * 3); const s = Math.floor(k * 12); if (s > d.s) { d.s = s; const a = s * 2.399 + .3; v.spark(x, cy, 8, hexc('#fff0b0'), 140); v.kick(-Math.cos(a) * 2.5, -Math.sin(a) * 2.5); }
  v.r.spr(v.r.A, n, x + (R() - .5) * 3 * k, y - m.fly, W, { flash: .08 + .6 * k * k, mode: 1, sx: 1 + k * .06, sy: 1 + k * .06 }); v.r.light(x, cy, 50 + 70 * k, rgba(255, 220, 150, .5 * k));
  if (k >= 1) { d.on = 0; d.boom(d.x); v.zoom = 1.14; v.shake(9); slam(v, d.x, y, 1.15); for (let i = 0; i < 3; i++) v.ring(d.x, cy, 10, 120 + i * 60, hexc(i ? d.c : '#ffffff'), .5 + i * .15); }
}
export function leak(v) { const d = v.dy, m = d.m; cel(v, v.r.N, 'leak', Math.min(14, Math.floor(d.t / d.len * 15)), d.x, d.y - m.fly - m.h * .45, W, 1.12); }
