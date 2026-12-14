// Motor de motion graphics @raquetada.br — tudo é função do tempo t (determinístico, quadro a quadro)
const W = 1080, H = 1920;
const S = window.SPEC;
const ACC = S.acc, BG = '#0B2D49', WHITE = '#F4F6F8', MUTED = '#8FA3B6', CARD = '#12324F', CARDB = '#24476A';
const root = document.getElementById('root');

// ---------- utilidades ----------
const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, d) => clamp((t - a) / d);
const eo = k => 1 - Math.pow(1 - k, 3);             // easeOutCubic
const eio = k => k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
const back = k => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(k - 1, 3) + c1 * Math.pow(k - 1, 2); };
const elastic = k => k === 0 ? 0 : k === 1 ? 1 : Math.pow(2, -10 * k) * Math.sin((k * 10 - .75) * (2 * Math.PI / 3)) + 1;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
function rng(seed) { let s = seed >>> 0; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }

// marca *destaque*
function marks(s) { return esc(s).replace(/\*(.+?)\*/g, '<span style="color:' + ACC + '">$1</span>'); }

// texto cinético: palavras entram em sequência (sobe + desfoca)
function kin(text, t, t0, opt = {}) {
  const st = opt.stagger ?? .07, dur = opt.dur ?? .45, dy = opt.dy ?? 46;
  let i = 0;
  const parts = String(text).split(/(\*[^*]+\*)/).filter(Boolean);
  let html = '';
  for (const p of parts) {
    const accent = p.startsWith('*');
    const words = (accent ? p.slice(1, -1) : p).split(/(\s+)/);
    for (const w of words) {
      if (!w.trim()) { html += w; continue; }
      const k = eo(seg(t, t0 + i * st, dur));
      const blur = (1 - k) * 10;
      html += `<span style="display:inline-block;opacity:${k};transform:translateY(${(1 - k) * dy}px) scale(${lerp(1.18, 1, k)});filter:blur(${blur.toFixed(1)}px);${accent ? 'color:' + ACC : ''}">${esc(w)}</span>`;
      i++;
    }
  }
  return html;
}

// ---------- câmera e quadra em perspectiva ----------
function camera(L, Wd, push, yaw) {
  const c = [Wd / 2 + yaw, -L * .10 - push, L * 1.25];
  const tg = [Wd / 2, L * .50, 0];
  let f = [tg[0] - c[0], tg[1] - c[1], tg[2] - c[2]]; const n = Math.hypot(...f); f = f.map(v => v / n);
  let r = [f[1] * 1 - f[2] * 0, f[2] * 0 - f[0] * 1, 0]; const rn = Math.hypot(...r); r = r.map(v => v / rn);
  const u = [r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0]];
  return (x, y, z = 0) => {
    const d = [x - c[0], y - c[1], z - c[2]];
    const zc = d[0] * f[0] + d[1] * f[1] + d[2] * f[2];
    return [(d[0] * r[0] + d[1] * r[1] + d[2] * r[2]) / zc, -(d[0] * u[0] + d[1] * u[1] + d[2] * u[2]) / zc, zc];
  };
}
const COURTS = {
  bt: { L: 16, W: 8, net: 8, nh: 1.7 },
  tenis: { L: 23.77, W: 10.97, net: 11.885, nh: 1.0 },
};
function courtProj(sport, box, push, yaw) {
  const C = COURTS[sport];
  const base = camera(C.L, C.W, 0, 0);
  const pts = [[-.7, -.7, 0], [C.W + .7, -.7, 0], [-.7, C.L + .7, 0], [C.W + .7, C.L + .7, 0], [-.6, C.net, C.nh + .3]];
  const P = pts.map(p => base(...p));
  const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
  const bw = Math.max(...xs) - Math.min(...xs), bh = Math.max(...ys) - Math.min(...ys);
  const sc = Math.min(box.w / bw, box.h / bh);
  const ox = box.x + box.w / 2 - sc * (Math.max(...xs) + Math.min(...xs)) / 2;
  const oy = box.y + box.h / 2 - sc * (Math.max(...ys) + Math.min(...ys)) / 2;
  const cam = camera(C.L, C.W, push, yaw);
  const pr = (x, y, z = 0) => { const p = cam(x, y, z); return [ox + sc * p[0], oy + sc * p[1], p[2], sc / p[2]]; };
  pr.C = C; return pr;
}
function line(pr, a, b, k, sw, col, op = 1) {
  const p0 = pr(...a), p1 = pr(a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, (a[2] || 0) + ((b[2] || 0) - (a[2] || 0)) * k);
  return `<line x1="${p0[0].toFixed(1)}" y1="${p0[1].toFixed(1)}" x2="${p1[0].toFixed(1)}" y2="${p1[1].toFixed(1)}" stroke="${col}" stroke-width="${sw}" stroke-linecap="round" opacity="${op}"/>`;
}
function poly(pr, pts, fill, op, stroke = 'none', sw = 0, dash = '') {
  const d = pts.map(p => pr(...p)).map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ');
  return `<polygon points="${d}" fill="${fill}" fill-opacity="${op}" stroke="${stroke}" stroke-width="${sw}" ${dash ? 'stroke-dasharray="' + dash + '"' : ''}/>`;
}
function drawCourt(sport, pr, k, op = 1) {
  const C = pr.C; let s = '';
  // piso
  const surf = sport === 'bt' ? '#C9A46A' : '#1C5A86';
  s += poly(pr, [[-1.2, -1.2], [C.W + 1.2, -1.2], [C.W + 1.2, C.L + 1.2], [-1.2, C.L + 1.2]], surf, (sport === 'bt' ? .16 : .35) * op * eo(k));
  s += poly(pr, [[0, 0], [C.W, 0], [C.W, C.L], [0, C.L]], sport === 'bt' ? '#D8B57A' : '#2470A6', (sport === 'bt' ? .2 : .42) * op * eo(k));
  const L = [];
  L.push([[0, 0], [C.W, 0]], [[C.W, 0], [C.W, C.L]], [[C.W, C.L], [0, C.L]], [[0, C.L], [0, 0]]);
  if (sport === 'tenis') {
    const a = 1.37, sl = 5.485;
    L.push([[a, 0], [a, C.L]], [[C.W - a, 0], [C.W - a, C.L]], [[a, sl], [C.W - a, sl]], [[a, C.L - sl], [C.W - a, C.L - sl]],
      [[C.W / 2, sl], [C.W / 2, C.L - sl]], [[C.W / 2, 0], [C.W / 2, .3]], [[C.W / 2, C.L], [C.W / 2, C.L - .3]]);
  }
  L.forEach((l, i) => { const kk = eo(clamp(k * 1.6 - i * .05)); if (kk > 0) s += line(pr, [...l[0], 0], [...l[1], 0], kk, 4, WHITE, .92 * op); });
  // rede
  const nk = eo(seg(k, .35, .65));
  if (nk > 0) {
    const n = C.net, h = C.nh;
    s += poly(pr, [[-.5, n, 0], [C.W + .5, n, 0], [C.W + .5, n, h * nk], [-.5, n, h * nk]].map(p => p), WHITE, .13 * op);
    for (let x = 0; x <= C.W + .01; x += C.W / 14) s += line(pr, [x, n, 0], [x, n, h * nk], 1, 1.2, WHITE, .35 * op);
    s += line(pr, [-.5, n, h * nk], [C.W + .5, n, h * nk], 1, 5, WHITE, op);
    s += line(pr, [-.5, n, 0], [-.5, n, h * nk], 1, 5, WHITE, op) + line(pr, [C.W + .5, n, 0], [C.W + .5, n, h * nk], 1, 5, WHITE, op);
  }
  return s;
}
function player(pr, x, y, kind, k, label) {
  if (k <= 0) return '';
  const b = pr(x, y, 0), top = pr(x, y, 1.75 * back(k));
  const r = Math.max(14, .42 * b[3] * 1);
  const col = kind === 'op' ? WHITE : ACC, op = kind === 'mate' ? .62 : 1;
  let s = `<ellipse cx="${b[0]}" cy="${b[1]}" rx="${r * 1.25}" ry="${r * .45}" fill="#000" opacity="${.35 * k}"/>`;
  const bw = Math.max(16, .36 * b[3]);
  if (kind === 'op') {
    s += `<line x1="${b[0]}" y1="${b[1]}" x2="${top[0]}" y2="${top[1] + bw}" stroke="${WHITE}" stroke-width="${bw}" stroke-linecap="round" opacity="${k}"/>`;
    s += `<line x1="${b[0]}" y1="${b[1]}" x2="${top[0]}" y2="${top[1] + bw}" stroke="${BG}" stroke-width="${bw - 9}" stroke-linecap="round" opacity="${k}"/>`;
    s += `<circle cx="${top[0]}" cy="${top[1]}" r="${bw * .62}" fill="${BG}" stroke="${WHITE}" stroke-width="4.5" opacity="${k}"/>`;
  } else {
    s += `<line x1="${b[0]}" y1="${b[1]}" x2="${top[0]}" y2="${top[1] + bw}" stroke="${col}" stroke-width="${bw}" stroke-linecap="round" opacity="${op * k}"/>`;
    s += `<circle cx="${top[0]}" cy="${top[1]}" r="${bw * .62}" fill="${col}" opacity="${op * k}"/>`;
  }
  if (label) s += `<text x="${top[0]}" y="${top[1] - bw - 10}" text-anchor="middle" font-family="M" font-weight="800" font-size="24" letter-spacing="2" fill="${col}" opacity="${k}">${esc(label)}</text>`;
  return s;
}
function ballGlyph(x, y, r, rot, op = 1) {
  return `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${rot.toFixed(0)})" opacity="${op}"><circle r="${r}" fill="${ACC}"/>
  <path d="M${-r * .72} ${-r * .62} C${-r * .2} ${-r * .3} ${-r * .2} ${r * .3} ${-r * .72} ${r * .62}" stroke="${BG}" stroke-width="${r * .16}" fill="none" stroke-linecap="round"/>
  <path d="M${r * .72} ${-r * .62} C${r * .2} ${-r * .3} ${r * .2} ${r * .3} ${r * .72} ${r * .62}" stroke="${BG}" stroke-width="${r * .16}" fill="none" stroke-linecap="round"/></g>`;
}
function ballAt(a, s) {  // a: ação de bola; s: 0..1
  const [x0, y0] = a.ball[0], [x1, y1] = a.ball[1];
  const h = a.h ?? 1.2, z0 = a.z0 ?? 1.0, z1 = .12;
  return [lerp(x0, x1, s), lerp(y0, y1, s), lerp(z0, z1, s) + 4 * h * s * (1 - s)];
}

// ---------- HUD fixo ----------
function hud(t) {
  const tot = S.total;
  let s = `<img src="${S.logo}" style="position:absolute;left:64px;top:74px;width:96px;opacity:.95">`;
  s += `<div style="position:absolute;left:190px;right:64px;top:110px;height:6px;border-radius:3px;background:#1B4266"><div style="height:6px;border-radius:3px;width:${(100 * clamp(t / tot)).toFixed(2)}%;background:${ACC}"></div></div>`;
  s += `<div style="position:absolute;left:0;right:0;top:1650px;text-align:center;font:800 26px M;letter-spacing:3px;color:${WHITE};opacity:.85">RAQUETADA<span style="color:${ACC}">.BR</span></div>`;
  return s;
}

// ---------- cenas ----------
const SC = {};

SC.hook = (sc, t) => {
  const pr = courtProj(S.sport, { x: 40, y: 760, w: 1000, h: 1100 }, t * 1.2, Math.sin(t * .6) * 1.0);
  let bgc = `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0;opacity:.32">${drawCourt(S.sport, pr, seg(t, 0, 1.4))}</svg>`;
  // bola atravessa a tela e "revela" o título
  const bk = eio(seg(t, .15, .85));
  const bx = lerp(-160, 1240, bk), by = 560 + Math.sin(bk * Math.PI) * -90;
  let speed = '';
  if (bk > 0 && bk < 1) for (let i = 1; i <= 4; i++) speed += `<line x1="${bx - 70 - i * 46}" y1="${by - 30 + i * 16}" x2="${bx - 30 - i * 30}" y2="${by - 30 + i * 16}" stroke="${ACC}" stroke-width="${12 - i * 2}" stroke-linecap="round" opacity="${.9 - i * .18}"/>`;
  const ball = `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${speed}${bk > 0 && bk < 1 ? ballGlyph(bx, by, 46, bk * 900) : ''}</svg>`;
  const rev = clamp((bx - 40) / 1000);
  const kk = eo(seg(t, .1, .5));
  let title = '';
  sc.title.forEach((ln, i) => {
    const li = clamp(rev * 1.15 - i * .12);
    const sx = lerp(1.25, 1, eo(seg(t, .3 + i * .12, .55)));
    title += `<div style="clip-path:inset(-20% ${(100 - li * 100).toFixed(1)}% -20% -5%);transform:scale(${sx});transform-origin:left center;white-space:nowrap">${marks(ln)}</div>`;
  });
  const fsz = sc.fs || 118;
  const pk = back(seg(t, 1.25, .5));
  const breathe = 1 + .02 * Math.sin(t * 2.2);
  return bgc + ball + `
  <div style="position:absolute;left:72px;top:300px;font:800 32px M;letter-spacing:7px;color:${ACC};opacity:${kk};transform:translateX(${(1 - kk) * -40}px)">${esc(sc.kicker)}</div>
  <div style="position:absolute;left:66px;top:370px;font:900 ${fsz}px/1.0 M;letter-spacing:-2px;text-transform:uppercase;transform:scale(${breathe});transform-origin:left top">${title}</div>
  <div style="position:absolute;left:72px;top:${370 + sc.title.length * fsz * 1.02 + 46}px;opacity:${clamp(pk)};transform:scale(${pk})">
    <span style="display:inline-block;padding:16px 30px;border-radius:40px;background:${ACC};color:${BG};font:800 38px M">${esc(sc.sub)}</span></div>`;
};

SC.court = (sc, t) => {
  const box = sc.box || { x: 20, y: 500, w: 1040, h: 930 };
  const pr = courtProj(S.sport, box, t * .9, Math.sin(t * .5) * .5);
  const C = pr.C;
  let svg = drawCourt(S.sport, pr, seg(t, 0, .9));
  // zonas
  for (const a of sc.actions) if (a.zone) {
    const k = seg(t, a.at, .4); if (k <= 0) continue;
    const [x0, y0, x1, y1] = a.zone;
    const pulse = .22 + .12 * Math.sin((t - a.at) * 6);
    svg += poly(pr, [[x0, y0], [x1, y0], [x1, y1], [x0, y1]], ACC, pulse * eo(k), ACC, 4, '14 9');
    if (a.label) { const c = pr((x0 + x1) / 2, (y0 + y1) / 2); svg += `<text x="${c[0]}" y="${c[1] + 12}" text-anchor="middle" font-family="M" font-weight="900" font-size="34" letter-spacing="2" fill="${ACC}" opacity="${eo(k)}" stroke="${BG}" stroke-width="7" paint-order="stroke">${esc(a.label)}</text>`; }
  }
  // setas de deslocamento
  for (const a of sc.actions) if (a.arrow) {
    const k = eo(seg(t, a.at, a.dur ?? .6)); if (k <= 0) continue;
    const [p0, p1] = a.arrow; const N = 18; let pts = [];
    for (let i = 0; i <= N * k; i++) { const s = i / N; pts.push(pr(lerp(p0[0], p1[0], s), lerp(p0[1], p1[1], s), 0)); }
    if (pts.length > 1) svg += `<polyline points="${pts.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" fill="none" stroke="${a.col || WHITE}" stroke-width="6" stroke-dasharray="4 14" stroke-linecap="round"/>`;
    if (k > .95) { const e = pts[pts.length - 1], b = pts[Math.max(0, pts.length - 3)]; const ang = Math.atan2(e[1] - b[1], e[0] - b[0]) * 180 / Math.PI; svg += `<path d="M0 -13 L24 0 L0 13 z" fill="${a.col || WHITE}" transform="translate(${e[0]} ${e[1]}) rotate(${ang})"/>`; }
  }
  // jogadores (posição pode mudar com "move")
  const pos = {};
  for (const [id, p] of Object.entries(sc.players)) pos[id] = [p.x, p.y];
  for (const a of sc.actions) if (a.move) { const k = eio(seg(t, a.at, a.dur ?? .6)); const p0 = pos[a.move]; pos[a.move] = [lerp(p0[0], a.to[0], k), lerp(p0[1], a.to[1], k)]; }
  const plist = Object.entries(sc.players).map(([id, p]) => ({ id, p, y: pos[id][1] })).sort((a, b) => b.y - a.y);
  // bola(s): aparecem na ordem de profundidade junto com jogadores
  let balls = '';
  sc.actions.forEach((a, ai) => {
    if (!a.ball) return;
    const d = a.dur ?? .8; const s = seg(t, a.at, d);
    const next = sc.actions.find((b, bi) => bi > ai && b.ball);
    const gone = next ? t > next.at : t > a.at + d + 1.6;
    if (t < a.at || gone) return;
    // rastro
    let tr = '';
    for (let i = 1; i <= 16; i++) { const s0 = clamp(s - i * .025), s1 = clamp(s - (i - 1) * .025); const p0 = pr(...ballAt(a, s0)), p1 = pr(...ballAt(a, s1)); tr += `<line x1="${p0[0]}" y1="${p0[1]}" x2="${p1[0]}" y2="${p1[1]}" stroke="${ACC}" stroke-width="${Math.max(2, 18 - i)}" stroke-linecap="round" opacity="${(1 - i / 17) * .75}"/>`; }
    // trajetória pontilhada completa (depois que a bola passa)
    if (a.path !== false) { let pp = []; for (let i = 0; i <= 30; i++) { const ss = i / 30 * s; pp.push(pr(...ballAt(a, ss))); } tr = `<polyline points="${pp.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" fill="none" stroke="${ACC}" stroke-width="4" stroke-dasharray="3 12" stroke-linecap="round" opacity=".8"/>` + tr; }
    const bp = ballAt(a, s), g = pr(bp[0], bp[1], 0), b = pr(...bp);
    const r = Math.max(17, .55 * b[3]);
    balls += `<ellipse cx="${g[0]}" cy="${g[1]}" rx="${r}" ry="${r * .35}" fill="#000" opacity=".4"/>` + tr + ballGlyph(b[0], b[1], r, s * 720);
    if (s >= 1) { // quique: anel que expande
      const q = seg(t, a.at + d, .7); const lp = pr(a.ball[1][0], a.ball[1][1], 0);
      balls += `<ellipse cx="${lp[0]}" cy="${lp[1]}" rx="${20 + q * 70}" ry="${(20 + q * 70) * .36}" fill="none" stroke="${ACC}" stroke-width="5" opacity="${1 - q}"/>`;
    }
  });
  svg += plist.map(o => player(pr, pos[o.id][0], pos[o.id][1], o.p.kind, back(seg(t, .5 + (o.p.d || 0), .45)), o.p.label)).join('') + balls;
  // marcas
  for (const a of sc.actions) if (a.mark) {
    const k = back(seg(t, a.at, .45)); if (k <= 0) continue;
    const p = pr(a.mark[0], a.mark[1], 0);
    if (a.m === 'x') svg += `<g transform="translate(${p[0]} ${p[1] - 50}) scale(${k})"><circle r="38" fill="${WHITE}"/><path d="M-15 -15 L15 15 M15 -15 L-15 15" stroke="${BG}" stroke-width="9" stroke-linecap="round"/></g>`;
    else svg += `<g transform="translate(${p[0]} ${p[1] - 50}) scale(${k})"><circle r="38" fill="${ACC}"/><path d="M-16 1 L-5 13 L17 -11" stroke="${BG}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`;
  }
  // cabeçalho
  const nk = back(seg(t, .05, .5));
  let head = '';
  if (sc.num) head += `<div style="position:absolute;left:72px;top:250px;width:118px;height:118px;border-radius:50%;border:7px solid ${ACC};display:flex;align-items:center;justify-content:center;font:900 64px M;color:${ACC};transform:scale(${nk}) rotate(${(1 - clamp(nk)) * -90}deg)">${esc(sc.num)}</div>`;
  const hx = sc.num ? 220 : 72;
  head += `<div style="position:absolute;left:${hx}px;right:60px;top:${sc.num ? 252 : 250}px;font:900 ${sc.hfs || 64}px/1.04 M;text-transform:uppercase;letter-spacing:-1px">${kin(sc.head, t, .15)}</div>`;
  if (sc.tag) head += `<div style="position:absolute;left:72px;top:200px;font:800 26px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag)}</div>`;
  // legenda que muda com as ações
  let cap = null, cat = 0;
  for (const a of sc.actions) if (a.caption !== undefined && t >= a.at) { cap = a.caption; cat = a.at; }
  let capHtml = '';
  if (cap) {
    const k = eo(seg(t, cat, .4));
    capHtml = `<div style="position:absolute;left:60px;right:60px;top:1450px;min-height:150px;border-radius:26px;background:${CARD};border:3px solid ${CARDB};display:flex;align-items:center;padding:24px 36px;gap:26px;opacity:${k};transform:translateY(${(1 - k) * 60}px)">
    <div style="flex:none;width:14px;align-self:stretch;border-radius:7px;background:${ACC}"></div>
    <div style="font:700 40px/1.3 M">${marks(cap)}</div></div>`;
  }
  return `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${svg}</svg>` + head + capHtml;
};

// lista de itens com ícones (sem quadra)
SC.points = (sc, t) => {
  let s = '';
  if (sc.tag) s += `<div style="position:absolute;left:72px;top:250px;font:800 28px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag)}</div>`;
  s += `<div style="position:absolute;left:72px;right:60px;top:300px;font:900 ${sc.hfs || 80}px/1.02 M;text-transform:uppercase;letter-spacing:-1px">${kin(sc.head, t, .1)}</div>`;
  const top0 = sc.top ?? 640;
  sc.items.forEach((it, i) => {
    const at = it.at ?? (.9 + i * 1.6);
    const k = seg(t, at, .5), kb = back(seg(t, at, .45));
    if (k <= 0) return;
    const icon = it.icon === 'x'
      ? `<div style="width:84px;height:84px;border-radius:50%;background:${WHITE};display:flex;align-items:center;justify-content:center;transform:scale(${kb})"><svg width="44" height="44" viewBox="0 0 24 24"><path d="M5 5 L19 19 M19 5 L5 19" stroke="${BG}" stroke-width="4" stroke-linecap="round"/></svg></div>`
      : it.icon === 'num'
        ? `<div style="width:84px;height:84px;border-radius:50%;border:6px solid ${ACC};display:flex;align-items:center;justify-content:center;font:900 46px M;color:${ACC};transform:scale(${kb})">${i + 1}</div>`
        : `<div style="width:84px;height:84px;border-radius:50%;background:${ACC};display:flex;align-items:center;justify-content:center;transform:scale(${kb})"><svg width="46" height="46" viewBox="0 0 24 24"><path d="M5 12.5 L10 17.5 L19.5 7" stroke="${BG}" stroke-width="3.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>`;
    s += `<div style="position:absolute;left:72px;right:70px;top:${top0 + i * (sc.gap || 230)}px;display:flex;gap:34px;align-items:center">
      <div style="flex:none">${icon}</div>
      <div style="clip-path:inset(-10% ${(100 - eo(k) * 100).toFixed(1)}% -10% 0);">
        <div style="font:800 54px/1.15 M">${marks(it.t)}</div>${it.d ? `<div style="font:500 34px/1.35 M;color:#C9D4DF;margin-top:8px">${marks(it.d)}</div>` : ''}</div></div>`;
  });
  return s;
};

// erro × certo com virada de card
SC.flip = (sc, t) => {
  let s = `<div style="position:absolute;left:72px;top:250px;font:800 28px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag || '')}</div>`;
  s += `<div style="position:absolute;left:72px;right:60px;top:300px;font:900 ${sc.hfs || 76}px/1.03 M;text-transform:uppercase;letter-spacing:-1px">${kin(sc.head, t, .1)}</div>`;
  const ft = sc.fix ?? 2.3;
  const k = seg(t, ft, .5), flipped = k >= .5;
  const sx = Math.abs(Math.cos(k * Math.PI));
  const ek = back(seg(t, .5, .5));
  const card = flipped
    ? `<div style="font:900 34px M;letter-spacing:6px;color:${BG};opacity:.8">✓ FAÇA ASSIM</div><div style="font:900 64px/1.12 M;color:${BG};margin-top:22px">${esc(sc.good)}</div>`
    : `<div style="font:900 34px M;letter-spacing:6px;color:${MUTED}">✗ ERRO COMUM</div><div style="font:800 60px/1.15 M;color:${WHITE};margin-top:22px;text-decoration:line-through;text-decoration-color:${seg(t, .9, .6) > 0 ? 'rgba(244,246,248,' + seg(t, .9, .6) + ')' : 'transparent'};text-decoration-thickness:6px">${esc(sc.bad)}</div>`;
  s += `<div style="position:absolute;left:72px;right:72px;top:${sc.top ?? 700}px;min-height:560px;border-radius:34px;padding:56px 54px;display:flex;flex-direction:column;justify-content:center;
    background:${flipped ? ACC : CARD};border:4px solid ${flipped ? ACC : CARDB};transform:scaleX(${sx}) scale(${ek});box-shadow:0 40px 80px rgba(0,0,0,.35)">${card}</div>`;
  if (sc.note && t > ft + .6) { const nk = eo(seg(t, ft + .6, .5)); s += `<div style="position:absolute;left:72px;right:72px;top:${(sc.top ?? 700) + 610}px;font:600 38px/1.35 M;color:#DCE4EB;opacity:${nk};transform:translateY(${(1 - nk) * 30}px)">${marks(sc.note)}</div>`; }
  return s;
};

// número grande que conta
SC.stat = (sc, t) => {
  const k = eo(seg(t, .2, 1.2));
  const v = Math.round(lerp(sc.from ?? 0, sc.value, k));
  const pk = back(seg(t, .1, .5));
  let s = `<div style="position:absolute;left:72px;top:300px;font:800 30px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag || '')}</div>`;
  s += `<div style="position:absolute;left:0;right:0;top:${sc.top ?? 520}px;text-align:center;font:900 ${sc.nfs || 380}px/1 M;color:${ACC};letter-spacing:-12px;transform:scale(${pk})">${esc(sc.prefix || '')}${v}${esc(sc.suffix || '')}</div>`;
  s += `<div style="position:absolute;left:80px;right:80px;top:${(sc.top ?? 520) + (sc.nfs || 380) + 40}px;text-align:center;font:900 64px/1.08 M;text-transform:uppercase">${kin(sc.head, t, .8)}</div>`;
  if (sc.sub) { const sk = eo(seg(t, 1.6, .5)); s += `<div style="position:absolute;left:90px;right:90px;top:${(sc.top ?? 520) + (sc.nfs || 380) + 240}px;text-align:center;font:500 38px/1.35 M;color:#DCE4EB;opacity:${sk}">${marks(sc.sub)}</div>`; }
  return s;
};

// linhas (placar/retrospectiva)
SC.rows = (sc, t) => {
  let s = `<div style="position:absolute;left:72px;top:250px;font:800 28px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag || '')}</div>`;
  s += `<div style="position:absolute;left:72px;right:60px;top:300px;font:900 ${sc.hfs || 76}px/1.03 M;text-transform:uppercase;letter-spacing:-1px">${kin(sc.head, t, .1)}</div>`;
  sc.rows.forEach((r, i) => {
    const at = .8 + i * (sc.step ?? .55); const k = eo(seg(t, at, .5));
    if (k <= 0) return;
    s += `<div style="position:absolute;left:60px;right:60px;top:${(sc.top ?? 600) + i * (sc.gap ?? 210)}px;height:${(sc.gap ?? 210) - 26}px;border-radius:24px;background:${CARD};border:3px solid ${CARDB};
      display:flex;align-items:center;gap:30px;padding:0 34px;opacity:${k};transform:translateX(${(1 - k) * 700}px)">
      <div style="flex:none;width:${sc.lw ?? 250}px;font:900 34px/1.1 M;color:${ACC};letter-spacing:1px">${esc(r[0])}</div>
      <div style="flex:1;font:800 42px/1.2 M">${marks(r[1])}${r[2] ? `<div style="font:600 32px/1.3 M;color:#C9D4DF;margin-top:6px">${marks(r[2])}</div>` : ''}</div></div>`;
  });
  return s;
};

// texto de impacto
SC.big = (sc, t) => {
  let s = '';
  if (sc.tag) s += `<div style="position:absolute;left:72px;top:${(sc.top ?? 560) - 70}px;font:800 30px M;letter-spacing:6px;color:${ACC};opacity:${eo(seg(t, 0, .4))}">${esc(sc.tag)}</div>`;
  s += `<div style="position:absolute;left:72px;right:60px;top:${sc.top ?? 560}px;font:900 ${sc.fs || 104}px/1.02 M;text-transform:uppercase;letter-spacing:-2px">${kin(sc.text, t, .1, { stagger: .09 })}</div>`;
  if (sc.sub) { const k = eo(seg(t, sc.subAt ?? 1.4, .5)); s += `<div style="position:absolute;left:72px;right:80px;top:${sc.subTop ?? 1180}px;font:500 44px/1.38 M;color:#DCE4EB;opacity:${k};transform:translateY(${(1 - k) * 30}px)">${marks(sc.sub)}</div>`; }
  return s;
};

// bolas caindo e formando uma árvore de Natal
SC.tree = (sc, t) => {
  const R = rng(7); let s = '';
  const rows = 8, cx = 540, top = 560, rh = 104, br = 44;
  let idx = 0, balls = [];
  for (let r = 0; r < rows; r++) for (let c = 0; c <= r; c++) balls.push([cx + (c - r / 2) * 100, top + r * rh, idx++]);
  balls.push([cx - 50, top + rows * rh, 99], [cx + 50, top + rows * rh, 99]);  // tronco
  balls.forEach(([x, y, i], j) => {
    const at = .25 + (i === 99 ? 2.0 : (rows * rows - i) * 0 + j * .055);
    const k = seg(t, at, .55); if (k <= 0) return;
    const yy = lerp(-120, y, 1 - Math.abs(Math.cos(k * Math.PI * 1.5)) * (1 - k) - (1 - k) * (1 - k) * 0) ;
    const e = 1 - Math.pow(1 - k, 2);
    const by = lerp(-150, y, e) - (k > .7 ? Math.sin((k - .7) / .3 * Math.PI) * 26 : 0);
    if (i === 99) s += `<rect x="${x - 40}" y="${by - 40}" width="80" height="80" rx="14" fill="#8A5A2B"/>`;
    else s += ballGlyph(x, by, br, (1 - k) * 400 + j * 37, 1);
  });
  const sk = back(seg(t, 2.6, .6));
  s += `<g transform="translate(${cx} ${top - 92}) scale(${sk}) rotate(${(t * 40) % 360})"><path d="M0 -58 L15 -18 L56 -18 L23 6 L35 46 L0 22 L-35 46 L-23 6 L-56 -18 L-15 -18 Z" fill="${WHITE}"/></g>`;
  // brilhos
  for (let i = 0; i < 26; i++) { const x = R() * 1000 + 40, y = R() * 1200 + 300, ph = R() * 6; const a = clamp(Math.sin(t * 3 + ph)) * seg(t, 2.8, .5); s += `<circle cx="${x}" cy="${y}" r="${3 + R() * 4}" fill="${WHITE}" opacity="${a}"/>`; }
  let txt = `<div style="position:absolute;left:0;right:0;top:${top + rows * rh + 110}px;text-align:center;font:900 ${sc.fs || 96}px/1.04 M;text-transform:uppercase">${kin(sc.text, t, 3.0)}</div>`;
  if (sc.sub) { const k = eo(seg(t, 4.0, .6)); txt += `<div style="position:absolute;left:80px;right:80px;top:${top + rows * rh + 330}px;text-align:center;font:500 40px/1.35 M;color:#DCE4EB;opacity:${k}">${marks(sc.sub)}</div>`; }
  return `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${s}</svg>` + txt;
};

// contagem regressiva + fogos de bolinhas
SC.countdown = (sc, t) => {
  let s = '';
  const nums = sc.nums || ['3', '2', '1'];
  const step = sc.step ?? .9;
  const endc = nums.length * step;
  nums.forEach((n, i) => {
    const k = seg(t, i * step, step); if (k <= 0 || k >= 1) return;
    const sc2 = lerp(1.8, .7, eo(k)), op = k < .7 ? 1 : 1 - (k - .7) / .3;
    s += `<div style="position:absolute;left:0;right:0;top:620px;text-align:center;font:900 520px/1 M;color:${i === nums.length - 1 ? ACC : WHITE};opacity:${op};transform:scale(${sc2})">${n}</div>`;
  });
  if (t >= endc) {
    const k = seg(t, endc, .6);
    let fw = '';
    const R = rng(11);
    for (let b = 0; b < 3; b++) {
      const cx = [300, 780, 540][b], cy = [620, 560, 420][b], tb = endc + b * .35;
      const q = seg(t, tb, 1.6);
      if (q <= 0) continue;
      for (let i = 0; i < 18; i++) { const a = i / 18 * Math.PI * 2 + R(), sp = 220 + R() * 160; const x = cx + Math.cos(a) * sp * eo(q), y = cy + Math.sin(a) * sp * eo(q) + 160 * q * q; fw += ballGlyph(x, y, 16 * (1 - q * .6), q * 500 + i * 20, 1 - q); }
    }
    s += `<svg width="${W}" height="${H}" style="position:absolute;left:0;top:0">${fw}</svg>`;
    const pk = back(k);
    s += `<div style="position:absolute;left:0;right:0;top:760px;text-align:center;font:900 300px/1 M;color:${ACC};letter-spacing:-10px;transform:scale(${pk})">${esc(sc.year)}</div>`;
    s += `<div style="position:absolute;left:70px;right:70px;top:1110px;text-align:center;font:900 80px/1.05 M;text-transform:uppercase">${kin(sc.text, t, endc + .5)}</div>`;
  }
  return s;
};

SC.cta = (sc, t) => {
  const lk = back(seg(t, .05, .6));
  let s = `<img src="${S.logoBig}" style="position:absolute;left:290px;top:260px;width:500px;transform:scale(${lk});opacity:${clamp(lk)}">`;
  s += `<div style="position:absolute;left:70px;right:70px;top:650px;text-align:center;font:900 76px/1.06 M;text-transform:uppercase">${kin(sc.q, t, .45)}</div>`;
  const items = [['heart', 'CURTA'], ['send', 'COMPARTILHE'], ['bookmark', 'SALVE'], ['user', 'SIGA']];
  const icons = {
    heart: `<path d="M12 20s-7-4.4-8.6-9A4.6 4.6 0 0 1 12 6.6 4.6 4.6 0 0 1 20.6 11C19 15.6 12 20 12 20z" fill="${ACC}"/>`,
    send: '<path d="M21 3 3 10.5l7 2.5 2.5 7z"/><path d="M21 3 10 13"/>',
    bookmark: '<path d="M7 3h10v18l-5-4-5 4z"/>',
    user: '<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6"/><path d="M19 8v6M16 11h6"/>'
  };
  items.forEach(([ic, lb], i) => {
    const k = back(seg(t, 1.2 + i * .22, .45)); if (k <= 0) return;
    const bob = Math.sin((t - 1.2 - i * .22) * 4) * 6 * seg(t, 2.4, .3);
    s += `<div style="position:absolute;left:${80 + i * 235}px;top:${1040 + bob}px;width:220px;display:flex;flex-direction:column;align-items:center;gap:18px;transform:scale(${k})">
      <div style="width:132px;height:132px;border-radius:50%;background:${CARD};border:4px solid ${ACC};display:flex;align-items:center;justify-content:center">
      <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="${ACC}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${icons[ic]}</svg></div>
      <div style="font:900 27px M;letter-spacing:2px">${lb}</div></div>`;
  });
  const hk = eo(seg(t, 2.3, .5));
  s += `<div style="position:absolute;left:0;right:0;top:1330px;text-align:center;font:800 54px M;color:${ACC};opacity:${hk};transform:translateY(${(1 - hk) * 30}px)">@raquetada.br</div>`;
  return s;
};

// ---------- transição (faixa diagonal) ----------
function wipe(t) {
  let s = '';
  for (const b of S.cuts) {
    const k = seg(t, b - .26, .52); if (k <= 0 || k >= 1) continue;
    const x = lerp(-1700, 1500, eio(k));
    s += `<div style="position:absolute;left:${x}px;top:-200px;width:900px;height:2400px;background:${ACC};transform:skewX(-18deg)"></div>`;
    s += `<div style="position:absolute;left:${x - 220}px;top:-200px;width:160px;height:2400px;background:#1B4266;transform:skewX(-18deg)"></div>`;
  }
  return s;
}

window.T = (t) => {
  let cur = S.scenes[S.scenes.length - 1];
  for (const sc of S.scenes) if (t >= sc.start && t < sc.start + sc.dur) { cur = sc; break; }
  const lt = t - cur.start;
  const fadeOut = 1;
  root.innerHTML = `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%, #12406A 0%, ${BG} 62%)"></div>` +
    `<div style="position:absolute;inset:0;opacity:${fadeOut}">${SC[cur.type](cur, lt)}</div>` + hud(t) + wipe(t);
};
window.__ready = true;
