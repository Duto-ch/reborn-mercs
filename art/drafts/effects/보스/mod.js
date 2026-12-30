// 보스 등장과 처치 시안. window.IN, window.OUT = now | a | b | c. shoot.py 가 게임에 끼워 넣는다
import { rgba, hexc } from './js/gl.js';
import * as D from './js/data.js';
const { view: v, B, ui } = G, r = v.r, R = Math.random, W = 0xffffffff, PI = Math.PI, cl = (x, a, b) => Math.min(b, Math.max(a, x)), fx = B.fx, old = { ...fx }, IN = window.IN, OUT = window.OUT;
const COL = { b_slime: '#7be05a', b_scorpion: '#ffc23a', b_treant: '#9ae05a', b_dragon: '#7ad8ff', b_lava: '#ff7a2a', b_lich: '#5affa0', b_lion: '#a8d8ff', b_abyss: '#a06aff', b_demon: '#ff4a4a', b_succubus: '#ff5a9a' };
const css = document.createElement('style'); css.textContent = `
.bn{position:absolute;left:0;top:96px;width:62%;padding:5px 0 6px 12px;color:#fff;text-shadow:var(--ol3)}
.bn i{position:absolute;inset:0 0 0 -20px;background:linear-gradient(90deg,#1a1024 60%,#1a102400);border-left:26px solid var(--c);transform:skewX(-14deg);transform-origin:0 0;animation:bnb .2s both,bno .25s var(--e,1.7s) forwards}
.bn b{position:relative;display:flex;font:30px/1.1 Sun;white-space:nowrap}.bn b u{text-decoration:none;animation:bnl .2s calc(var(--i)*.045s + .06s) both cubic-bezier(.2,1.6,.4,1),bno .2s var(--e,1.7s) forwards}
.bn small{position:relative;display:block;font:15px/1.3 Sun;color:var(--c);animation:bnl .2s .4s both,bno .2s var(--e,1.7s) forwards}
.bn.c{top:auto;bottom:25%;width:100%;padding-left:16px}.bn.c b{font-size:40px}.bn.c i{display:none}
#bossbar.in{animation:bbi .3s both steps(8)}@keyframes bbi{from{clip-path:inset(-9px 100% -9px -9px)}to{clip-path:inset(-9px -9px -9px -9px)}}
@keyframes bnb{from{transform:skewX(-14deg) scaleX(0)}}@keyframes bnl{from{opacity:0;scale:2.4}}@keyframes bno{to{opacity:0;translate:0 -8px}}`; document.head.append(css);
const let_ = (s) => [...s].map((c, i) => `<u style="--i:${i}">${c === ' ' ? '&nbsp;' : c}</u>`).join('');
const plate = (b, e = 1.7) => ui.big(`<div class="bn" style="--c:${COL[b.boss]};--e:${e}s"><i></i><b>${let_(b.bn)}</b><small>${D.TRAIT[b.boss][0]}</small></div>`, (e + .3) * 1000);
/** 그림의 일부(ax, ay, aw, ah)만 그린다 */
const piece = (Q, n, x, y, ax, ay, aw, ah, c = W, o = {}) => { const f = r.fr[n], T = r.art.size, X = x + f[5] + ax, Y = y + f[6] + ay; Q.quad(X, Y, X + aw, Y, X, Y + ah, X + aw, Y + ah, (f[1] + ax) / T, (f[2] + ay) / T, (f[1] + ax + aw) / T, (f[2] + ay + ah) / T, c, ((o.mode || 0) << 16 | f[0] * 2 << 8 | Math.min(255, (o.flash || 0) * 255)) >>> 0); };
const cover = (Q, c) => r.rect(Q, -12, -12, v.vw + 24, v.vh + 24, c), dust = (x, y, n, s = 1) => { for (let i = 0; i < n; i++) { const d = R() < .5 ? -1 : 1; v.part({ x: x + d * R() * 20, y: y + (R() - .5) * 8, vx: d * (40 + R() * 130) * s, vz: 10 + R() * 60, g: 120, drag: 2.5, c: hexc(['#f5e2c0', '#cbb08c', '#a8896a'][R() * 3 | 0], .9), s: R() < .4 ? 3 : 2, life: .5 + R() * .7, floor: 1 }); } };
let en = null, dy = null; const stopX = (m) => v.vw - 78 + m.w / 2;
if (IN !== 'now') fx.boss = (m, b) => {
  const big = ui.big; ui.big = () => {}; ui.boss(m, b); ui.big = big; en = { m, b, t: 0, c: COL[m.k], st: 0 }; v.dimT = IN === 'b' ? 0 : .5; clearTimeout(0);
  old.boss && B.fx.bg?.(); if (IN !== 'c') bar(1);
};
const bar = (h) => { const o = document.querySelector('#bossbar'); o.hidden = !!h; o.classList.toggle('in', !h); };
const land = (e, y) => { const m = e.m, x = e.x; e.st = 2; e.lt = 0; v.dimT = 0; plate(e.b); bar(0); return x; };
const mon = v.mon.bind(v), shadow = v.shadow.bind(v), frame = v.frame.bind(v), ramDraw = v.ramDraw.bind(v), num = v.num.bind(v);
v.frame = (b, dt, real) => { v.rl = v.stopT > 0 ? 0 : real; v.rr = real; frame(b, dt, real); };
v.shadow = (k, e, y) => { if (k === 1 && en?.m === e && en.st < 2 && IN !== 'b') return; shadow(k, e, y); };
v.mon = (m, y, dt, b) => {
  if (!en || en.m !== m) return mon(m, y, dt, b); const e = en, x0 = m.x; e.t += v.rr; m.x = e.x = Math.max(m.x, Math.min(m.x, stopX(m))); const tx = stopX(m), near = m.x <= tx + 18;
  if (IN === 'a') { // 하늘에서 쿵
    e.x = tx; if (e.st < 2) { const g = Math.min(1, e.t / 1.1); r.spr(r.A, 'x/shade', tx, y, rgba(10, 4, 22, .3 + .5 * g), { sx: m.w * .5 * g / 24, sy: m.w * .5 * g / 24 * .36, free: true }); if (R() < v.rr * 30 * g) v.part({ x: tx + (R() - .5) * 90, y: y + (R() - .5) * 20, vz: 20 + R() * 40 * g, g: 200, c: hexc('#d8c09c'), s: 1 + (R() < .4), life: .4, floor: 1 }); v.sh = Math.max(v.sh, g * 1.1); }
    if (!e.st) { if (near) { e.st = 1; e.f = 0; } else return; }
    if (e.st === 1) { e.f += v.rr / .17; const z = 260 * (1 - Math.min(1, e.f) ** 2); for (let i = 0; i < 6; i++) r.rect(r.F, tx + (i - 2.5) * m.w * .15, y - z - m.h - 60 - i * 13 % 30, 2, 70, hexc(i % 2 ? e.c : '#ffffff', .5), 3); m.x = tx; const f = m.fly; m.fly = z; m.born = 1; mon(m, y, 0, b); m.fly = f; m.x = x0;
      if (e.f >= 1) { land(e, y); v.stop(.07, 0); v.shake(9); v.kick(0, -4); v.flash(.3, [1, .95, .85]); v.zoom = 1.12; for (let i = 0; i < 3; i++) v.ring(tx, y, 8, 80 + i * 70, hexc(i ? '#e8d4b0' : '#ffffff', .9 - i * .2), .4 + i * .14); dust(tx, y, 80, 1.3); for (const h of b.h) if (!h.dead) b.later(Math.max(0, (tx - h.x) / 900), () => { h.hop = 1; }); } return; }
    if (e.st === 2) { e.lt += v.rr; const k = Math.exp(-e.lt * 9) * Math.cos(e.lt * 24), a = cl(1.6 - e.lt * .8, 0, 1); for (let i = 0; i < 9; i++) { let px = tx, py = y + 1; const an = i / 9 * PI * 2 + .3, q = e.lt < .06 ? .5 : 1; for (let j = 1; j < 5; j++) { const L = j * (6 + i % 3 * 2) * q, nx = tx + Math.cos(an + ((i * 7 + j * 5) % 5 - 2) * .11) * L * 1.5, ny = y + 1 + Math.sin(an + ((i * 5 + j * 3) % 5 - 2) * .11) * L * .5; v.seg(r.A, px, py, nx, ny, 3.4 - j * .6, rgba(24, 12, 30, a * .85), 0); px = nx; py = ny; } }
      m.x = Math.min(x0, Math.max(x0, tx)); e.sq = k; const s = r.spr.bind(r); r.spr = (Q, n, X, Y, c, o) => s(Q, n, X, Y, c, o && { ...o, sx: (o.sx ?? 1) * (1 + .3 * k), sy: (o.sy ?? 1) * (1 - .32 * k) }); m.x = x0; mon(m, y, dt, b); delete r.spr; if (e.lt > 2) en = null; return; }
  }
  if (IN === 'b') { // 어둠 속 그림자
    const k = e.st ? cl(1 - e.lt / .35, 0, 1) : cl(e.t / .3, 0, 1); e.dk = k;
    if (!e.st) { e.sp = (e.sp || 0) + v.rr; if (e.sp > .36) { e.sp = 0; v.shake(3.4); v.kick(0, -1.5); dust(m.x, y, 10, .5); } if (m.x <= tx + 2) { land(e, y); v.flash(.6); v.shake(8); v.zoom = 1.14; v.ca = .025; e.roar = 0; for (const h of b.h) if (!h.dead) { h.hop = .6; v.part({ x: h.x, y: v.sy(h), vx: -60, vz: 20, g: 90, c: hexc('#e8d4b0'), s: 2, life: .5 }); } } } else e.lt += v.rr;
    if (e.st) { m.x = x0; mon(m, y, dt, b); if (e.lt < .75) { if ((e.roar -= v.rr) <= 0) { e.roar = .11; v.ring(m.x - m.w * .3, y - m.h * .6, 10, 190, hexc(e.c, .8), .5); v.sh = Math.max(v.sh, 4); } } if (e.lt > 2) en = null; return; }
    const st = v.step(m.k, m.ph * .8, ''); m.ph += dt; e.d = () => { cover(r.N, rgba(8, 4, 18, .86 * k)); r.glow(m.x, y - m.h * .5, 78 + 5 * Math.sin(v.t * 9), hexc(e.c, .8 * k), r.N); r.glow(m.x, y - m.h * .5, 40, hexc(e.c, .5 * k), r.N); for (const [a, q] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) r.spr(r.N, st, m.x + a, y - Math.abs(Math.sin(e.sp / .36 * PI)) * 3 + q, hexc(e.c), { mode: 2 }); r.spr(r.N, st, m.x, y - Math.abs(Math.sin(e.sp / .36 * PI)) * 3, rgba(12, 6, 22), { mode: 2 }); }; m.born = 1; return;
  }
  if (IN === 'c') { m.x = x0; mon(m, y, dt, b); // 사선 컷인
    if (!e.p) { e.p = 1; v.flash(.25); v.shake(3); } e.d = () => cutin(e); if (e.t > 1.25 && !e.st) { e.st = 2; v.dimT = 0; v.flash(.5); v.shake(8); v.zoom = 1.12; v.ring(m.x, y - m.h * .4, 10, 170, hexc(e.c), .5); dust(m.x, y, 40); } if (e.t > 1.9) en = null; return; }
};
const cutin = (e) => { // 비스듬한 판에 크게 잡힌 보스와 이름
  const Q = r.N, t = e.t, vw = v.vw, vh = v.vh, i = cl(t / .16, 0, 1), o = cl((t - 1.12) / .16, 0, 1), cy = v.hy + 6, H = 62 * (1 - (1 - i) ** 3) * (1 - o), sl = 16; if (H < 1) return; if (!e.nm && t > .16) { e.nm = 1; ui.big(`<div class="bn c" style="--c:${e.c};--e:.95s"><b>${let_(e.b.bn)}</b><small>${D.TRAIT[e.b.boss][0]}</small></div>`, 1300); }
  const band = (h, c, d = 0) => r.poly(Q, [-10, cy - h + sl + d, vw + 10, cy - h - sl + d, -10, cy + h + sl + d, vw + 10, cy + h - sl + d], c); band(H + 5, rgba(24, 12, 30)); band(H + 2, hexc(e.c)); band(H, rgba(34, 18, 46));
  for (let k = 0; k < 16; k++) { const y = cy - H + ((k * 37.7) % (2 * H)), x = vw + 80 - ((t * 620 + k * 91) % (vw + 200)), L = 40 + k * 13 % 60, s = -sl * 2 / (vw + 20), q = 1 + k % 3; r.poly(Q, [x, y + (x - vw / 2) * s, x + L, y + (x + L - vw / 2) * s, x, y + q + (x - vw / 2) * s, x + L, y + q + (x + L - vw / 2) * s], hexc(e.c, .22 + .1 * (k % 3))); }
  const m = e.m, n = v.step(m.k, v.t * .5, ''), S = 2, X = vw * .62 + (1 - i) * 90 - t * 7 - o * 80, f = r.fr[n], top = (x) => cy - H - sl * 2 / (vw + 20) * (x - vw / 2), bot = (x) => cy + H - sl * 2 / (vw + 20) * (x - vw / 2), Y = cy + m.h * S * .5 + 6, T = r.art.size;
  for (let a = 0; a < f[3]; a += 2) { const x = X + (f[5] + a) * S, w = Math.min(2, f[3] - a) * S, y0 = Math.max(top(x), Y + f[6] * S), y1 = Math.min(bot(x), Y + (f[6] + f[4]) * S); if (y1 <= y0) continue; const u0 = (f[1] + a) / T, u1 = (f[1] + a + w / S) / T, V = (q) => (f[2] + (q - Y) / S - f[6]) / T; Q.quad(x, y0, x + w, y0, x, y1, x + w, y1, u0, V(y0), u1, V(y1), W, (f[0] * 2 << 8) >>> 0); }
};
// ── 처치 ──
const boom = (d) => { d.m.x = d.x; old.die(d.m, d.g, d.st, d.h); d.on = 2; v.zoom = 1.14; v.shake(9); };
if (OUT !== 'now') { fx.die = (m, g, st, h) => { if (!m.boss) return old.die(m, g, st, h); dy = { m, g, st, h, t: 0, x: m.x, y: v.sy(m), n: m.fr || 'm/' + m.k, c: COL[m.k], on: 1, s: [] }; document.querySelector('#bossbar').hidden = true; v.nums = []; v.slow(.06, { a: 1.15, b: 1.2, c: 1.5 }[OUT]); v.stop(OUT === 'b' ? .1 : .16, 0); v.shake(6); v.flash(.5); };
  const pk = ui.picker.bind(ui); ui.picker = (...x) => { if (!dy) pk(...x); }; /* 유물 고르기 창은 연출이 끝난 뒤에 */ const bio = v.biome.bind(v); v.biome = async (b, now) => { await bio(b, now); if (dy && v.trans) v.trans = -2.6; }; }
const dying = (ps) => {
  const d = dy; if (!d) return; d.x -= ps; const t = d.t += v.rr, { x, y, n, m } = d, f = r.fr[n], cx = x, cy = y - m.h * .45;
  if (OUT === 'a' && d.on === 1) { // 빛이 새어 나오다 폭발
    const k = cl(t / 1.0, 0, 1); v.sh = Math.max(v.sh, 1 + k * 3); while (d.s.length < Math.floor(k * 11)) { const a = d.s.length * 2.4 + R() * .5; d.s.push({ a, t }); v.play('hit', x + (R() - .5) * m.w * .8, y - R() * m.h * .8, { real: 1 }); v.spark(cx, cy, 10, hexc('#fff0b0'), 140); v.kick(Math.cos(a) * 2.5, Math.sin(a) * 2.5); }
    for (const s of d.s) { const q = cl((t - s.t) / .12, 0, 1), L = 210 * q, w = (.034 + .02 * Math.sin(t * 20 + s.a)) * L, C = Math.cos(s.a + t * .3), S = Math.sin(s.a + t * .3); r.poly(r.N, [cx, cy, cx + C * L + S * w, cy + S * L - C * w, cx, cy, cx + C * L - S * w, cy + S * L + C * w], hexc(d.s.indexOf(s) % 3 ? '#fff2c0' : d.c, .5 * (1 - .3 * k)), 3); }
    const j = (R() - .5) * 3 * k; r.spr(r.A, n, x + j, y, W, { flash: .1 + .75 * k * k, mode: 1, sx: 1 + k * .06, sy: 1 + k * .06 }); r.light(cx, cy, 50 + 70 * k, rgba(255, 220, 150, .5 * k)); r.glow(cx, cy, 16 + 26 * k, hexc('#ffdc8a', .5 * k), r.N); if (t > 1.05) { boom(d); for (let i = 0; i < 3; i++) v.ring(cx, cy, 10, 120 + i * 60, hexc(i ? d.c : '#ffffff'), .5 + i * .15); dust(x, y, 60, 1.4); v.coin(x, y, 30, 24); } }
  if (OUT === 'b' && d.on === 1) { // 한칼에 두 동강
    const hold = .42, w = f[3], h = f[4], cutY = (a) => h * .62 - a / w * h * .34; if (t < hold) { v.hb.length = 0; d.top = () => { cover(r.N, rgba(14, 6, 22)); r.spr(r.N, n, x, y, hexc('#fff4e0'), { mode: 2 }); const q = cl((t - .06) / .1, 0, 1), a = cl((hold - t) / .16, 0, 1), L = v.vw * 1.2, mx = x + f[5] + w / 2, my = y + f[6] + h * .45, sl = -h * .34 / w, X0 = mx - L, X1 = X0 + 2 * L * q; v.seg(r.N, X0, my - L * sl, X1, my + (X1 - mx) * sl, 5 * a + 1, hexc(d.c)); v.seg(r.N, X0, my - L * sl, X1, my + (X1 - mx) * sl, 2.4 * a + .6, hexc('#e8322a')); }; }
    else { if (!d.k) { d.k = 1; d.top = 0; v.flash(.55); v.shake(7); v.ca = .03; for (let i = 0; i < 40; i++) { const a = R() * w; v.part({ x: x + f[5] + a, y, z: -(f[6] + cutY(a)), vx: (R() - .3) * 130, vz: R() * 90, g: 200, c: hexc(R() < .5 ? d.c : '#fff4d0'), add: 1, s: 2, life: .7, floor: 1 }); } }
      const q = t - hold, e = q * q; for (let a = 0; a < w; a += 2) { const c = Math.round(cutY(a)), ww = Math.min(2, w - a); piece(r.A, n, x, y, a, c, ww, h - c, W, { flash: q * .5 }); piece(r.A, n, x - q * 62 - e * 14, y + q * 21 + e * 34, a, 0, ww, c, W, { flash: q * .5 }); r.rect(r.F, x + f[5] + a, y + f[6] + c, 2, 2, hexc(d.c, .9 - q), 3); } if (q > .7) { boom(d); dust(x, y, 50); } } }
  if (OUT === 'c' && d.on) { // 재가 되어 날아가고 빛기둥이 선다
    const q = 3, k = cl((t - .2) / 1.2, 0, 1), w = f[3], h = f[4], up = cl((t - .15) / .4, 0, 1), a = d.on === 2 ? cl(1 - (t - 1.4) / .7, 0, 1) : up; for (const [z, c] of [[26, .09], [15, .12], [5, .22]]) { const p = z * (.8 + .2 * Math.sin(t * 9 + z)) * a; r.rect(r.N, x - p, -12, p * 2, y + 12, hexc(z > 25 ? d.c : '#fff4d0', c * a), 3); } r.light(cx, cy, 80, rgba(255, 240, 200, .35 * a)); v.dimT = d.on === 1 ? .6 : 0;
    if (d.on === 1) { for (let b = 0; b < h; b += q) for (let g = 0; g < w; g += q) { const e = ((g * 13 + b * 29) % 17) / 17 * .22 + b / h * .78 - k * 1.05; if (e < 0) continue; if (e < .035 && R() < .22) v.part({ x: x + f[5] + g, y, z: -(f[6] + b), vx: 10 + R() * 40, vz: 40 + R() * 70, c: hexc(R() < .5 ? d.c : '#fff0c0'), add: 1, s: R() < .5 ? 3 : 2, life: .7 + R() * .6 }); piece(r.A, n, x, y, g, b, Math.min(q, w - g), Math.min(q, h - b), W, { flash: e < .06 ? 1 : .12 * up }); }
      if (t > 1.42) { d.on = 2; v.play('boss_death', x, y, { real: 1 }); v.flash(.4, [1, .95, .75]); v.shake(6); v.ring(x, y, 10, 170, hexc('#fff2c8'), .7); for (let i = 0; i < 44; i++) v.coins.push({ x: x - 70 + R() * 120, y: v.ly + R() * 50, z: 150 + R() * 130, vx: 0, vz: -40, t: -R() * .35, ph: R() * 4, st: 0, w: 1 + R() * .7 }); v.loot('x/stone', x, y, 6); window.G.au?.bossKill?.(); } } }
  if (d.on === 2 && t > 2.6) dy = null;
};
const parts = v.parts.bind(v); v.parts = (dt) => parts(dy ? v.rl : dt); /* 전투가 느려져도 조각과 불티는 제 속도로 */
let ps; v.ramDraw = (b, dt) => { dying(b.scroll - (ps ?? b.scroll)); ps = b.scroll; ramDraw(b, dt); }; const numbers = v.numbers.bind(v); v.numbers = (d) => { numbers(d); if (en?.d && (IN !== 'b' || !en.st)) en.d(); if (dy?.top) dy.top(); };
