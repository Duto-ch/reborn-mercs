// 스테이지 넘어가기 시안. window.K = now a b c, 일반 칸이면 ST, 장이 바뀌면 CH 를 튼다. 진짜 게임 위에 얹어 찍는다(shoot.py)
import { rgba, hexc } from './js/gl.js';
import { loadImg } from './js/view.js';
import { STG, BIOMES } from './js/data.js';
const { B, view: v, ui } = G, r = v.r, K = window.K, MT = window.META, IMG = window.IMGS, W = 0xffffffff, PI = Math.PI, cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), out = (k) => 1 - (1 - k) ** 3, inn = (k) => k * k * k, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, seg = (t, a, b) => cl((t - a) / (b - a));
const INK = hexc('#2b1d2f'), DARK = hexc('#1a1020'), GOLD = hexc('#ffd968'), CREAM = hexc('#fff6e6');
ui.picker = () => {}; ui.guide = () => {};
{ // 조각과 땅 그림 아홉을 a3 아래 빈 줄에 붙인다
  const a = await loadImg('./art/a3.webp'), c = document.createElement('canvas'); c.width = c.height = v.art.size; const g = c.getContext('2d'); g.drawImage(a, 0, 0); let y = 1000;
  for (const k in MT) { const i = new Image(); i.src = IMG[k]; await i.decode(); g.drawImage(i, 0, y); const m = MT[k]; for (let q = 0; q < m.n; q++) r.fr[`t/${k}/${q}`] = [3, q * m.w, y, m.w, m.h, -m.ax, -m.ay]; y += m.h + 2; }
  for (const [n, b] of BIOMES.entries()) { const im = await v.loadBg(b.id), hz = v.art.bg[b.id].hz, x = n * 40; for (let j = -18; j < 18; j++) { const w = Math.floor(Math.sqrt(18 * 18 - (j + .5) ** 2)); g.drawImage(im, 60 + 18 - w, hz - 6 + j, w * 2, 1, x + 18 - w, y + 18 + j, w * 2, 1); } r.fr['t/land/' + n] = [3, x, y, 36, 36, -18, -18]; }
  r.setTexture(6, c);
}
const cel = (k, i, x, y, c = W, o = {}) => r.spr(r.N, `t/${k}/${i}`, x, y, c, o), num = (s, x, y, z, c = W) => r.text(r.N, s, x, y, c, z), full = (c) => r.rect(r.N, -14, -14, v.vw + 28, v.vh + 28, c);
/** 용병을 Z 배로: 몸, 무기, 손 그대로. finisher.js 의 big 과 같다 */
function big(h, i, X, Y, Z, col = W, mode = 0) {
  const c = h.c, T = v.art.size, at = (x, y) => [X - x * Z, Y + y * Z], rf = c.rf?.[i], put = (n, g) => { const f = r.fr[n]; if (f) r.N.quad(...g(f[5], f[6]), ...g(f[5] + f[3], f[6]), ...g(f[5], f[6] + f[4]), ...g(f[5] + f[3], f[6] + f[4]), f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, col, f[0] * 2 << 8 | mode << 16); }, body = () => put(`c/${h.id}/${i}`, at);
  if (!rf) return body(); const [wx, wy, d, bh, hs] = rf, a = -d * PI / 180, A = Math.cos(a), S = Math.sin(a), wp = () => put('w/' + h.id, (u, w) => { u = c.wp[0] - u; w -= c.wp[1]; const [x, y] = at(wx, wy); return [x + (u * A - w * S) * Z, y + (u * S + w * A) * Z]; });
  if (bh) wp(); body(); if (!bh) wp(); for (const e of hs) put('h/' + h.id, (x, y) => at(e[0] + 4 - x, e[1] + y));
}
const puffs = [], dust = (x, y) => puffs.push({ x, y, t: 0 });
const team = () => B.h.filter((h) => !h.dead), idle = (h, t) => h.c.idle[Math.floor(t * 9) % h.c.idle.length];
let S = null, C = null; // S 일반 칸, C 장 넘어가기
// ── 보상: 글 대신 그림과 수. 튀어나왔다가 위 재화 칸으로 날아간다 ──
function loot(s, x, y, t) { [['x/gem', s.rw.gem, .84], ['x/stone', s.rw.stone, .6]].forEach(([k, n, to], i) => { const a = back(seg(t, i * .07, .25 + i * .07)), f = inn(seg(t, .62 + i * .08, .95 + i * .08)); if (a <= 0 || f >= 1) return; const X = x + i * 44 * a, Y = y - Math.sin(PI * seg(t, 0, .3)) * 10, q = [X + (v.vw * to - X) * f, Y + (8 - Y) * f]; r.spr(r.N, k, q[0], q[1], W, { sx: 1, sy: 1 }); if (!f) num('+' + n, q[0] + 18, q[1] - 5, 1, GOLD); }); }
const ST = {
  a(s, t, ds) { // 이정표 깃발: 앞에서 다가온 깃대의 천이 확 펴지고 그 곁을 지나간다
    s.x = (s.x ?? v.vw * .8) - ds; const y = v.ly + 28, up = t < .16 ? 1 - back(t / .16) : 0, i = t < .2 ? 0 : t < .5 ? Math.floor((t - .2) / .06) : 5 + Math.floor((t - .5) / .06) % 6; r.spr(r.N, 'x/shade', s.x, y, rgba(18, 10, 32, .4), { sx: .5, sy: .16 }); cel('flag', Math.min(i, 10), s.x, y + up * 70 * (t < .16));
    if (!s.p && t > .16) { s.p = 1; v.shake(3); dust(s.x, y); v.spark(s.x + 24, y - 55, 14, GOLD, 120); } if (t > .34) num(STG.name(s.n + 1), s.x + 25, y - 61 + Math.round(Math.sin(t * 9)), 1); if (t > .3) loot(s, s.x + 8, y - 26, t - .3); return t > 1.75;
  },
  b(s, t) { // 질주: 땅이 세 배로 흐르고, 번호 띠가 화면을 가로지른다
    if (t < .75) B.sv = 300; const y = v.hy - 13, k = out(seg(t, 0, .16)), e = inn(seg(t, .95, 1.15)), L = -40 + (v.vw + 100) * e, R = -40 + (v.vw + 100) * k, sk = 10;
    for (let i = 0; i < 16; i++) { const z = (i * 73) % 97 / 97, X = ((i * 61 - t * (520 + z * 300)) % (v.vw + 120) + v.vw + 120) % (v.vw + 120) - 60; if (t < .8) r.rect(r.N, X, v.hy + 4 + z * (v.vh - v.hy), 26 + z * 40, 1, rgba(255, 250, 230, .5)); }
    if (R > L) { const q = (a, b, c) => r.poly(r.N, [L + sk, y + a, R + sk, y + a, L - sk, y + b, R - sk, y + b], c); q(-15, 15, GOLD); q(-13, 13, DARK); q(-11, 11, hexc('#7c2032')); }
    const c = v.vw / 2, u = seg(t, .28, .42); { const w = e * (v.vw + 40); if (u < 1) num(STG.name(s.n), c - inn(u) * v.vw, y - 12, 2, rgba(200, 180, 190)); if (u > 0) num(STG.name(s.n + 1), c + (1 - out(u)) * v.vw + w, y - 12, 2, GOLD); } if (u >= 1 && !s.p) { s.p = 1; v.shake(5); v.kick(4, 0); v.spark(c, y, 22, GOLD, 170); } if (t > .45) loot(s, c - 34, y + 31, t - .45); return t > 1.6;
  },
  c(s, t) { // 문장: 위에서 쾅 찍히고, 띠의 번호가 다음으로 넘어간다
    const x = v.vw / 2, y = v.hy - 2, k = seg(t, 0, .13), e = inn(seg(t, 1.0, 1.18)), z = 1 + (1 - k) * 2.2; if (k < 1) return cel('seal', 0, x, y - (1 - k) * 40, rgba(255, 255, 255, k), { sx: z, sy: z, free: true }); if (!s.p) { s.p = 1; v.shake(7); v.kick(0, 5); v.ring(x, y, 24, 90, GOLD, .35); v.spark(x, y, 26, GOLD, 180); }
    const Y = y - e * 130; const i = t > .34 && t < .56 ? 1 + Math.floor((t - .34) / .055) : 0; cel('seal', Math.min(4, i), x, Y); const w = back(seg(t, .13, .27)), fl = seg(t, .42, .56), f = Math.abs(1 - fl * 2); cel('ribbon', 0, x, Y + 27, W, { sx: w, sy: Math.max(.08, f), free: true }); if (w > .9 && f > .5) num(STG.name(s.n + (fl > .5)), x, Y + 20, 1, fl > .5 ? GOLD : CREAM); if (t > .5) loot(s, x - 34, y + 50, t - .5); return t > 1.6;
  },
};
/** 새 땅의 이름. 비스듬한 판 위에 장 번호와 이름이 차례로 박힌다 */
function title(c) { const n = c.n + 1, o = document.querySelector('#big'), b = STG.bio(n); o.innerHTML = `<div class="lnd"><i></i><b>${STG.ch(n)}장</b><em>${[...b.n].map((h, i) => `<s style="animation-delay:${.08 + i * .035}s">${h === ' ' ? '&nbsp;' : h}</s>`).join('')}</em></div>`; clearTimeout(ui.bgT); ui.bgT = setTimeout(() => o.innerHTML = '', 1500); }
document.head.append(Object.assign(document.createElement('style'), { textContent: `.lnd{position:relative;text-align:center;padding:12px 34px 14px;margin-top:-130px;color:#fff;text-shadow:var(--ol3);animation:lndo .22s 1.25s ease-in both}.lnd i{position:absolute;inset:0;background:#1a1020e0;border-block:3px solid #ffd968;transform:skewX(-14deg);animation:lndi .2s cubic-bezier(.2,1.4,.4,1) both}.lnd b{display:block;position:relative;font:18px/1.2 Sun;color:#ffd968;animation:lndu .2s .08s both}.lnd em{display:block;position:relative;font:38px/1.1 Sun;font-style:normal;white-space:nowrap}.lnd s{display:inline-block;text-decoration:none;animation:lnds .26s cubic-bezier(.2,1.6,.4,1) both}@keyframes lndi{from{scale:0 1}}@keyframes lndu{from{opacity:0;translate:0 8px}}@keyframes lnds{from{opacity:0;scale:2.4}}@keyframes lndo{to{opacity:0;translate:0 -16px}}` }));
const CH = {
  a(c, t) { // 여정 지도: 두루마리가 펴지고, 용병단이 다음 땅으로 뛰어가 그 그림 속으로 들어간다
    const cx = v.vw / 2, cy = Math.min(v.vh / 2, v.hy + 8), H = 88, g = 74, i0 = (c.n / 5 - 1) % 9, hop = seg(t, .42, 1.0), cam = i0 + out(seg(t, .4, 1.05)), X = (i) => cx + (i - cam) * g, Y = (i) => cy + (i & 1 ? 20 : -16), open = out(seg(t, 0, .3)), w = (v.vw / 2 + 14) * open;
    if (c.sw) { const q = inn(seg(t, 1.22, 1.62)), R = 17 + q * Math.hypot(v.vw, v.vh), x0 = X(i0 + 1), y0 = Y(i0 + 1); if (q >= 1) return t > 2.2; c.hole = [x0, y0, R]; }
    const paper = (x, y, w, h, col) => { if (w > 0) r.rect(r.N, x, y, w, h, col); }, row = (y, h, x, w, col) => { const q = c.hole; if (!q || Math.abs(y + h / 2 - q[1]) >= q[2]) return paper(x, y, w, h, col); const d = Math.sqrt(q[2] ** 2 - (y + h / 2 - q[1]) ** 2); paper(x, y, Math.min(w, q[0] - d - x), h, col); const s = Math.max(x, q[0] + d); paper(s, y, x + w - s, h, col); };
    for (let y = -14; y < v.vh + 14; y += 2) { row(y, 2, -14, v.vw + 28, rgba(26, 16, 32, open * .9)); if (Math.abs(y - cy) < H) { const e = H - Math.abs(y - cy); row(y, 2, cx - w, w * 2, hexc(e < 3 ? '#8a5c38' : e < 6 ? '#b98a56' : e < 12 ? '#ecce9a' : '#f7e2b8')); } }
    const see = (x, y, p = 24) => Math.abs(x - cx) < w - p && !(c.hole && Math.hypot(x - c.hole[0], y - c.hole[1]) < c.hole[2] + p); 
    for (let i = Math.floor(cam) - 3; i < cam + 4; i++) { const m = ((i % 3) + 3) % 3, mx = X(i) + 6, my = cy + (i & 1 ? -40 : 44); if (see(mx, my, 20)) cel('ink', i === 1 ? 3 : m, mx, my); if (see(mx + 36, cy + (i & 1 ? 56 : -56), 20)) cel('ink', (m + 1) % 3, mx + 36, cy + (i & 1 ? 56 : -56)); for (let q = 2; q < 9; q++) { const u = q / 10, x = X(i + u), y = Y(i) + (Y(i + 1) - Y(i)) * u + Math.sin(u * PI) * (i & 1 ? 12 : -12), on = i < i0 || (i === i0 && hop > u); if (i >= 0 && i < 8 && see(x, y, 4)) r.rect(r.N, x - 2, y - 1, 4, 3, hexc(on ? '#b8323a' : '#b98a56')); } }
    for (let i = 0; i < 9; i++) { const x = X(i), y = Y(i), me = i === i0 + 1; if (c.hole && me) { if (c.hole[2] < 60) cel('ringmap', 0, x, y, W, { sx: c.hole[2] / 17, sy: c.hole[2] / 17, free: true }); continue; } if (!see(x, y)) continue; const p = me ? 1 + .25 * Math.sin(PI * seg(t, 1.0, 1.2)) : 1, far = i > i0 + 1 || (me && t < .98); cel('land', i, x, y, far ? rgba(150, 118, 96) : W, { sx: p, sy: p, free: true }); cel('ringmap', 0, x, y, far ? rgba(170, 140, 120) : W, { sx: p, sy: p, free: true }); }
    const L = team(); L.forEach((h, j) => { const u = cl(seg(t, .42 + j * .035, .86 + j * .035)), i = i0 + u, x = X(i) - 16 + j * 8, y = Y(i0) + (Y(i0 + 1) - Y(i0)) * u + 14 + (j & 1) * 4 - Math.abs(Math.sin(u * PI * 3)) * 12; if (!c.hole && see(x, y, 14)) big(h, idle(h, t), x, y, 1); });
    if (open < 1 || t < .4) for (const s of [-1, 1]) cel('roll', 0, cx + s * Math.min(w, v.vw), cy); if (t > 1.0 && !c.p) { c.p = 1; v.shake(4); } if (t > 1.2 && !c.sw) c.swap(); if (t > 1.45 && !c.ti) { c.ti = 1; title(c); } return t > 2.2;
  },
  b(c, t) { // 비스듬한 판 셋이 새 땅을 싣고 밀려들고, 용병단이 그 위를 내달린다
    const sk = .32, H = v.vh + 28, M = v.art.bg[c.to.id], P = v.vw / 3, sc = t * 170; if (c.sw && !c.fl) { c.fl = 1; v.flash(.5, [1, .97, .88]); v.shake(6); }
    if (!c.sw) { full(rgba(26, 16, 32, .45 * seg(t, 0, .15))); for (let i = 0; i < 3; i++) { const k = out(seg(t, .1 + i * .15, .34 + i * .15)), dy = (1 - k) * H * (i & 1 ? 1 : -1), x0 = i ? P * i : -80, x1 = i < 2 ? P * (i + 1) : v.vw + 80; if (k <= 0) continue; for (let y = -14; y < v.vh + 14; y += 4) { const Y = y + dy; if (Y < -18 || Y > v.vh + 14) continue; const o = (v.vh / 2 - Y) * sk, gy = y - v.hy, a = x0 + o, w = x1 - x0; if (gy < 0) { if (M.hz + gy < 0) r.rect(r.N, a, Y, w, 4, rgba(...M.skyTop)); else r.layer(r.N, 3, a, M.hz + gy, w, 4, a, Y, sc * .1); } else for (const q of M.bands) { const e = gy - q.dy, l = q === M.bands.at(-1); if (e > -4 && (e < q.h || l)) r.layer(r.N, 3, a, q.sy + (e < q.h - 4 ? Math.max(0, e) : 20 + (e % 40)), w, 4, a, Y, sc * q.s); } if (i) r.rect(r.N, a - 2, Y, 4, 4, CREAM); } } }
    const L = team(), z = 2, go = t < .75 ? out(seg(t, .12, .7)) * .62 : .62 + inn(seg(t, .75, 1.1)) * 1.1; if (t < 1.12) { L.forEach((h, j) => { const x = -60 + (v.vw + 60) * go - j * 30 + 34, y = v.hy + 46 + (j % 3) * 16 - Math.abs(Math.sin(t * 13 + j)) * 7; for (let q = 2; q; q--) big(h, idle(h, 0), x - q * 9, y, z, rgba(255, 236, 190, .42 - q * .13), 2); big(h, idle(h, t), x, y, z); }); for (let i = 0; i < 14; i++) { const u = (i * 37) % 53 / 53, x = ((i * 61 - t * 620) % (v.vw + 90) + v.vw + 90) % (v.vw + 90) - 50; r.rect(r.N, x, u * v.vh, 30 + u * 34, 1 + (i % 3 === 0), rgba(255, 255, 255, .6)); } }
    if (t > .72 && !c.sw) c.swap(); if (t > .78 && !c.ti) { c.ti = 1; title(c); } c.hide = t < 1.12; return t > 1.9;
  },
  c(c, t) { // 구름 위로 뛰어올라, 새 땅으로 내려선다
    const T = v.vh + 40, up = inn(seg(t, .16, .8)), dn = 1 - out(seg(t, .98, 1.5)), L = team(), land = 1.55; c.off = c.sw ? dn * T : up * T; c.hide = t > .1 && t < land;
    const mist = Math.min(seg(t, .55, .82), 1 - seg(t, 1.0, 1.2)); full(rgba(216, 230, 246, mist));
    for (let i = 0; i < 26; i++) { const k = t < .9 ? -1.9 + inn(seg(t, .2, .9)) * 1.9 : -inn(seg(t, .9, 1.4)) * 1.9, y = v.vh * (-.15 + i / 26 * 1.35 + k * (1 + (i % 3) * .12)) + 20 + Math.sin(t * 5 + i) * 2, x = ((i * 83) % 100) / 100 * (v.vw + 60) - 30; if (y > -60 && y < v.vh + 60) cel('cloud', i % 3, x, y, W, { flip: i & 1 }); }
    L.forEach((h, j) => { if (!c.hide) return; const y0 = v.sy(h), mid = v.vh * .5 + (j % 3) * 14 - 8, d = j * .025, a = out(seg(t, .1 + d, .5 + d)), b = inn(seg(t, 1.2 + d, land - .12 + d)), x = h.x + (v.vw * (.24 + j * .13) - h.x) * a * (1 - b), y = y0 + (mid - y0) * a * (1 - b) + Math.sin(t * 9 + j) * 2 * a * (1 - b), f = h.c.atk[0]; for (let q = 3; q; q--) big(h, idle(h, 0), x, y + (b > 0 ? -1 : 1) * q * 9 * (a < 1 || b > 0 ? 1 : 0), 1, rgba(255, 240, 200, .5 - q * .13), 2); big(h, a < 1 || b ? f : idle(h, t), x, y, 1); });
    if (t > land && !c.p) { c.p = 1; v.shake(8); v.kick(0, 6); for (const h of L) dust(h.x, v.sy(h) + 2); } if (t > .88 && !c.sw) c.swap(); if (t > 1.58 && !c.ti) { c.ti = 1; title(c); } return t > 2.5;
  },
};
const DUR = { a: 2.0, b: 1.5, c: 2.0 };
// == 거는 곳 ==
if (K !== 'now') {
  ui.clear = (n, first, rw) => { if (rw && first && !STG.boss(n)) S = { n, rw, t: 0 }; };
  const bio = v.biome.bind(v); v.biome = async (b, now) => { if (!C) return bio(b, now); const im = await v.loadBg(b.id); await bio(b, now); v.trans = 0; C.go = v.swap; if ('bd'.includes(K)) r.setTexture(3, im, true); };
  const cr = B.clear.bind(B); B.clear = () => { const n = B.n; if (STG.boss(n)) { C = { n, t: 0, to: STG.bio(n + 1), swap() { this.sw = 1; this.go?.(); for (const h of B.h) { h.x = h.fx; h.y = h.fy; h.an = h.kb = h.hop = 0; } } }; } cr(); if (C) v.stop(DUR[K], -9); };
  const fr = v.frame.bind(v); v.frame = (b, dt, real) => { v.dreal = real; const h = b.h, hy = v.hy, ly = v.ly, o = C?.off || 0; if (C?.hide) b.h = []; if (o) { v.hy += o; v.ly += o; C.hy0 = hy; } const f = v.hy; fr(b, dt, real); b.h = h; if (o) { v.hy -= o; v.ly -= o; } };
  const nm = v.numbers.bind(v); let ps = B.scroll; v.numbers = (d) => { nm(d); const ds = B.scroll - ps; ps = B.scroll; for (const q of puffs) { q.t += d; q.x -= ds; const i = Math.floor(q.t / .045); if (i > 6) q.end = 1; else cel('dust', i, q.x, q.y); } puffs.splice(0, 1e9, ...puffs.filter((q) => !q.end)); if (S) { S.t += d; if (ST[K](S, S.t, ds)) S = null; } if (C) { const o = C.off || 0, h = B.h; v.hy -= o; v.ly -= o; if (C.all) B.h = C.all; C.t += d; v.hb.length = 0; const e = CH[K](C, C.t); v.hy += o; v.ly += o; if (e) C = null; } };
  const st = v.frame; v.frame = (b, dt, real) => { if (C) C.all = b.h; st(b, dt, real); if (C) C.all = null; };
}
window.OK = 1;
