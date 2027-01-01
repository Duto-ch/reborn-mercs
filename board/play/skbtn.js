// 스킬 버튼을 누르는 순간의 연출 시안. now 지금(속성 빛만), a 펑 커짐, b 용병이 튀어나옴, c 카드가 날아올라 쾅, d 카드가 베였다 붙음
// fx(버튼, k, 색) 은 게임의 ui.js glow() 자리에 그대로 옮길 수 있다. 기울기는 transform 이라 scale·translate·rotate 속성만 쓴다
const R = Math.random, PI = Math.PI;
const tag = (b, c, css = '') => { const i = document.createElement('i'); i.className = c; i.style.cssText = css; b.append(i); return i; };
const go = (e, K, ms, o = {}) => e.animate(K, { duration: ms, easing: 'ease-out', ...o });
const bits = (b, x, y, n, c, r, ms, up = 0) => { for (let i = 0; i < n; i++) { const a = up ? PI + PI * (i + .5) / n : i / n * PI * 2 + R() * .3, d = r * (.7 + R() * .5), s = 3 + (i % 3) * 2, e = tag(b, 'sb', `left:${x}px;top:${y}px;width:${s}px;height:${s}px;background:${i % 3 ? c : '#fff6c8'}`); go(e, [{ translate: '0 0' }, { translate: `${Math.cos(a) * d * .85}px ${Math.sin(a) * d * .85}px`, offset: .5, scale: 1 }, { translate: `${Math.cos(a) * d}px ${Math.sin(a) * d + (up ? 8 : 0)}px`, scale: 0 }], ms, { easing: 'cubic-bezier(.1,.8,.3,1)' }).onfinish = () => e.remove(); } };
const ring = (b, c, grow, ms, delay = 0) => { const e = tag(b, 'sr', `border-color:${c};opacity:0`); go(e, [{ inset: '-6px', opacity: 1 }, { inset: `${-6 - grow}px`, opacity: 0 }], ms, { delay }).onfinish = () => e.remove(); };
export function fx(b, k, c) {
  for (const e of b.querySelectorAll('.up,.sb,.sr,.so,.sy,.sh2')) e.remove(); for (const a of b.getAnimations()) if (a.id === 'sk') a.cancel();
  const lit = () => { const u = tag(b, 'up', `--c:${c}`); u.onanimationend = () => u.remove(); }; if (k !== 'd') lit(); if (k === 'now') return;
  const w = b.offsetWidth, h = b.offsetHeight, top = (ms) => { b.style.zIndex = 5; clearTimeout(b._z); b._z = setTimeout(() => b.style.zIndex = '', ms); };
  if (k === 'a') { top(440); go(b, [{ scale: '.86 .78' }, { scale: '1.46 1.5', offset: .22 }, { scale: '1.34 1.3', offset: .42 }, { scale: '.93 .9', offset: .7 }, { scale: '1.05 1.06', offset: .86 }, { scale: '1 1' }], 440, { id: 'sk' }); ring(b, '#fff6c8', 16, 300, 60); ring(b, c, 26, 360, 110); bits(b, w / 2, h / 2, 14, c, 62, 420); }
  if (k === 'b') {
    top(620); const ray = tag(b, 'sy', `--c:${c}`); go(ray, [{ scale: 0, rotate: '0deg', opacity: 1 }, { scale: 1, rotate: '14deg', opacity: 1, offset: .25 }, { scale: 1.05, rotate: '34deg', opacity: 1, offset: .7 }, { scale: .5, rotate: '44deg', opacity: 0 }], 560).onfinish = () => ray.remove();
    const o = tag(b, 'so'), m = b.querySelector('.in img').cloneNode(); o.append(m); b.querySelector('.in img').style.visibility = 'hidden';
    go(m, [{ translate: '0 0', scale: '1.1 .8' }, { translate: '0 -46px', scale: '1.25 1.5', offset: .2 }, { translate: '0 -40px', scale: '1.4 1.34', offset: .36 }, { translate: '0 -42px', scale: '1.36 1.38', offset: .62 }, { translate: '0 0', scale: '1.2 .84', offset: .84 }, { translate: '0 0', scale: '1 1' }], 600, { easing: 'linear' }).onfinish = () => { o.remove(); b.querySelector('.in img').style.visibility = ''; };
    go(b, [{ scale: '1.1 .8' }, { scale: '.94 1.1', offset: .2 }, { scale: '1 1', offset: .4 }, { scale: '1 1', offset: .8 }, { scale: '1.08 .9', offset: .87 }, { scale: '1 1' }], 600, { id: 'sk' }); setTimeout(() => bits(b, w / 2, 0, 9, c, 46, 380, 1), 60);
  }
  if (k === 'c') {
    top(560); go(b, [{ translate: '0 0', scale: '1.06 .84', rotate: 'y 0deg', easing: 'cubic-bezier(.1,.8,.4,1)' }, { translate: '0 -44px', scale: '1.2 1.2', rotate: 'y 360deg', offset: .5, easing: 'cubic-bezier(.7,0,1,.6)' }, { translate: '0 0', scale: '1.24 .72', rotate: 'y 360deg', offset: .72 }, { translate: '0 -3px', scale: '.96 1.08', rotate: 'y 360deg', offset: .86 }, { translate: '0 0', scale: '1 1', rotate: 'y 360deg' }], 520, { id: 'sk', easing: 'linear' });
    setTimeout(() => { if (!b.isConnected) return; ring(b, '#fff6c8', 20, 260); bits(b, w / 2, h, 12, c, 54, 380, 1); for (const s of b.parentNode.children) if (s !== b) { const d = Math.abs([...b.parentNode.children].indexOf(s) - [...b.parentNode.children].indexOf(b)); go(s, [{ translate: '0 0' }, { translate: `0 ${-12 / d}px`, offset: .4 }, { translate: '0 0' }], 220, { delay: d * 25, id: 'hop' }); } }, 374);
  }
  if (k === 'd') {
    top(520); const i = b.querySelector('.in'), cut = [['polygon(-20% -20%,120% -20%,120% 30%,-20% 70%)', -1], ['polygon(-20% 70%,120% 30%,120% 120%,-20% 120%)', 1]];
    for (const [p, s] of cut) { const e = tag(b, 'sh2', `clip-path:${p};border-image:${b.style.borderImage}`), q = i.cloneNode(true); e.append(q); go(e, [{ translate: '0 0' }, { translate: '0 0', offset: .14 }, { translate: `${s * 9}px ${s * 10}px`, offset: .34 }, { translate: `${s * 11}px ${s * 12}px`, offset: .66 }, { translate: '0 0', offset: .8 }, { translate: '0 0' }], 480, { easing: 'linear' }).onfinish = () => { e.remove(); b.classList.remove('cutting'); }; } b.classList.add('cutting');
    const l = tag(b, 'sb', `left:50%;top:50%;width:${w * 2.1}px;height:6px;margin:-3px 0 0 ${-w * 1.05}px;background:linear-gradient(${c} 0 1px,#fff 1px 5px,${c} 5px);rotate:${-Math.atan2(h * .4, w * 1.4) * 180 / PI}deg`); go(l, [{ scale: '0 1', offset: 0 }, { scale: '1 1.6', offset: .25 }, { scale: '1 1', offset: .55 }, { scale: '1 0' }], 300).onfinish = () => l.remove();
    setTimeout(() => { lit(); go(b, [{ scale: 1.14 }, { scale: .97, offset: .6 }, { scale: 1 }], 180, { id: 'sk' }); ring(b, '#fff6c8', 14, 260); bits(b, w / 2, h / 2, 8, c, 46, 320); }, 384);
  }
}
export default async () => {
  if (!document.getElementById('skcss')) { const c = document.createElement('style'); c.id = 'skcss'; c.textContent = `
.skd{display:flex!important;gap:6px;align-items:end;justify-content:center;padding:74px 16px 20px;background:#4f8f46!important;width:100%;user-select:none;-webkit-user-select:none;overflow:hidden}
.skd .sk{position:relative;flex:0 0 46px;height:63px;min-width:0;padding:0;color:#fff;transform:skewX(-7deg);touch-action:manipulation;overflow:visible;border:6px solid transparent;image-rendering:pixelated;transform-origin:50% 100%}
.skd .in{position:absolute;inset:0;overflow:hidden;border:0;padding:0;display:block}.skd .in img{position:absolute;left:54%;bottom:-14px;width:108px;height:99px;max-width:none;margin-left:-54px;transform:skewX(7deg);image-rendering:pixelated}
.skd .cd{position:absolute;inset:0;background:#241829cc;transform-origin:50% 100%;transform:scaleY(0);border:0;padding:0}
.skd i{position:absolute;display:block;pointer-events:none;padding:0;font-size:0}.skd .up{left:-6px;right:-6px;bottom:-6px;height:118px;overflow:hidden;background:none;border:0;top:auto}.skd .up:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent,var(--c) 52%,#fff2b8 84%,#fff);animation:skup .45s ease-out both}.skd .sk:has(.up) .in{animation:sklit .48s ease-out}
@keyframes sklit{0%{filter:brightness(1);box-shadow:0 0 0 0 #fff2b800}18%{filter:brightness(1.9) saturate(1.15);box-shadow:0 0 16px 5px #fff2b8cc}100%{filter:brightness(1);box-shadow:0 0 20px 8px #fff2b800}}@keyframes skup{0%{opacity:0}16%{opacity:.95}34%{opacity:.8}100%{opacity:0}}
.skd .sr{inset:-6px;border:4px solid;background:none}.skd .sb{border:0;z-index:6}.skd .so{inset:-110px -60px 0;overflow:hidden;border:0;background:none;z-index:4}.skd .so img{position:absolute;left:54%;bottom:-14px;width:108px;height:99px;max-width:none;margin-left:-54px;image-rendering:pixelated;transform-origin:50% 100%}
.skd .sy{left:50%;top:0;width:128px;height:128px;margin:-92px 0 0 -64px;border:0;border-radius:50%;background:repeating-conic-gradient(var(--c) 0 15deg,#fff2b8 15deg 20deg,transparent 20deg 40deg);z-index:-1}.skd .sh2{inset:-6px;border:6px solid transparent;background:none;z-index:3}.skd .cutting{border-image-source:none!important}.skd .cutting>.in{visibility:hidden}`; document.head.append(c); }
  const src = new URL('./skbtn.png', import.meta.url), im = new Image(); im.src = src; await im.decode(); const face = [0, 1, 2].map((n) => { const c = document.createElement('canvas'); c.width = 36; c.height = 33; c.getContext('2d').drawImage(im, -n * 36, 0); return c.toDataURL(); });
  return (box, k) => {
    box.classList.add('skd'); box.innerHTML = SKG.map(([f, g, c, bg, n]) => `<button type="button" class="sk" data-c="${c}" aria-label="${n} 스킬" style="border-image:url(./ui/g${g}.png) 18 fill/6px stretch"><span class="in" style="background:${bg}"><img alt="" src="${face[f]}"></span><span class="cd"></span></button>`).join('');
    for (const b of box.children) b.onpointerdown = b.onclick = (e) => { if (e.type === 'click' && e.detail) return; fx(b, k, b.dataset.c); const a = b.querySelector('.cd'); for (const x of a.getAnimations()) x.cancel(); a.animate([{ transform: 'scaleY(1)' }, { transform: 'scaleY(0)' }], { duration: 1100, delay: 420 }); };
    return () => {};
  };
};
const SKG = [[1, 4, '#7f9a3c', 'linear-gradient(#ffb636,#fff0b8)', '리켈트'], [0, 3, '#d42a3c', 'linear-gradient(#5aa4f0,#cfe8ff)', '엘브라'], [2, 2, '#7d6bff', 'linear-gradient(#8fd29c,#e6f6d6)', '모이렌']];   // 그림 번호, 등급, 속성 색, 등급 바탕, 이름
