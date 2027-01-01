// 길드 의뢰 창 시안. a 풍경 카드, b 의뢰서 게시판, c 여정 길. 지금 창(ui.jobs)을 연 뒤 dress(k, G.ui, G.D)로 속만 갈아 끼운다.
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
`;
/** 배경 그림은 땅이 띠로 나뉘어 있어 한 장으로 이어 붙인다 */
async function flat(ui, id) {
  const M = ui.art.bg[id], im = new Image(); im.src = `./bg/${id}.webp`; await im.decode(); const c = document.createElement('canvas'), g = c.getContext('2d'); c.width = 384; c.height = M.hz + 110;
  g.drawImage(im, 0, 0, 384, M.hz, 0, 0, 384, M.hz); for (const b of M.bands) g.drawImage(im, 0, b.sy, 384, b.h, 0, M.hz + b.dy, 384, b.h); return c.toDataURL();
}
export async function dress(k, ui, D) {
  const st = ui.st, l = st.jobs(), P = {}; for (const j of l) P[j.l] ||= await flat(ui, BG[j.l]); document.querySelector('#qst')?.remove(); document.head.insertAdjacentHTML('beforeend', `<style id="qst">${CSS}</style>`);
  const card = (j, i) => {
    const J = D.JOBS[j.l], left = j.t && st.jobLeft(j), end = j.t && !left, p = j.t ? 1 - left / (J[1] * 36e5) : 0, w = D.CLS[j.want] || D.ORG[j.want];
    const hz = ui.art.bg[BG[j.l]].hz, base = k === 'a' ? [384, 62] : k === 'b' ? [300, 30] : [190, 26], y = Math.round(base[1] - hz * base[0] / 384);
    const v = `style="--j:var(--g${Math.min(4, 1 + Math.floor((j.l - 1) / 2.6))});--b:url(${P[j.l]});--y:${y}px;--p:${p}"`;
    const lv = `<span class="lv">Lv.${j.l}</span>`, h = `<h3>${J[0][j.i]}</h3>`, g = `<span class="g r">${ui.gem(st.jobGem(j))}</span>`, bar = `<div class="bar t"><i style="width:${p * 100}%"></i></div>`;
    const n = j.t ? `<span class="n num">${end ? '완료' : ui.clock(left)}</span>` : `<span class="n">${ui.hrs(J[1])}</span>`, want = `<span class="wt">${ui.img('i/' + w[2], 1.2)}${w[0]} +50%</span>`;
    const b = !j.t ? '<button class="btn sky">보내기</button>' : end ? '<button class="btn honey">받기</button>' : `<button class="btn">즉시 완료 ${ui.gem(st.jobCost(j))}</button>`;
    const m = (s) => j.t ? j.p.map((q) => ui.merc(q, s)).join('') : '';
    if (k === 'a') return `<div class="ja ${end ? 'end' : ''}" ${v}>${lv}${h}${g}<div class="m">${j.t ? m(2) : Array(j.n).fill('<span class="s">+</span>').join('')}</div>${j.t ? bar : `<span class="w2">${want}<b style="font-weight:400">★${j.st}</b></span>`}${n}${b}</div>`;
    if (k === 'b') return `<div class="jb2" ${v}>${lv}${h}<div class="m">${m(1.5)}</div>${end ? '<img class="seal" src="./ui/deed_seal.png" alt="">' : ''}${j.t ? `${end ? '' : bar}${n}` : `${want}<span class="n i">${ui.hrs(J[1])} · ${j.n}명 · ★${j.st}</span>`}${g}${b}</div>`;
    return `<div class="jc" ${v}><div class="h">${lv}${h}${g}</div><div class="w"><div class="rd"><i style="width:${p * 100}%"></i></div><span class="hm">${ui.img('i/emblem_guild', 2)}</span><div class="to"></div>${j.t ? `<div class="m">${m(1.5)}</div>` : ''}</div><div class="f">${n}${j.t ? '' : want + `<span>★${j.st}</span>`}${b}</div></div>`;
  };
  const sh = document.querySelector('#modal .sh'), gl = st.s.guild; sh.classList.add('q'); sh.querySelectorAll('.job').forEach((e, i) => i ? e.remove() : e.outerHTML = `<div class="${k === 'b' ? 'brd' : k === 'c' ? 'map' : ''}" style="${k === 'a' ? 'padding:6px 4px 0' : 'margin-bottom:8px'}">${l.map(card).join('')}</div>`);
}
