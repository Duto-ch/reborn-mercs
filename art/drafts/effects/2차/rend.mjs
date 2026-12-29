// pixelfx 이펙트를 캐릭터 없이 굽는다: node rend.mjs 작업.json  → out.bin(RGBA 이어 붙임)
import fs from 'fs'; const P=new URL('./pixelfx/src/',import.meta.url);
const { createFrame, clearFrame, createFx, composite, stockActor } = await import(P+'core/index.js');
for (const j of JSON.parse(fs.readFileSync(process.argv[2]))) try {
  const m = await import(P + `fx/${j.id}.js`), a = stockActor(2), W = j.w || 256, H = j.h || 256, ox = W / 2, oy = j.oy || H - 40;
  const actor = { ...a, mask: a.mask && new a.mask.constructor(a.mask.length), pixels: a.pixels && new a.pixels.constructor(a.pixels.length) };
  const fx = createFx(m, { x: ox, y: oy, ...(m.meta.actor && !j.keep ? { actor } : {}), ...(j.opts || {}) }), f = createFrame(W, H), n = Math.min(j.n || 140, Math.ceil(m.meta.duration * 30)), o = Buffer.alloc(W * H * 4 * n);
  for (let i = 0; i < n; i++) { clearFrame(f); fx.draw(f, 'back'); fx.draw(f, 'front'); const q = new Uint8ClampedArray(W * H * 4); composite(f, q, null); o.set(q, i * W * H * 4); fx.update(1 / 30); }
  fs.writeFileSync(j.out + '.bin', o); fs.writeFileSync(j.out + '.json', JSON.stringify({ w: W, h: H, ox, oy, n })); console.log(j.id, n);
} catch (e) { console.log('못 구움', j.id, e.message); }
