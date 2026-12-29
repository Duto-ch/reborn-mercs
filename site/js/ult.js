// 총공격 연출: 다 함께 구름을 뚫고 솟구쳐 달을 등지고 모였다가, 잔상(산데비스탄)을 남기며 차례로 내리꽂혀 대폭발. 그림은 tools/ult.py, 시안은 art/drafts/effects/총공격/
// 게임 위에 겹치는 도트 캔버스에 그린다. 시간은 view.js의 frame이 넘긴다. 대폭발은 HIT초
import { loadImg, HIT } from './view.js';
const G0 = .58, SPREAD = .3, DV = .2, GAP = .1; // 잔상이 뻗기 시작하는 때, 다 뻗는 데 걸리는 시간, 한 명이 내리꽂히는 시간, 다음 사람과의 간격
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k, eo = (k) => 1 - (1 - k) ** 3, ei = (k) => k ** 3, back = (k) => 1 + 2.6 * (k - 1) ** 3 + 1.6 * (k - 1) ** 2, R = Math.round, rnd = (n) => { const v = Math.sin(n * 127.1 + 3.7) * 43758.5453; return v - Math.floor(v); };
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map((v) => (v + .5) / 16), INK = '#1a0c1e';
const RAMP = { red: ['#4a0a1c', '#8c1428', '#d43a32', '#ff8a4a', '#ffe08a'], blue: ['#1c1450', '#3a2c9c', '#5a5ae0', '#7cb0ff', '#dff4ff'], green: ['#14301c', '#2c5a24', '#5a8c2c', '#a8cc48', '#f2f8a0'] };
/** 잔상 색: 빨강 → 보라 → 파랑 → 하늘, 그리고 되돌아온다(돌려도 끊기지 않게). 사이를 메워 두 배로 돌린다 */
const SANDE = ['#d0264a', '#9a2a8e', '#4a34c8', '#2a78e8', '#7ce6ff', '#2a78e8', '#4a34c8', '#9a2a8e'];
const FLOW = SANDE.flatMap((c, i) => { const h = (v) => [1, 3, 5].map((k) => parseInt(v.slice(k, k + 2), 16)), a = h(c), b = h(SANDE[(i + 1) % SANDE.length]); return [c, `rgb(${a.map((v, k) => (v + b[k]) >> 1)})`]; });
const mk = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f?.(c.getContext('2d', { willReadFrequently: true }), w, h); return c; };
const sil = (c, col) => mk(c.width, c.height, (x) => { x.drawImage(c, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, c.width, c.height); });
/** 계단이 살아 있는 다각형 */
const poly = (g, P, c) => { g.fillStyle = c; let a = 1e9, b = -1e9; for (const p of P) { a = Math.min(a, p[1]); b = Math.max(b, p[1]); } a = Math.max(0, Math.ceil(a - .5)); b = Math.min(g.canvas.height - 1, Math.floor(b - .5)); for (let y = a; y <= b; y++) { const X = [], v = y + .5; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; if ((p[1] <= v) !== (q[1] <= v)) X.push(p[0] + (v - p[1]) / (q[1] - p[1]) * (q[0] - p[0])); } X.sort((m, n) => m - n); for (let i = 0; i + 1 < X.length; i += 2) { const l = R(X[i]), r = R(X[i + 1]); if (r > l) g.fillRect(l, y, r - l, 1); } } };
/** 끝이 뾰족한 획 */
const cut = (g, x0, y0, x1, y1, w, c, m = .5) => { const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L * w, ny = dx / L * w, mx = lerp(x0, x1, m), my = lerp(y0, y1, m); poly(g, [[x0, y0], [mx + nx, my + ny], [x1, y1], [mx - nx, my - ny]], c); };

let ART = null;
export const loadUlt = async () => { const [m, im] = await Promise.all([fetch('./art/ult.json').then((r) => r.json()), loadImg('./art/ult.webp')]); ART = { ...m, im, neon: neon(im, m.sky) }; };
/** 잔상이 나올 때 바뀌는 형광 하늘. 밝기만 남기고 색을 새로 입힌다: 달은 연두, 구름은 청록 */
const NEON = [['#0c7a4a', '#22c04a', '#8cf04a', '#dcff8c', '#fbffe0'], ['#04343c', '#0a6660', '#12a884', '#5cecb4', '#dcfff0']];
const neon = (im, AT) => mk(Math.max(...AT.map((a) => a[0] + a[2])), Math.max(...AT.map((a) => a[1] + a[3])), (x, w, h) => { x.drawImage(im, 0, 0); const e = x.getImageData(0, 0, w, h), D = e.data, C = NEON.map((r) => r.map((c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)))), my = AT[0][1] + AT[0][3]; for (let i = 0; i < D.length; i += 4) { if (!D[i + 3]) continue; const P = C[i / 4 / w < my ? 0 : 1], v = cl((D[i] * .3 + D[i + 1] * .59 + D[i + 2] * .11 - 18) / 190) * 3.999, k = Math.floor(v); for (let q = 0; q < 3; q++) D[i + q] = lerp(P[k][q], P[k + 1][q], v - k); } x.putImageData(e, 0, 0); });

/** hs의 X, Y와 표적 X, Y는 화면 도트 */
export function ult(ui, field, W, hs, X, Y) {
  X = Math.min(X, W - 30);
  if (!ART) return null; // 그림을 아직 못 받았으면 연출 없이 피해만
  const k = W / field.clientWidth, cv = mk(Math.ceil(W), Math.ceil(field.clientHeight * k)), H = cv.height, G = cv.getContext('2d'); W = cv.width; cv.id = 'cut'; cv.style.width = W / k + 'px'; field.querySelector('#cut')?.remove(); field.append(cv);
  const C = ui.art.chars, N = hs.length, memo = {}, M = (k, f) => memo[k] ??= f();
  const body = (i, f) => M(i + f, () => mk(64, 56, (x) => ui.drawMerc(x, i, f, 32, 48, 1))), bs = (i, f, c) => M(i + f + c, () => sil(body(i, f), c));
  const put = (g, c, x, y, z) => g.drawImage(c, R(x) - 32 * z, R(y) - 48 * z, 64 * z, 56 * z), ol = (g, i, f, x, y, z, c = INK) => { const s = bs(i, f, c); for (const [a, b] of [[z, 0], [-z, 0], [0, z], [0, -z]]) put(g, s, x + a, y + b, z); put(g, body(i, f), x, y, z); };
  /** 공격 그림: k 0 준비 … 1 때리는 칸 */
  const atk = (h, k) => { const c = C[h.id]; return c.atk[Math.min(c.atk.length - 1, Math.floor(k * c.hit))]; }, idle = (h, t) => { const c = C[h.id]; return c.idle[Math.floor(t * 8) % c.idle.length]; }, rp = (h) => RAMP[h.c.at] || RAMP.red;
  const veil = (g, k) => { if (k <= 0) return; g.drawImage(M('veil' + Math.floor(k * 8), () => mk(W, H, (x) => { const e = x.createImageData(W, H), D = e.data; for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) { const m = (y * W + i) * 4; D[m] = 22; D[m + 1] = 8; D[m + 2] = 36; D[m + 3] = Math.floor(k * 8) / 8 * 215; } x.putImageData(e, 0, 0); })), 0, 0); };
  const fx = (g, n, t, x, y, fl) => { const m = ART[n], f = m.f[Math.floor(t / m.s)]; if (t < 0 || !f) return; g.save(); g.translate(R(x), R(y)); if (fl) g.scale(-1, 1); g.globalAlpha = 1 - seg(t, m.f.length * m.s - .35, m.f.length * m.s); g.drawImage(ART.im, f[0], f[1], f[2], f[3], f[4], f[5], f[2], f[3]); g.restore(); };
  /** 벤 자리에서 튀는 불똥: 길이가 있는 획 */
  const spark = (g, t, n, at, col, v = 150) => { if (t < 0 || t > .7) return; for (let i = 0; i < n; i++) { const [x, y] = at(rnd(i + 3)), a = rnd(i + 17) * 6.28, d = eo(cl(t / .6)) * v * (.3 + rnd(i + 31) * .8), e = Math.max(0, d - 16 * (1 - t / .7)), k = 1 - seg(t, .2, .3 + rnd(i) * .4); if (k <= 0) continue; const G = t * t * 120, q = (u) => [R(x + Math.cos(a) * u), R(y + Math.sin(a) * u * .75 + G)], [x0, y0] = q(e), [x1, y1] = q(d), st = Math.max(1, Math.ceil(Math.hypot(x1 - x0, y1 - y0))); for (let u = 0; u <= st; u++) { g.fillStyle = col[Math.min(col.length - 1, Math.floor((1 - u / st) * col.length))]; const z = k > .5 && u > st * .5 ? 2 : 1; g.fillRect(R(lerp(x0, x1, u / st)), R(lerp(y0, y1, u / st)), z, z); } } };
  const GY = Y + 14;
  /** 카메라 높이 c: 땅 0 → 하늘 1. 층마다 y = 자리 - (1 - c) × 깊이, 가까울수록 빨리 지나간다. 퇴장 o(0~1)는 첫 용병이 꽂힐 때 시작해 대폭발 전에 끝난다 */
  const io = (k) => k * k * (3 - 2 * k), SK = [['#0b0a24', '#1a1440', '#33205a', '#5a3068', '#94506a'], ['#4fe03a', '#1fe65c', '#10ea86', '#16dcae', '#3accd0']], AT = ART.sky;
  const grads = SK.map((SK) => mk(W, H, (x) => { const e = x.createImageData(W, H), D = e.data, C = SK.map((c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16))); for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) { const b = BAY[(y & 3) * 4 + (i & 3)], u = Math.min(C.length - 1, Math.floor(y / H * (C.length - .6) + b * .9)), m = (y * W + i) * 4; for (let q = 0; q < 3; q++) D[m + q] = C[u][q]; D[m + 3] = 255; } x.putImageData(e, 0, 0); }));
  let im, grad, GL; const dye = (n) => { im = n ? ART.neon : ART.im; grad = grads[n]; GL = n ? '236,255,150' : '255,200,96'; }; dye(0);
  const cam = (T) => eo(seg(T, .03, .5)); const fy0 = Math.max(44, Math.min(H * .41, Y - 56)); let ux = 0, uy = 0; const out = (o, z) => W * .9 * z * o ** 1.5, late = (o, d) => seg(o, d, Math.min(1, d + .55)); // late: 조각마다 d만큼 늦게 떠난다. 하늘이 잔상과 같은 방향(ux, uy)으로 빠진다. 가까운 층일수록 빨리
  const part = (g, i, x, y, fl) => { const [sx, sy, w, h] = AT[i]; if (y > H || y + h < 0) return; g.save(); g.translate(R(x) + (fl ? w : 0), R(y)); if (fl) g.scale(-1, 1); g.drawImage(im, sx, sy, w, h, 0, 0, w, h); g.restore(); };
  /** [그림, 가운데 x, 가운데 y, 깊이, 흐르는 속도, 뒤집기, 늦게 떠나는 만큼] */
  const puff = (g, T, c, u, L) => { for (const [i, x, y, z, v, f, d = 0] of L) { const o = late(u, d); g.globalAlpha = 1 - io(o); part(g, i, W * x - AT[i][2] / 2 + v * T + ux * out(o, z), H * (y - (1 - c) * z) - AT[i][3] / 2 + uy * out(o, z), f); } g.globalAlpha = 1; };
  const band = (g, T, y, v, u) => { const o = late(u, .56); g.globalAlpha = 1 - io(o); for (let x = -60 + v * T + ux * out(o, 1.5); x < W; x += 396) part(g, 5, x, y + uy * out(o, 1.5), 0); g.globalAlpha = 1; };
  const buf = mk(W, H).getContext('2d');
  /** 겹친 층이 서로 비치지 않게 따로 그린 뒤 한꺼번에 흐리게 한다 */
  const sky = (G, T, c, o) => { const k = seg(T, G0, G0 + .12); if (k < 1) { dye(0); paint(G, T, c, o, 1); } if (k > 0) { dye(1); paint(G, T, c, o, k); } };
  const paint = (G, T, c, o, k) => {
    const a = k * seg(T, .02, .2) * (1 - io(seg(o, .64, 1))), g = buf; if (a <= 0) return;
    g.drawImage(grad, 0, 0);
    for (let i = 0; i < 54; i++) { const x = R(rnd(i) * W + ux * out(o, .3)), y = R(H * (rnd(i + 60) * 1.1 - (1 - c) * (.3 + rnd(i + 9) * .25)) + uy * out(o, .3)), b = Math.sin(T * (3 + rnd(i + 4) * 6) + i); if (y < 0 || y > H * .62 || b < -.55) continue; g.fillStyle = b > .7 ? '#ffffff' : `rgba(${GL},.75)`; g.fillRect(x, y, 1, 1); if (i % 9 === 0 && b > .3) { g.fillRect(x - 1, y, 3, 1); g.fillRect(x, y - 1, 1, 3); } }
    const q = late(o, .1), [, , w, mh] = AT[0], mx = W * .5 + ux * out(q, .7), my = fy0 - 6 - H * (1 - c) * .78 - T * 2 + uy * out(q, .7); g.globalAlpha = 1 - io(q); for (const [r, k] of [[40, .05], [31, .06], [22, .07], [14, .09], [7, .13]]) { const e = w / 2 + r + Math.sin(T * 5) * 1.5; poly(g, Array.from({ length: 40 }, (_, i) => [mx + Math.cos(i / 20 * Math.PI) * e, my + Math.sin(i / 20 * Math.PI) * e]), `rgba(${GL},${k})`); }
    part(g, 0, mx - w / 2, my - mh / 2); g.globalAlpha = 1;
    puff(g, T, c, o, [[1, .14, .22, .95, 9, 0, 0], [3, .84, .53, 1.1, -8, 0, .28]]); puff(g, T, c, o, [[2, -.02, .66, 1.3, 7, 0, .19], [4, 1.02, .72, 1.5, -6, 1, .37]]); band(g, T, H * (.78 - (1 - c) * 1.5), -16, o); G.globalAlpha = a; G.drawImage(buf.canvas, 0, 0); G.globalAlpha = 1; };
  const ghost = (i, f, c) => M('g' + i + f + c, () => mk(64, 56, (x) => { x.drawImage(body(i, f), 0, 0); x.globalCompositeOperation = 'color'; x.fillStyle = c; x.fillRect(0, 0, 64, 56); x.globalCompositeOperation = 'source-over'; x.globalAlpha = .4; x.fillRect(0, 0, 64, 56); x.globalCompositeOperation = 'destination-in'; x.globalAlpha = 1; x.drawImage(body(i, f), 0, 0); x.globalCompositeOperation = 'destination-over'; x.globalAlpha = 1; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) x.drawImage(bs(i, f, INK), a, b); }));
  const show = (g, T) => { const th = HIT, up = .42, mx = Math.max(W * .44, X - (GY - fy0) * 1.2); /* 적보다 넉넉히 높고 너무 멀지 않게 모인다. 직선이 눕지 않게 */ veil(g, seg(T, 0, .16) * (1 - seg(T, th, th + .12)));
    const gap = N > 5 ? 22 : 26, d0 = th - DV - GAP * (N - 1); const c = cam(T), o = seg(T, th - .8, th); 
    const dive = (i) => d0 + i * GAP, aim = (i) => Math.max(Math.min(X + (i - (N - 1) / 2) * gap * .7, W - 12), spot(i)[0] + 27) /* 적이 가까워도 늘 왼쪽 위에서 오른쪽 아래로 */, spot = (i) => { const j = i - (N - 1) / 2; return [mx + j * gap, fy0 + Math.abs(j) * 4]; };
    { const [x, y] = spot((N - 1) / 2), dx = x - aim((N - 1) / 2), dy = y - GY, l = Math.hypot(dx, dy); ux = dx / l; uy = dy / l; } sky(g, T, c, o);
    for (let i = 0; i < N; i++) { const t = T - (d0 + i * GAP + DV - .01); if (t >= 0 && T < th + .06) fx(g, 'pop', t + .134, aim(i) + (rnd(i) - .5) * 24, GY - 4 + (rnd(i + 3) - .5) * 14, i % 2); }
    // 산데비스탄: 용병은 공중에 멈춰 있고, 잔상만 공격할 직선을 거꾸로 이은 왼쪽 대각선 위로 화면 밖까지 뻗는다. 색이 바깥으로 흘러 계속 나오는 것처럼 보인다. 내리꽂히면 먼 것부터 사라진다
    hs.forEach((h, i) => { const [x, y] = spot(i), dx = x - aim(i), dy = y - GY, l = Math.hypot(dx, dy), LEN = Math.min((x + 64) / -dx, (y + 16) / -dy) * l, n = Math.ceil(LEN / 13); for (let q = n; q > 0; q--) { const e = q / n, a = 1 - seg(T, dive(i) + (1 - e) * .16, dive(i) + (1 - e) * .16 + .18); if (T < G0 + e * SPREAD || a <= 0) continue; g.globalAlpha = a; put(g, ghost(h.id, atk(h, .3), FLOW[((q - 1 - Math.floor((T - G0) * 24)) % FLOW.length + FLOW.length) % FLOW.length]), x + dx / l * LEN * e, y + dy / l * LEN * e, 2); } g.globalAlpha = 1; });
    for (const ps of [0, 1]) hs.forEach((h, i) => { const [fx, fy] = spot(i), a = i * .035, u = seg(T, a, a + up), dv = dive(i), v = seg(T, dv, dv + DV), P = rp(h); if (T > th + .02 || v >= 1) return;
      if (v <= 0) { const x = lerp(h.X, fx, eo(u)), y = lerp(h.Y, fy, back(u)); if (u < 1 && !ps) { const w = seg(T - .13, a, a + up), bx = lerp(h.X, fx, eo(w)), by = lerp(h.Y, fy, back(w)); cut(g, bx, by, x, y - 8, 6, P[2], .8); cut(g, bx, by, x, y - 8, 3.4, P[3], .85); cut(g, bx, by, x, y - 8, 1.6, '#fffbe8', .9); } if (!ps) return; const f = u < 1 ? idle(h, 0) : atk(h, seg(T, a + up, dv) * .55); ol(g, h.id, f, x, y, 2, T > dv - .07 ? '#fffbe8' : INK); }
      else if (ps) { const k = ei(v), x = lerp(fx, aim(i), k), y = lerp(fy, GY, k); for (const [w, c] of [[9, P[1]], [6, P[2]], [3, P[3]], [1.4, '#fffbe8']]) cut(g, fx, fy - 16, x, y - 12, w, c, .85); ol(g, h.id, atk(h, 1), x, y, 2, '#fffbe8'); } });
    puff(g, T, c, 0, [[4, .2, 2.4, 3.6, 0, 0], [2, .85, 2.75, 4, 0, 1]]); // 카메라 바로 앞을 스치는 구름
    g.save(); if (T >= th) g.translate(R(ox), R(oy)); /* 폭발은 화면이 아니라 땅에 붙는다 */ if (T >= th) fx(g, 'boom', T - th + .134, X, GY); spark(g, T - th - .16, 34, () => [X, GY - 20], ['#fffbe8', '#ffd45a', '#ff6a2a'], 170); g.restore(); };
  let ox = 0, oy = 0; return { T: 0, x: X, y: GY, get up() { return this.T < HIT; }, step(dt, dx = 0, dy = 0) { ox = dx; oy = dy; this.T += dt; if (this.T > HIT + 1.5) { cv.remove(); return null; } G.imageSmoothingEnabled = buf.imageSmoothingEnabled = false; G.clearRect(0, 0, W, H); show(G, this.T); return this; } };
}
