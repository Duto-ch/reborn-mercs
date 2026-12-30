// 배치 고치기: 소품을 끌어 옮기고, 더하고, 빼서 Claude에게 보낸다. 배치는 scene.js 와 같은 "이름 x 깊이" 글로 저장한다(이름 뒤 @66 은 크기 %)
import { lay, field, speed, lap } from './js/scene.js';
const NAME = { angel: '천사상', arch: '꽃 아치', birch: '자작나무', birch1: '자작나무 1', birch2: '자작나무 2', brazier: '화로', cactus: '큰 선인장', cart: '수레', cherry: '벚나무', column: '기둥', dead1: '죽은 나무 1', dead2: '죽은 나무 2', dead3: '죽은 나무 3', fence: '철 울타리', fir1: '전나무 1', fir2: '전나무 2', fir3: '전나무 3', ice: '얼음 수정', lantern: '등불', maple: '단풍나무', oak: '참나무', pillar: '용암 기둥', s_barrel: '나무통', s_bush: '눈 덤불', s_bush_berry: '열매 덤불', s_bush_flower: '흰 꽃 덤불', s_bush_green: '초록 덤불', s_bush_orange: '주황 덤불', s_bush_pink: '분홍 덤불', s_bush_red: '붉은 덤불', s_cactus: '둥근 선인장', s_crate: '사과 상자', s_cross: '돌 십자가', s_crosses: '나무 십자가', s_crystal: '작은 수정', s_drift: '눈 더미', s_fallen: '쓰러진 기둥', s_fence: '울타리', s_grass: '풀', s_ice: '작은 얼음', s_jar: '항아리', s_leaves: '낙엽 더미', s_log: '통나무', s_mushroom: '버섯', s_obsidian: '흑요석', s_pots: '깨진 항아리', s_pumpkin: '호박', s_ribs: '갈비뼈', s_ridge: '바위 능선', s_rock: '바위', s_shards: '얼음 조각', s_shrub: '마른 덤불', s_sign: '표지판', s_skull: '소뼈', s_skulls: '해골 더미', s_stones: '돌', s_stump: '그루터기', s_tomb1: '묘비 1', s_tomb2: '기운 묘비', s_tomb3: '묘비 2', s_urn: '꽃 항아리', s_wood: '장작더미', shrine: '사당', skull: '큰 해골', snowman: '눈사람', urn: '석조 항아리', wall: '돌담', willow: '버드나무' };
const ROW = { far: { foot: 9, band: 1, lo: 0, hi: 8, ko: '뒷줄' }, near: { foot: 21, band: 2, lo: -3, hi: 16, ko: '앞줄' }, field: { foot: 0, lo: 38, hi: 216, ko: '필드' } }, SZ = [50, 66, 75, 100], RAIL = 's_balustrade';   // foot, band 는 view.js 의 row 와 같다. 필드의 깊이는 지평선에서 밑동까지
const mod = (a, n) => ((a % n) + n) % n, clamp = (v, a, z) => Math.max(a, Math.min(z, v));
const one = (q) => `${q.flip ? '~' : ''}${q.k}${q.z < 100 ? '@' + q.z : ''} ${q.x} ${q.dy}`;
const write = (L, row) => L.filter((q) => q.row === row).sort((a, c) => a.x - c.x || a.dy - c.dy || (a.k < c.k ? -1 : 1)).map(one).join(', ');
const read = (s, row) => String(s || '').split(',').map((t) => /^\s*(~?)(\w+)(?:@(\d+))? (-?\d+) (-?\d+)\s*$/.exec(t)).filter(Boolean).map((m) => ({ row, k: m[2], flip: !!m[1], z: +(m[3] || 100), x: +m[4], dy: +m[5] }));
const all = (d) => `${d.far}|${d.near}|${d.field || ''}`, sig = (d) => `${all(d)}|${d.note || ''}`, el = (t, o) => Object.assign(document.createElement(t), o);

export function editor({ $, b, draw, repaint, name, pan }) {
  let v, img, id = '', L = [], P = {}, sel = null, grab = null, undo = [], db, com = null, ready = 0, bad = '', busy = 0, timer = 0;
  const X = {}, G = {}, alpha = {}, E = { on: false }, props = () => v.art.props[id], stage = $('#stage'), key = (q) => q.k + (q.z < 100 ? '@' + q.z : ''), baked = (q) => props()[key(q)], fr = (q) => v.art.fr[`p/${id}/${baked(q) ? key(q) : q.k}`], zoom = (q) => baked(q) ? 1 : q.z / 100;   // 게임에 넣은 크기는 다시 구운 그림(이름@66)으로, 아직이면 줄여서 보인다
  /** 게임에 지금 있는 배치 */
  const game = (i) => G[i] ||= (() => { const o = { P: {} }; for (const row in ROW) { const l = row === 'field' ? { list: field(i, v.art.bg[i], v.art.props[i]) } : lay(i, row, v.art.props[i]); o.P[row] = l.P; o[row] = write(l.list.filter((q) => !q.n.endsWith(RAIL)).map((q) => ({ row, k: q.n.split('/')[2], flip: !!q.flip, z: 100, x: q.x, dy: q.dy })), row); } o.base = all(o); return o; })();
  const changed = (i) => { const d = X[i]; return !!d && sig(d) !== d.sent && (all(d) !== d.base || !!d.note || !!d.sent); };
  const draft = (i) => X[i] && (X[i].base === game(i).base || changed(i)) ? X[i] : null;   // 보낸 뒤 게임이 바뀌었으면 게임 것부터 다시
  const has = (i) => !!v?.art.props[i];

  function show() {
    const put = (row) => L.filter((q) => q.row === row).map((q) => { const p = baked(q) || props()[q.k], z = zoom(q), s = pace(q); return { n: `p/${id}/${key(q)}`, x: q.x, dy: q.dy, flip: q.flip, bx: (q.flip ? -p[1] : p[1]) * z, b: p[2] * z, sway: p[3], fr: p[4], s, P: per(q), q }; });
    v.field = put('field').sort((a, c) => a.dy - c.dy);
    for (const row of ['far', 'near']) {
      const rail = row === 'far' ? lay(id, 'far', props()).list.filter((q) => q.n.endsWith(RAIL)) : [];
      v[row] = { P: P[row], list: [...rail, ...put(row)].sort((a, c) => a.dy - c.dy) };
    }
  }
  function load() { const g = game(id), d = E.on && draft(id) || g; P = g.P; L = [...read(d.far, 'far'), ...read(d.near, 'near'), ...read(d.field, 'field')].filter((q) => props()[q.k]); sel = null; undo = []; show(); }
  // 화면 위치. n 은 되풀이되는 몇 번째 것인지
  const pace = (q) => q.row === 'field' ? speed(v.meta, q.dy) : v.meta.bands[ROW[q.row].band].s, per = (q) => q.row === 'field' ? lap(pace(q)) : P[q.row], off = (q) => { const S = v.r.S; return Math.round(b.scroll * pace(q) * S) / S; };
  const at = (q, n) => { const f = fr(q), z = zoom(q), x = q.x - off(q) + n * per(q), y = v.hy + ROW[q.row].foot + q.dy; return { x, y, l: x + (q.flip ? -(f[5] + f[3]) : f[5]) * z, t: y + f[6] * z, w: f[3] * z, h: f[4] * z }; };
  function solid(q, u, w) {   // 그림의 빈 곳은 잡히지 않는다
    const f = fr(q), a = alpha[id + key(q)] ||= (() => { const c = el('canvas', { width: f[3], height: f[4] }), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, f[1], f[2], f[3], f[4], 0, 0, f[3], f[4]); return g.getImageData(0, 0, f[3], f[4]).data; })();
    for (const [i, j] of [[0, 0], [3, 0], [-3, 0], [0, 3], [0, -3]]) { const x = Math.floor(u + i), y = Math.floor(w + j); if (x >= 0 && y >= 0 && x < f[3] && y < f[4] && a[(y * f[3] + x) * 4 + 3]) return true; } return false;
  }
  function* seen() { for (const l of [v.field, v.near.list, v.far.list]) for (const { q } of [...l].reverse()) if (q) for (let n = Math.floor((off(q) - q.x - 80) / per(q)); q.x - off(q) + n * per(q) < v.vw + 80; n++) yield { q, n, r: at(q, n) }; }
  const dot = (e) => { const r = stage.getBoundingClientRect(), k = v.dpr / v.r.S; return [(e.clientX - r.left) * k, (e.clientY - r.top) * k]; };
  const hit = (x, y) => { for (const s of seen()) { const { q, r } = s, u = (x - r.l) / r.w, w = (y - r.t) / r.h, f = fr(q); if (u > -.2 && u < 1.2 && w > -.2 && w < 1.2 && solid(q, (q.flip ? 1 - u : u) * f[3], w * f[4])) return s; } };
  function place(q, x, foot) {   // 화면 자리(도트)를 줄, x, 깊이로. 줄마다, 필드는 깊이마다 흐르는 속도가 달라 x를 다시 센다
    const row = foot < 18 ? 'far' : foot < 38 ? 'near' : 'field', R = ROW[row]; Object.assign(q, { row, dy: clamp(Math.round(foot) - R.foot, R.lo, R.hi) }); const w = Math.round(x + off(q)); q.x = mod(w, per(q)); return Math.round((w - q.x) / per(q));
  }
  const snap = () => JSON.stringify(L);
  function keep(was) { if (was) { undo.push(was); if (undo.length > 60) undo.shift(); } const g = game(id), d = X[id]; X[id] = { sent: '', ...d, note: $('#memo').value.trim(), far: write(L, 'far'), near: write(L, 'near'), field: write(L, 'field'), base: g.base, t: Date.now() }; show(); save(id); draw(0); paint(); }
  const Q = new Set(); function save(i) { Q.add(i); clearTimeout(timer); timer = setTimeout(flush, 500); }
  async function flush() { clearTimeout(timer); if (!db || !ready) return; for (const i of [...Q]) { Q.delete(i); const d = X[i]; try { await db.doc('layout/' + i).set({ ...d }); bad = ''; } catch { Q.add(i); bad = '저장하지 못했습니다. 한 번 더 옮겨 보세요'; } } paint(); }
  function change(f) { if (!sel) return; const was = snap(); if (f(sel.q) !== false) keep(was); }

  function box() {
    const o = $('#sel'); if (!E.on || !sel) { o.hidden = true; return; } const r = at(sel.q, sel.n), k = v.r.S / v.dpr; o.hidden = r.l + r.w < 0 || r.l > v.vw;
    Object.assign(o.style, { left: r.l * k - 3 + 'px', top: r.t * k - 3 + 'px', width: r.w * k + 6 + 'px', height: r.h * k + 6 + 'px' }); o.className = sel.q.row;
  }
  function paint() {
    const q = sel?.q; $('#ed').hidden = !E.on; $('#info').hidden = E.on; $('#edit').hidden = !v || !has(id) && !E.on; $('#edit').textContent = E.on ? '끝내기' : '배치 고치기'; $('#edit').setAttribute('aria-pressed', E.on); stage.classList.toggle('edit', E.on); stage.tabIndex = E.on ? 0 : -1; box(); if (!E.on) return;
    const no = !has(id); $('#tools').hidden = $('#pal').hidden = $('#memo').hidden = no; $('#what').textContent = no ? '이 장에는 소품이 없습니다' : q ? `${NAME[q.k] || q.k} · ${ROW[q.row].ko}${q.dy > 85 ? ' · 게임에서 메뉴를 내려야 다 보임' : ''}${q.z < 100 ? ` · ${q.z}%` : ''}` : '소품을 끌어 옮기세요. 빈 곳을 끌면 화면이 움직입니다';
    for (const k of ['flip', 'less', 'more', 'copy', 'del']) $('#e-' + k).disabled = !q; if (q) { $('#e-less').disabled = q.z === SZ[0]; $('#e-more').disabled = q.z === 100; } $('#e-undo').disabled = !undo.length; $('#e-reset').disabled = no || all({ far: write(L, 'far'), near: write(L, 'near'), field: write(L, 'field') }) === game(id).base;
    const C = Object.keys(X).filter(changed); $('#send').hidden = !com; $('#send').disabled = busy || !C.length || !ready; $('#send').textContent = busy ? '보내는 중' : 'Claude에게 보내기';
    $('#state').textContent = bad || (db === null ? '여기서는 저장되지 않습니다' : !ready ? '저장소를 불러오는 중' : Q.size ? '저장하는 중' : C.length ? `고친 장: ${C.map(name).join(', ')}${com ? '' : ' · 저장됨. 대화창에 "배치 봐 줘"라고 적으면 됩니다'}` : X[id]?.sent && draft(id) ? '보냈습니다' : '');
  }
  function palette() {
    $('#pal').replaceChildren(...(has(id) ? Object.keys(props()).filter((k) => k !== RAIL && !k.includes('@')) : []).map((k) => { const f = v.art.fr[`p/${id}/${k}`], c = el('canvas', { width: f[3], height: f[4] }), t = el('button', { type: 'button', title: NAME[k] || k, onclick: () => add(k) }); c.getContext('2d').drawImage(img, f[1], f[2], f[3], f[4], 0, 0, f[3], f[4]); t.setAttribute('aria-label', `${NAME[k] || k} 더하기`); t.append(c); return t; }));
  }
  function add(k, from) { const was = snap(), q = { k, flip: !!from?.flip, z: from?.z || 100, row: 'far', x: 0, dy: 0 }, r = from && at(from, sel.n); const n = place(q, r ? r.x + 16 : v.vw / 2, r ? r.y - v.hy : 13); L.push(q); sel = { q, n }; keep(was); }

  E.attach = (view, image) => { v = view; img = image; const spr = v.r.spr.bind(v.r); v.r.spr = (B, n, x, y, c, o) => { const m = !v.art.fr[n] && /@(\d+)/.exec(n), z = m && m[1] / 100; return m ? spr(B, n.replace(m[0], ''), x, y, c, { ...o, sx: z, sy: z }) : spr(B, n, x, y, c, o); }; };
  E.chapter = (i) => { id = i; if (has(id)) load(); else { L = []; sel = null; undo = []; } palette(); $('#memo').value = has(id) && draft(id)?.note || ''; paint(); };
  E.box = box; E.paint = paint;
  E.down = (e) => { if (!E.on || !has(id)) return false; const [x, y] = dot(e), s = hit(x, y); sel = s ? { q: s.q, n: s.n } : null; if (s) grab = { x: x - s.r.x, y: y - s.r.y, was: snap() }; paint(); return !!s; };
  E.move = (e) => { if (!grab) return false; let [x, y] = dot(e); if (y > v.vh - 10) pan(5); else if (y < 10) pan(-5); sel.n = place(sel.q, x - grab.x, y - grab.y - v.hy); show(); draw(0); paint(); return true; };
  E.up = () => { if (!grab) return; const was = grab.was; grab = null; if (was !== snap()) keep(was); };
  $('#edit').onclick = () => { E.on = !E.on; if (!E.on) flush(); if (has(id)) load(); $('#memo').value = has(id) && draft(id)?.note || ''; repaint(E.on); draw(0); };
  $('#e-flip').onclick = () => change((q) => { q.flip = !q.flip; }); $('#e-less').onclick = () => change((q) => { q.z = SZ[Math.max(0, SZ.indexOf(q.z) - 1)]; }); $('#e-more').onclick = () => change((q) => { q.z = SZ[Math.min(3, SZ.indexOf(q.z) + 1)]; });
  $('#e-copy').onclick = () => sel && add(sel.q.k, sel.q); const del = () => change((q) => { L.splice(L.indexOf(q), 1); sel = null; }); $('#e-del').onclick = del;
  $('#e-undo').onclick = () => { if (!undo.length) return; L = JSON.parse(undo.pop()); sel = null; keep(); };
  $('#e-reset').onclick = () => { const was = snap(), g = game(id); L = [...read(g.far, 'far'), ...read(g.near, 'near'), ...read(g.field, 'field')]; sel = null; keep(was); };
  $('#memo').oninput = () => { const d = X[id]; if (d || $('#memo').value.trim()) keep(); };
  stage.onkeydown = (e) => {
    if (!E.on || !has(id)) return; const n = e.shiftKey ? 8 : 1, d = { ArrowLeft: [-n, 0], ArrowRight: [n, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key];
    if (e.key === 'Enter') { const A = [...seen()].filter((s) => s.r.l > 0 && s.r.l + s.r.w < v.vw).sort((a, c) => a.r.x - c.r.x), i = A.findIndex((s) => s.q === sel?.q && s.n === sel?.n), s = A[(i + 1) % A.length]; sel = s ? { q: s.q, n: s.n } : null; paint(); }
    else if (d && sel) change((q) => { const r = at(q, sel.n); sel.n = place(q, r.x + d[0], r.y + d[1] - v.hy); }); else if (d?.[0]) { b.scroll = Math.max(0, b.scroll + d[0] * 8); draw(0); } else if (d) pan(d[1] * n * 4); else if (sel && (e.key === 'Delete' || e.key === 'Backspace')) del(); else return; e.preventDefault();
  };
  // 보내기: 장마다 게임과 다른 것만 적는다. 전체 배치는 저장소 layout/<지역>
  function diff(i) {
    const d = X[i], list = (o) => Object.keys(ROW).flatMap((r) => read(o[r], r)), [far, near, field] = d.base.split('|'), s = (q) => `${ROW[q.row].ko} ${one(q)}`, A = list({ far, near, field }), B = list(d), out = [];
    for (let j = A.length; j--;) { const k = B.findIndex((q) => s(q) === s(A[j])); if (k >= 0) { B.splice(k, 1); A.splice(j, 1); } }
    for (const q of B) { const same = A.filter((a) => a.k === q.k).sort((a, c) => Math.abs(a.x - q.x) + (a.row !== q.row) * 1e4 - Math.abs(c.x - q.x) - (c.row !== q.row) * 1e4)[0]; if (same) { A.splice(A.indexOf(same), 1); out.push(`고침 ${s(same)} → ${s(q)}`); } else out.push(`더함 ${s(q)}`); }
    return [...out, ...A.map((q) => `뺌 ${s(q)}`)];
  }
  $('#send').onclick = async () => {
    const C = Object.keys(X).filter(changed); if (!C.length || busy) return; busy = 1; bad = ''; paint(); await flush(); const mark = C.map((i) => [i, sig(X[i])]);
    const say = (full) => '배치를 고쳤습니다\n' + C.map((i) => { const l = diff(i); return `${name(i)} [layout/${i}]${full ? '\n' + l.map((t) => '- ' + t).join('\n') : ` ${l.length}곳`}${X[i].note ? `\n메모: ${full ? X[i].note : '저장소에'}` : ''}`; }).join('\n'); let text = say(1); if (new Blob([text]).size > 4000) text = say(0);   // 댓글은 4KB까지
    try { const anchor = await com.anchorFor($('h1')); await com.sendToClaude({ anchor, text }); for (const [i, s] of mark) { X[i] = { ...X[i], sent: s, t: Date.now() }; save(i); } }
    catch (e) { bad = e?.code === 'consent_required' ? '보내기를 취소했습니다. 배치는 저장돼 있습니다' : '보내지 못했습니다. 배치는 저장돼 있으니 대화창에 "배치 봐 줘"라고 적어 주세요'; }
    busy = 0; paint();
  };
  const use = (n) => Promise.resolve(window.claude?.use(n)).catch(() => null);
  use('db').then((d) => { db = d || null; paint(); d?.collection('layout').onSnapshot((s) => {
    if (s.metadata.fromCache) return; const first = !ready; ready = 1; let mine = 0; for (const x of s.docs) { const d = x.data(), h = X[x.id]; if (!h || d.t > h.t) { X[x.id] = { ...d }; if (x.id === id) mine = 1; } }
    if (first && Q.size) flush(); if (mine && E.on && !grab && has(id)) { load(); $('#memo').value = draft(id)?.note || ''; draw(0); } paint();
  }, () => { bad = '저장소에 연결하지 못했습니다. 새로고침해 주세요'; paint(); }); });
  use('comments').then(async (c) => { const check = async () => { com = c && await c.canSendToClaude().catch(() => 'off') === 'available' ? c : null; paint(); }; await check(); if (!c) return; addEventListener('focus', check); document.addEventListener('visibilitychange', () => document.hidden || check()); });
  E.peek = () => ({ L, X, sel, P, at }); return E;
}
