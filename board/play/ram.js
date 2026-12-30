// 돌격 버튼 시안: 1·2·3단계가 차오르는 모습을 되풀이하고, 누르면 돌격이 나간다. now 불 뺀 것, a 뽑혀 나오는 검, b 번개, c 솟는 화살표
// mount(칸, k) 가 버튼을 넣고, 끄는 함수를 돌려준다. fx(g, k, l, t, u) 는 게임에 그대로 옮길 수 있다(1칸 = 1도트, u: 누른 뒤 초)
export const W = 64, H = 84, CX = 32, CY = 60;                       // 버튼은 가운데 (32, 60), 30×32도트
const R = Math.round, PI = Math.PI, hash = (n) => { const v = Math.sin(n * 127.1 + 3.7) * 43758.5; return v - Math.floor(v); };
const px = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(R(x), R(y), w, h); };
const star = (g, x, y, s) => { px(g, x - s, y, s * 2 + 1, 1, '#fff6c8'); px(g, x, y - s, 1, s * 2 + 1, '#fff6c8'); if (s > 1) px(g, x - 1, y - 1, 3, 3, '#ffffff'); };
const bolt = (g, x0, y0, x1, y1, s, w, c) => { const n = Math.max(3, R(Math.hypot(x1 - x0, y1 - y0) / 4)), P = []; for (let i = 0; i <= n; i++) { const j = i % n ? (i % 4 < 2 ? 1 : -1) * (1.5 + hash(s + i * 5.3) * 3) : 0; P.push([x0 + (x1 - x0) * i / n + j, y0 + (y1 - y0) * i / n + (i % n ? (i % 2 ? 1 : -1) * (1 + hash(s + i * 9.1) * 2) : 0)]); } for (const [q, col] of [[w + 2, c], [w, '#ffffff']]) for (let i = 0; i < n; i++) { const [a, b] = P[i], [d, e] = P[i + 1], m = Math.ceil(Math.max(Math.abs(d - a), Math.abs(e - b), 1)); for (let k = 0; k <= m; k++) px(g, a + (d - a) * k / m - q / 2 + .5, b + (e - b) * k / m - q / 2 + .5, q, q, col); } };
const chev = (g, x, y, w, h, c) => { for (let i = 0; i <= w; i++) for (const q of [x - i, x + i]) px(g, q, y + (i >> 1), 1, h, c); };
const arrow = (g, x, y, c, lo) => { for (const [ox, oy] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) chev(g, x + ox, y + oy, 9, 5, '#2b1d2f'); chev(g, x, y, 9, 5, c); chev(g, x, y + 4, 9, 1, lo); };
/** 버튼 윗선(y1)에서 n 도트만큼 뽑혀 나온 칼날. 왼쪽은 빛, 오른쪽은 그늘 */
const blade = (g, x, y1, n, hot) => { const y0 = y1 - n, C = hot ? ['#fffbe0', '#ffe98a', '#e8a31c'] : ['#ffffff', '#c4cfdc', '#7d8ba6']; const o = hot ? '#fff2a8' : '#2b1d2f'; for (let y = 0; y < n; y++) { const h = Math.min(4, 1 + (y >> 1)); px(g, x - h - 1, y0 + y, h * 2 + 3, 1, '#2b1d2f'); if (hot) { px(g, x - h - 2, y0 + y, 1, 1, o); px(g, x + h + 2, y0 + y, 1, 1, o); } px(g, x - h, y0 + y, h, 1, C[0]); px(g, x + 1, y0 + y, h, 1, C[2]); px(g, x, y0 + y, 1, 1, C[1]); if (h > 2) px(g, x - 1, y0 + y, 3, 1, C[1]); } px(g, x - 1, y0 - 1, 3, 1, '#2b1d2f'); if (hot) px(g, x - 1, y0 - 2, 3, 1, o); };
export function fx(g, k, l, t, u) {
  g.clearRect(0, 0, W, H); const go = u < .42, q = u / .42;
  if (k === 'a') {                                                    // 단계마다 검이 버튼 밖으로 솟고 날에 빛이 훑고 지나간다
    if (go) { for (let i = 0; i < 26; i++) { const a = -2.5 + i / 25 * 2.6, r = 26 + q * 8, w = R(Math.sin(i / 25 * PI) * 11 * (1 - q * q)); if (i / 25 < q * 2.6 && w > 0) px(g, CX + Math.cos(a) * r - w / 2, CY - 8 + Math.sin(a) * r - w / 2, w, w, i % 2 ? '#fff6c8' : '#ffd23a'); } }
    if (l && !go) { const n = R([0, 7, 17, 30][l] * 1 + Math.sin(t * (l > 2 ? 9 : 4)) * (l > 1 ? 1 : 0)), y1 = CY - 17; if (l > 2) for (let i = 0; i < 6; i++) { const f = (t * 1.8 + i * .37) % 1, sd = i % 2 ? 1 : -1; px(g, CX + sd * (8 + i % 3 * 3), y1 - 4 - f * (n + 6), 1, 3 + R(5 * (1 - f)), f < .6 ? '#fff2a8' : '#ffb03a'); } blade(g, CX, y1, n, l > 2); const f = (t * (l > 2 ? 1.6 : .9)) % 1; if (f < .5) star(g, CX - 2, y1 - (f / .5) * n, f > .36 ? (l > 1 ? 4 : 2) : 1); }
    if (l > 2 && !go) for (let i = 0; i < 4; i++) { const f = (t * 1.3 + i * .27) % 1, sd = i % 2 ? 1 : -1; star(g, CX + sd * (17 + hash(i + Math.floor(t * 1.3 + i * .27) * 7) * 8), CY - 24 + hash(i * 3 + Math.floor(t * 1.3 + i * .27)) * 34, f < .5 ? 2 : 1); }
  } else if (k === 'b') {                                             // 테두리를 타고 도는 번개. 단계가 오르면 갈래가 늘고 위로 뻗는다
    const f = Math.floor(t * 14), C = ['#7fd4ff', '#7fd4ff', '#ffd23a', '#ff9a3a'][l] || '#ffd23a', e = (a) => { const p = ((a % 1) + 1) % 1 * 4, s = p % 1; return p < 1 ? [CX - 16 + s * 33, CY - 17] : p < 2 ? [CX + 17, CY - 17 + s * 33] : p < 3 ? [CX + 17 - s * 33, CY + 16] : [CX - 16, CY + 16 - s * 33]; };
    if (go) for (let i = 0; i < 7; i++) { const a = -PI / 2 + (i - 3) * .42, r = 14 + q * 30; bolt(g, CX + Math.cos(a) * r * .5, CY - 6 + Math.sin(a) * r * .5, CX + Math.cos(a) * r, CY - 6 + Math.sin(a) * r, f * 3 + i, q < .5 ? 2 : 1, C); }
    else if (l) { for (let i = 0; i < [0, 1, 2, 4][l]; i++) { if (l < 2 && f % 5 > 2) continue; const a = t * .45 + i / [0, 1, 2, 4][l]; const [x0, y0] = e(a), [x1, y1] = e(a + .1 + l * .02); bolt(g, x0, y0, x1, y1, f + i * 17, 1, C); } if (l > 1) for (let i = 0; i < l - 1; i++) if (hash(f * .7 + i * 5) > (l > 2 ? .25 : .5)) { const x = CX - 12 + hash(f + i * 11) * 24; bolt(g, x, CY - 18, x + (hash(f + i) - .5) * 14, CY - 18 - 10 - l * 5 * hash(f + i * 2), f * 2 + i, l > 2 ? 2 : 1, C); } }
  } else if (k === 'c') {                                             // 단계 수만큼 화살표가 버튼에서 차례로 솟는다
    const C = ['', '#8fe08a', '#ffd23a', '#ff7a3a'][l]; if (go) { for (let i = 0; i < 4; i++) { const y = CY - 14 - q * 56 + i * 9; if (y > -6) chev(g, CX, y, 15 - i * 2, 5, i % 2 ? '#fff6c8' : '#ffb03a'); } for (let i = 0; i < 6; i++) px(g, CX - 18 + i * 7, CY - 10 - q * 40 + hash(i) * 20, 1, 8, '#ffe27a'); }
    else if (l) for (let i = 0; i < l; i++) { const p = (t * (l > 2 ? 2.2 : 1.5) - i * .24 + 9) % 1.3, y = CY - 27 - i * 9 - R(Math.max(0, Math.sin(Math.min(1, p * 2) * PI)) * 3); arrow(g, CX, y, p < .4 ? '#fffbe0' : C, p < .4 ? C : ['', '#3f8a4a', '#b8741a', '#a82c1c'][l]); }
  }
}
export default async () => {
  const sw = new Image(); sw.src = new URL('./sword.png', import.meta.url); await sw.decode();
  if (!document.getElementById('ramcss')) { const c = document.createElement('style'); c.id = 'ramcss'; c.textContent = `
.rmd{position:relative;width:100%;height:228px;display:block;background:linear-gradient(#7fb0dc 0 42%,#cfe2f2 42% 62%,#8f9fc0 62% 78%,#2f2440 78%);cursor:pointer;touch-action:manipulation;overflow:hidden}
.rmd .b{--c:#7a86c0;position:absolute;left:50%;top:116px;width:60px;height:64px;margin-left:-30px;transform:skewX(-7deg) scale(1.3);transform-origin:50% 60%;border:6px solid transparent;border-image:url(./ui/g1.png) 18/6px stretch;image-rendering:pixelated;background:#3d2c47 padding-box}
.rmd .b[data-l="1"]{--c:#5a9a4a;border-image-source:url(./ui/g2.png)}.rmd .b[data-l="2"]{--c:#e0a32a;border-image-source:url(./ui/g4.png)}.rmd .b[data-l="3"]{--c:#ff5a3a;border-image-source:url(./ui/g4.png)}
.rmd .b i{position:absolute;inset:0;background:linear-gradient(#fff5 0 3px,transparent 3px),var(--c);transform:scaleY(0);transform-origin:50% 100%;opacity:.85}.rmd .b img{position:absolute;left:52%;top:-3px;width:32px;transform:translateX(-50%) skewX(7deg);image-rendering:pixelated;max-width:none}.rmd .b b{position:absolute;left:-6px;right:-6px;bottom:8px;transform:skewX(7deg);font:17px/1 Sun;color:#fff;text-align:center;text-shadow:2px 0 #2b1d2f,-2px 0 #2b1d2f,0 2px #2b1d2f,0 -2px #2b1d2f}.rmd .b span{position:absolute;left:3px;right:3px;bottom:1px;display:flex;gap:3px}.rmd .b u{flex:1;height:4px;background:#33243a;box-shadow:0 0 0 1px #2b1d2f;position:static;padding:0;border:0}
.rmd .b[data-l="1"] u:nth-child(-n+1),.rmd .b[data-l="2"] u:nth-child(-n+2),.rmd .b[data-l="3"] u{background:#ffe27a}.rmd .b canvas{position:absolute;left:50%;top:50%;width:128px;height:168px;margin:-120px 0 0 -64px;transform:skewX(7deg);pointer-events:none;image-rendering:pixelated;max-width:none}`; document.head.append(c); }
  return (box, k) => {
    box.classList.add('rmd'); box.dataset.k = k; box.innerHTML = `<span class="b" data-l="0"><i></i><img src="${sw.src}" alt=""><b>돌격</b><span><u></u><u></u><u></u></span><canvas width="${W}" height="${H}"></canvas></span>`;
    const b = box.firstChild, g = box.querySelector('canvas').getContext('2d'), fill = box.querySelector('i'); let t = 0, c = 0, u = 9, l = 0, last = 0, on = 1;
    const pop = (z) => b.animate([{ scale: z, filter: 'brightness(2)' }, { scale: 1.16, filter: 'brightness(1.5)', offset: .4 }, { scale: 1, filter: 'none' }], { duration: 320, easing: 'ease-out' });
    box.onclick = () => { pop(.76); u = 0; c = 0; };
    requestAnimationFrame(function tick(now) { if (!on || !box.isConnected) return; const dt = Math.min(.05, (now - last) / 1e3 || 0); last = now; t += dt; u += dt; if (u > .42) c += dt; const n = c < .8 ? 0 : c < 2.6 ? 1 : c < 5 ? 2 : 3; if (c > 9) { pop(.76); u = 0; c = 0; } if (n !== l) { l = n; b.dataset.l = n; if (n) pop(.9); } const lo = [0, .8, 2.6, 5][n], hi = [.8, 2.6, 5, 5][n]; fill.style.transform = `scaleY(${n > 2 ? 1 : (c - lo) / (hi - lo)})`; if (k !== 'now') fx(g, k, l, t, u); requestAnimationFrame(tick); });
    return () => { on = 0; };
  };
};
