// 대장간 강화 연출: 장비 칸이 아래부터 딱딱 차오르고, 다 차면 번쩍이며 숫자가 굴러 바뀐다. 실패하면 차다가 내려간다.
// 성공과 실패는 칸 안쪽 48칸을 넘지 않고, 다섯 단계째 성공만 금밧줄이 칸 밖을 한 바퀴 감는다(사용자가 정함). 1칸 = 2px
// 시안과 고르지 않은 것은 art/drafts/ui/강화/
const { PI, sin, cos, floor, round, min, max, abs, hypot } = Math, cl = (v, a = 0, b = 1) => min(b, max(a, v)), sg = (t, a, b) => cl((t - a) / (b - a));
const out = (k) => 1 - (1 - k) ** 3, inn = (k) => k * k * k, back = (k) => 1 + 2.7 * (k - 1) ** 3 + 1.7 * (k - 1) ** 2, rnd = (i) => { const v = sin(i * 127.1 + 3.7) * 43758.5; return v - floor(v); }, wob = (t, f, d) => Math.exp(-t * d) * cos(t * f);
const B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], dit = (x, y, v) => v * 16 > B4[(y & 3) * 4 + (x & 3)] + .5;
const INK = '#2b1d2f', LEAF = ['#fffbe0', '#ffe27a', '#f0b030', '#c0741c'], GREY = ['#d8d4dc', '#a49eae', '#766f84', '#4c465c'], ASH = ['#8a8398', '#5f586e'], WARM = ['#96622f', '#a8743a'], Z = 120, O = Z / 2;
/** kind: ok 성공, ng 실패, dn 실패하고 단계 하락, up 다섯 단계째 성공. hit 은 수치를 바꾸는 함수(한 번만 부름). draw(t)는 끝나면 거짓을 돌려준다 */
export function forge(kind, hit) {
  const DN = kind === 'dn', OK = kind !== 'ng' && !DN, UP = kind === 'up', T = UP ? .72 : .36, n = UP ? 5 : 3, END = UP ? 2.1 : .95, T1 = T + (OK ? 0 : .28);
  // 칸 가운데가 (O, O)인 캔버스 둘: bc 는 장비 뒤와 장비, fc 는 그 위와 칸 밖
  const mk = (z) => { const c = document.createElement('canvas'); c.width = c.height = Z; c.style.cssText = `position:absolute;left:50%;top:50%;margin:${-Z}px;width:${Z * 2}px;height:${Z * 2}px;z-index:${z};image-rendering:pixelated;pointer-events:none`; return c; };
  const bc = mk(0), fc = mk(2), bg = bc.getContext('2d'), fg = fc.getContext('2d'), dim = document.createElement('i'); dim.style.cssText = 'position:absolute;inset:2px;z-index:-1;background:#180c22'; let g = bg, slot, img, num, card, pit, S, did = 0;
  const px = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(round(x), round(y), w, h); };
  const free = () => { if (!slot) return; bc.remove(); fc.remove(); dim.remove(); img.style.visibility = ''; for (const e of [num, card, pit]) e.style.cssText = ''; };
  // 수치를 바꾸면 메뉴가 새로 그려지므로 새 칸으로 옮겨 붙는다
  const hold = () => { const s = document.querySelector('#fitem'); if (!s) return false; if (s !== slot) { free(); slot = s; img = s.querySelector('img'); num = s.querySelector('b'); card = s.closest('.anv'); pit = [...card.querySelectorAll('.kv b')].at(-1); num.before(bc, fc); num.style.zIndex = 3; if (UP) { card.style.overflow = 'visible'; card.style.isolation = 'isolate'; card.prepend(dim); } img.style.visibility = 'hidden'; S = S && { ...S, old: 1 }; }
    if ((!S || S.old) && img.complete && img.naturalWidth) { const c = document.createElement('canvas'), w = c.width = img.naturalWidth, h = c.height = img.naturalHeight, x = c.getContext('2d'); x.drawImage(img, 0, 0); S = { w, h, d: x.getImageData(0, 0, w, h).data }; } return true; };
  const item = (dy, sx, sy, tint) => { if (!S) return; for (let j = -30; j < 30; j++) for (let i = -30; i < 30; i++) { const u = floor((i + .5) / sx / 2 + S.w / 2), v = floor((j + .5) / sy / 2 + S.h / 2); if (u < 0 || v < 0 || u >= S.w || v >= S.h) continue; const o = (v * S.w + u) * 4, d = S.d; if (d[o + 3] < 128) continue; const l = (d[o] * .3 + d[o + 1] * .59 + d[o + 2] * .11) / 255; px(O + i, O + j + dy, 1, 1, tint && tint(i, j, l) || `rgb(${d[o]},${d[o + 1]},${d[o + 2]})`); } };
  const twk = (x, y, s) => { s = floor(s); if (s < 0) return; px(x - s, y, s * 2 + 1, 1, '#fff'); px(x, y - s, 1, s * 2 + 1, '#fff'); if (s > 2) px(x - 1, y - 1, 3, 3, '#fff'); };
  // 칸이 눈금 n 개로 차오른다
  const fill = (t, u) => { const p = cl(t / (T - .02)) * n, s = min(n, floor(p) + back(cl((p % 1) / .5))), lv = OK ? (u < 0 ? s / n : 1) : u < 0 ? min(.72, s / n) + (t > T * .66 ? sin(t * 80) * .015 : 0) : .72 * (1 - inn(sg(u, .04, .26))), y = round(24 - 48 * cl(lv)), gone = OK ? sg(u, UP ? .5 : .1, UP ? .85 : .42) : 0;
    for (let j = max(-24, y); j < 24; j++) for (let i = -24; i < 24; i++) { if (gone > 0 && !dit(i + 64, j + 64, 1 - gone)) continue; const k = ((i + j + 200) >> 2) & 1; px(O + i, O + j, 1, 1, u >= 0 ? OK ? u < .06 ? LEAF[0] : LEAF[k ? 2 : 1] : ASH[k] : j - y < 2 ? LEAF[0] : WARM[k]); } return p; };
  const shine = (p) => (i, j) => { const d = abs(i + j * .7 - (p * 84 - 42)); return d < 2.5 ? '#fff' : d < 5 ? '#fff6c8' : 0; }, dull = (v) => (i, j, l) => dit(i + 64, j + 64, v) ? GREY[cl(floor((1 - l) * 4), 0, 3)] : 0;
  const body = (u, p) => { if (u < 0) return item(round(-2 * max(0, 1 - (p % 1) * 3)), 1, 1); if (OK) { const s = 1 + .22 * wob(u, 24, 8); item(0, s, s, u < .06 ? () => '#8a4a1c' : shine(sg(u, .1, .36))); } else { const w = wob(u, 30, 9); item(round(2 * abs(w)), 1 + .1 * w, 1 - .16 * w, u < .4 ? dull(.85 * (1 - sg(u, .2, .4))) : 0); } };
  const box = (r, w, c) => { r = round(r); w = max(1, round(w)); px(O - r, O - r, r * 2, w, c); px(O - r, O + r - w, r * 2, w, c); px(O - r, O - r, w, r * 2, c); px(O + r - w, O - r, w, r * 2, c); };
  // 금밧줄: 위 왼쪽 모서리부터 시계 방향으로 감고, 감은 순서대로 풀린다. 모서리마다 금단추
  const rope = (u) => { const k = sg(u, .06, .42), z = sg(u, .98, 1.25);
    for (let j = -33; j < 33; j++) for (let i = -33; i < 33; i++) { const x = i + .5, y = j + .5, d = max(abs(x), abs(y)), e = d - 25.5; if (e < 0) continue; const [s, a] = y === -d ? [x, 1] : x === d ? [y, 3] : y === d ? [-x, 5] : [-y, 7], q = (a + s / d) / 8; if (q > k || q < z) continue; if (k < 1 && q > k - .02) { px(O + i, O + j, 1, 1, '#fff'); continue; } const p = (s + 70 + (e - 3) * .9) % 7, c = e < 1 || e > 6 ? p > 1 && p < 6 ? INK : 0 : p < 1.2 ? INK : p < 2.6 ? LEAF[0] : p < 4.6 ? LEAF[1] : p < 6 ? LEAF[2] : LEAF[3]; if (c) px(O + i, O + j, 1, 1, c); }
    for (const [m, [a, c]] of [[-1, -1], [1, -1], [1, 1], [-1, 1]].entries()) { const r = 5.4 * back(sg(u, .08 + m * .09, .2 + m * .09)) * (1 - sg(u, .98 + m * .06, 1.06 + m * .06)); if (r < 1) continue; for (let j = -7; j <= 7; j++) for (let i = -7; i <= 7; i++) { const d = hypot(i, j); if (d <= r + 1) px(O + a * 28 + i, O + c * 28 + j, 1, 1, d > r ? INK : d < 1.6 ? LEAF[3] : d > r - 1 ? LEAF[i + j < 0 ? 1 : 3] : i + j < -2 ? LEAF[0] : i + j > 3 ? LEAF[2] : LEAF[1]); } } };
  const text = (u) => { const r = DN ? u - .28 : u, f = DN ? -1 : 1, d = f * (!OK && !DN || r < -.08 ? 0 : r < 0 ? -20 * inn(sg(r, -.08, 0)) : 20 * (1 - back(sg(r, 0, .2)))); if (DN) num.style.color = r > 0 && r < .3 ? '#ff6a5a' : ''; num.style.translate = `0 ${d}px`; num.style.clipPath = `inset(${max(0, -d)}px -4px ${max(0, d)}px -4px)`;
    if (!OK && u > .1) { pit.style.transformOrigin = '100% 50%'; pit.style.scale = 1 + .4 * (1 - back(sg(u, .1, .38))); pit.style.color = u < .45 ? '#d8571c' : ''; }
    if (UP) dim.style.opacity = .4 * sg(u, -.62, -.22) * (1 - sg(u, .95, 1.3));   // 카드 바탕만 어둡게
    if (UP) card.style.translate = u < 0 || u > .3 ? '' : `${round(sin(u * 95) * 2 * (1 - u / .3)) * 2}px ${round(cos(u * 78) * 1.4 * (1 - u / .3)) * 2}px`; };
  const end = () => { if (!did) { did = 1; hit(); } free(); slot = 0; };
  return { up: UP, get did() { return did; }, end, draw(t) {
    if (t >= T1 && !did) { did = 1; hit(); } if (t >= END || !hold()) { end(); return false; }
    const u = t - T; for (const c of [bg, fg]) { c.clearRect(0, 0, Z, Z); c.save(); if (!UP) { c.beginPath(); c.rect(O - 24, O - 24, 48, 48); c.clip(); } }
    g = bg; body(u, fill(t, u)); g = fg; text(u);
    if (UP && u >= 0) { for (let i = 0; i < 3; i++) { const q = sg(u, i * .09, .38 + i * .09); if (q > 0 && q < 1) box(26 + out(q) * 26, 4 - q * 3, LEAF[i]); } rope(u); }
    if (OK) for (let i = 0; i < (UP ? 7 : 3); i++) { const k = sg(u, .14 + i * .07, .44 + i * .07); if (k > 0 && k < 1) twk(O + (rnd(i + 3) - .5) * 44, O + (rnd(i * 5 + 1) - .5) * 40, 3.4 * sin(k * PI)); }
    bg.restore(); fg.restore(); return true;
  } };
}
