// 창 다듬기 시안. dress(k, ui, D): 지금 열려 있는 [용병 정보 | 원정 채비] 창을 시안 k 로 갈아입힌다
const U = '/art/drafts/ui/창/', q = (s, r = document) => r.querySelector(s), el = (h) => { const t = document.createElement('template'); t.innerHTML = h.trim(); return t.content.firstChild; };
const IC = { 공격력: 'i/giant_sword', '공격 속도': 'i/gale_boots', 체력: 'i/r_stone_heart', 전투력: 'i/emblem_knight' };
const base = `
.w .sh{border:16px solid transparent;border-image:url(${U}frame.png) 8 fill/16px;image-rendering:pixelated;background:none;padding:2px 2px 6px;overflow-x:hidden}
.w .sh .x{right:-4px;top:-2px;z-index:3}
.w .ttl{height:30px;border:solid transparent;border-width:10px 14px;border-image:url(${U}plate.png) 5 7 fill/10px 14px;box-sizing:content-box;height:14px;line-height:15px;width:max-content;min-width:150px;margin:0 auto 10px;text-align:center;color:#ffe9a8;font:20px/15px Sun;text-shadow:0 2px 0 #1a1020;image-rendering:pixelated}
.w .stars{display:flex;gap:1px;justify-content:center}.w .stars img{width:18px;height:18px;image-rendering:pixelated}
.w .stagey{position:relative;overflow:hidden}.w .stagey canvas{position:relative}
.w .stat{display:flex;align-items:center;gap:6px;height:27px;padding:0 6px 0 3px;font-size:14px}.w .stat i{width:24px;display:grid;place-items:center}.w .stat span{flex:1;color:var(--sub);white-space:nowrap}.w .stat b{font:14px/1 Gal}
.w .tg{border:2px solid var(--ink);box-shadow:inset 0 2px 0 #ffffff45,inset 0 -2px 0 #0003}
.w .skh{display:flex;align-items:center;gap:8px}.w .skh .slot{width:40px;height:40px;display:grid;place-items:center;flex:none}
.w .pv{box-sizing:border-box}.w .fl30{display:grid;grid-template-columns:repeat(30,1fr);gap:1px;padding:3px;background:var(--ink)}.w .fl30 u{height:8px;background:#5d4566}.w .fl30 u.on{background:#f0b43c;box-shadow:inset 0 2px 0 #fff0b0}.w .fl30 u.b{background:#8c3a48}.w .fl30 u.b.on{background:#f0b43c}.w .fl30 u.now{background:#fff;animation:none;box-shadow:0 0 0 2px #ffd23a}
.w .rule{display:inline-flex;align-items:center;gap:6px;font:14px/1.2 Sun}.w .rule u{width:12px;height:12px;box-shadow:0 0 0 2px var(--ink)}
.w .rws{display:flex;align-items:center;gap:8px}.w .rws .slot{width:46px;height:46px;display:grid;place-items:center;flex:none}`;
const CSS = {
  // A 금테 장부: 크림 종이는 그대로, 금테와 이름판, 종이 무늬, 아이콘 붙은 능력치 줄
  a: `.w .sh{background:url(${U}weave.png) 0 0/32px,var(--cream);background-clip:padding-box;border-image:url(${U}frame.png) 8/16px}
.w .dt{gap:10px}.w .stagey{border:10px solid transparent!important;border-image:url(${U}pic.png) 5/10px!important;background-clip:border-box}.w .stat:nth-child(odd){background:#e9d6a666}.w .stats{border-top:2px solid #cdb98e;border-bottom:2px solid #cdb98e;margin-top:6px}
.w .sk1{margin:10px 0;border:2px solid var(--ink);background:#fff8e4;box-shadow:inset 0 0 0 2px #e0c98f}.w .sk1 h3{background:linear-gradient(90deg,var(--at),var(--at) 55%,transparent);color:#fff;font:16px/1 Sun;padding:7px 8px;text-shadow:0 1px 0 #0006;margin:2px}.w .sk1 p{padding:5px 9px 8px;font-size:14px;color:var(--txt)}
.w .pv{border:10px solid transparent;border-image:url(${U}pic.png) 5/10px;background-clip:border-box;height:128px;margin:0 0 6px}.w .bar{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;margin:6px 0 8px;padding:5px 8px;background:#e9d6a688;border-top:2px solid #cdb98e;border-bottom:2px solid #cdb98e}
.w .par{padding:6px;background:#33243a;box-shadow:0 0 0 2px var(--ink),inset 0 2px 0 #5d4566}`,
  // B 등급 카드: 그림이 창 윗부분을 꽉 채우고 이름이 그 위에
  b: `.w .sh{padding:0 0 6px;background:var(--cream);background-clip:padding-box;border-image:url(${U}frame.png) 8/16px}.w .sh .x{color:#fff;text-shadow:var(--ol);right:-2px;top:-4px}
.w .hero{position:relative;height:206px;margin:-5px -5px 0;overflow:hidden;border-bottom:4px solid var(--ink);background:#241829 -90px -150px/auto 630px;image-rendering:pixelated}.w .hero .ry{position:absolute;inset:-60% -20%;background:repeating-conic-gradient(from 0deg at 50% 62%,var(--gc) 0 9deg,transparent 9deg 22deg);opacity:.42}.w .hero .sd{position:absolute;inset:0;background:linear-gradient(transparent 52%,#1a1020e6)}
.w .hero canvas{position:absolute;left:50%;bottom:4px;width:232px;height:232px;margin-left:-116px}.w .hero h2{position:absolute;left:10px;bottom:28px;color:#fff;font:29px/1 Sun;text-shadow:var(--ol3);margin:0}.w .hero .stars{position:absolute;left:8px;bottom:6px}.w .hero .tagz{position:absolute;left:8px;top:8px;display:flex;flex-direction:column;align-items:flex-start;gap:4px}
.w .hero .cp{position:absolute;right:8px;bottom:8px;text-align:right;color:#ffe27a;font:24px/1 Gal;text-shadow:var(--ol)}.w .hero .cp small{display:block;font:12px/1.3 Sun;color:#fff}
.w .stats{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;margin:8px 4px}.w .stat{display:grid;grid-template-columns:auto 1fr;height:46px;gap:0 5px;padding:2px 4px;color:#fff}.w .stat i{grid-row:span 2}.w .stat span{color:#cbb8d2;font-size:12px;align-self:end}.w .stat b{color:#ffe9b0;align-self:start}
.w .sk1{margin:0 4px 8px;padding:6px 8px;border-left:6px solid var(--at)!important;background:#fff8e4;border:2px solid var(--ink)}.w .sk1 h3{font:17px/1.2 Sun;color:var(--at)}.w .sk1 p{font-size:14px;color:var(--txt)}.w .two,.w .par,.w .syn,.w .grid5,.w .rws{margin-left:4px;margin-right:4px}
.w .hero.t{height:176px;background-size:576px auto;background-position:50% -34px}.w .hero.t .bo{position:absolute;right:14px;bottom:26px;transform:scale(1.35);transform-origin:100% 100%}.w .hero.t h2{bottom:52px}.w .hero.t .fl{position:absolute;left:10px;bottom:27px;display:block;color:#ffe27a;font:18px/1 Gal;text-shadow:var(--ol);padding:0;margin:0}.w .hero .fl30{position:absolute;left:6px;right:6px;bottom:6px}
.w .rws{margin-top:8px;margin-bottom:8px}.w .rws b{font:16px/1.2 Sun}.w .hero.t>.rule{position:absolute;left:8px;top:8px;background:var(--no);color:#fff;padding:4px 8px;border:2px solid var(--ink);font-size:13px;box-shadow:inset 0 2px 0 #ffffff45}.w .rws small{color:var(--sub);font-size:13px;display:block}`,
  // C 밤 창: 창 전체를 어두운 보라로. 그림과 등급 색이 떠 보인다
  c: `.w .sh{background:linear-gradient(#4a3552,#2f2136 45%);background-clip:padding-box;border-image:url(${U}frame_d.png) 8/16px;color:#f6ead0;--sub:#cbb8d2;--txt:#f6ead0}.w .sh .x{color:#ffe9a8}
.w .dt{gap:10px}.w .stagey{border:10px solid transparent!important;border-image:url(${U}pic.png) 5/10px!important;background-clip:border-box}.w .stagey:before{content:"";position:absolute;inset:-60%;background:repeating-conic-gradient(var(--gc) 0 9deg,transparent 9deg 24deg);opacity:.35}
.w .stat{margin-top:3px;background:#241829;box-shadow:inset 0 0 0 2px #5d4566}.w .stat b{color:#ffe27a}
.w .sk1{margin:10px 0;padding:7px 9px;background:linear-gradient(90deg,var(--at),#241829 70%);box-shadow:inset 0 0 0 2px #ffffff22,0 0 0 2px var(--ink)}.w .sk1 h3{font:17px/1.3 Sun;color:#fff}.w .sk1 p{font-size:14px;color:#f6ead0}
.w .pv{border:10px solid transparent;border-image:url(${U}pic.png) 5/10px;background-clip:border-box;height:128px;margin:0 0 6px}.w .bar{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;margin:6px 0 8px;padding:6px 8px;background:#241829;box-shadow:inset 0 0 0 2px #5d4566}
.w .par{padding:6px;background:#1c1322;box-shadow:inset 0 0 0 2px #5d4566}.w .sy:not(.on){color:#86735a}`
};
export function dress(k, ui, D) {
  q('#wst')?.remove(); document.head.append(el(`<style id="wst">${base}${CSS[k]}</style>`)); const mo = q('#modal .mo'), sh = q('.sh', mo); mo.classList.add('w'); sh.style.animation = mo.style.animation = 'none';
  const h2 = q('h2', sh), nm = h2.textContent, stars = (n, m) => `<div class="stars">${Array.from({ length: m }, (_, i) => `<img src="${U}star${i < n ? 1 : 0}.png">`).join('')}</div>`; if (k !== 'b') h2.outerHTML = `<div class="ttl">${nm}</div>`;
  const dt = q('.dt', sh);
  if (dt) {
    const id = ui.wid, c = ui.art.chars[id], o = ui.st.s.mercs[id], kv = [...q('.kv', dt).children].map((e) => e.textContent), at = D.ATTR[c.at].hx; sh.style.setProperty('--gc', D.GRADES[c.g].c); sh.style.setProperty('--at', at);
    let v = []; for (let i = 0; i < kv.length; i += 2) if (IC[kv[i]]) v.push([kv[i], kv[i + 1]]); const cp = v.at(-1)[1]; if (k === 'b') v.pop();
    const stats = `<div class="stats">${v.map(([n, x]) => `<div class="stat ${k === 'b' ? 'slot' : ''}"><i>${ui.img(IC[n], 1.6)}</i><span>${n}</span><b>${x}</b></div>`).join('')}</div>`, s = q('.soft', sh), sk = el(`<div class="sk1"><h3>${q('h3', s).textContent}</h3>${q('p', s).outerHTML}</div>`); q('p', sk).removeAttribute('style'); q('p', sk).style.wordBreak = 'keep-all'; s.replaceWith(sk);
    if (k === 'b') { const he = el(`<div class="hero" style="background-image:${q('.stagey', dt).style.backgroundImage.replace(/"/g, "'")}"><div class="ry"></div><div class="sd"></div><h2>${nm}</h2>${stars(o.s, 10)}<div class="cp"><small>전투력</small>${cp}</div></div>`); q('.sd', he).before(q('canvas', dt)); he.append(q('.tagz', dt)); h2.remove(); dt.replaceWith(he); he.after(el(stats)); }
    else { q('.kv', dt).replaceWith(el(stats)); q('.stagey', dt).after(''); const L = q('.stagey', dt), box = el('<div></div>'); L.before(box); box.append(L, el(stars(o.s, 10).replace('class="stars"', 'class="stars" style="margin-top:5px;zoom:.78"'))); }
  } else {
    const pv = q('.pv', sh), f = +pv.querySelector('b').textContent.split('/')[0], W = q('.wk', pv), no = q('u', W)?.style.background, rw = q('.rwl', sh), tr = `<div class="fl30">${Array.from({ length: 30 }, (_, i) => `<u class="${i + 1 < f ? 'on' : i + 1 === f ? 'now' : ''} ${i % 5 === 4 ? 'b' : ''}"></u>`).join('')}</div>`, it = q('.it', rw).outerHTML, tx = rw.lastChild.textContent; sh.style.setProperty('--no', no);
    if (k === 'b') { const im = q('img', pv), he = el(`<div class="hero t" style="background-image:${pv.style.backgroundImage.replace(/"/g, "'")}"><div class="sd"></div>${im ? `<div class="bo">${im.outerHTML}</div>` : ''}<h2>${nm}</h2><span class="rule">${W.textContent}</span><b class="fl">${f}/30층</b>${tr}</div>`); h2.remove(); pv.replaceWith(he); rw.replaceWith(el(`<div class="rws"><span class="slot">${it}</span><b><small>보상</small>${tx}</b></div>`)); }
    else { W.remove(); pv.after(el(tr)); rw.replaceWith(el(`<div class="bar"><span class="rule"><u style="background:${no}"></u>${W.textContent}</span><span class="rule">${it}${tx}</span></div>`)); }
  }
}
