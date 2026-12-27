// Jogadora, tênis, raquete e quadra em 3D com traço de desenho — @raquetada.br
const V3 = THREE.Vector3, Q4 = THREE.Quaternion, INK = '#0A1826', LIME = '#DAFF01', NAVY = '#0B2D49';
const COL = { skin: '#C07E50', shirt: '#DAFF01', short: '#1D4468', hair: '#2A1A14', white: '#FFFFFF', dark: '#14324E' };
const FLOOR = { saibro: ['#C4552D', '#B2481F', '#8A3417'], dura: ['#2E6FB5', '#235A97', '#1B4776'], grama: ['#4A9A43', '#3F8A3A', '#285E25'] };
const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mixn = (a, b, k) => a + (b - a) * k, sst = k => { k = cl(k); return k * k * (3 - 2 * k); }, sm5 = k => { k = cl(k); return k * k * k * (k * (6 * k - 15) + 10); };
const v3 = a => new V3(a[0], a[1], a[2]), q4 = a => new Q4(a[0], a[1], a[2], a[3]);
let AC = LIME, R, scene, cam, sun, OUTL = [], grad;
const outMat = { uniforms: { w: { value: .003 }, c: { value: new THREE.Color(INK) } } };
function toon(color, o = {}) { const c = new THREE.Color(color); return { k: 't', color: c, map: o.map || null, dbl: o.side === THREE.DoubleSide }; }
function add(par, geo, mat, line = 1) { const m = new THREE.Mesh(geo, undefined); m.material = mat; m.line = line ? 1 : 0; m.sh = 1; m.frustumCulled = false; par.add(m); return m; }
// ---------- superfície por anéis, refeita a cada quadro ----------
class Loft {
  constructor(par, M, N, mat, line = 1) {
    this.M = M; this.N = N; const g = this.g = new THREE.BufferGeometry(); g.dyn = 1; g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(M * N * 3), 3)); const ix = [];
    for (let i = 0; i < M - 1; i++) for (let j = 0; j < N; j++) { const a = i * N + j, b = i * N + (j + 1) % N, c = a + N, d = b + N; ix.push(a, b, c, b, d, c); }
    g.setIndex(ix); this.mesh = add(par, g, mat, line);
  }
  set(rings) { // [{c,x,z,rx,rz,p}]
    const P = this.g.attributes.position.array, { M, N } = this; let k = 0;
    for (let i = 0; i < M; i++) { const r = rings[i], e = r.p || 1; for (let j = 0; j < N; j++) { const a = j / N * Math.PI * 2; let u = Math.cos(a), v = Math.sin(a); if (e !== 1) { u = Math.sign(u) * Math.pow(Math.abs(u), e); v = Math.sign(v) * Math.pow(Math.abs(v), e); } u *= r.rx; v *= r.rz; if (r.f) [u, v] = r.f(u, v, a); P[k++] = r.c.x + r.x.x * u + r.z.x * v; P[k++] = r.c.y + r.x.y * u + r.z.y * v; P[k++] = r.c.z + r.x.z * u + r.z.z * v; } }
    this.g.ver = (this.g.ver || 0) + 1;
  }
}
// caminho de 3 juntas com canto arredondado
function path3(A, B, C, rc) {
  const d1 = B.clone().sub(A), d2 = C.clone().sub(B), L1 = d1.length(), L2 = d2.length(); d1.normalize(); d2.normalize(); rc = Math.min(rc, L1 * .45, L2 * .45);
  const p = s => { if (s < L1 - rc) return A.clone().addScaledVector(d1, s); if (s > L1 + rc) return B.clone().addScaledVector(d2, s - L1); const u = (s - L1 + rc) / (2 * rc), a = B.clone().addScaledVector(d1, -rc), c = B.clone().addScaledVector(d2, rc); return a.multiplyScalar((1 - u) * (1 - u)).addScaledVector(B, 2 * u * (1 - u)).addScaledVector(c, u * u); };
  const d = s => { if (s < L1 - rc) return d1.clone(); if (s > L1 + rc) return d2.clone(); const u = (s - L1 + rc) / (2 * rc); return d1.clone().lerp(d2, u).normalize(); };
  return { p, d, L1, L2, L: L1 + L2 };
}
// S: lista de [s, raio, raioFundo, desvio] com frações 0..1 (coxa/braço) e 1..2 (canela/antebraço)
function ringsOn(pt, S, ref) {
  let x = null; return S.map(q => { const s = q[0] <= 1 ? q[0] * pt.L1 : pt.L1 + (q[0] - 1) * pt.L2, c = pt.p(cl(s, 0, pt.L)), d = pt.d(cl(s, 0, pt.L)); if (s < 0) c.addScaledVector(d, s); if (s > pt.L) c.addScaledVector(d, s - pt.L);
    x = (x || ref).clone(); x.addScaledVector(d, -x.dot(d)).normalize(); const z = d.clone().cross(x); if (q[3]) c.addScaledVector(x, q[3]); return { c, x: x.clone(), z, rx: q[1], rz: q[2] === undefined ? q[1] : q[2] }; });
}
const interp = (K, s) => { let i = 0; while (i < K.length - 2 && s > K[i + 1][0]) i++; const a = K[i], b = K[i + 1], u = sst((s - a[0]) / (b[0] - a[0])); return a.map((v, j) => j ? mixn(v, b[j], u) : s); };
const sample = (K, n, s0, s1) => Array.from({ length: n }, (_, i) => interp(K, mixn(s0, s1, i / (n - 1))));
const capped = (S, r = .6) => { const a = S[0], b = S[S.length - 1], o = []; const e = .06; return [[a[0] - e * r, .001, .001, a[3]], [a[0] - e * r * .8, a[1] * .6, a[2] * .6, a[3]], [a[0] - e * r * .4, a[1] * .9, a[2] * .9, a[3]], ...S, [b[0] + e * r * .4, b[1] * .9, b[2] * .9, b[3]], [b[0] + e * r * .8, b[1] * .6, b[2] * .6, b[3]], [b[0] + e * r, .001, .001, b[3]]]; };
const LEG = [[0, .092, .092, 0], [.35, .084, .082, .006], [.75, .064, .062, .004], [1, .056, .054, .004], [1.12, .053, .052, -.004], [1.35, .059, .056, -.016], [1.65, .046, .044, -.010], [1.9, .034, .034, 0], [2, .036, .035, 0]];
const ARM = [[0, .047, .047, 0], [.3, .045, .045, 0], [.8, .036, .036, 0], [1, .035, .035, 0], [1.25, .038, .036, 0], [1.6, .032, .030, 0], [2, .025, .024, 0]];
// ---------- tênis ----------
let OUTPTS; const SH = { z0: -.082, z1: .222, y: -.088 };
function outline(n) { const T = 'M200,20 C292,20 342,92 346,205 C350,305 330,382 320,452 C311,520 330,602 336,684 C342,804 292,882 200,882 C108,882 58,804 64,690 C70,602 96,522 90,452 C84,382 54,305 58,205 C62,92 108,20 200,20 Z'.match(/[A-Z]|-?[\d.]+/g); let i = 0, c = 0, p = [0, 0], P = []; const N = () => +T[i++]; while (i < T.length) { if (/[A-Z]/.test(T[i])) c = T[i++]; if (c === 'M') { p = [N(), N()]; P.push(p); } else if (c === 'C') { const a = [N(), N()], b = [N(), N()], d = [N(), N()]; for (let k = 1; k <= 60; k++) { const u = k / 60, v = 1 - u; P.push([0, 1].map(q => v * v * v * p[q] + 3 * v * v * u * a[q] + 3 * v * u * u * b[q] + u * u * u * d[q])); } p = d; } else break; }
  const L = [0]; for (let k = 1; k < P.length; k++) L.push(L[k - 1] + Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1])); const tot = L[L.length - 1], o = []; let k = 0; for (let m = 0; m < n; m++) { const s = tot * m / n; while (L[k + 1] < s) k++; const u = (s - L[k]) / (L[k + 1] - L[k]), x = P[k][0] + (P[k + 1][0] - P[k][0]) * u, y = P[k][1] + (P[k + 1][1] - P[k][1]) * u; o.push([(x - 200) / 862 * (SH.z1 - SH.z0), mixn(SH.z1, SH.z0, (y - 20) / 862)]); } return o; }
const toeUp = z => .016 * Math.pow(cl((z - .13) / .09), 2) + .006 * Math.pow(cl((-.05 - z) / .035), 2);
function shoeTex(ACCS = AC) {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 1024, 512); // x: calcanhar->ponta, y: lado->topo->lado
  for (const s of [0, 1]) { g.save(); if (s) { g.translate(0, 512); g.scale(1, -1); }
    g.fillStyle = ACCS; g.beginPath(); g.moveTo(300, 0); g.lineTo(400, 0); g.lineTo(520, 150); g.lineTo(430, 150); g.fill(); g.beginPath(); g.moveTo(450, 0); g.lineTo(505, 0); g.lineTo(600, 130); g.lineTo(550, 130); g.fill();
    g.fillStyle = '#DDE5EC'; g.beginPath(); g.moveTo(760, 0); g.quadraticCurveTo(800, 90, 1024, 130); g.lineTo(1024, 0); g.fill(); g.strokeStyle = '#A9B8C5'; g.lineWidth = 5; g.beginPath(); g.moveTo(760, 0); g.quadraticCurveTo(800, 90, 1024, 130); g.stroke();
    g.fillStyle = COL.short; g.fillRect(0, 0, 70, 260); g.restore(); }
  g.fillStyle = '#E8EEF3'; g.fillRect(370, 196, 300, 120); g.strokeStyle = '#8FA2B3'; g.lineWidth = 4; g.strokeRect(370, 196, 300, 120); g.fillStyle = '#1C2E40'; g.beginPath(); g.ellipse(205, 256, 150, 50, 0, 0, 7); g.fill();
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
const shoeTs = {};
function makeShoe(par, mir, accs = AC) {
  const g = new THREE.Group(); par.add(g); const N = 72, pts = OUTPTS = OUTPTS || outline(N), parts = [];
  const slab = (lv, mat, line) => { const P = [], ix = []; for (const [y, s, up] of lv) for (const [x, z] of pts) P.push(x * s * mir, SH.y + y + toeUp(z) * up, .07 + (z - .07) * (s > .02 ? 1 - (1 - s) * .5 : 0)); for (let i = 0; i < lv.length - 1; i++) for (let j = 0; j < N; j++) { const a = i * N + j, b = i * N + (j + 1) % N, c = a + N, d = b + N; mir > 0 ? ix.push(a, b, c, b, d, c) : ix.push(a, c, b, b, c, d); } const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setIndex(ix); ge.computeVertexNormals(); const m = add(g, ge, mat, line); parts.push(ge); return m; };
  const dbl = { side: THREE.DoubleSide };
  slab([[0, .001, 1], [0, .93, 1], [.003, .985, 1], [.011, .99, 1], [.0115, .9, 1]], toon(COL.dark, dbl), 1);
  const midM = toon('#F4F7FA', dbl); slab([[.0105, .9, 1], [.0112, 1, 1], [.020, 1.035, 1], [.029, 1.01, .9], [.034, .93, .8], [.034, .001, .8]], midM, 1); g.midM = midM;
  // cabedal
  const Hh = [[0, .066], [.10, .077], [.24, .072], [.36, .068], [.5, .056], [.68, .045], [.84, .034], [.95, .024], [1, .004]], hw = z => { let m = 0; for (const [x, zz] of pts) if (Math.abs(zz - z) < .012) m = Math.max(m, Math.abs(x)); return m; };
  const A = 44, B = 28, P = [], U = [], ix = [];
  for (let i = 0; i <= A; i++) { const u = i / A, z = mixn(SH.z0 + .004, SH.z1 - .004, 1 - Math.cos(u * Math.PI / 2 * 1) * 0 - (1 - u)), h = interp(Hh, u)[1], e = Math.min(1, Math.sqrt(cl(u / .06) * (2 - cl(u / .06)))), e2 = Math.sqrt(cl((1 - u) / .10) * (2 - cl((1 - u) / .10))), w = Math.max(.002, hw(cl(z, SH.z0 + .012, SH.z1 - .012)) * .965 * Math.min(e * .35 + .65, e2 * .8 + .2)), y0 = SH.y + .031 + toeUp(z) * .85;
    for (let j = 0; j <= B; j++) { const a = j / B * Math.PI, cx = Math.cos(a), sy = Math.sin(a); const nar = u < .42 ? 1 - .30 * Math.pow(sy, 2) * sst((.42 - u) / .15) : 1; const op = sst((u - .03) / .04) * sst((.40 - u) / .05), pit = op * sst((sy - .80) / .07); P.push(-Math.sign(cx) * Math.pow(Math.abs(cx), .72) * w * nar * mir, y0 + Math.pow(sy, .78) * h * (1 - pit * .55), z); U.push(u, 1 - j / B); } }
  for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { const a = i * (B + 1) + j, b = a + 1, c = a + B + 1, d = c + 1; mir > 0 ? ix.push(a, c, b, b, c, d) : ix.push(a, b, c, b, d, c); }
  const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); ge.setIndex(ix); ge.computeVertexNormals(); shoeTs[accs] = shoeTs[accs] || shoeTex(accs); g.upM = toon('#fff', { map: shoeTs[accs], side: THREE.DoubleSide }); add(g, ge, g.upM, 1); parts.push(ge);
  // tampa do calcanhar, gola e cadarço
  const lace = toon(COL.dark), lg = new THREE.Group(); g.add(lg);
  for (let i = 0; i < 5; i++) { const u = .44 + i * .056, z = mixn(SH.z0, SH.z1, u), h = interp(Hh, u)[1]; const m = add(lg, new THREE.CapsuleGeometry(.0036, .036 - i * .002, 3, 6), lace, 0); m.position.set(0, SH.y + .034 + h * 1.0, z); m.rotation.set(.35, 0, Math.PI / 2); }
  const col = add(g, new THREE.TorusGeometry(.042, .0095, 10, 32), toon('#DDE5EC'), 1); col.rotation.x = Math.PI / 2 - .06; col.scale.set(.80, 1.12, .95); col.position.set(0, .0025, -.020); const tg = add(g, new THREE.SphereGeometry(.03, 18, 14), toon('#E8EEF3'), 1); tg.scale.set(.80, 1.0, .24); tg.position.set(0, .004, .036); tg.rotation.x = -.55;
  const ins = add(g, new THREE.SphereGeometry(.040, 20, 10), toon('#24384C'), 0); ins.scale.set(.80, .10, 1.10); ins.position.set(0, -.001, -.020); 
  const tab = add(g, new THREE.SphereGeometry(.016, 12, 10), toon(AC), 1); tab.scale.set(1.1, 1.5, .6); tab.position.set(0, -.002, -.070);
  parts.forEach(x => x.dyn = 1); g.base = parts.map(x => x.attributes.position.array.slice()); g.parts = parts;
  g.bend = b => { if (Math.abs(b - (g.lb || 0)) < .004) return; g.lb = b; const z0 = .118, y0 = SH.y; parts.forEach((x, k) => { const s = g.base[k], d = x.attributes.position.array; for (let i = 0; i < s.length; i += 3) { const z = s[i + 2], y = s[i + 1]; if (z < z0 - .03) { d[i + 1] = y; d[i + 2] = z; continue; } const a = b * sst((z - z0 + .03) / .06), dz = z - z0, dy = y - y0, c = Math.cos(a), n = Math.sin(a); d[i + 1] = y0 + dy * c + dz * n; d[i + 2] = z0 + dz * c - dy * n; } x.ver = (x.ver || 0) + 1; }); };
  return g;
}
// ---------- raquete ----------
function makeRacket(par) {
  const g = new THREE.Group(); par.add(g); const N = 12, M = 72, W_ = .134, H_ = .176, C_ = .505, white = toon('#fff'), lim = toon(AC);
  const ell = (a0, a1, n, mat, r) => { const pts = []; for (let i = 0; i <= n; i++) { const a = mixn(a0, a1, i / n); pts.push(new V3(Math.sin(a) * W_, C_ - Math.cos(a) * H_, 0)); } const m = add(g, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), n, r, 10), mat, 1); return m; };
  ell(-.62 * Math.PI, .62 * Math.PI, 40, white, .0115); ell(.62 * Math.PI, 1.38 * Math.PI, 26, lim, .0122);
  for (const s of [-1, 1]) add(g, new THREE.TubeGeometry(new THREE.CatmullRomCurve3([new V3(s * .010, .12, 0), new V3(s * .022, .20, 0), new V3(s * .062, .30, 0), new V3(s * .098, .385, 0)]), 16, .0098, 8), white, 1);
  add(g, new THREE.CylinderGeometry(.0165, .0185, .225, 14), toon(COL.dark), 1).position.y = .015; add(g, new THREE.CylinderGeometry(.0215, .0215, .014, 14), toon('#fff'), 1).position.y = -.10; add(g, new THREE.CylinderGeometry(.018, .018, .010, 14), lim, 0).position.y = .125;
  const c = document.createElement('canvas'); c.width = c.height = 512; const x = c.getContext('2d'); x.strokeStyle = 'rgba(255,255,255,.95)'; x.lineWidth = 5; for (let i = 0; i < 17; i++) { const p = 16 + i * 30; x.beginPath(); x.moveTo(p, 0); x.lineTo(p, 512); x.moveTo(0, p); x.lineTo(512, p); x.stroke(); } const t = new THREE.CanvasTexture(c); t.anisotropy = 8;
  const st = new THREE.Mesh(new THREE.CircleGeometry(1, 40), new THREE.MeshBasicMaterial({ map: t, transparent: true, side: THREE.DoubleSide, depthWrite: false })); st.scale.set(W_, H_, 1); st.position.y = C_; g.add(st); return g;
}
// ---------- cabeça ----------
function santaHat(par, M) { // gorro: aba branca, cone que dobra para o lado e pompom (usado só com S.natal)
  const g = new THREE.Group(); par.add(g); g.visible = false; const red = toon('#D7263D', { side: THREE.DoubleSide }), wh = toon('#FFFFFF');
  const C = [[0, .018, -.004, .1235], [0, .050, -.005, .1245], [0, .080, -.008, .117], [.004, .108, -.013, .102], [.013, .136, -.020, .083], [.030, .158, -.028, .064], [.056, .170, -.036, .048], [.086, .167, -.042, .036], [.110, .150, -.046, .027], [.124, .127, -.047, .019]], P = C.map(c => new V3(c[0], c[1], c[2])), cv_ = new THREE.CatmullRomCurve3(P), N = 22, L = new Loft(g, N, 26, red, 1), R = []; let X = new V3(0, 0, 1);
  for (let i = 0; i < N; i++) { const u = i / (N - 1), t = cv_.getTangent(u); X = X.clone().addScaledVector(t, -X.dot(t)).normalize(); const q = u * (C.length - 1), k = Math.min(C.length - 2, Math.floor(q)), r = mixn(C[k][3], C[k + 1][3], q - k); R.push({ c: cv_.getPoint(u), x: X, z: t.clone().cross(X), rx: r * 1.03, rz: r * .965, p: 1 }); } L.set(R);
  const b = add(g, new THREE.TorusGeometry(.1215, .0195, 14, 48), wh, 1); b.rotation.x = Math.PI / 2; b.scale.set(.965, 1.03, 1.15); b.position.set(0, .030, -.004); const pm = add(g, new THREE.SphereGeometry(.030, 18, 14), wh, 1); pm.position.set(.129, .108, -.048); g.rotation.x = -.10; return g; }
function makeHead(par, K) {
  const g = new THREE.Group(); par.add(g); const k = new THREE.Group(); g.add(k); k.position.set(0, .112, .012); k.scale.setScalar(K.head); const M = K.male;
  const sk = new THREE.SphereGeometry(.105, 72, 56), P = sk.attributes.position; for (let i = 0; i < P.count; i++) { let x = P.getX(i) / .105, y = P.getY(i) / .105, z = P.getZ(i) / .105; const d = cl(-y); x *= (M ? .93 : .90) * (1 - (M ? .17 : .30) * Math.pow(d, M ? 2.2 : 1.5)); z = z * (z > 0 ? .96 : 1.02) * (1 - .10 * d) + (M ? .13 : .10) * d; y *= y < 0 ? (M ? 1.17 : 1.12) : 1.02; P.setXYZ(i, x * .105, y * .105, z * .105); } sk.computeVertexNormals(); add(k, sk, toon(K.skin), 1);
  const hair = toon(K.hair);
  if (!M) { const hr = new THREE.SphereGeometry(.112, 36, 28), Hp = hr.attributes.position; for (let i = 0; i < Hp.count; i++) { let x = Hp.getX(i), y = Hp.getY(i), z = Hp.getZ(i); const f = sst((z - .012) / .03) * sst((.062 - y) / .02), low = sst((-.035 - y) / .05); const s = 1 - .16 * f - .20 * low; Hp.setXYZ(i, x * .95 * s, y * 1.0, z * 1.04 * s - .004); } hr.computeVertexNormals(); add(k, hr, hair, 1); }
  else { // cabelo curto com topete, costeleta e barba rente
    const hr = new THREE.SphereGeometry(.112, 44, 34), Hp = hr.attributes.position; for (let i = 0; i < Hp.count; i++) { let x = Hp.getX(i), y = Hp.getY(i), z = Hp.getZ(i); const u = x / .112, v = y / .112, w = z / .112; const face = sst((w - .10) / .26) * sst((.60 - v) / .14), low = sst((mixn(-.18, -.46, sst((.10 - w) / .35)) - v) / .20), top = sst((v - .42) / .4); const wav = 1 + top * (.055 + .030 * Math.sin(u * 13 + w * 3) + .05 * sst((w - .1) / .5)); const s = (1 - .17 * face) * (1 - .21 * low) * wav; Hp.setXYZ(i, x * .965 * s, y * (1.0 + .10 * top) * (low ? 1 : 1), z * 1.03 * s - .004); } hr.computeVertexNormals(); add(k, hr, hair, 1);
    const bd = new THREE.SphereGeometry(.1068, 132, 100), Bp = bd.attributes.position; for (let i = 0; i < Bp.count; i++) { let x = Bp.getX(i) / .1068, y = Bp.getY(i) / .1068, z = Bp.getZ(i) / .1068; const d = cl(-y), side = Math.abs(x), edge = sst((-.30 - .34 * sst((side - .45) / .4) * -1 - y) / .10) , mouth = 1 - sst((.34 - Math.hypot(x * 1.15, (y + .52) * 1.55)) / .06) * (z > 0 ? 1 : 0), back = sst((z + .12) / .16); const on = edge * mouth * back; x *= .93 * (1 - .17 * Math.pow(d, 2.2)); z = z * (z > 0 ? .96 : 1.02) * (1 - .10 * d) + .13 * d; y *= y < 0 ? 1.17 : 1.02; const q = .1068 * mixn(.955, 1.0, on); Bp.setXYZ(i, x * q, y * q, z * q); } bd.computeVertexNormals(); add(k, bd, toon(K.beard), 0); }
  for (const s of [-1, 1]) { const e = add(k, new THREE.SphereGeometry(.018, 14, 12), toon(K.skin), 1); e.scale.set(.55, 1.15, .85); e.position.set(s * (M ? .100 : .098), -.012, -.002);
    if (!M) { const lk = add(k, new THREE.CapsuleGeometry(.009, .035, 4, 8), hair, 0); lk.position.set(s * .092, .012, .032); lk.rotation.set(.15, 0, s * .1); } }
  const eye = new THREE.MeshBasicMaterial({ color: '#0A1826' }), wh = new THREE.MeshBasicMaterial({ color: '#fff' }), brow = new THREE.MeshBasicMaterial({ color: K.hair }); g.eyes = []; g.brows = [];
  for (const s of [-1, 1]) { const e = new THREE.Group(); e.position.set(s * .036, -.006, M ? .0945 : .0935); e.rotation.y = s * .36; k.add(e); const a = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 14), eye); a.scale.set(.0108, M ? .0150 : .0165, .006); e.add(a); const h = new THREE.Mesh(new THREE.SphereGeometry(.0042, 10, 8), wh); h.position.set(.003, .0065, .0052); e.add(h); g.eyes.push(e);
    const b = new THREE.Mesh(new THREE.CapsuleGeometry(M ? .0046 : .0034, M ? .024 : .022, 4, 8), brow); b.position.set(s * .038, .0245, .0965); b.rotation.set(0, s * .36, Math.PI / 2 + s * -.16); b.sd = s; k.add(b); g.brows.push(b); }
  const no = new THREE.SphereGeometry(.0115, 14, 12); const n = add(k, no, toon(K.nose), 0); n.scale.set(M ? 1.0 : .85, M ? 1.1 : .95, M ? 1.05 : .9); n.position.set(0, -.026, .1045);
  const mo = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([-1, -.5, 0, .5, 1].map(u => new V3(u * .021, -.0555 + .0065 * u * u, .1005 - .006 * u * u))), 16, .0026, 8), eye); mo.position.z = M ? .0045 : 0; k.add(mo); g.mouth = mo;
  const op = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), new THREE.MeshBasicMaterial({ color: '#5A1F1B' })); op.position.set(0, -.0555, M ? .1000 : .0960); op.visible = false; k.add(op); g.open = op;
  if (M) { // faixa de cabeça
    const hb = add(k, new THREE.TorusGeometry(.1015, .0062, 12, 56), toon(AC), 1); hb.rotation.x = Math.PI / 2 - .10; hb.scale.set(.965, 1.05, 2.3); hb.position.set(0, .044, -.001); { const q = hb.geometry.attributes.position; for (let i = 0; i < q.count; i++) { const f = sst(q.getY(i) / .07 + .15) * sst(1.25 - Math.abs(q.getX(i)) / .085); q.setXYZ(i, q.getX(i) * (1 - .02 * f), q.getY(i) * (1 - .075 * f), q.getZ(i)); } hb.geometry.computeVertexNormals(); } g.std = [hb]; g.nat = santaHat(k, 1); return g; }
  const cp = new THREE.Group(); k.add(cp); cp.position.y = .036; cp.rotation.x = -.16; const dome = new THREE.SphereGeometry(.1165, 36, 18, 0, Math.PI * 2, 0, Math.PI * .5), dp = dome.attributes.position; for (let i = 0; i < dp.count; i++) dp.setXYZ(i, dp.getX(i) * .93, dp.getY(i) * .80, dp.getZ(i) * 1.03); dome.computeVertexNormals(); add(cp, dome, toon('#fff', { side: THREE.DoubleSide }), 1);
  const bd = add(cp, new THREE.TorusGeometry(.1130, .0075, 10, 44), toon(AC), 1); bd.rotation.x = Math.PI / 2; bd.scale.set(.94, 1.04, 1.5);
  add(cp, new THREE.SphereGeometry(.008, 10, 8), toon(AC), 1).position.y = .094;
  { const A = 28, B = 10, V = [], I = []; for (const lay of [0, 1]) for (let i = 0; i <= A; i++) for (let j = 0; j <= B; j++) { const a = mixn(-1.08, 1.08, i / A), r = j / B, ex = .066 * Math.pow(Math.cos(a * .92), .8), rx = .107 + ex * r * .55, rz = .115 + ex * r; V.push(Math.sin(a) * rx, -.002 - .010 * r * r - .022 * Math.pow(Math.sin(a), 2) * (.3 + r * .7) - lay * .006, Math.cos(a) * rz); }
    const q = (A + 1) * (B + 1); for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { const a = i * (B + 1) + j, b = a + 1, c = a + B + 1, d = c + 1; I.push(a, b, c, b, d, c, a + q, c + q, b + q, b + q, c + q, d + q); } for (let i = 0; i < A; i++) { const a = i * (B + 1) + B, c = a + B + 1; I.push(a, a + q, c, c, a + q, c + q); }
    const vg = new THREE.BufferGeometry(); vg.setAttribute('position', new THREE.Float32BufferAttribute(V, 3)); vg.setIndex(I); vg.computeVertexNormals(); add(cp, vg, toon(AC, { side: THREE.DoubleSide }), 1); }
  g.std = [cp]; g.nat = santaHat(k, 0); return g;
}
function makeHand(par, grip, skin = COL.skin, sc = 1) {
  const g = new THREE.Group(); par.add(g); g.scale.setScalar(sc); const m = toon(skin), pl = add(g, new THREE.SphereGeometry(.034, 18, 14), m, 1); // eixo x: dedos
  if (grip) { pl.scale.set(1.15, 1.0, 1.05); for (let i = 0; i < 4; i++) { const f = add(g, new THREE.CapsuleGeometry(.0105, .022, 4, 8), m, 1); f.position.set(.030, -.004, -.030 + i * .019); f.rotation.set(0, 0, .25); } const th = add(g, new THREE.CapsuleGeometry(.0105, .026, 4, 8), m, 1); th.position.set(.012, .026, .030); th.rotation.set(1.2, 0, .5); }
  else { pl.scale.set(1.15, .62, 1.05); for (let i = 0; i < 4; i++) { const f = add(g, new THREE.CapsuleGeometry(.0088, .030 + (i % 3 ? .007 : 0), 4, 8), m, 1); f.position.set(.050 + (i % 3 ? .004 : 0), -.006, -.026 + i * .0175); f.rotation.set(0, (1.5 - i) * -.08, Math.PI / 2 - .35); } const th = add(g, new THREE.CapsuleGeometry(.0095, .026, 4, 8), m, 1); th.position.set(.022, -.004, .036); th.rotation.set(.75, .3, Math.PI / 2 - .3); }
  return g;
}
// ---------- personagem ----------
const KF0 = { male: 0, skin: '#C07E50', nose: '#B06F44', hair: '#2A1A14', shirt: '#DAFF01', hem: '#A9C800', short: '#1D4468', shoe: AC, head: 1.14, lr: 1, ar: 1, hand: 1, slen: 0,
  TR: [[.0, .050, .045], [.03, .110, .092], [.09, .146, .118], [.14, .148, .116], [.20, .132, .102], [.25, .116, .090], [.31, .121, .094], [.38, .138, .104], [.44, .146, .104], [.49, .138, .094], [.525, .108, .078], [.555, .070, .062], [.572, .052, .052]] };
const KM0 = { male: 1, skin: '#DDA57A', nose: '#CE936A', hair: '#1B1412', beard: '#5B4034', shirt: '#F6F8FA', hem: AC, short: '#1D4468', shoe: '#1D4468', head: 1.13, lr: 1.13, ar: 1.24, hand: 1.13, slen: .10, stripe: 1,
  TR: [[.0, .052, .050], [.03, .108, .096], [.09, .140, .118], [.14, .143, .118], [.20, .138, .110], [.25, .136, .106], [.31, .144, .110], [.38, .162, .118], [.45, .176, .120], [.505, .166, .108], [.55, .126, .088], [.59, .078, .068], [.612, .058, .058]] };
class Player {
  constructor(K) {
    AC = K.acc || LIME; this.K = K; const g = this.g = new THREE.Group(); scene.add(g); const sk = toon(K.skin), sh = toon(K.shirt, { side: THREE.DoubleSide }), so = toon(K.short, { side: THREE.DoubleSide }), wt = toon('#fff', { side: THREE.DoubleSide }), lm = toon(AC), hm = toon(K.hem);
    this.leg = [0, 1].map(() => new Loft(g, 34, 18, sk)); this.arm = [0, 1].map(() => new Loft(g, 30, 16, sk)); this.neck = new Loft(g, 6, 16, sk, 1); this.shirt = new Loft(g, 24, 28, sh); this.short = new Loft(g, 14, 28, so); this.band = new Loft(g, 4, 28, K.male ? lm : lm, 0);
    this.slv = [0, 1].map(() => new Loft(g, 27, 22, sh)); this.slb = [0, 1].map(() => new Loft(g, 4, 18, hm, 0)); this.sho = [0, 1].map(() => new Loft(g, 13, 20, so)); this.shb = K.male ? [0, 1].map(() => new Loft(g, 4, 20, lm, 0)) : null; this.sock = K.bare && !K.pe ? [] : [0, 1].map(() => new Loft(g, 7, 16, K.pe ? toon(K.peC) : wt)); this.col = new Loft(g, 4, 18, K.male ? lm : wt, 0); if (K.nu) { for (const q of [...this.slb, this.col, this.band]) q.mesh.visible = false; for (const q of this.slv) q.mesh.line = 1; }
    if (K.stripe) { this.st1 = new Loft(g, 4, 28, toon(COL.short), 0); this.st2 = new Loft(g, 4, 28, lm, 0); }
    this.wb = new Loft(g, 6, 16, K.male ? lm : wt); if (!K.male) { this.hairM = new Loft(g, 24, 14, toon(K.hair)); this.tie = add(g, new THREE.TorusGeometry(.021, .009, 8, 18), lm, 1); }
    this.shoe = [1, -1].map(m => K.bare ? makeFoot(g, m, K.skin, K.pe, K.peC) : makeShoe(g, m, K.shoe)); this.head = makeHead(g, K); this.hL = makeHand(g, 0, K.skin, K.hand); this.hR = makeHand(g, 1, K.skin, K.hand); this.hLg = makeHand(g, 1, K.skin, K.hand); this.hLg.scale.y *= -1; this.hRo = makeHand(g, 0, K.skin, K.hand); this.hRo.scale.z *= -1; this.rk = K.pad ? makePaddle(g, K.pad) : makeRacket(g, K.rk);
    // a mão espelhada inverte as faces: material próprio
    for (const h of [this.hLg, this.hRo]) h.traverse(m => { if (m.isMesh) { m.material = { ...m.material, dbl: true }; } });
  }
  pose(f, blink) {
    const o = {}, K = this.K; for (const k in f) if (f[k].length === 3) o[k] = v3(f[k]); else if (f[k].length === 4) o[k] = q4(f[k]);
    const qp = o.qp, qw = o.qw, qc = o.qc, X = new V3(1, 0, 0), Zv = new V3(0, 0, 1), left = f.rl[0] > .5, hs = o.hs || new V3(), hem = [o.hl || hs, o.hr || hs];
    ['L', 'R'].forEach((s, i) => {
      const H = o['hip' + s], Kn = o['kn' + s], A = o['an' + s], pt = path3(H, Kn, A, .075), ref = Kn.clone().sub(H.clone().add(A).multiplyScalar(.5)); const fw = Zv.clone().applyQuaternion(o['fq' + s]); if (ref.length() < .05) ref.addScaledVector(fw, .06);
      const ins_ = q => mixn(.80, 1, sst((q - .36 - K.slen) / .12)); this.leg[i].set(ringsOn(pt, capped(sample(LEG, 28, .06, 2).map(q => [q[0], q[1] * ins_(q[0]) * mixn(K.lr, 1, cl(q[0] - 1.6) * 2.5), q[2] * ins_(q[0]) * mixn(K.lr, 1, cl(q[0] - 1.6) * 2.5), q[3]])), ref)); if (this.sock.length) this.sock[i].set(ringsOn(pt, [[1.79, .034], [1.79, .0415, .041], [1.81, .043, .0425], [1.835, .0425, .042], [1.86, .040, .0395], [2.0, .041, .040], [2.03, .03]].map(q => [q[0], q[1], q[2] || q[1], 0]), ref));
      const e = K.slen, sw = [[-.10, .02], [-.08, .055], [-.01, .086], [.09, .105], [.2, .108], [.32, .107], [.42 + e, .1065], [.50 + e, .107], [.53 + e, .1075], [.55 + e, .107], [.553 + e, .100], [.54 + e, .092], [.5 + e, .088]], hv = hem[i]; const lag = (R_, a = .05, b = .55) => R_.map(q => { const w = sst((q._s - a) / (b - a)); q.c.addScaledVector(hv, w); return q; });
      const tag = (S, R_) => R_.map((q, k) => { q._s = S[k][0]; return q; }); this.sho[i].set(lag(tag(sw, ringsOn(pt, sw.map(q => [q[0], q[1] * mixn(1, 1.03, K.male), q[1] * .98 * mixn(1, 1.04, K.male), .003]), ref)))); if (this.shb) { const b = [[.485 + e, .1098], [.49 + e, .1105], [.515 + e, .1110], [.52 + e, .1100]]; this.shb[i].set(lag(tag(b, ringsOn(pt, b.map(q => [q[0], q[1] * 1.03, q[1] * 1.02, .003]), ref)))); }
      const S = this.shoe[i]; S.position.copy(A); S.quaternion.copy(o['fq' + s]); S.bend(f['bd' + s][0]);
      const Sh = o['sh' + s], E = o['el' + s], W = o['wr' + s], pa = path3(Sh, E, W, .055), ra = E.clone().sub(Sh.clone().add(W).multiplyScalar(.5)); if (ra.length() < .03) ra.add(new V3(0, 0, -.03).applyQuaternion(qc)); this.arm[i].set(ringsOn(pa, capped(sample(ARM, 24, .30, 2).map(q => [q[0], q[1] * mixn(K.ar, 1.08, cl(q[0] - 1.5) * 2 * (K.male ? 1 : 0)), q[2] * mixn(K.ar, 1.08, cl(q[0] - 1.5) * 2 * (K.male ? 1 : 0)), q[3]])), ra));
      const wd = K.male ? 1.13 : 1, inn = o.neck.clone().add(new V3(i ? -.045 : .045, K.male ? -.072 : -.062, -.002).applyQuaternion(qc)), ps = path3(inn, Sh, E, .085), rs = new V3(0, 0, 1).applyQuaternion(qc), sl = K.male ? .06 : 0; this.slv[i].set(ringsOn(ps, [...sample(K.nu ? [[.05, .030], [.30, .049], [.55, .0555], [.80, .0565], [1.0, .0555], [1.15, .0535], [1.30, .0515], [1.42, .0500], [1.55 + sl, .0480]] : [[.05, .030], [.30, .049], [.55, .0555], [.80, .0565], [1.0, .056], [1.15, .0565], [1.30, .058], [1.42, .0595], [1.55 + sl, .061]], 23, .05, 1.55 + sl), ...(K.nu ? [[1.553 + sl, .044], [1.552 + sl, .040], [1.54 + sl, .036], [1.5 + sl, .034]] : [[1.553 + sl, .058], [1.552 + sl, .053], [1.54 + sl, .048], [1.5 + sl, .046]])].map(q => [q[0], q[1] * wd, q[1] * wd, 0]), rs)); this.slb[i].set(ringsOn(ps, [[1.475 + sl, .0612], [1.48 + sl, .0620], [1.525 + sl, .0628], [1.53 + sl, .062]].map(q => [q[0], q[1] * wd, q[1] * wd, 0]), rs));
      if (i) this.wb.set(ringsOn(pa, [[1.70, .02], [1.70, .036], [1.73, .038], [1.88, .036], [1.91, .034], [1.91, .02]].map(q => [q[0], q[1] * (K.male ? 1.1 : 1), q[1] * (K.male ? 1.1 : 1), 0]), ra));
      const d = W.clone().sub(E).normalize(), hold = i ? !left : left, two = !i && !left && f.lg[0] > .5, grip = i ? this.hR : this.hLg, open = i ? this.hRo : this.hL; grip.visible = hold || two; open.visible = !grip.visible;
      if (grip.visible) { const ax = o.rkd.clone(), fx = d.clone().addScaledVector(ax, -d.dot(ax)); if (fx.length() < .2) fx.add(o.rkn); fx.normalize(); grip.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(fx, ax.clone().cross(fx), ax)); if (two) { const t = W.clone().addScaledVector(d, .055).sub(o.rk).dot(ax); grip.position.copy(o.rk).addScaledVector(ax, t).addScaledVector(d, -.012); } else grip.position.copy(o.rk).addScaledVector(d, -.012); }
      else { const y = new V3(0, 1, 0).applyQuaternion(o['hq' + s]); y.addScaledVector(d, -y.dot(d)).normalize(); const dd = d.clone(); open.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(dd, y, dd.clone().cross(y))); open.position.copy(W).addScaledVector(d, .035); }
    });
    const sB = K.male ? [0, .122, .270, .425, .612, .68] : [0, .12, .24, .385, .56, .63], sp = new THREE.CatmullRomCurve3([o.pel.clone().add(new V3(0, -.12, 0).applyQuaternion(qp)), o.pel, o.waist, o.chest, o.neck, o.headb], false, 'centripetal'), base = sB, u2 = s => { let i = 0; while (i < 4 && s > base[i + 1]) i++; return (i + (s - base[i]) / (base[i + 1] - base[i])) / 5; };
    const fr = s => { const q = qp.clone().slerp(qc, sst((s - .10) / .26)); const c = sp.getPoint(cl(u2(s))), t = sp.getTangent(cl(u2(s), .02, .98)), x = X.clone().applyQuaternion(q); x.addScaledVector(t, -x.dot(t)).normalize(); return { c, x, z: t.clone().cross(x) }; };
    const TR = K.TR, top = TR[TR.length - 1][0], ring = (s, dx = 0) => { const q = interp(TR, s), r = fr(s); return { ...r, rx: q[1] + dx, rz: q[2] + dx, p: .92 }; };
    this.short.set([.0, .012, .03, .05, .07, .09, .11, .13, .15, .17, .19, .205, .21, .21].map((s, i) => { const r = ring(s, i > 11 ? -.02 : .004); if (!i) r.rx = r.rz = .004; return r; }));
    const lagS = (r, s) => { r.c.addScaledVector(hs, sst((.33 - s) / .15)); return r; }, s0 = K.male ? .182 : .178, hemR = s => (K.male ? .012 : .013) * sst((.27 - s) / .09); this.shirt.set(Array.from({ length: 24 }, (_, i) => { if (i === 0) return lagS(ring(s0 + .022, -.02), s0); const s = mixn(s0, top, (i - 1) / 22); return lagS(ring(s, .005 + hemR(s)), s); })); this.band.set([s0 + .005, s0 + .007, s0 + .019, s0 + .021].map((s, i) => lagS(ring(s, [.0062, .0072, .0072, .0060][i] + hemR(s)), s)));
    if (this.st1) { this.st1.set([.375, .377, .423, .425].map((s, i) => ring(s, [.0058, .0068, .0068, .0058][i]))); this.st2.set([.428, .430, .443, .445].map((s, i) => ring(s, [.0058, .0068, .0068, .0058][i]))); }
    this.col.set([ring(top - .010, .008), ring(top - .006, .012), ring(top + .004, .009), ring(top + .006, .002)]);
    const nk = K.male ? 1.16 : 1, nd = o.headb.clone().sub(o.neck).normalize(), nx = X.clone().applyQuaternion(qc); nx.addScaledVector(nd, -nx.dot(nd)).normalize(); const nz_ = nd.clone().cross(nx); this.neck.set([-.05, -.02, 0, .03, .07, .11].map((d, i) => ({ c: o.neck.clone().addScaledVector(nd, d), x: nx, z: nz_, rx: [.062, .055, .049, .045, .044, .044][i] * nk, rz: [.058, .052, .048, .045, .045, .045][i] * nk })));
    const fa = f.fa || [0, 0, 1]; this.head.position.copy(o.headb); this.head.quaternion.copy(o.qh); this.head.eyes.forEach(e => e.scale.setScalar(fa[2]) && (e.scale.y = fa[2] * Math.max(.08, 1 - blink))); this.head.eyes.forEach(e => e.scale.set(1 + (fa[2] - 1) * .6, fa[2] * Math.max(.08, 1 - blink), 1)); this.head.brows.forEach(b => { b.position.y = .0245 + .010 * Math.max(0, fa[1]) - .004 * Math.max(0, -fa[1]); b.rotation.z = Math.PI / 2 + b.sd * (-.16 + .30 * Math.max(0, -fa[1])); }); const op = this.head.open; op.visible = fa[0] > .10; this.head.mouth.visible = !op.visible; op.scale.set(.0125 - .002 * fa[0], .003 + .015 * fa[0], .007);
    if (this.hairM) { const hp = []; for (let i = 0; i < f.hair.length; i += 3) hp.push(new V3(f.hair[i], f.hair[i + 1], f.hair[i + 2])); const hc = new THREE.CatmullRomCurve3(hp), HR = [[0, .016], [.08, .022], [.3, .040], [.55, .040], [.8, .026], [1, .003]]; let hx = X.clone().applyQuaternion(o.qh); const hr = [];
      for (let i = 0; i < 24; i++) { const u = i / 23, t = hc.getTangent(u); hx = hx.clone().addScaledVector(t, -hx.dot(t)).normalize(); const r = interp(HR, u)[1]; hr.push({ c: hc.getPoint(u), x: hx, z: t.clone().cross(hx), rx: r * 1.12, rz: r }); } this.hairM.set(hr); this.tie.position.copy(hc.getPoint(.07)); this.tie.quaternion.setFromUnitVectors(Zv, hc.getTangent(.07)); }
    const ry = o.rkd, rz = o.rkn, rx = ry.clone().cross(rz); this.rk.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(rx, ry, rz)); this.rk.position.copy(o.rk);
    this.o = o;
  }
}

// ---------- pé descalço ----------
function makeFoot(par, mir, skin, pe, peC) { // pe: undefined descalço, 'meia' ou 'sap' (sapatilha com sola)
  const g = new THREE.Group(); par.add(g); const m = toon(pe ? peC : skin, { side: THREE.DoubleSide }), pts = OUTPTS = OUTPTS || outline(72), parts = [], k = .88, y0 = SH.y - .004 + (pe === 'sap' ? .010 : 0), A = 34, B = 22, z0 = -.066 - (pe ? .003 : 0), z1 = pe ? .197 : .172, gd = pe === 'sap' ? 1.10 : pe ? 1.05 : 1;
  const hw = z => { let v = 0; for (const [x, zz] of pts) if (Math.abs(zz * k - .004 - z) < .012) v = Math.max(v, Math.abs(x)); return v * .80 * gd; };
  const Hh = [[0, .040], [.08, .074], [.22, .098], [.36, .092], [.52, .066], [.70, .044], [.88, .031], [1, .024]], P = [], ix = [];
  for (let i = 0; i <= A; i++) { const u = i / A, z = mixn(z0, z1, u), h = interp(Hh, u)[1], e = Math.sqrt(cl(u / .10) * (2 - cl(u / .10))), e2 = u > .93 ? Math.sqrt(cl(1 - Math.pow((u - .93) / .075, 2))) : 1, w = Math.max(.002, hw(cl(z, z0 + .012, z1 - .004)) * (e * .4 + .6) * (.55 + .45 * e2)), cx0 = .004 * mir * sst((u - .5) / .5); for (let j = 0; j < B; j++) { const a = j / B * Math.PI * 2, c = Math.cos(a), s = Math.sin(a), nar = u < .5 && s > 0 ? 1 - .34 * s * sst((.5 - u) / .2) : 1; P.push(cx0 - Math.sign(c) * Math.pow(Math.abs(c), .75) * w * nar * mir, y0 + .012 + (s > 0 ? Math.pow(s, .85) * (h - .012) : -Math.pow(-s, .5) * .012) * (.6 + .4 * Math.min(e, e2)), z); } }
  for (let i = 0; i < A; i++) for (let j = 0; j < B; j++) { const a = i * B + j, b = i * B + (j + 1) % B, c = a + B, d = b + B; mir > 0 ? ix.push(a, c, b, b, c, d) : ix.push(a, b, c, b, d, c); }
  const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setIndex(ix); ge.computeVertexNormals(); add(g, ge, m, 1); parts.push(ge);
  // dedos: do dedão (lado de dentro) ao mindinho
  if (pe === 'sap') { const lv = [[0, .02], [0, .86], [.004, .915], [.013, .925], [.0145, .87], [.0145, .02]], Q = [], jx = [], n = pts.length; for (const [y, q] of lv) for (const [x, zz] of pts) Q.push(x * q * mir, SH.y - .004 + y, .062 + (zz * k - .004 - .062) * (q > .03 ? q / .86 : 0)); for (let i = 0; i < lv.length - 1; i++) for (let j = 0; j < n; j++) { const a = i * n + j, b = i * n + (j + 1) % n, c = a + n, d = b + n; mir > 0 ? jx.push(a, b, c, b, d, c) : jx.push(a, c, b, b, c, d); } const e = new THREE.BufferGeometry(); e.setAttribute('position', new THREE.Float32BufferAttribute(Q, 3)); e.setIndex(jx); e.computeVertexNormals(); add(g, e, toon('#FF8A3D', { side: THREE.DoubleSide }), 1); parts.push(e); }
  if (!pe) [[-.0235, .183, .0150], [-.004, .186, .0112], [.0125, .181, .0104], [.0265, .172, .0098], [.038, .160, .0092]].forEach(([x, z, r]) => { const t = new THREE.SphereGeometry(1, 14, 12); t.scale(r * 1.02, r * .92, r * 1.55); t.translate(x * mir, y0 + r * .95, z); add(g, t, m, 1); parts.push(t); });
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
  Fbw: { ...KF0, acc: ORG, shirt: '#F8FAFC', hem: ORG, short: '#F3F6F9', bare: 1, pad: 'F' }, Mbw: { ...KM0, acc: ORG, hem: ORG, short: '#F3F6F9', bare: 1, pad: 'M' }, // de branco, para o réveillon (S.branco)
  Fbm: { ...KF0, acc: ORG, shirt: ORG, hem: '#D9661B', short: '#14365A', bare: 1, pad: 'F', pe: 'meia', peC: '#25384C' }, Mbm: { ...KM0, acc: ORG, hem: ORG, short: '#14365A', bare: 1, pad: 'M', pe: 'meia', peC: '#25384C' }, Fbs: { ...KF0, acc: ORG, shirt: ORG, hem: '#D9661B', short: '#14365A', bare: 1, pad: 'F', pe: 'sap', peC: '#1D6F8F' }, Mbs: { ...KM0, acc: ORG, hem: ORG, short: '#14365A', bare: 1, pad: 'M', pe: 'sap', peC: '#1D6F8F' }, Mbt: { ...KM0, acc: ORG, hem: ORG, short: '#14365A', pad: 'M', shoe: ORG }, // meia de areia, sapatilha e tênis de quadra na areia
  avo: { ...KM0, acc: ORG, hair: '#E3E8EC', beard: '#F2F4F6', shirt: '#4C9BD1', hem: '#2F7FB8', short: '#F2F5F8', bare: 1, pad: 'M', stripe: 0 }, neta: { ...KF0, acc: ORG, shirt: '#FFD166', hem: '#E2AA3A', short: '#14365A', bare: 1, pad: 'F', head: 1.42 }, // família (Natal)
  mina: { ...KF0, shirt: '#FF6B9A', hem: '#E04E80', short: '#14365A', head: 1.44 }, mino: { ...KM0, hair: '#5A3820', beard: '#DDA57A', shirt: '#5BC8FF', hem: '#2F9BD6', short: '#14365A', shoe: '#DAFF01', stripe: 0, head: 1.62, ar: .98, lr: .96 }, // crianças (guia das bolas)
  Mbn: { ...KM0, acc: ORG, shirt: '#DDA57A', hem: '#DDA57A', short: '#14365A', bare: 1, pad: 'M', stripe: 0, nu: 1 }, // sem camisa (guia do protetor, visto de costas)
  // adversários: mesmos avatares com outro uniforme
  Fx: { ...KF0, acc: '#FF6B6B', shirt: '#FF6B6B', hem: '#D84A4A', short: '#F2F5F8', shoe: '#FF6B6B' }, Mx: { ...KM0, acc: '#FF6B6B', shirt: '#33475B', hem: '#FF6B6B', short: '#1B2A3A', shoe: '#FF6B6B', stripe: 0 },
  Fy: { ...KF0, acc: '#36C2B4', shirt: '#36C2B4', hem: '#1F9A8E', short: '#F2F5F8', bare: 1, pad: 'M' }, My: { ...KM0, acc: '#36C2B4', shirt: '#36C2B4', hem: '#1F9A8E', short: '#F2F5F8', bare: 1, pad: 'M', stripe: 0 } };
