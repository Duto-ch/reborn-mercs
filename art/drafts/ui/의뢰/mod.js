// 길드 의뢰 창 시안. a 풍경 카드, a2 그것을 다듬은 것(가는 중이면 걷고 배경이 흐름), a3 a2 카드에 윈도우 창 같은 상단 바, a4 창 전체까지, b 의뢰서 게시판, c 여정 길. 지금 창(ui.jobs)을 연 뒤 dress(k, G.ui, G.D)로 속만 갈아 끼운다.
const BG = [0, 'grass', 'autumn', 'desert', 'snow', 'dungeon2', 'grave', 'dungeon1', 'dungeon5', 'volcano', 'castle'];
const CSS = `
.ja,.jb2,.jc{position:relative;color:#fff;font:14px/1.2 Gal}.q *{box-sizing:border-box}
.q h3{margin:0;border:0;padding:0;background:none;font:19px/1.1 Sun;color:#fff;text-shadow:var(--ol)}.q .px{display:block}
.q .g{display:inline-flex;align-items:center;gap:3px;font-size:16px;text-shadow:var(--ol)}.q .wt{margin:0;text-shadow:var(--ol)}
.q .btn{min-width:0;min-height:38px;padding:0 8px;font:15px/1 Gal}
.q .bar{height:8px;background:#241829;box-shadow:0 0 0 2px var(--ink)}.q .bar i{display:block;height:100%;background:#ffd23a;box-shadow:inset 0 -3px #e0901c}
.q .lv{background:var(--j);box-shadow:0 0 0 2px var(--ink);color:#fff;padding:3px 7px;font-size:14px;text-shadow:0 1px #0006}
/* a */
.ja{height:104px;margin:0 2px 9px;box-shadow:0 0 0 2px var(--ink),0 0 0 4px var(--j),0 0 0 6px var(--ink);background:var(--b) 50% var(--y)/384px auto;image-rendering:pixelated;overflow:hidden}
.ja::before{content:'';position:absolute;inset:0;background:linear-gradient(#1a102066,#1a102000 45%,#1a102000 62%,#1a1020aa)}
.ja>*{position:absolute}.ja .lv{left:0;top:0;padding:5px 8px;font-size:17px}.ja h3{left:56px;top:6px}.ja .r{right:8px;top:6px}
.ja .m{left:6px;bottom:18px;display:flex}.ja .m .px{margin-right:-22px}.ja .t{left:9px;right:146px;bottom:9px}.ja .n{right:10px;bottom:47px;font-size:16px;text-shadow:var(--ol)}.ja .btn{right:5px;bottom:5px;width:132px}
.ja.end .lv,.ja.end h3,.ja.end .r{z-index:2}.ja.end::after{content:'';position:absolute;inset:0;box-shadow:inset 0 0 0 3px #ffe36b,inset 0 0 22px #ffd23a}.ja .btn{z-index:2}
.ja .w2{left:9px;bottom:8px;display:flex;align-items:center;gap:8px;font-size:15px;text-shadow:var(--ol)}.ja .s{width:30px;height:32px;border:2px dashed #fff;background:#0004;margin:0 2px 13px 5px;display:grid;place-content:center;font-size:22px}
/* b */
.brd{display:grid;grid-template-columns:1fr 1fr;gap:16px 12px;margin:0 -4px;padding:18px 12px 16px;background:repeating-linear-gradient(#5c3a26 0 30px,#3a2218 30px 32px,#69452d 32px 34px,#553522 34px 62px,#3a2218 62px 64px);box-shadow:inset 0 0 0 3px var(--ink),inset 0 0 0 6px #8a5a35,inset 0 6px 14px 6px #0007}
.jb2{background:#f0dcae;color:#4a3320;padding:20px 8px 8px;box-shadow:0 0 0 2px #7b552f,inset 0 0 0 3px #dcc08a,3px 5px 0 2px #0006;display:grid;justify-items:center;gap:5px;align-content:start;min-height:200px}
.jb2:nth-child(odd){rotate:-.9deg}.jb2:nth-child(even){rotate:.8deg}
.jb2::before{content:'';position:absolute;left:50%;top:-6px;width:12px;height:12px;margin-left:-6px;background:#d8433a;box-shadow:inset -3px -3px #96252b,inset 3px 3px #ff8d78,0 0 0 2px var(--ink),0 5px 0 #0004}
.jb2 h3{font-size:17px;color:#4a2a1a;text-shadow:none;text-align:center}.jb2 .g,.jb2 .wt{text-shadow:none;color:#4a3320}.jb2 .lv{position:absolute;left:5px;top:-7px}
.jb2 .m{display:flex;justify-content:center;gap:3px;height:56px;width:100%;background:var(--b) 50% var(--y)/300px auto;image-rendering:pixelated;box-shadow:0 0 0 2px var(--ink);align-items:flex-end;overflow:hidden}.jb2 .m .px{margin:0 -11px}
.jb2 .bar{width:100%}.jb2 .n{font-size:16px;white-space:nowrap}.jb2 .i{font-size:14px}.jb2 .btn{width:100%;margin-top:auto}
.jb2 .seal{position:absolute;right:-3px;top:78px;width:46px;rotate:12deg;image-rendering:pixelated;filter:drop-shadow(2px 3px #0005)}
/* c */
.map{background:#e9d3a0;margin:0 -2px;padding:4px 10px;box-shadow:inset 0 0 0 2px #7b552f,inset 0 0 0 5px #d2b279,inset 0 0 30px #a8763f88}
.jc{color:#4a3320;padding:6px 0 5px;border-bottom:2px dashed #b08d55}.jc:last-child{border:0}.jc h3{color:#4a2a1a;text-shadow:none;font-size:18px}.jc .g,.jc .wt{text-shadow:none;color:#4a3320}
.jc .h{display:flex;align-items:center;gap:7px}.jc .h .g{margin-left:auto}
.jc .w{position:relative;height:44px;margin:-3px 0 5px}.jc .rd{position:absolute;left:30px;right:58px;bottom:11px;height:6px;background:repeating-linear-gradient(90deg,#a47c48 0 9px,#0000 9px 15px)}.jc .rd i{display:block;height:100%;background:repeating-linear-gradient(90deg,#d8433a 0 9px,#0000 9px 15px)}
.jc .hm{position:absolute;left:0;bottom:3px}.jc .to{position:absolute;right:0;bottom:0;width:58px;height:40px;background:var(--b) 50% var(--y)/190px auto;image-rendering:pixelated;box-shadow:0 0 0 2px var(--ink),0 0 0 4px var(--j),0 0 0 6px var(--ink)}
.jc .m{position:absolute;bottom:8px;left:calc(30px + (100% - 88px)*var(--p));display:flex;translate:-50% 0}.jc .m .px{margin:0 -11px}
.jc .f>*{white-space:nowrap}.jc .f{display:flex;align-items:center;gap:8px}.jc .f .btn{margin-left:auto}.jc .f .n{margin-right:0;font-size:16px}.jc .f .btn{min-width:130px;min-height:34px}
/* a2 */
.jd{position:relative;height:108px;margin:0 2px 13px;overflow:hidden;color:#fff;font:14px/1.2 Gal;box-shadow:0 0 0 2px var(--ink),0 0 0 4px var(--j),0 0 0 6px var(--ink),0 9px 0 -1px #0003;image-rendering:pixelated;background:#1a1020}
.jd i,.jd b{font-style:normal;font-weight:400}.jd>*{position:absolute}
.jd .far,.jd .gr{left:0;right:0;background:var(--f) 0 100%/384px auto repeat-x}.jd .far{top:0;height:58px}.jd .gr{top:58px;bottom:0;background:var(--g) 0 0/384px auto repeat-x}
.jd.go .far{animation:jfar 64s linear infinite}.jd.go .gr{animation:jfar 16s linear infinite}@keyframes jfar{to{background-position-x:-384px}}
.jd .sh1{inset:0;background:linear-gradient(#120a1ab0,#120a1a00 34px,#120a1a00 70px,#120a1a99)}
.jd .lv{left:0;top:0;height:28px;padding:5px 18px 0 9px;font-size:17px;clip-path:polygon(0 0,100% 0,calc(100% - 11px) 100%,0 100%);box-shadow:none}
.jd h3{left:calc(var(--lw) + 4px);top:5px;font-size:20px;white-space:nowrap}
.jd .rw{right:6px;top:5px;display:flex;align-items:center;gap:4px;padding:3px 8px 3px 6px;background:#1a1020d0;box-shadow:0 0 0 2px var(--ink),inset 0 0 0 1px #ffffff26;font-size:18px;line-height:1}.jd .rw.up{color:#ffe36b;box-shadow:0 0 0 2px var(--ink),inset 0 0 0 1px #ffd23a}
.jd .m{left:10px;bottom:33px;display:flex}.jd .m span{position:relative;width:48px;height:52px}.jd .m span::before{content:'';position:absolute;left:9px;right:9px;bottom:-1px;height:7px;background:#0006;clip-path:polygon(12% 0,88% 0,88% 28%,100% 28%,100% 72%,88% 72%,88% 100%,12% 100%,12% 72%,0 72%,0 28%,12% 28%)}
.jd .m .px{position:absolute;left:-12px;bottom:-4px}
.jd.go .m .px{animation:jwalk .44s steps(1) infinite;animation-delay:calc(var(--i)*-.17s)}@keyframes jwalk{0%{translate:0 0;rotate:0deg}25%{translate:0 -4px;rotate:3deg}50%{translate:0 0;rotate:0deg}75%{translate:0 -4px;rotate:-3deg}}
.jd.end .m .px{animation:jhop .9s cubic-bezier(.3,0,.5,1) infinite;animation-delay:calc(var(--i)*.14s)}@keyframes jhop{0%,45%,100%{translate:0 0;scale:1}8%{scale:1.08 .9}24%{translate:0 -11px;scale:.95 1.06}40%{translate:0 0;scale:1.08 .9}}
.jd .pg{left:8px;right:146px;bottom:8px;height:20px;background:#1a1020;box-shadow:0 0 0 2px var(--ink),0 0 0 3px #ffffff3a;text-align:center;font-size:15px;line-height:20px;overflow:hidden}
.jd .pg i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(#ffe98a 0 3px,#f3b32c 3px 13px,#c9791a 13px);box-shadow:2px 0 #fff8d0}.jd .pg b{position:relative;text-shadow:var(--ol)}
.jd .btn{right:5px;bottom:4px;width:132px;min-height:42px}
.jd.end .glow{inset:0;box-shadow:inset 0 0 0 3px #ffe36b,inset 0 0 20px #ffd23acc;animation:jglow 1.1s steps(6) infinite alternate}@keyframes jglow{from{opacity:.45}}
.jd.end .lv,.jd.end h3,.jd.end .rw,.jd .btn{z-index:2}
.jd .sp{width:5px;height:5px;background:#fff6c0;clip-path:polygon(40% 0,60% 0,60% 40%,100% 40%,100% 60%,60% 60%,60% 100%,40% 100%,40% 60%,0 60%,0 40%,40% 40%);scale:2;animation:jsp 1.3s steps(5) infinite}@keyframes jsp{0%,100%{opacity:0;scale:0}50%{opacity:1;scale:2.4}}
.jd.idle .far,.jd.idle .gr{filter:brightness(.78) saturate(.85)}
.jd .n4 span{width:37px}.jd .n4 .px{left:-17px}.jd .n4 .e{width:26px;margin-right:4px;font-size:17px}
.jd .e{width:32px;height:36px;margin-right:5px;background:#120a1a66;clip-path:polygon(4px 0,calc(100% - 4px) 0,100% 4px,100% calc(100% - 4px),calc(100% - 4px) 100%,4px 100%,0 calc(100% - 4px),0 4px);display:grid;place-content:center;font-size:20px;color:#fffc;box-shadow:inset 0 0 0 2px #ffffff90}.jd.idle .m{bottom:35px}
.jd .cs{left:6px;bottom:6px;display:flex;gap:4px}.jd .cs span{display:inline-flex;align-items:center;gap:3px;height:22px;padding:0 6px;background:#1a1020d0;box-shadow:0 0 0 2px var(--ink);font-size:14px;white-space:nowrap;margin:0;color:#fff}.jd .cs .wt{color:#ffe36b}.jd .wa{left:auto;right:7px;bottom:53px}
.q .gx{position:relative;height:18px;margin:8px 4px 12px;background:#241829;box-shadow:0 0 0 2px var(--ink);text-align:center;font:14px/18px Gal;color:#fff}.q .gx i{position:absolute;left:0;top:0;bottom:0;background:linear-gradient(#ffe98a 0 3px,#f3b32c 3px 12px,#c9791a 12px)}.q .gx b{position:relative;font-weight:400;text-shadow:var(--ol)}
/* a3: 카드의 상단 바 */
.w3 .jd{height:108px;margin-bottom:12px}
.w3 .jd .tb{left:0;right:0;top:0;height:27px;z-index:1;background:linear-gradient(90deg,var(--j),color-mix(in srgb,var(--j) 55%,#1a1020) 78%);box-shadow:inset 0 2px #ffffff5c,inset 2px 0 #ffffff38,inset 0 -2px #0005,0 2px var(--ink)}
.w3 .jd .lv{background:none;clip-path:none;padding:6px 0 0 8px;font-size:15px;height:27px;z-index:2;text-shadow:var(--ol)}
.w3 .jd h3{left:calc(var(--lw) - 12px);top:4px;font-size:18px;z-index:2}
.w3 .jd .rw{right:4px;top:4px;height:19px;padding:0 6px;font-size:15px;z-index:2;background:#1a1020;box-shadow:inset 0 0 0 1px #0009,inset 2px 2px #0008,1px 1px #ffffff50}
.w3 .jd .far{top:27px;height:37px}.w3 .jd .gr{top:64px}.w3 .jd .sh1{background:linear-gradient(#0000 60%,#120a1a80)}.w3 .jd.end .glow{top:29px}
/* a4: 창 전체 */
.w4{padding-top:0}.w4>h2{height:36px;margin:0 -2px 11px!important;padding:0 44px 0 38px!important;display:flex!important;align-items:center;font-size:20px;background:linear-gradient(90deg,#3a55b8,#6a8fe0 70%,#8fb4f0);box-shadow:inset 0 2px #ffffff70,inset 0 -3px #0004,0 2px var(--ink);min-height:0}
.w4 .ic{position:absolute;left:8px;top:8px;z-index:3}.w4 .ic .px{height:20px;width:auto}
.w4>.x{top:6px!important;right:6px!important;width:26px;height:24px;min-width:0;min-height:0;padding:0;display:grid;place-content:center;background:#d8503f;color:#fff;font:20px/1 Gal;box-shadow:inset 2px 2px #ff9b86,inset -2px -2px #8f2a24,0 0 0 2px var(--ink);z-index:4}
.w4>.x::after{content:'';position:absolute;inset:-10px}
.w4 .pg i,.w4 .gx i{background:repeating-linear-gradient(90deg,#f3b32c 0 8px,#241829 8px 10px);box-shadow:inset 0 3px #ffe98a,inset 0 -5px #c9791a88}
.w4 .pg,.w4 .gx{box-shadow:0 0 0 2px var(--ink),inset 2px 2px #0008,2px 3px #ffffff60}
.w4 .jd{box-shadow:0 0 0 2px var(--ink),0 0 0 4px #e6dcc8,0 0 0 6px var(--ink),0 9px 0 -1px #0003}
@media(prefers-reduced-motion:reduce){.jd *{animation:none!important}}
`;
/** 배경 그림은 땅이 띠로 나뉘어 있어 한 장으로 이어 붙인다 */
async function flat(ui, id) {
  const M = ui.art.bg[id], im = new Image(); im.src = `./bg/${id}.webp`; await im.decode(); const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 384; c.height = M.hz + 110;
  g.drawImage(im, 0, 0, 384, M.hz, 0, 0, 384, M.hz); for (const b of M.bands) g.drawImage(im, 0, b.sy, 384, b.h, 0, M.hz + b.dy, 384, b.h); const cut = (y, h) => { const o = document.createElement('canvas'); o.width = 384; o.height = h; o.getContext('2d').drawImage(c, 0, -y); return o.toDataURL(); };
  return [c.toDataURL(), cut(0, M.hz), cut(M.hz, 110)];
}
export async function dress(k, ui, D) {
  const st = ui.st, l = st.jobs(), P = {}; for (const j of l) P[j.l] ||= await flat(ui, BG[j.l]); document.querySelector('#qst')?.remove(); document.head.insertAdjacentHTML('beforeend', `<style id="qst">${CSS}</style>`);
  const S = k; if (/a[34]/.test(k)) k = 'a2';
  const card = (j, i) => {
    const J = D.JOBS[j.l], left = j.t && st.jobLeft(j), end = j.t && !left, p = j.t ? 1 - left / (J[1] * 36e5) : 0, w = D.CLS[j.want] || D.ORG[j.want];
    const hz = ui.art.bg[BG[j.l]].hz, base = k === 'a' ? [384, 62] : k === 'b' ? [300, 30] : [190, 26], y = Math.round(base[1] - hz * base[0] / 384);
    const v = `style="--j:var(--g${Math.min(4, 1 + Math.floor((j.l - 1) / 2.6))});--b:url(${P[j.l][0]});--y:${y}px;--p:${p}"`;
    const lv = `<span class="lv">Lv.${j.l}</span>`, h = `<h3>${J[0][j.i]}</h3>`, g = `<span class="g r">${ui.gem(st.jobGem(j))}</span>`, bar = `<div class="bar t"><i style="width:${p * 100}%"></i></div>`;
    const n = j.t ? `<span class="n num">${end ? '완료' : ui.clock(left)}</span>` : `<span class="n">${ui.hrs(J[1])}</span>`, want = `<span class="wt">${ui.img('i/' + w[2], 1.2)}${w[0]} +50%</span>`;
    const b = !j.t ? '<button class="btn sky">보내기</button>' : end ? '<button class="btn honey">받기</button>' : `<button class="btn">즉시 완료 ${ui.gem(st.jobCost(j))}</button>`;
    const m = (s) => j.t ? j.p.map((q) => ui.merc(q, s)).join('') : '';
    if (k === 'a2') {
      const lw = j.l > 9 ? 74 : 66, say = (x) => x.replace('즉시 완료', '바로 완료');
      return `<div class="jd ${end ? 'end' : j.t ? 'go' : 'idle'}" ${v.slice(0, -1)};--f:url(${P[j.l][1]});--g:url(${P[j.l][2]});--lw:${lw}px"><div class="far"></div><div class="gr"></div><div class="sh1"></div>${S === 'a2' ? '' : '<div class="tb"></div>'}${lv}${h}<div class="rw ${j.b ? 'up' : ''}">${ui.gem(st.jobGem(j))}</div>
        <div class="m n${j.n}">${j.t ? j.p.map((q, n) => `<span style="--i:${n}">${ui.merc(q, 2)}</span>`).join('') : Array(j.n).fill('<div class="e">+</div>').join('')}</div>
        ${end ? '<div class="glow"></div>' + [[44, 38, 0], [130, 34, .5], [176, 60, .9], [14, 62, .3]].map(([x, y, d]) => `<div class="sp" style="left:${x}px;top:${y}px;animation-delay:-${d}s"></div>`).join('') : ''}
        ${j.t ? `<div class="pg"><i style="width:${p * 100}%"></i><b>${end ? '완료' : ui.clock(left)}</b></div>` : `<div class="cs"><span>${ui.hrs(J[1])}</span><span>★${j.st}</span></div><div class="cs wa">${want}</div>`}${say(b)}</div>`;
    }
    if (k === 'a') return `<div class="ja ${end ? 'end' : ''}" ${v}>${lv}${h}${g}<div class="m">${j.t ? m(2) : Array(j.n).fill('<span class="s">+</span>').join('')}</div>${j.t ? bar : `<span class="w2">${want}<b style="font-weight:400">★${j.st}</b></span>`}${n}${b}</div>`;
    if (k === 'b') return `<div class="jb2" ${v}>${lv}${h}<div class="m">${m(1.5)}</div>${end ? '<img class="seal" src="./ui/deed_seal.png" alt="">' : ''}${j.t ? `${end ? '' : bar}${n}` : `${want}<span class="n i">${ui.hrs(J[1])} · ${j.n}명 · ★${j.st}</span>`}${g}${b}</div>`;
    return `<div class="jc" ${v}><div class="h">${lv}${h}${g}</div><div class="w"><div class="rd"><i style="width:${p * 100}%"></i></div><span class="hm">${ui.img('i/emblem_guild', 2)}</span><div class="to"></div>${j.t ? `<div class="m">${m(1.5)}</div>` : ''}</div><div class="f">${n}${j.t ? '' : want + `<span>★${j.st}</span>`}${b}</div></div>`;
  };
  const sh = document.querySelector('#modal .sh'), gl = st.s.guild; sh.classList.add('q'); if (S !== 'a2') sh.classList.add(...({ a3: ['w3'], a4: ['w3', 'w4'] }[S] || [])); if (S === 'a4') sh.insertAdjacentHTML('beforeend', `<span class="ic">${ui.img('i/emblem_guild', 2)}</span>`); sh.querySelectorAll('.job').forEach((e, i) => i ? e.remove() : e.outerHTML = `<div class="${k === 'b' ? 'brd' : k === 'c' ? 'map' : ''}" style="${k[0] === 'a' ? 'padding:6px 4px 0' : 'margin-bottom:8px'}">${l.map(card).join('')}</div>`);
  if (k === 'a2') { const nd = D.jobNeed(gl.lv), mx = gl.lv >= D.JOB_MAX; sh.querySelector('.jx').outerHTML = `<div class="gx"><i style="width:${mx ? 100 : gl.xp / nd * 100}%"></i><b>${mx ? 'MAX' : gl.xp + ' / ' + nd}</b></div>`; }
}
