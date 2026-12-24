# adapta p4.js (kit aprovado) para rodar em Node, com cor de destaque por modalidade, pés descalços e raquete de beach tennis
import re
s=open("/home/claude/r3d/p4.js").read(); b=open("/home/claude/work/sole_base.js").read(); OUT=re.search(r"const OUT = '([^']+)'",b).group(1)
def rep(a,c,n=1):
    global s
    assert s.count(a)>=1,a[:60]; s=s.replace(a,c) if n==0 else s.replace(a,c,n)
i=s.index("const outMat = new THREE.ShaderMaterial"); j=s.index("\n",i); s=s[:i]+"const outMat = { uniforms: { w: { value: .003 }, c: { value: new THREE.Color(INK) } } };"+s[j:]
i=s.index("function toon("); j=s.index("function add(",i); k=s.index("\n",j)
s=s[:i]+"""function toon(color, o = {}) { const c = new THREE.Color(color); return { k: 't', color: c, map: o.map || null, dbl: o.side === THREE.DoubleSide }; }
function add(par, geo, mat, line = 1) { const m = new THREE.Mesh(geo, undefined); m.material = mat; m.line = line ? 1 : 0; m.sh = 1; m.frustumCulled = false; par.add(m); return m; }"""+s[k:]
rep("this.g.attributes.position.needsUpdate = true; this.g.computeVertexNormals();","this.g.ver = (this.g.ver || 0) + 1;")
rep("this.g = new THREE.BufferGeometry(); g.setAttribute","this.g = new THREE.BufferGeometry(); g.dyn = 1; g.setAttribute")
rep("x.attributes.position.needsUpdate = true; x.computeVertexNormals();","x.ver = (x.ver || 0) + 1;")
rep("g.base = parts.map(","parts.forEach(x => x.dyn = 1); g.base = parts.map(")
i=s.index("function outline(n)"); j=s.index("\n",i)
s=s[:i]+"""function outline(n) { const T = '%s'.match(/[A-Z]|-?[\\d.]+/g); let i = 0, c = 0, p = [0, 0], P = []; const N = () => +T[i++]; while (i < T.length) { if (/[A-Z]/.test(T[i])) c = T[i++]; if (c === 'M') { p = [N(), N()]; P.push(p); } else if (c === 'C') { const a = [N(), N()], b = [N(), N()], d = [N(), N()]; for (let k = 1; k <= 60; k++) { const u = k / 60, v = 1 - u; P.push([0, 1].map(q => v * v * v * p[q] + 3 * v * v * u * a[q] + 3 * v * u * u * b[q] + u * u * u * d[q])); } p = d; } else break; }
  const L = [0]; for (let k = 1; k < P.length; k++) L.push(L[k - 1] + Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1])); const tot = L[L.length - 1], o = []; let k = 0; for (let m = 0; m < n; m++) { const s = tot * m / n; while (L[k + 1] < s) k++; const u = (s - L[k]) / (L[k + 1] - L[k]), x = P[k][0] + (P[k + 1][0] - P[k][0]) * u, y = P[k][1] + (P[k + 1][1] - P[k][1]) * u; o.push([(x - 200) / 862 * (SH.z1 - SH.z0), mixn(SH.z1, SH.z0, (y - 20) / 862)]); } return o; }"""%OUT+s[j:]
i=s.index("if (m.isMesh && m.material !== outMat) {"); j=s.index("} });",i); s=s[:i]+"if (m.isMesh) { m.material = { ...m.material, dbl: true }; "+s[j:]
# destaque por modalidade
h,t=s.split("// ---------- tênis ----------"); t=t.replace("LIME","AC"); s=h+"// ---------- tênis ----------"+t; rep("let R, scene","let AC = LIME, R, scene")
s=s.replace("const KF = {","const KF0 = {").replace("const KM = {","const KM0 = {")
rep("constructor(K) {\n    this.K = K;","constructor(K) {\n    AC = K.acc || LIME; this.K = K;")
rep("this.shoe = [1, -1].map(m => makeShoe(g, m, K.shoe));","this.shoe = [1, -1].map(m => K.bare ? makeFoot(g, m, K.skin) : makeShoe(g, m, K.shoe));")
rep("this.rk = makeRacket(g);","this.rk = K.pad ? makePaddle(g, K.pad) : makeRacket(g, K.rk);")
rep("this.sock[i].set(","if (!K.bare) this.sock[i].set("); rep("this.sock = [0, 1].map(() => new Loft(g, 7, 16, wt));","this.sock = K.bare ? [] : [0, 1].map(() => new Loft(g, 7, 16, wt));")
# legs descalças: panturrilha desce até o pé
s+="""
// ---------- pé descalço ----------
function makeFoot(par, mir, skin) {
  const g = new THREE.Group(); par.add(g); const m = toon(skin, { side: THREE.DoubleSide }), pts = OUTPTS = OUTPTS || outline(72), parts = [], k = .88, y0 = SH.y - .004, A = 34, B = 22, z0 = -.066, z1 = .172;
  const hw = z => { let v = 0; for (const [x, zz] of pts) if (Math.abs(zz * k - .004 - z) < .012) v = Math.max(v, Math.abs(x)); return v * .80; };
  const Hh = [[0, .040], [.08, .074], [.22, .098], [.36, .092], [.52, .066], [.70, .044], [.88, .031], [1, .024]], P = [], ix = [];
  for (let i = 0; i <= A; i++) { const u = i / A, z = mixn(z0, z1, u), h = interp(Hh, u)[1], e = Math.sqrt(cl(u / .10) * (2 - cl(u / .10))), e2 = u > .93 ? Math.sqrt(cl(1 - Math.pow((u - .93) / .075, 2))) : 1, w = Math.max(.002, hw(cl(z, z0 + .012, z1 - .004)) * (e * .4 + .6) * (.55 + .45 * e2)), cx0 = .004 * mir * sst((u - .5) / .5); for (let j = 0; j < B; j++) { const a = j / B * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), nar = u < .5 && s > 0 ? 1 - .34 * s * sst((.5 - u) / .2) : 1; P.push(cx0 - Math.sign(c) * Math.pow(Math.abs(c), .75) * w * nar * mir, y0 + .012 + (s > 0 ? Math.pow(s, .85) * (h - .012) : -Math.pow(-s, .5) * .012) * (.6 + .4 * Math.min(e, e2)), z); } }
  for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { const a = i * B + j, b = i * B + (j + 1) % B, c = a + B, d = b + B; mir > 0 ? ix.push(a, c, b, b, c, d) : ix.push(a, b, c, b, d, c); }
  const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setIndex(ix); ge.computeVertexNormals(); add(g, ge, m, 1); parts.push(ge);
  // dedos: do dedão (lado de dentro) ao mindinho
  [[-.0235, .183, .0150], [-.004, .186, .0112], [.0125, .181, .0104], [.0265, .172, .0098], [.038, .160, .0092]].forEach(([x, z, r]) => { const t = new THREE.SphereGeometry(1, 14, 12); t.scale(r * 1.02, r * .92, r * 1.55); t.translate(x * mir, y0 + r * .95, z); add(g, t, m, 1); parts.push(t); });
  parts.forEach(x => x.dyn = 1); g.base = parts.map(x => x.attributes.position.array.slice()); g.parts = parts;
  g.bend = b => { if (Math.abs(b - (g.lb || 0)) < .004) return; g.lb = b; const zf = .118; parts.forEach((x, q) => { const s = g.base[q], d = x.attributes.position.array; for (let i = 0; i < s.length; i += 3) { const z = s[i + 2], y = s[i + 1]; if (z < zf - .03) { d[i + 1] = y; d[i + 2] = z; continue; } const a = b * sst((z - zf + .03) / .06), dz = z - zf, dy = y - SH.y, c = Math.cos(a), n = Math.sin(a); d[i + 1] = SH.y + dy * c + dz * n; d[i + 2] = zf + dz * c - dy * n; } x.ver = (x.ver || 0) + 1; }); };
  return g;
}
// ---------- raquete de beach tennis: face sólida com furos ----------
const PD = { c: .262, w: .126, h: .150, th: .0115 };
function paddleTex(kind) {
  const c = document.createElement('canvas'); c.width = c.height = 512; const g = c.getContext('2d'), X = x => 256 + x / .15 * 256, Y = y => 256 - (y - PD.c) / .19 * 256, A = kind === 'F' ? ['#FF8A3D', '#0B2D49', '#FFFFFF'] : ['#0F3A5E', '#FF8A3D', '#FFFFFF'];
  g.fillStyle = A[0]; g.fillRect(0, 0, 512, 512); g.fillStyle = A[1]; g.beginPath(); g.moveTo(0, 512); g.lineTo(0, 330); g.quadraticCurveTo(256, 470, 512, 250); g.lineTo(512, 512); g.fill(); g.strokeStyle = A[2]; g.lineWidth = 12; g.beginPath(); g.moveTo(0, 330); g.quadraticCurveTo(256, 470, 512, 250); g.stroke();
  const holes = []; for (let r = -3; r <= 3; r++) for (let q = -3; q <= 3; q++) { const x = (q + (r & 1 ? .5 : 0)) * .0262, y = r * .0262; if (Math.hypot(x, y) < .086) holes.push([x, PD.c + .012 + y]); } for (const [x, y] of holes) { g.fillStyle = 'rgba(6,18,30,.92)'; g.beginPath(); g.ellipse(X(x), Y(y), .0068 / .15 * 256, .0068 / .19 * 256, 0, 0, 7); g.fill(); }
  const t = new THREE.CanvasTexture(c); return t; }
function makePaddle(par, kind) {
  const g = new THREE.Group(); par.add(g); const N = 40, R_ = [], hw = y => { const q = (y - PD.c) / PD.h, e = Math.abs(q) < 1 ? PD.w * Math.pow(1 - Math.pow(Math.abs(q), 2.25), 1 / 2.25) : 0, n = .0165 + .060 * sst((y - .080) / .075); return y < .175 ? Math.max(Math.min(n, .09), e) : e; };
  const ys = []; for (let i = 0; i <= N; i++) { const u = i / N; ys.push(mixn(.078, PD.c + PD.h, u < .5 ? u : 1 - Math.pow(1 - u, 2) * 2 * .5 - (1 - u) * 0)); } for (let i = 0; i <= N; i++) ys[i] = i < N * .4 ? mixn(.078, .20, i / (N * .4)) : mixn(.20, PD.c + PD.h, Math.sin((i - N * .4) / (N * .6) * Math.PI / 2));
  const O = [...ys.map(y => [hw(y), y]), ...ys.slice(0, -1).reverse().map(y => [-hw(y), y])], M = O.length;
  const uv = (x, y) => [.5 + x / .30, .5 + (y - PD.c) / .38], face = s => { const P = [], U = [], I = []; for (let i = 0; i <= N; i++) for (let j = 0; j <= 6; j++) { const x = mixn(-1, 1, j / 6) * Math.max(0, hw(ys[i]) - .003), y = Math.min(ys[i], PD.c + PD.h - .002); P.push(x, y, s * PD.th); U.push(...uv(x, y)); } for (let i = 0; i < N; i++) for (let j = 0; j < 6; j++) { const a = i * 7 + j, b = a + 1, c = a + 7, d = c + 1; s > 0 ? I.push(a, b, c, b, d, c) : I.push(a, c, b, b, c, d); } const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); ge.setIndex(I); ge.computeVertexNormals(); return ge; };
  const tx = paddleTex(kind), fm = toon('#fff', { map: tx }); add(g, face(1), fm, 0); add(g, face(-1), fm, 0);
  { const P = [], I = [], L = [[-1, -.0035], [-.9, 0], [-.3, .0012], [.3, .0012], [.9, 0], [1, -.0035]]; for (const [z, e] of L) for (const [x, y] of O) { const nx = Math.sign(x) * (Math.abs(x) > .004 ? 1 : 0), ny = y > PD.c + PD.h * .8 ? 1 : 0; P.push(x + nx * e, y + ny * e, z * PD.th); } for (let i = 0; i < L.length - 1; i++) for (let j = 0; j < M; j++) { const a = i * M + j, b = i * M + (j + 1) % M, c = a + M, d = b + M; I.push(a, b, c, b, d, c); } const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setIndex(I); ge.computeVertexNormals(); add(g, ge, toon(kind === 'F' ? '#0B2D49' : '#FF8A3D', { side: THREE.DoubleSide }), 1); }
  add(g, new THREE.CylinderGeometry(.0160, .0172, .185, 14), toon('#1A2B3C'), 1).position.y = -.004; add(g, new THREE.CylinderGeometry(.0205, .0205, .014, 14), toon('#FF8A3D'), 1).position.y = -.098; add(g, new THREE.CylinderGeometry(.0178, .0178, .010, 14), toon('#fff'), 0).position.y = .084; return g;
}
const ORG = '#FF8A3D';
const KIT = {
  F: KF0, M: KM0,
  Fb: { ...KF0, acc: ORG, shirt: ORG, hem: '#D9661B', short: '#14365A', bare: 1, pad: 'F' }, Mb: { ...KM0, acc: ORG, hem: ORG, short: '#14365A', bare: 1, pad: 'M' },
  // adversários: mesmos avatares com outro uniforme
  Fx: { ...KF0, acc: '#FF6B6B', shirt: '#FF6B6B', hem: '#D84A4A', short: '#F2F5F8', shoe: '#FF6B6B' }, Mx: { ...KM0, acc: '#FF6B6B', shirt: '#33475B', hem: '#FF6B6B', short: '#1B2A3A', shoe: '#FF6B6B', stripe: 0 },
  Fy: { ...KF0, acc: '#36C2B4', shirt: '#36C2B4', hem: '#1F9A8E', short: '#F2F5F8', bare: 1, pad: 'M' }, My: { ...KM0, acc: '#36C2B4', shirt: '#36C2B4', hem: '#1F9A8E', short: '#F2F5F8', bare: 1, pad: 'M', stripe: 0 } };
"""
open("avatar.js","w").write(s); print(len(s))
