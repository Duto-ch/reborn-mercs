// 총공격 3차 시안: 2차 B안에 하늘 셋(sky.py). 게임 위에 겹치는 도트 캔버스에 그린다. make(ui, 'a'|'b'|'c', 용병들, W, H, [표적 x, y], {im, meta}).paint(ctx, T초). 때리는 순간은 HIT
export const HIT = 1.7;
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k, eo = (k) => 1 - (1 - k) ** 3, ei = (k) => k ** 3, back = (k) => 1 + 2.6 * (k - 1) ** 3 + 1.6 * (k - 1) ** 2, R = Math.round, rnd = (n) => { const v = Math.sin(n * 127.1 + 3.7) * 43758.5453; return v - Math.floor(v); };
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5].map((v) => (v + .5) / 16), INK = '#1a0c1e';
export const RAMP = { red: ['#4a0a1c', '#8c1428', '#d43a32', '#ff8a4a', '#ffe08a'], blue: ['#1c1450', '#3a2c9c', '#5a5ae0', '#7cb0ff', '#dff4ff'], green: ['#14301c', '#2c5a24', '#5a8c2c', '#a8cc48', '#f2f8a0'] };
const FIRE = ['#fffbe8', '#ffe680', '#ffb03a', '#f0642a', '#9c2030'];
const mk = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f?.(c.getContext('2d', { willReadFrequently: true }), w, h); return c; };
const sil = (c, col) => mk(c.width, c.height, (x) => { x.drawImage(c, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, c.width, c.height); });
/** 계단이 살아 있는 다각형 */
export const poly = (g, P, c) => { g.fillStyle = c; let a = 1e9, b = -1e9; for (const p of P) { a = Math.min(a, p[1]); b = Math.max(b, p[1]); } a = Math.max(0, Math.ceil(a - .5)); b = Math.min(g.canvas.height - 1, Math.floor(b - .5)); for (let y = a; y <= b; y++) { const X = [], v = y + .5; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length]; if ((p[1] <= v) !== (q[1] <= v)) X.push(p[0] + (v - p[1]) / (q[1] - p[1]) * (q[0] - p[0])); } X.sort((m, n) => m - n); for (let i = 0; i + 1 < X.length; i += 2) { const l = R(X[i]), r = R(X[i + 1]); if (r > l) g.fillRect(l, y, r - l, 1); } } };
/** 끝이 뾰족한 획 */
const cut = (g, x0, y0, x1, y1, w, c, m = .5) => { const dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L * w, ny = dx / L * w, mx = lerp(x0, x1, m), my = lerp(y0, y1, m); poly(g, [[x0, y0], [mx + nx, my + ny], [x1, y1], [mx - nx, my - ny]], c); };

export function make(ui, V, hs, W, H, [X, Y], FXI) {
  const C = ui.art.chars, N = hs.length, L = mk(W, H), l = L.getContext('2d'), memo = {}, M = (k, f) => memo[k] ??= f();
  const body = (i, f) => M(i + f, () => mk(64, 56, (x) => ui.drawMerc(x, i, f, 32, 48, 1))), bs = (i, f, c) => M(i + f + c, () => sil(body(i, f), c));
  const put = (g, c, x, y, z) => g.drawImage(c, R(x) - 32 * z, R(y) - 48 * z, 64 * z, 56 * z), ol = (g, i, f, x, y, z, c = INK) => { const s = bs(i, f, c); for (const [a, b] of [[z, 0], [-z, 0], [0, z], [0, -z]]) put(g, s, x + a, y + b, z); put(g, body(i, f), x, y, z); };
  /** 공격 그림: k 0 준비 … 1 때리는 칸 */
  const atk = (h, k) => { const c = C[h.id]; return c.atk[Math.min(c.atk.length - 1, Math.floor(k * c.hit))]; }, idle = (h, t) => { const c = C[h.id]; return c.idle[Math.floor(t * 8) % c.idle.length]; }, rp = (h) => RAMP[h.c.at] || RAMP.red;
  const veil = (g, k) => { if (k <= 0) return; g.drawImage(M('veil' + Math.floor(k * 8), () => mk(W, H, (x) => { const e = x.createImageData(W, H), D = e.data; for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) { const m = (y * W + i) * 4; D[m] = 22; D[m + 1] = 8; D[m + 2] = 36; D[m + 3] = Math.floor(k * 8) / 8 * 215; } x.putImageData(e, 0, 0); })), 0, 0); };
  const fx = (g, n, t, x, y, fl) => { const m = FXI.meta[n], f = m.f[Math.floor(t / m.s)]; if (t < 0 || !f) return; g.save(); g.translate(R(x), R(y)); if (fl) g.scale(-1, 1); g.globalAlpha = 1 - seg(t, m.f.length * m.s - .35, m.f.length * m.s); g.drawImage(FXI.im, f[0], f[1], f[2], f[3], f[4], f[5], f[2], f[3]); g.restore(); };
  /** 벤 자리에서 튀는 불똥: 길이가 있는 획 */
  const spark = (g, t, n, at, col, v = 150) => { if (t < 0 || t > .7) return; for (let i = 0; i < n; i++) { const [x, y] = at(rnd(i + 3)), a = rnd(i + 17) * 6.28, d = eo(cl(t / .6)) * v * (.3 + rnd(i + 31) * .8), e = Math.max(0, d - 16 * (1 - t / .7)), k = 1 - seg(t, .2, .3 + rnd(i) * .4); if (k <= 0) continue; const G = t * t * 120, q = (u) => [R(x + Math.cos(a) * u), R(y + Math.sin(a) * u * .75 + G)], [x0, y0] = q(e), [x1, y1] = q(d), st = Math.max(1, Math.ceil(Math.hypot(x1 - x0, y1 - y0))); for (let u = 0; u <= st; u++) { g.fillStyle = col[Math.min(col.length - 1, Math.floor((1 - u / st) * col.length))]; const z = k > .5 && u > st * .5 ? 2 : 1; g.fillRect(R(lerp(x0, x1, u / st)), R(lerp(y0, y1, u / st)), z, z); } } };
  const GY = Y + 14;
  const lines = (g, t, col, n = 16, y0 = 0, y1 = H, sp = 520, sl = 0) => { for (let i = 0; i < n; i++) { const w = 26 + rnd(i) * 60, x = W + 60 - ((t * sp * (.6 + rnd(i + 5) * .8) + rnd(i + 11) * 400) % (W + 180)), y = R(lerp(y0, y1, rnd(i + 21))); g.fillStyle = col[i % col.length]; const h = 1 + (i % 4 === 0); for (let q = 0; q < w; q += 8) g.fillRect(R(x + q), R(y - (x + q) * sl), 8, h); } };
  const dots = (g, x0, x1, y0, y1, c, k) => { g.fillStyle = c; for (let y = R(y0); y < y1; y += 4) for (let x = R(x0) - (R(x0) % 4) + (y >> 2 & 1) * 2; x < x1; x += 4) { const s = Math.floor((y - y0) / (y1 - y0) * 3.4 * k); if (s > 0) g.fillRect(x, y, s, s); } };

  // ── B: 모두 뛰어올라 달을 등지고 모였다가, 유성처럼 차례로 내리꽂힌다 ──
  /** 하늘은 구름 띠 E 위에만 있다. 솟구칠 때 구름 띠가 화면을 훑고 내려가고, 꽂힐 때 반쯤 올라가 아래에 전장이 드러나고, 터질 때 위로 빠진다 */
  const MY = { a: 78, b: 90, c: 92 }[V], io = (k) => k * k * (3 - 2 * k), low = H * .6;
  const bank = (g, x, y, fl) => { for (let q = 0; q < W; ) { g.save(); const X0 = R(x) + q; g.translate(X0, R(y)); if (fl) { g.translate(396, 0); g.scale(-1, 1); } g.drawImage(FXI.sky, 0, 256, 396, 92, 0, 0, 396, 92); g.restore(); q = X0 + 396; } };
  const sky = (g, T, d0) => { const top = H + 34, E = T < d0 - .06 ? lerp(-30, top, eo(seg(T, .02, .34))) : lerp(lerp(top, low, io(seg(T, d0 - .06, d0 + .3))), -96, ei(seg(T, HIT - .02, HIT + .2))); if (E < -90) return;
    const y0 = R(H * .37 - MY + (E - top) * (T < .4 ? .5 : .3) - seg(T, .34, HIT) * 7), e = Math.max(0, R(E)), x0 = R((W - 256) / 2), im = FXI.sky; if (e > 0) { g.save(); g.beginPath(); g.rect(0, 0, W, Math.min(H, e)); g.clip(); const c = M('ends', () => { const q = mk(256, 256, (x) => x.drawImage(im, 0, 0, 256, 256, 0, 0, 256, 256)).getContext('2d'), p = (y) => 'rgb(' + [...q.getImageData(128, y, 1, 1).data].slice(0, 3) + ')'; return [p(1), p(253)]; }); g.fillStyle = c[0]; g.fillRect(0, 0, W, Math.max(0, y0)); g.fillStyle = c[1]; g.fillRect(0, y0 + 256, W, H); g.drawImage(im, 0, 0, 256, 256, x0, y0, 256, 256);
      for (const d of [-1, 1]) if (x0 > 0) { g.save(); g.translate(d < 0 ? x0 : x0 + 512, y0); g.scale(-1, 1); g.drawImage(im, 0, 0, 256, 256, 0, 0, 256, 256); g.restore(); } g.restore(); }
    bank(g, -70 - T * 14, E - 62); };
  const Bv = (g, T) => { const th = HIT, up = .42, mx = W * .5; veil(g, seg(T, 0, .16) * (1 - seg(T, th, th + .12)));
    const gap = N > 5 ? 25 : 29, D = .1, d0 = th - .2 - D * (N - 1); sky(g, T, d0); for (const ps of [0, 1]) hs.forEach((h, i) => { const j = i - (N - 1) / 2, fx = mx + j * gap, fy = H * .45 + Math.abs(j) * 8, a = i * .035, u = seg(T, a, a + up), dv = d0 + i * D, v = seg(T, dv, dv + .2), P = rp(h); if (T > th + .02 || v >= 1) return;
      if (v <= 0) { const x = lerp(h.X, fx, eo(u)), y = lerp(h.Y, fy, back(u)) - (u >= 1 ? eo(seg(T, a + up, dv)) * 5 : 0); if (u < 1 && !ps) { const w = seg(T - .13, a, a + up), bx = lerp(h.X, fx, eo(w)), by = lerp(h.Y, fy, back(w)); cut(g, bx, by, x, y - 8, 6, P[2], .8); cut(g, bx, by, x, y - 8, 3.4, P[3], .85); cut(g, bx, by, x, y - 8, 1.6, '#fffbe8', .9); } if (!ps) return; const f = u < 1 ? idle(h, 0) : atk(h, seg(T, a + up, dv) * .55); ol(g, h.id, f, x, y, 2, T > dv - .07 ? '#fffbe8' : INK); }
      else if (ps) { const e = ei(v), x = lerp(fx, X, e), y = lerp(fy, Y + 8, e), b = Math.max(0, v - .5), bx = lerp(fx, X, ei(b)), by = lerp(fy, Y + 8, ei(b)); for (const [q, c] of [[10, INK], [8, P[1]], [6, P[2]], [4, P[3]], [2, '#fffbe8']]) cut(g, bx, by - 14, x, y - 10, q, c, .85); ol(g, h.id, atk(h, 1), x, y, 2, '#fffbe8'); } });
    { const k = seg(T, 0, .36); if (k > 0 && k < 1) bank(g, -190, lerp(-110, H * 1.5, k), 1); } // 카메라 바로 앞을 스치는 구름
    for (let i = 0; i < N; i++) { const t = T - (d0 + i * D + .19); if (t >= 0 && T < th + .06) fx(g, 'pop', t + .134, X + (rnd(i) - .5) * 60, GY - 4 + (rnd(i + 3) - .5) * 14, i % 2); }
    if (T >= th) fx(g, 'boom', T - th + .134, X, GY); spark(g, T - th - .16, 34, () => [X, GY - 20], ['#fffbe8', '#ffd45a', '#ff6a2a'], 170); };

  const F = Bv; return { end: HIT + 1.5, paint(g, T) { g.imageSmoothingEnabled = false; l.imageSmoothingEnabled = false; g.clearRect(0, 0, W, H); if (T < HIT + 1.5) F(g, T); } };
}
