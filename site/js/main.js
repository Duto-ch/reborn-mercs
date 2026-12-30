import { State, fresh } from './state.js';
import { Battle } from './battle.js';
import { View, loadImg } from './view.js';
import { UI } from './ui.js';
import { audio } from './audio.js';
import * as D from './data.js';
const $ = (q) => document.querySelector(q), msg = (t, p) => { $('#lmsg').textContent = t; $('#lbar').style.width = p + '%'; };
async function boot() {
  const [art, atlas, walk, fx, fx2] = await Promise.all([fetch('./art/art.json').then((r) => r.json()), loadImg('./art/a0.webp'), loadImg('./art/a1.webp'), loadImg('./art/a2.webp'), loadImg('./art/a3.webp')]); msg('무기를 닦는 중', 60);
  const st = new State(art), saved = st.read(); st.load(saved || fresh()); const view = new View($('#cv'), art, atlas, walk, fx, fx2), ui = new UI(st, art, atlas); var size = () => { const r = $('#cv').getBoundingClientRect(); /* 틀을 뺀 크기라야 도트가 안 눌린다 */ view.resize(r.width, r.height, Math.min(dq, devicePixelRatio || 1)); view.frame(B, 0, 0); hud(); }; let dq = 3, slowN = 0;
  const hud = () => { const f = $('#field').getBoundingClientRect(), q = view.r.W / (view.tw ? view.tw.b[0] : view.r.S) / f.width, k = (e) => { const i = $(e + ' img'); if (!i) return null; const r = i.getBoundingClientRect(); return { x: (r.left - f.left + r.width / 2) * q, y: (r.top - f.top + r.height / 2) * q }; }; view.hud = { gold: k('#pg'), gem: k('#pm'), stone: { x: f.width * q / 2, y: f.height * q + 6 } }; };
  view.resize(390, 400, 2); const B = new Battle(st, {}, () => view.vw); view.b = B; const war = new Proxy(audio, { get: (o, k) => typeof o[k] !== 'function' ? o[k] : (...a) => ui.deal ? (k === 'playMusic' ? ui.bgm = a[0] : 0) : o[k](...a) }); B.fx = view.hooks(ui, war); /* 모집 연출 중에는 전투 소리를 내지 않고, 전투가 바꾸려던 곡은 끝난 뒤에 튼다 */ await view.biome(D.STG.bio(st.s.cur), true); msg('출전 준비 끝', 100); ui.boot(B, view); size(); addEventListener('resize', size); new ResizeObserver(size).observe($('#field')); B.begin();
  let ct = 0; view.onCoin = (n) => { const p = $(n === 'x/gem' ? '#pm' : '#pg'); if (performance.now() - ct > 90) { ct = performance.now(); ui.deal || audio.coinfly(); p.classList.remove('bump'); void p.offsetWidth; p.classList.add('bump'); } };
  // 입력
  $('#cv').addEventListener('pointerdown', (e) => { const r = $('#cv').getBoundingClientRect(), k = view.vw / r.width; B.tap((e.clientX - r.left) * k, (e.clientY - r.top) * k - view.ly); }); const wake = () => audio.init(); for (const e of ['pointerdown', 'pointerup', 'touchend', 'click', 'keydown']) addEventListener(e, wake, true); /* 아이폰은 손을 뗄 때(pointerup, touchend, click)만 소리를 켜 준다 */ addEventListener('contextmenu', (e) => e.preventDefault());
  addEventListener('keydown', (e) => { if (e.repeat || ui.hold || e.target.tagName === 'INPUT') return; if (e.key >= '1' && e.key <= '6') B.use(+e.key - 1); else if (e.key === ' ') { e.preventDefault(); if (B.ram) B.flip(); } });
  // 저장 — 이 기기에 바로, 계정 저장소에는 1분마다
  let cloud = null, wiping = 0; const push = async () => { if (!cloud || cloud.busy || wiping) return; cloud.busy = 1; try { await cloud.doc.set({ t: st.s.t, top: st.s.top, save: JSON.stringify(st.s) }); } catch { /* 다음에 다시 */ } cloud.busy = 0; };
  ui.onWipe = async () => { wiping = 1; const f = fresh(); f.t = st.s.t + 1; st.load(f); st.save(); if (cloud) try { await cloud.doc.set({ t: st.s.t, top: 1, save: JSON.stringify(st.s) }); } catch { /* 무시 */ } location.reload(); };
  const save = () => { if (!wiping) st.save(); }; setInterval(save, 5000); setInterval(push, 60000);
  const away = (sec) => { if (sec < 90 || st.s.top < 2) return; const r = st.idle(sec); st.s.gold += r.gold; st.s.stone += r.stone; const h = Math.floor(r.sec / 3600), m = Math.floor(r.sec / 60) % 60; ui.reward('모닥불 보상', `${h ? h + '시간 ' : ''}${m}분${r.sec >= D.IDLE_MAX ? ' (12시간 한도)' : ''}`, [['x/coin0', r.gold], ['x/stone', r.stone], ['i/r_estate_deed', r.exp]]); ui.after = () => st.addExp(r.exp); save(); };
  let hid = 0; document.addEventListener('visibilitychange', () => { if (document.hidden) { hid = Date.now(); save(); push(); audio.ctx?.suspend(); } else { audio.ctx?.resume(); if (hid) away((Date.now() - hid) / 1000); hid = 0; last = performance.now(); } }); addEventListener('pagehide', save);
  // 다른 창이나 게임 밖을 누르거나, 화면이 가려져 그리기가 멈추면 소리를 끈다
  let on = true, seen = true; const hush = () => audio.hush(!on || !seen || performance.now() - last > 1000); for (const [e, v] of [['blur', false], ['focus', true], ['pointerdown', true]]) addEventListener(e, (x) => { if (e === 'blur' && x.target !== window) return; on = v; if (v) audio.hush(false); else hush(); }, true); setInterval(hush, 500);
  new IntersectionObserver((r) => { seen = r.at(-1).isIntersecting; hush(); }).observe(document.querySelector('canvas'));
  // 돌아가기
  let last = performance.now(), lt = 0; const loop = (n) => { requestAnimationFrame(loop); if (document.hidden) return; const real = Math.min(.05, (n - last) / 1000); last = n; if (ui.deal) slowN = 0; else if (real > .027) { if (++slowN > 150 && dq > 2) { dq = 2; slowN = 0; size(); } } else if (slowN) slowN -= .5; const dt = view.stopT > 0 ? 0 : real * view.ts, sp = st.s.opt.spd; if (!ui.hold && dt) for (let i = 0; i < sp; i++) { B.step(dt); B.flush(); } view.frame(B, dt * (sp > 1 ? 1.35 : 1), real); ui.frame(real); lt += real; if (lt > .2) { lt = 0; ui.live(); } }; requestAnimationFrame(loop);
  await document.fonts.ready.catch?.(() => {}); $('#cover').style.opacity = 0; setTimeout(() => $('#cover').remove(), 520); if (saved) away((Date.now() - saved.last) / 1000); window.G = { st, B, view, ui, D, audio }; window.ok = 1;
  try { const c = window.claude; if (c?.use) { const [db, user] = await Promise.all([c.use('db'), c.use('user')]); const id = user && await user.id(); if (db && id) { const doc = db.doc(`data/users/${id}/save`), sn = await doc.get(), v = sn.exists ? sn.data() : null; if (v && v.t > st.s.t && v.top >= st.s.top) { st.load(JSON.parse(v.save)); view.biome(D.STG.bio(st.s.cur), true); B.begin(); ui.go(ui.tab); ui.quest(); away((Date.now() - st.s.last) / 1000); } cloud = { doc }; } } } catch { /* 이 기기에만 저장 */ }
}
boot().catch((e) => { console.error(e); $('#lmsg').textContent = /webgl/i.test(e.message) ? '이 브라우저는 3D 그래픽(WebGL2)을 지원하지 않음' : '불러오기 실패 · 새로고침 필요'; });
