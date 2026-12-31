// 일반 칸을 처음 깼을 때: 용병단이 오른쪽으로 튀어 나가고, 땅이 휙 흐른 뒤 왼쪽에서 미끄러져 들어온다. 보이는 자리만 옮기고 전투는 그대로 흐른다
import { rgba, hexc } from './gl.js';
import { STG, fmt as F } from './data.js';
import { big } from './finisher.js';
const PI = Math.PI, W = 0xffffffff, GOLD = hexc('#ffd968'), EDGE = hexc('#8a4a1c'), cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3, inn = (k) => k ** 3, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, seg = (t, a, b) => cl((t - a) / (b - a)), rnd = (n) => { const s = Math.sin(n * 127.1) * 43758.5; return s - Math.floor(s); };
const END = 1.75;
export function start(v, n, rw) { v.go = { t: 0, n: [...STG.name(n + 1)], rw }; }
/** 한 프레임: 용병을 잠깐 옮겨 놓고 draw 로 그린 뒤 제자리로 되돌린다. 시간은 전투의 시간이라 배속과 멈춤을 따른다 */
export function frame(v, b, dt, draw) {
  const g = v.go; if (!v.ult?.up) g.t += dt; const t = g.t, X = b.h.map((h) => h.x); if (t > .1 && t < .7) b.scroll += 536 * dt;
  b.h.forEach((h, j) => { const o = seg(t, .06 + j * .03, .34 + j * .03), i = seg(t, .52 + j * .04, .86 + j * .04); if (!h.dead) h.x += o < 1 ? inn(o) * (v.vw + 70) - 10 * Math.sin(PI * cl(o * 3)) : i < 1 ? (out(i) - 1) * 170 : 0; });
  draw(); b.h.forEach((h, j) => { h.x = X[j]; }); if (t > END) v.go = null;
}
/** 용병 위에: 속도선, 번호, 보상 */
export function over(v) {
  const g = v.go; if (!g) return; const { t } = g, r = v.r, vw = v.vw, c = vw / 2;
  if (t > .12 && t < .85) for (let i = 0; i < 22; i++) { const z = rnd(i), w = vw + 160; r.rect(r.N, ((i * 61 - t * (900 + z * 500)) % w + w) % w - 90, v.hy - 30 + z * (v.vh - v.hy + 30), 50 + z * 60, i % 4 ? 1 : 2, rgba(255, 250, 230, .55)); }
  if (t > .8 && !g.d) { g.d = 1; v.shake(4); for (const h of v.b.h) if (!h.dead) v.play('dust', h.x + 8, v.sy(h) + 2); }
  const a = seg(t, .3, .46); if (a > 0) { const x = c + (out(a) - 1) * vw + inn(seg(t, 1, 1.2)) * vw; g.n.forEach((h, i, L) => { const X = x + (i - (L.length - 1) / 2) * 27 - (v.art.glyph[h] ?? 5) * 1.5; for (let q = 4; q >= 0; q--) r.spr(r.N, 'g/' + h, X, v.hy - 24 + q, q ? EDGE : GOLD, { sx: 3, sy: 3, free: true }); }); }
  if (t > .6) { // 다이아는 위의 재화 칸으로, 강화석은 아래 대장간 쪽으로
    if (!g.to) { const f = document.querySelector('#field')?.getBoundingClientRect(), p = document.querySelector('#pm')?.getBoundingClientRect(); g.to = p?.width ? [(p.left - f.left + 12) / f.width * vw, (p.top + p.height / 2 - f.top) / f.width * vw] : [vw * .75, 0]; }
    const u = t - .6; [['x/gem', g.rw.gem, g.to], ['x/stone', g.rw.stone, [c, v.vh + 12]]].forEach(([k, n, to], i) => { const p = back(seg(u, i * .07, .25 + i * .07)), f = inn(seg(u, .62 + i * .08, .95 + i * .08)); if (u <= i * .07 || f >= 1) return; const x = c - 34 + i * 48 * p, y = v.hy + 26 - Math.sin(PI * seg(u, 0, .3)) * 10; r.spr(r.N, k, x + (to[0] - x) * f, y + (to[1] - y) * f, W); if (!f) r.text(r.N, '+' + F(n), x + 7, y - 5, GOLD, 1, 0); });
  }
}

// ── 새로운 장: 용병단이 튀어 나가면 땅이 옆으로 늘어나고, 새 땅이 밀려든 뒤 튕겨 돌아온다 ──
const LEN = 1.4, SWAP = .78, spring = (k) => 1 - Math.exp(-6 * k) * Math.cos(k * 9), NONE = { P: 1e9, list: [] };
/** 새 땅의 그림(im)을 받아 두고 보스 처치가 끝나기를 기다린다. set 은 지역을 정말로 바꾸는 일 */
export function depart(v, bio, im, set, n) { v.mv = { t: 0, bio, im, set, n, on: 0 }; }
export const moving = (v) => v.mv?.on;
export function travel(v, b, dt, real, draw) {
  const m = v.mv; if (!m.on) { if (v.ult?.up || (v.dy && (v.dy.on || v.dy.t < v.dy.len + .6))) return draw(dt); m.on = 1; m.X = b.h.map((h) => h.x); v.stop(LEN - .05, -9); v.r.setTexture(3, m.im, true); v.flow = null; for (const h of b.h) h.an = h.kb = h.hop = 0; }
  const t = m.t += real, up = seg(t, .16, .46), L = b.h, foe = b.m, sv = b.sv;
  b.scroll += 1500 * (t < .8 ? up : 1 - out(seg(t, .8, 1.1))) * real; if (t < .16) v.zoom = 1 + t * .5;
  if (t > .17 && !m.a) { m.a = 1; v.kick(-4, 0); v.shake(6); for (const h of L) if (!h.dead) v.play('dust', h.x - 6, v.sy(h) + 2, { real: 1 }); }
  if (t > SWAP && !m.sw) { m.sw = 1; m.set(); for (const h of L) { h.x = h.fx; h.y = h.fy; } } if (t > .6 && !m.ti) { m.ti = 1; v.land?.(m.n); }
  if (t > 1.06 && !m.d) { m.d = 1; v.shake(8); v.kick(4, 0); v.zoom = 1.08; v.flash(.22, [1, .97, .88]); for (const h of L) if (!h.dead) for (let q = 0; q < 3; q++) v.play('dust', h.x + 12 - q * 15, v.sy(h) + 2, { real: 1 }); const P = v.bio.pc.map((c) => hexc(c)); for (let i = 0; i < 34; i++) v.part({ x: 20 + rnd(i) * 60, y: v.hy + 30 + rnd(i + 9) * 70, vx: 120 + rnd(i + 20) * 260, vy: -30 - rnd(i + 30) * 90, c: P[i % P.length], add: 1, life: .5 + rnd(i) * .5 }); }
  L.forEach((h, j) => { m.X[j] = h.x; const o = seg(t, .16 + j * .025, .4 + j * .025), i = seg(t, .84 + j * .03, 1.18 + j * .03); h.ph += real; if (!h.dead) h.x += m.sw ? (out(i) - 1) * 190 : -9 * Math.sin(PI / 2 * seg(t, 0, .16)) + inn(o) * (v.vw + 80); });
  b.m = []; b.sv = 99; draw(0); b.m = foe; b.sv = sv; L.forEach((h, j) => { h.x = m.X[j]; }); if (t > LEN) v.mv = null;
}
/** 땅. view.back 이 그리는 것을 줄마다 가로로 늘린다. 층이나 타일 바닥이 있는 땅도 그대로 된다 */
export function land(v, b, t, B) {
  const m = v.mv, T = m.t, up = seg(T, .16, .46), k = T < .8 ? inn(up) : 1 - spring(seg(T, .8, 1.3)), front = v.vw * 1.4 - seg(T, .44, .76) * v.vw * 1.9, r = v.r, keep = [r.layer, r.beam, v.meta, v.far, v.near, v.bio], c = v.vw / 2, A = -14, Z = v.vw + 14;
  const edge = (g, gy) => cl(front + (rnd(g + 20) - .5) * 80 - Math.max(0, gy) * .25, A, Z);
  const pass = (tex, side) => { r.layer = (Q, i, sx, sy, w, h, dx, dy, sc) => {
    const S = r.tex[i === 1 ? tex : i], wide = w > v.vw && h > 1, s0 = Math.round((sx + (sc || 0)) * r.S) / r.S; for (let y = dy, e; y < dy + h; y = e) { e = Math.min(dy + h, (Math.floor(y / 2) + 1) * 2); if (e < -14 || y > v.vh + 14) continue;
      const g = Math.floor(y / 4), gy = y - v.hy, st = Math.max(wide ? .8 : 1, 1 + k * Math.abs(k) * 15 * (gy < 0 ? .55 + .3 * rnd(g) : .8 + gy / 90 + rnd(g) * .5)), f = edge(g, gy); let a = side > 0 ? f : A, z = side < 0 ? f : Z; if (!wide) { a = Math.max(a, c + (dx - c) * st); z = Math.min(z, c + (dx + w - c) * st); } if (z <= a) continue;
      const u = (x) => (s0 + c + (x - c) / st - dx + (wide ? (1 - 1 / st) * rnd(g) * 200 : 0)) / S.w; Q.quad(a, y, z, y, a, e, z, e, u(a), (sy + y - dy) / S.h, u(z), (sy + e - dy) / S.h, W, (i === 1 ? tex : i) << 8); } }; };
  r.beam = () => {}; if (Math.abs(k) > .12) v.far = v.near = NONE; // 땅이 늘어나는 동안 소품은 쉰다
  pass(1, m.sw ? 0 : -1); v.back(b, t, B);
  if (!m.sw && front < Z + 40) { v.meta = v.art.bg[m.bio.id]; v.bio = m.bio; v.far = v.near = NONE; pass(3, 1); v.back({ scroll: b.scroll, bio: m.bio }, t, m.bio); }
  [r.layer, r.beam, v.meta, v.far, v.near, v.bio] = keep;
  if (!m.sw) for (let y = -14; y < v.vh + 14; y += 2) { const g = Math.floor(y / 4), f = edge(g, y - v.hy); if (f > A && f < Z) r.rect(r.N, f - 3, y, 7 + rnd(g) * 26, 2, rgba(255, 250, 226, .95)); }
  if (T > .18 && T < 1.05) for (let i = 0; i < 24; i++) { const z = rnd(i + 5), w = v.vw + 200; r.rect(r.N, ((i * 61 - T * (1000 + z * 600)) % w + w) % w - 110, -8 + z * (v.vh + 8), 50 + z * 70, i % 4 ? 1 : 2, rgba(255, 250, 230, .6 * Math.min(1, Math.abs(k) * 2))); }
  if (T > .16) for (const h of b.h) if (!h.dead) for (let q = 3; q; q--) big(v, h, h.c.idle[0], h.x - q * 6, v.sy(h), 1, rgba(255, 236, 180, (.5 - q * .12) * (1 - seg(T, 1.1, 1.3))), 2, r.A);
}
