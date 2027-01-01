// 별 승급 연출: 별이 모여 내려와 몸을 뚫고, 새 별이 별 줄에 박힌다. 용병 정보 창의 윗그림(.hero)에 도트 캔버스 두 장(용병 뒤, 앞)을 겹친다. 1칸 = 2px
// 시안과 고르지 않은 것은 art/drafts/ui/승급/
const { PI, sin, cos, floor, min, max, abs, hypot } = Math, TAU = PI * 2, cl = (v, a = 0, b = 1) => min(b, max(a, v)), sg = (t, a, b) => cl((t - a) / (b - a));
const out = (k) => 1 - (1 - k) ** 3, inn = (k) => k * k * k, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, rnd = (i) => { const v = sin(i * 127.1 + 3.7) * 43758.5; return v - floor(v); };
const B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], dit = (x, y, v) => v * 16 > B4[(y & 3) * 4 + (x & 3)] + .5;
const GOLD = ['#fffbe0', '#fff0a0', '#ffd23a', '#f59a22', '#b4521c'], INK = '#3a1222';
/** 별이 몸에 꽂히는 때와 전체 길이(초) */
export const HIT = .84, END = 2;
/** H 윗그림, n 새로 켜지는 별(1부터). draw(t)는 시각만 보고 그린다 */
export function starup(H, n) {
  const W = floor(H.clientWidth / 2), HT = floor(H.clientHeight / 2), body = H.querySelector('canvas'), stars = H.querySelector('.stars i'), mk = (z) => { const c = document.createElement('canvas'); c.className = 'sup'; c.width = W; c.height = HT; c.style.cssText = `position:absolute;left:0;top:0;margin:0;width:${W * 2}px;height:${HT * 2}px;z-index:${z};image-rendering:pixelated;pointer-events:none`; return c; };
  const bc = mk(0), fc = mk(3); body.before(bc); H.append(fc); body.style.transformOrigin = '50% 82%'; const bg = bc.getContext('2d'), fg = fc.getContext('2d'); let g = fg;
  const X = W / 2, FY = HT * .77, SX = 9 + (n - 1) * 10, SY = HT - 9, C = getComputedStyle(H).getPropertyValue('--gc').trim() || '#ffb636';
  const px = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(Math.round(x), Math.round(y), w, h); };
  const star = (x, y, r, a = 0, hot = 0) => { x = Math.round(x); y = Math.round(y); const R = Math.ceil(r) + 2, ins = (px, py, r) => { const d = hypot(px, py), t = ((Math.atan2(py, px) - a + PI / 2) % (TAU / 5) + TAU / 5) % (TAU / 5), u = abs(t - TAU / 10) / (TAU / 10); return d < r * (.5 + .5 * u ** 1.6); }; for (let j = -R; j <= R; j++) for (let i = -R; i <= R; i++) { if (ins(i, j, r)) { const v = (i * .5 + j) / r; px(x + i, y + j, 1, 1, hot > .5 ? GOLD[0] : v < -.35 ? GOLD[0] : v < .05 ? GOLD[1] : v < .45 ? GOLD[2] : GOLD[3]); } else if (r > 3 && (ins(i - 1, j, r) || ins(i + 1, j, r) || ins(i, j - 1, r) || ins(i, j + 1, r))) px(x + i, y + j, 1, 1, INK); } };
  const twk = (x, y, s, c = GOLD[0]) => { if (s < 0) return; x = Math.round(x); y = Math.round(y); px(x - s, y, s * 2 + 1, 1, c); px(x, y - s, 1, s * 2 + 1, c); if (s > 1) px(x - 1, y - 1, 3, 3, GOLD[0]); };
  const ring = (x, y, r, w, c, sq = 1, v = 1) => { for (let j = floor(-r * sq - 1); j <= r * sq + 1; j++) for (let i = floor(-r - 1); i <= r + 1; i++) { const d = hypot(i, j / sq); if (d <= r && d > r - w && dit(i + 64, j + 64, v)) px(x + i, y + j, 1, 1, c); } };
  const glow = (x, y, r, c, v) => { for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const d = hypot(i, j) / r; if (d < 1 && dit(floor(x) + i + 64, floor(y) + j + 64, (1 - d) * v)) px(x + i, y + j, 1, 1, c); } };
  const dark = (v) => { g.fillStyle = `rgba(20,10,38,${v})`; g.fillRect(0, 0, W, HT); };
  const pillar = (x, w, v) => { for (const [s, c] of [[1, GOLD[3]], [.74, GOLD[2]], [.5, GOLD[1]], [.26, GOLD[0]]]) { const q = w * s; for (let y = 0; y < FY + 4; y++) { const e = q + sin(y * .5 + w) * .8; for (let i = floor(-e); i <= e; i++) if (abs(i) < e - 2 || dit(i + 64, y, .5)) if (v >= 1 || dit(i + 65, y + 2, v)) px(x + i, y, 1, 1, c); } } };
  const spark = (x, y, t, n, sp, gr, s = 1) => { for (let i = 0; i < n; i++) { const L = .35 + rnd(i * 3 + s) * .5, q = t / L; if (q <= 0 || q >= 1) continue; const a = rnd(i + s) * TAU, v = sp * (.45 + rnd(i * 7 + s) * .75), w = q < .45 ? 2 : 1; px(x + cos(a) * v * out(q) * .6, y + sin(a) * v * out(q) * .5 + gr * t * t, w, w, GOLD[min(4, floor(q * 5))]); } };
  const rays = (x, y, t, v, m = 12) => { for (let j = 0; j < HT; j++) for (let i = 0; i < W; i++) { const a = Math.atan2(j - y, i - x) + t, d = hypot(i - x, j - y), u = ((a / TAU * m) % 1 + 1) % 1; if (u < .42 && dit(i, j, v * cl(1.15 - d / 110))) px(i, j, 1, 1, u < .2 ? GOLD[1] : GOLD[2]); } };
  const merc = (x, y, sx, sy, f = '', o = 1) => { body.style.transform = `translate(${x * 2}px,${y * 2}px) scale(${sx},${sy})`; body.style.filter = f; body.style.opacity = o; };
  const white = (k) => k <= 0 ? '' : k >= 1 ? 'brightness(0) invert(1) sepia(1) saturate(1.6) hue-rotate(-8deg) brightness(1.25)' : `brightness(${1 + k * 1.6}) saturate(${1 - k * .6})`;
  const lit = (on) => stars.style.width = `${(on ? n : n - 1) * 10}%`;
  // 박힌 별 자리의 여운: 튀어 커졌다가 제자리
  const slot = (t) => { if (t <= 0) return; const q = sg(t, 0, .34); if (q < 1) star(SX, SY, 4 + 6 * (1 - back(q)) + 5 * (1 - q), 0, q < .25); ring(SX, SY, 3 + out(sg(t, 0, .32)) * 20, 2, GOLD[1], 1, 1 - sg(t, .05, .32)); spark(SX, SY, t, 22, 46, 60, 5); for (let i = 0; i < 3; i++) twk(SX - 8 + i * 8, SY - 6 - (i & 1) * 5, 2 - abs(sg(t, .2 + i * .12, .55 + i * .12) * 4 - 2) | 0); };
  return {
    draw(t) {
      bg.clearRect(0, 0, W, HT); fg.clearRect(0, 0, W, HT);
      const ty = 15, T1 = .62, T2 = HIT; g = bg; const dk = sg(t, 0, .25) * (1 - sg(t, 1.25, 1.6)); if (dk) dark(.72 * dk); if (t > T2) { rays(X, FY - 24, t * .5, .75 * (1 - sg(t, 1.3, 1.95))); const p = sg(t, T2, T2 + .5); if (p < 1) pillar(X, 30 * (1 - p) ** .7, 1); }
      const w = sg(t, .1, .4) * (1 - sg(t, T2 + .05, T2 + .3)), h = sg(t, T2, T2 + .4); merc(0, t < T2 ? sg(t, .1, .5) * 1.5 : 0, t < T2 ? 1 - .05 * sg(t, .1, .5) : .8 + .2 * back(h), t < T2 ? 1 - .05 * sg(t, .1, .5) : 1.22 - .22 * back(h), white(w > .55 ? 1 : w));
      lit(t >= 1.16); g = fg;
      if (t < T1) { for (let i = 0; i < 34; i++) { const s = rnd(i) * .32, q = sg(t, s, s + .3); if (q <= 0 || q >= 1) continue; const a = rnd(i * 5) * TAU + q * 1.6, r = (1 - inn(q)) * (48 + rnd(i * 9) * 44), x = X + cos(a) * r, y = ty + sin(a) * r * .6; px(x, y, q < .6 ? 1 : 2, q < .6 ? 1 : 2, GOLD[floor((1 - q) * 3)]); px(x + cos(a) * 3, y + sin(a) * 2, 1, 1, GOLD[3]); } const r = 11 * back(sg(t, .2, .58)); glow(X, ty, floor(8 + r * 1.7), GOLD[2], .6 * sg(t, .1, .5)); if (r > 1) star(X, ty, r, t * 5 * (1 - sg(t, .3, .62))); if (t > .5) twk(X + 5, ty - 5, floor(sin(sg(t, .5, .62) * PI) * 7)); }
      else if (t < T2) { const q = inn(sg(t, T1, T2)), y = ty - 5 * sin(sg(t, T1, T1 + .08) * PI) + (FY - 22 - ty) * q; for (let i = 10; i > 0; i--) px(X - i * .25 - 2, y - i * 5 * q, max(1, floor(7 - i * .6)), 5, GOLD[min(4, floor(i / 2.4))]); star(X, y, 11, 0, 0); }
      else { const u = t - T2; if (u < .09) { g.fillStyle = 'rgba(255,251,224,.92)'; g.fillRect(0, 0, W, HT); } ring(X, FY - 20, 8 + out(sg(u, 0, .38)) * 78, 5 * (1 - sg(u, 0, .38)) + 1, GOLD[1], .62, 1 - sg(u, .12, .38)); ring(X, FY + 2, 6 + out(sg(u, .04, .5)) * 62, 3, GOLD[2], .26, 1 - sg(u, .15, .5)); spark(X, FY - 20, u, 46, 92, 70); const q = sg(t, T2 + .06, 1.16); if (q > 0 && q < 1) { for (let i = 5; i >= 0; i--) { const p = cl(q - i * .035), e = p * p * (3 - 2 * p), x = X + (SX - X) * e, y = FY - 22 + (SY - FY + 22) * e - sin(e * PI) * 26; i ? px(x - 1, y - 1, 3 - (i >> 1), 3 - (i >> 1), GOLD[min(4, i)]) : star(x, y, 5.5, q * 9); } } slot(t - 1.16); }
    },
    end() { bc.remove(); fc.remove(); body.style.transform = body.style.filter = body.style.opacity = ''; lit(1); }
  };
}
