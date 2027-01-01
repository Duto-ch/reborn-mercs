// 보스 입장 검사: node tools/boss.mjs (약 10초)
// 이기는 동안은 보스도 스스로 만난다. 지면 앞 칸으로 물러나 버튼을 누를 때까지 그 칸만 되풀이한다
import fs from 'fs'; import assert from 'assert'; 
let sd = 7; Math.random = () => (sd = sd * 16807 % 2147483647) / 2147483647;   // 운에 따라 결과가 갈리지 않게. battle.js가 난수를 붙잡기 전에 바꾼다
const { State } = await import('../site/js/state.js'), { Battle } = await import('../site/js/battle.js'), D = await import('../site/js/data.js');
D.BAL.e = 1;   // 규칙 검사라 초반 체력 배수는 끈다. 켜면 싸움이 길어진 사이 강해져 일반 칸에서 지지 않는다
const art = JSON.parse(fs.readFileSync(new URL('../site/art/art.json', import.meta.url))); globalThis.localStorage = { getItem() { return null; }, setItem() {} };
const st = new State(art), B = new Battle(st, {}), s = st.s; s.opt.auto = 1; let T = 0, met = {}, lost = 0, again = 0, back = 0;
const run = (sec) => { for (let i = 0; i < sec * 30; i++) { B.step(1 / 30); B.flush(); } };
B.fx.stage = (n) => { if (D.STG.boss(n)) { if (lost === n) again++; met[n] ??= T; } };
B.fx.lose = () => { if (s.farm) return; if (D.STG.boss(s.cur)) lost = s.cur; else back++; };
s.party = ['kaira', 'elin', 'agnes']; s.mercs = Object.fromEntries(s.party.map((i) => [i, { s: 1, c: 0 }])); st.calc(); B.begin();   // 지금 처음 용병은 강해서 일반 칸에서 지지 않는다
while (T < 60 * 40 && !lost) { if (s.farm) { const at = s.cur, to = s.best; run(120); assert(s.farm && s.cur <= at && s.best === to, `${to} 에서 진 뒤 저절로 다시 도전함`); B.challenge(); assert(s.cur === to && !s.farm); } run(1); T++; if (!back && s.cur > 6 && !D.STG.boss(s.cur) && !s.farm && B.phase === 'fight') B.lose(0); /* 일반 칸에서 지는 일이 드물어 한 번은 일부러 진다 */ for (const k of ['atk', 'hp']) while (st.train(k, 1)); while (s.gem >= 1350) { s.gem -= 1350; st.pull(10); } s.picks = []; s.party = st.best5(); st.calc(); B.refresh(); }
assert(back, '일반 칸에서 한 번도 안 져서 확인이 안 됨'); assert(lost, '보스에게 질 때까지 못 감'); for (let n = 5; n <= lost; n += 5) assert(met[n], `보스 ${n} 을 건너뜀`);
run(240); assert(!again && s.farm, '진 보스에 저절로 다시 들어감');
for (const [at, to] of [[9, 8], [6, 4], [1, 1]]) { s.cur = at; B.lose(0); assert.equal(s.cur, to, `${at} 에서 지면 ${to}`); }
B.challenge(); assert(s.cur === lost && !s.farm);
{ // 아무리 세도 소개가 끝나기 전에는 보스가 죽지 않는다
  let hold = 1; B.fx.intro = () => hold; s.cur = 5; B.begin(); let n = 0; const go = () => { B.step(.05); if (B.boss) B.hurt(B.boss, 1e99, B.h[0], { kind: 'ram' }); for (const m of B.m) if (!m.boss) m.hp = 0; };
  while (B.phase !== 'meet' && n++ < 4000) go(); assert(B.phase === 'meet', '보스를 못 만남'); for (let i = 0; i < 40; i++) go(); assert(B.boss.hp === B.boss.max && B.phase === 'meet', '소개 중에 맞음');
  hold = 0; go(); go(); assert(!(B.boss?.hp > 0), '소개가 끝나도 안 맞음'); B.fx.intro = undefined; }
console.log('OK   boss', '처음 만난 때(초)', JSON.stringify(met), '일반 칸 패배', back);
