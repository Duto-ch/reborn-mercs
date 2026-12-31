// 피해 숫자의 움직임 시안. 글꼴과 색은 지금 그대로. window.DN: a 쿵 찍힘, b 자릿수가 차례로 튀어오름, c 맞은 쪽으로 튕겨 날아감
import { View } from './js/view.js';
const K = window.DN, W = 0xffffff, R = () => Math.random(), cl = (v, a, b) => Math.max(a, Math.min(b, v)), al = (c, a) => ((c & W) | Math.round(cl(a, 0, 1) * 255) << 24) >>> 0;
const big = (n) => !n.lo && (n.cr || n.sc >= .85), life = { a: .7, b: .85, c: .8 }[K];
/** 떠난 자리에서 [오른쪽, 위] */
const go = (n, t = n.t) => {
  if (K !== 'c') return [0, 0];
  const T = .46, h = n.up, b = t < T ? 4 * h * (t / T) * (1 - t / T) : 4 * h * .3 * cl((t - T) / .24, 0, 1) * (1 - cl((t - T) / .24, 0, 1));
  return [n.dx * Math.min(t, T + .24), b - (t < T ? t / T : 1) * 7];
};
const P = View.prototype;
P.num = function (x, y, s, c, sc = 1, o = {}) {
  const G = this.r.art.glyph, h = 12 * sc, w = [...s].reduce((a, k) => a + (G[k] ?? 5), 0) * sc * .44 + 1, top = 92 * this.dpr / this.r.S + 25, bot = this.vh - (this.cl > 1 ? 146 : 98) * this.dpr / this.r.S - h / 2, n = { s, c, sc, w, h, t: 0, vx: 0, ...o, life: o.dot ? .5 : life * (o.cr > 1 ? 1.25 : 1) }; let q;
  n.up = 11 + sc * 8 + (o.cr || 0) * 5; n.dx = 26 + R() * 26 + (o.cr || 0) * 12; if (/^\+/.test(s)) n.up = n.dx = 6;
  const e = K === 'a' && sc >= 1 ? w * 1.4 : w; x = cl(x + (R() - .5) * 20, e + 2, this.vw - e - 2); if (K === 'c') { x = Math.min(x, this.vw - w - 4); n.dx = Math.min(n.dx, Math.max(0, (this.vw - w - 3 - x) / .7)); } y = Math.max(top, Math.min(y + (R() - .5) * 5 - (K === 'c' ? 0 : 9), bot)); // 스킬 버튼과 CHAIN 글자 위로
  const near = (m, Y, a, b, u, v) => Math.abs(m.x + a - x - u) < m.w + w && Math.abs(m.y - b - Y + v) < (m.h + h) / 2, E = go(n, 9), hit = (m, Y) => near(m, Y, ...go(m), 0, 0) || K === 'c' && near(m, Y, ...go(m, 9), ...E); // 지금 자리와 내려앉을 자리
  for (const k of [0, -1, 1, -2, 2, -3, -4]) if (y + k * h >= top && y + k * h <= bot + 1 && !this.nums.some((m) => hit(m, y + k * h))) { q = y + k * h; break; }
  if (q === undefined) { if (sc < 1) return; q = y; this.nums = this.nums.filter((m) => !hit(m, y)); }
  this.nums.push({ ...n, x, y: q });
};
P.numbers = function (dt) {
  const r = this.r, S = r.S, G = r.art.glyph;
  /** px: 기기 픽셀 정수 배율. f(글자 번호)는 [아래로, 색, 배율 더하기] */
  const put = (n, x, y, px, c, f) => { const z = px / S, L = [...n.s], w = L.reduce((a, k) => a + (G[k] ?? 5), 0) * z; let X = x - w / 2; L.forEach((k, i) => { const [d = 0, q = c] = f ? f(i, L.length) : [], sn = (v) => Math.round(v * S) / S; if (q >>> 24) r.spr(r.N, 'g/' + k, sn(X), sn(y + d - 5 * z), q, { sx: z, sy: z, free: true }); X += (G[k] ?? 5) * z; }); return w; };
  this.nums = this.nums.filter((n) => {
    n.t += dt; const t = n.t, k = t / n.life; if (k >= 1) return false; const B = big(n), p0 = Math.max(n.lo ? 1 : 2, Math.round(n.sc * (n.lo ? 1 : .88) * S));
    if (K === 'a') { // 크게 나타나 제자리에 박히고, 버티다가 뚝 꺼진다
      const p = p0 + (t < .034 ? (B ? 3 : 1) : t < .067 ? (B ? 2 : 0) : t < .1 && n.cr ? 1 : 0), sh = B && t > .09 && t < .2 ? (Math.floor(t * 60) & 1 ? 1 : -1) / S * (n.cr ? 2 : 1) : 0, w = G && t < .05 ? al(W, 1) : al(n.c, k > .85 ? (1 - k) / .15 : 1);
      const wd = put(n, n.x + sh, n.y - (k > .85 ? -(k - .85) * 20 : 0), p, w);
      if (n.cr && t > .06 && t < .24) { const u = (t - .06) / .18, l = (n.cr > 1 ? 16 : 10) * (1 - u), g = wd / 2 + 2 + u * 10, h = 2 / S * 2; for (const e of [-1, 1]) for (const d of [-3, 0, 3]) r.rect(r.N, e < 0 ? n.x - g - l : n.x + g, n.y + d * n.sc, l * (d ? .6 : 1), h, al(d ? n.c : W, 1 - u * .5)); }
    } else if (K === 'b') { // 한 자리씩 튀어오르고, 치명타는 흰빛이 자릿수를 훑고, 한 자리씩 날아간다
      const D = B ? .032 : .016, out = n.life - .2;
      put(n, n.x, n.y, p0, n.c, (i, N) => { const a = t - i * D; if (a < 0) return [0, al(W, 1)]; const H = (B ? 11 : 6) * n.sc, y = a < .17 ? -Math.sin(a / .17 * Math.PI) * H : a < .27 ? -Math.sin((a - .17) / .1 * Math.PI) * H * .28 : 0, e = cl((t - out - i * .1 / N) / .1, 0, 1), s = n.cr && Math.abs((t - .3) * 26 - i) < 1; return [y - e * e * 9, al(s || a < .035 ? W : n.c, 1 - e)]; });
    } else { // 맞은 쪽으로 튕겨 날아가 땅에 한 번 튄다
      if (B) for (const q of n.cr > 1 ? [3, 2, 1] : [2, 1]) { const u = t - q * .035; if (u > 0 && t < .5) { const [x, y] = go(n, u); put(n, n.x + x, n.y - y, p0, al(n.c, .42 - q * .1)); } }
      const [x, y] = go(n); put(n, n.x + x, n.y - y, p0 + (B && t < .05 ? 1 : 0), al(t < .04 ? W : n.c, k > .85 ? (1 - k) / .15 : 1));
    }
    return true;
  });
};
