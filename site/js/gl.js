// WebGL2 도트 렌더러 — 장면·조명·이펙트·빛번짐·색보정 순서로 겹친다.
// 아트 1px = 기기 S px (정수배)라 도트가 뭉개지지 않는다.
const VS = `#version 300 es
in vec2 p; in vec2 t; in vec4 c; in vec4 m; uniform vec4 V; out vec2 uv; out vec4 col; flat out vec4 ms;
void main(){ uv=t; col=c; ms=m*255.; gl_Position=vec4((p.x-V.x)*V.z-1., 1.-(p.y-V.y)*V.w, 0., 1.); }`;
// ms: x 흰빛, y 텍스처, z 방식(0 보통 1 테두리빛 2 실루엣 3 더하기), w 뒤집힘
const FS = `#version 300 es
precision highp float; in vec2 uv; in vec4 col; flat in vec4 ms; out vec4 o;
uniform sampler2D t0,t1,t2,t3,t4,t6; uniform vec2 px; uniform vec3 rim;
vec4 tx(vec2 p){ return ms.y<.5 ? texture(t0,p) : ms.y<1.5 ? texture(t1,p) : ms.y<2.5 ? texture(t2,p) : ms.y<3.5 ? texture(t3,p) : ms.y<4.5 ? texture(t4,p) : texture(t6,p); }
void main(){
  vec4 c = tx(uv);
  if(ms.z>1.5&&ms.z<2.5) c.rgb=vec3(1.);
  if(ms.z>.5&&ms.z<1.5&&c.a>.5){
    float d=ms.w>.5?1.:-1.; float up=tx(uv+vec2(0.,-px.y)).a, sd=tx(uv+vec2(d*px.x,0.)).a;
    c.rgb=mix(c.rgb,rim,(up<.5?.62:0.)+(sd<.5&&up>=.5?.34:0.));
  }
  c.rgb=mix(c.rgb,vec3(1.),ms.x/255.);
  o=vec4(c.rgb*col.rgb*c.a, c.a)*col.a; if(ms.z>2.5) o.a=0.;
}`;
const QV = `#version 300 es
out vec2 uv; void main(){ vec2 q=vec2((gl_VertexID<<1)&2, gl_VertexID&2); uv=q; gl_Position=vec4(q*2.-1.,0.,1.); }`;
const LIT = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D a,l; void main(){ vec3 c=texture(a,uv).rgb; vec3 k=texture(l,uv).rgb*2.; k=min(k,1.2+(k-1.2)*.35); vec3 r=c*k; o=vec4(r+max(k-1.,0.)*.10,1.); }`;
const BLUR = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D a; uniform vec2 d; void main(){
 vec3 s=texture(a,uv).rgb*.2270; s+=(texture(a,uv+d*1.3846).rgb+texture(a,uv-d*1.3846).rgb)*.3162; s+=(texture(a,uv+d*3.2308).rgb+texture(a,uv-d*3.2308).rgb)*.0703; o=vec4(s,1.); }`;
const BRI = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D a; uniform float th,k; void main(){ vec3 c=texture(a,uv).rgb; float m=max(c.r,max(c.g,c.b)); o=vec4(c*smoothstep(th,th+.22,m)*k,0.); }`;
const FIN = `#version 300 es
precision highp float; in vec2 uv; out vec4 o; uniform sampler2D a,b1,b2; uniform vec3 tint,fl; uniform float sat,vig,flash,ca,bloom,dim,time,see; uniform vec2 heat; uniform vec4 ed;
void main(){ vec2 u=uv,w=vec2(uv.x,1.-(1.-uv.y)/see); if(heat.x>0.) u.x+=sin(w.y*90.+time*3.)*heat.x*smoothstep(heat.y-.16,heat.y,w.y)*(1.-smoothstep(heat.y,heat.y+.1,w.y));
 vec3 c; if(ca>0.){ vec2 k=(uv-.5)*ca; c=vec3(texture(a,u+k).r,texture(a,u).g,texture(a,u-k).b);} else c=texture(a,u).rgb;
 vec3 g=texture(b1,u).rgb*.8+texture(b2,u).rgb*1.1; float L=dot(c,vec3(.3,.59,.11));
 c=mix(vec3(L),c,sat)*tint*(1.-dim); c+=g*bloom*(1.-c*.65); vec2 q=w-vec2(.5,.52); c*=1.-vig*smoothstep(.18,.62,dot(q,q)*1.6); c=mix(c,ed.rgb,ed.a*smoothstep(.12,.55,dot(q,q)*1.6));
 c=mix(c,fl,flash); o=vec4(c,1.); }`;

class Batch {
  constructor(gl, prog, max = 9000) {
    this.gl = gl; this.max = max; this.n = 0;
    this.f = new Float32Array(max * 24); this.u = new Uint32Array(this.f.buffer);
    this.vao = gl.createVertexArray(); gl.bindVertexArray(this.vao);
    this.vb = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, this.vb); gl.bufferData(gl.ARRAY_BUFFER, this.f.byteLength, gl.DYNAMIC_DRAW);
    const at = (n, s, ty, nm, o) => { const l = gl.getAttribLocation(prog, n); if (l < 0) return; gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, s, ty, nm, 24, o); };
    at('p', 2, gl.FLOAT, false, 0); at('t', 2, gl.FLOAT, false, 8); at('c', 4, gl.UNSIGNED_BYTE, true, 16); at('m', 4, gl.UNSIGNED_BYTE, true, 20);
    const ix = new Uint16Array(max * 6); for (let i = 0; i < max; i++) ix.set([0, 1, 2, 2, 1, 3].map((k) => k + i * 4), i * 6);
    this.ib = gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, this.ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, ix, gl.STATIC_DRAW); gl.bindVertexArray(null);
  }
  // 네 점: 왼위, 오위, 왼아래, 오아래
  quad(x0, y0, x1, y1, x2, y2, x3, y3, u0, v0, u1, v1, c, m) {
    if (this.n >= this.max) return; const f = this.f, u = this.u; let i = this.n++ * 24;
    f[i] = x0; f[i + 1] = y0; f[i + 2] = u0; f[i + 3] = v0; u[i + 4] = c; u[i + 5] = m; i += 6;
    f[i] = x1; f[i + 1] = y1; f[i + 2] = u1; f[i + 3] = v0; u[i + 4] = c; u[i + 5] = m; i += 6;
    f[i] = x2; f[i + 1] = y2; f[i + 2] = u0; f[i + 3] = v1; u[i + 4] = c; u[i + 5] = m; i += 6;
    f[i] = x3; f[i + 1] = y3; f[i + 2] = u1; f[i + 3] = v1; u[i + 4] = c; u[i + 5] = m;
  }
  upload() { const gl = this.gl; gl.bindBuffer(gl.ARRAY_BUFFER, this.vb); if (this.n) gl.bufferSubData(gl.ARRAY_BUFFER, 0, this.f.subarray(0, this.n * 24)); }
  draw() { if (!this.n) return; const gl = this.gl; gl.bindVertexArray(this.vao); gl.drawElements(gl.TRIANGLES, this.n * 6, gl.UNSIGNED_SHORT, 0); }
}

export const rgba = (r, g, b, a = 1) => ((Math.min(255, a * 255) & 255) << 24 | (b & 255) << 16 | (g & 255) << 8 | (r & 255)) >>> 0;
export const hexc = (h, a = 1) => { const n = parseInt(h.slice(1), 16); return rgba(n >> 16, n >> 8 & 255, n & 255, a); };
/** 아트 1px 이 기기 몇 px 인지. 세로로 길면 더 당겨 보되 폭 150도트 아래로는 좁히지 않는다 */
export const lens = (W, H) => Math.max(1, Math.round(W / 200), Math.min(Math.floor(W / 150), Math.ceil(H / 400)));
const mis = (flash, tex, mode, flip) => ((flip ? 1 : 0) << 24 | mode << 16 | tex << 8 | Math.min(255, flash * 255)) >>> 0;
const WHITE = 0xffffffff;

export class Renderer {
  constructor(canvas, art) {
    this.cv = canvas; this.art = art; this.fr = art.fr;
    const gl = this.gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, powerPreference: 'high-performance' });
    if (!gl) throw new Error('webgl2');
    this.init(); this.view = { x: 0, y: 0, w: 1, h: 1 }; this.S = 2;
    canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); this.lost = true; });
    canvas.addEventListener('webglcontextrestored', () => location.reload());
  }
  prog(v, f) {
    const gl = this.gl, p = gl.createProgram();
    for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const h = gl.createShader(t); gl.shaderSource(h, s); gl.compileShader(h); if (!gl.getShaderParameter(h, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(h)); gl.attachShader(p, h); }
    gl.linkProgram(p); const u = {}; for (let i = 0, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i < n; i++) { const a = gl.getActiveUniform(p, i).name; u[a] = gl.getUniformLocation(p, a); } return { p, u };
  }
  init() {
    const gl = this.gl; this.P = this.prog(VS, FS); this.pl = this.prog(QV, LIT); this.pb = this.prog(QV, BLUR); this.pf = this.prog(QV, FIN); this.pr = this.prog(QV, BRI);
    this.A = new Batch(gl, this.P.p, 5000); this.L = new Batch(gl, this.P.p, 700); this.F = new Batch(gl, this.P.p, 5000); this.N = new Batch(gl, this.P.p, 3000);
    this.ev = gl.createVertexArray(); this.tex = [null, null, null]; gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
  }
  setTexture(i, img, repeat) {
    const gl = this.gl, t = this.tex[i] || (this.tex[i] = gl.createTexture()); gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, repeat ? gl.REPEAT : gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); t.w = img.width; t.h = img.height;
  }
  fbo(w, h, lin) { const gl = this.gl, t = gl.createTexture(); gl.activeTexture(gl.TEXTURE7); gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); const f = lin ? gl.LINEAR : gl.NEAREST; gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, f); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); const b = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, b); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); return { b, t, w, h }; }
  resize(cssW, cssH, dpr) {
    const W = Math.max(2, Math.round(cssW * dpr)), H = Math.max(2, Math.round(cssH * dpr)), S = lens(W, H);
    if (W === this.W && H === this.H) return; this.W = W; this.H = H; this.cv.width = W; this.cv.height = H; this.scale(S);
    const gl = this.gl; for (const k of ['fs', 'fl', 'fm', 'b1', 'b1t', 'b2', 'b2t']) if (this[k]) { gl.deleteTexture(this[k].t); gl.deleteFramebuffer(this[k].b); }
    const d = (k) => [Math.max(2, Math.ceil(W / (S * k))), Math.max(2, Math.ceil(H / (S * k)))];
    this.fs = this.fbo(W, H); this.fl = this.fbo(...d(2), true); this.fm = this.fbo(W, H, true); this.b1 = this.fbo(...d(1), true); this.b1t = this.fbo(...d(1), true); this.b2 = this.fbo(...d(4), true); this.b2t = this.fbo(...d(4), true);
  }
  scale(S) { this.S = S; this.view.w = this.W / S; this.view.h = this.H / S; }
  begin() { this.A.n = this.L.n = this.F.n = this.N.n = 0; }
  // ── 그리기 도우미 ── o: {c 색, flash, mode, sx, sy, flip, rot, skew}
  spr(B, name, x, y, c = WHITE, o) {
    const f = this.fr[name]; if (!f) return; const T = this.art.size, tx = f[0] * 2; const u0 = f[1] / T, v0 = f[2] / T, u1 = (f[1] + f[3]) / T, v1 = (f[2] + f[4]) / T;
    let l = f[5], t = f[6], r = l + f[3], b = t + f[4];
    if (!o) { x = Math.round(x * this.S) / this.S; y = Math.round(y * this.S) / this.S; return B.quad(x + l, y + t, x + r, y + t, x + l, y + b, x + r, y + b, u0, v0, u1, v1, c, mis(0, tx, 0)); }
    const sx = (o.sx ?? 1) * (o.flip ? -1 : 1), sy = o.sy ?? 1, m = mis(o.flash || 0, tx, o.mode || 0, o.flip); l *= sx; r *= sx; t *= sy; b *= sy;
    if (o.rot) { const q = Math.cos(o.rot), s = Math.sin(o.rot), X = (a, d) => x + a * q - d * s, Y = (a, d) => y + a * s + d * q; return B.quad(X(l, t), Y(l, t), X(r, t), Y(r, t), X(l, b), Y(l, b), X(r, b), Y(r, b), u0, v0, u1, v1, c, m); }
    const k = o.skew || 0; if (!o.free) { x = Math.round(x * this.S) / this.S; y = Math.round(y * this.S) / this.S; }
    B.quad(x + l + t * k, y + t, x + r + t * k, y + t, x + l + b * k, y + b, x + r + b * k, y + b, u0, v0, u1, v1, c, m);
  }
  rect(B, x, y, w, h, c, mode = 0) { const f = this.fr['x/dot'], T = this.art.size, u = (f[1] + 1) / T, v = (f[2] + 1) / T, u2 = (f[1] + 3) / T, v2 = (f[2] + 3) / T; B.quad(x, y, x + w, y, x, y + h, x + w, y + h, u, v, u2, v2, c, mis(0, 0, mode)); }
  poly(B, p, c, mode = 0) { const f = this.fr['x/dot'], T = this.art.size, u = (f[1] + 2) / T, v = (f[2] + 2) / T; B.quad(...p, u, v, u, v, c, mis(0, 0, mode)); }
  layer(B, tex, sx, sy, w, h, dx, dy, scroll, c = WHITE) { const t = this.tex[tex], x = Math.round((sx + scroll) * this.S) / this.S; B.quad(dx, dy, dx + w, dy, dx, dy + h, dx + w, dy + h, x / t.w, sy / t.h, (x + w) / t.w, (sy + h) / t.h, c, mis(0, tex, 0)); }
  beam(p, c) { const f = this.fr['x/glow'], T = this.art.size, v = (f[2] + f[4] / 2) / T; this.F.quad(...p, f[1] / T, v, (f[1] + f[3]) / T, v, c, mis(0, 0, 3)); }
  light(x, y, r, c) { if (this.lk < 1) c = ((c & 0xffffff) | Math.round((c >>> 24) * this.lk) << 24) >>> 0; const f = this.fr['x/glow'], T = this.art.size, s = r / 48; this.L.quad(x - r, y - r, x + r, y - r, x - r, y + r, x + r, y + r, f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, c, mis(0, 0, 3)); }
  glow(x, y, r, c, B = this.F) { const f = this.fr['x/glow'], T = this.art.size; B.quad(x - r, y - r, x + r, y - r, x - r, y + r, x + r, y + r, f[1] / T, f[2] / T, (f[1] + f[3]) / T, (f[2] + f[4]) / T, c, mis(0, 0, 3)); }
  text(B, s, x, y, c = WHITE, sc = 1, al = .5) { const G = this.art.glyph; let w = 0; for (const h of s) w += G[h] ?? 5; const S = this.S, V = this.view; x = Math.round((x - w * sc * al - V.x) * S) / S + V.x; y = Math.round((y - V.y) * S) / S + V.y; const o = { sx: sc, sy: sc, free: true }; for (const h of s) { if (this.fr['g/' + h]) this.spr(B, 'g/' + h, x, y, c, o); x += (G[h] ?? 5) * sc; } return w * sc; }
  pass(B, V) { const gl = this.gl; gl.uniform4f(this.P.u.V, V.x, V.y, 2 / V.w, 2 / V.h); B.draw(); }
  full(P, dst, tx, set) { const gl = this.gl; gl.bindFramebuffer(gl.FRAMEBUFFER, dst ? dst.b : null); gl.viewport(0, 0, dst ? dst.w : this.W, dst ? dst.h : this.H); gl.useProgram(P.p); let i = 3; for (const k in tx) { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, tx[k].t); gl.uniform1i(P.u[k], i++); } set && set(P.u); gl.bindVertexArray(this.ev); gl.drawArrays(gl.TRIANGLES, 0, 3); }
  // g: 분위기 {amb,tint,rim,sat,vig,bloom,flash,fl,ca,dim}, cam: 흔들림
  end(g, cam) {
    const gl = this.gl, V = { x: this.view.x + cam.x, y: this.view.y + cam.y, w: this.view.w / cam.z, h: this.view.h / cam.z }; V.x += (this.view.w - V.w) * cam.px; V.y += (this.view.h - V.h) * cam.py;
    for (const b of [this.A, this.L, this.F, this.N]) b.upload();
    const use = () => { gl.useProgram(this.P.p); for (const i of [0, 1, 2, 3, 4, 6]) { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, this.tex[i] || this.tex[0]); gl.uniform1i(this.P.u['t' + i], i); } gl.uniform2f(this.P.u.px, 1 / this.art.size, 1 / this.art.size); gl.uniform3fv(this.P.u.rim, g.rim); };
    use(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.fs.b); gl.viewport(0, 0, this.W, this.H); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); this.pass(this.A, V);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.fl.b); gl.viewport(0, 0, this.fl.w, this.fl.h); gl.clearColor(g.amb[0] / 2, g.amb[1] / 2, g.amb[2] / 2, 1); gl.clear(gl.COLOR_BUFFER_BIT); this.pass(this.L, V);
    gl.disable(gl.BLEND); this.full(this.pl, this.fm, { a: this.fs, l: this.fl }); gl.enable(gl.BLEND);
    use(); gl.bindFramebuffer(gl.FRAMEBUFFER, this.fm.b); gl.viewport(0, 0, this.W, this.H); this.pass(this.F, V);
    gl.bindFramebuffer(gl.FRAMEBUFFER, this.b1.b); gl.viewport(0, 0, this.b1.w, this.b1.h); gl.clearColor(0, 0, 0, 1); gl.clear(gl.COLOR_BUFFER_BIT); this.pass(this.F, V);
    if (g.glowK) this.full(this.pr, this.b1, { a: this.fm }, (u) => { gl.uniform1f(u.th, g.glowT); gl.uniform1f(u.k, g.glowK); });
    gl.disable(gl.BLEND);
    const bl = (a, b) => { this.full(this.pb, b, { a }, (u) => gl.uniform2f(u.d, 1 / a.w, 0)); this.full(this.pb, a, { a: b }, (u) => gl.uniform2f(u.d, 0, 1 / a.h)); };
    bl(this.b1, this.b1t); this.full(this.pb, this.b2, { a: this.b1 }, (u) => gl.uniform2f(u.d, 1 / this.b1.w, 0)); bl(this.b2, this.b2t); bl(this.b2, this.b2t);
    this.full(this.pf, null, { a: this.fm, b1: this.b1, b2: this.b2 }, (u) => { gl.uniform3fv(u.tint, g.tint); gl.uniform3fv(u.fl, g.fl || [1, 1, 1]); for (const k of ['sat', 'vig', 'flash', 'ca', 'bloom', 'dim', 'time']) gl.uniform1f(u[k], g[k] || 0); gl.uniform1f(u.see, g.see || 1); gl.uniform2f(u.heat, g.heat || 0, g.heatY || .5); gl.uniform4fv(u.ed, g.ed || [0, 0, 0, 0]); });
    gl.enable(gl.BLEND); use(); this.pass(this.N, V);
  }
}
