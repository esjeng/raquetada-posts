"""Renderizador de reels em motion graphics (@raquetada.br).
render(spec, outdir) -> outdir/reel.mp4, capa-reel.png
spec = {sport: 'bt'|'tenis', bpm, seed, cover_t, scenes:[{type, dur, ...}]}"""
import json, os, subprocess, base64, math
import numpy as np
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = "/home/claude/work/package/files"
ASSETS = "/home/claude/raquetada-posts/scripts/assets"
ACC = {"tenis": "#DAFF01", "bt": "#FF8A3D"}
FPS = 30
SR = 44100

def b64(p): return "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()

def fontcss():
    out = []
    for w in (500, 600, 700, 800, 900):
        out.append(f"@font-face{{font-family:M;font-weight:{w};src:url(file://{FONTDIR}/montserrat-latin-{w}-normal.woff2)}}")
        out.append(f"@font-face{{font-family:M;font-weight:{w};src:url(file://{FONTDIR}/montserrat-latin-ext-{w}-normal.woff2);unicode-range:U+0100-024F}}")
    return "\n".join(out)

def prepare(spec):
    t = 0.0; cuts = []
    for i, sc in enumerate(spec["scenes"]):
        sc["start"] = round(t, 3); t += sc["dur"]
        if i < len(spec["scenes"]) - 1: cuts.append(round(t, 3))
    spec["total"] = round(t, 3); spec["cuts"] = cuts
    spec["acc"] = ACC[spec["sport"]]
    return spec

def html(spec):
    s = dict(spec); s["logo"] = b64(f"{ASSETS}/logo-small.png"); s["logoBig"] = b64(f"{ASSETS}/logo-big-name.png")
    eng = open(os.path.join(HERE, spec.get("engine", "mg_engine.js"))).read()
    warm = "".join(f'<span style="font:{w} 20px M">Aa ÇÃÉ</span>' for w in (500, 600, 700, 800, 900))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{fontcss()}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1920px;overflow:hidden;background:#0B2D49;color:#F4F6F8;font-family:M;-webkit-font-smoothing:antialiased}}
#root{{position:absolute;inset:0;overflow:hidden}} #warm{{position:absolute;left:-9999px}}</style></head>
<body><div id="warm">{warm}</div><div id="root"></div><script>window.SPEC={json.dumps(s, ensure_ascii=False)};</script><script>{eng}</script></body></html>"""

# ---------------------------------------------------------------- áudio
def _env(n, a, d):
    e = np.ones(n); na = max(1, int(a * SR)); e[:na] = np.linspace(0, 1, na)
    e[na:] = np.exp(-np.arange(n - na) / (d * SR)); return e

def _noise(n, rs): return rs.uniform(-1, 1, n)

def _lp(x, a):  # passa-baixa de um polo; a pode ser vetor
    y = np.empty_like(x); acc = 0.0
    if np.isscalar(a):
        for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    else:
        for i in range(len(x)): acc += a[i] * (x[i] - acc); y[i] = acc
    return y

def _add(buf, sig, t):
    i = int(t * SR)
    if i >= len(buf): return
    if i < 0: sig = sig[-i:]; i = 0
    n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n]

def music(total, bpm, style, seed):
    rs = np.random.RandomState(seed)
    n = int((total + .5) * SR); out = np.zeros(n)
    beat = 60 / bpm
    key = [0, 2, 3, 5, 7, 9, 10][seed % 7]
    prog = [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]] if seed % 2 == 0 else [[9, 12, 16], [5, 9, 12], [0, 4, 7], [7, 11, 14]]
    f = lambda m: 220 * 2 ** ((m + key - 9) / 12)
    # bateria
    kl = int(.3 * SR); tt = np.arange(kl) / SR
    kick = np.sin(2 * np.pi * np.cumsum(np.linspace(120, 42, kl)) / SR) * np.exp(-tt / .12) * .9
    clap = _noise(int(.18 * SR), rs); clap = (clap - _lp(clap, .25)) * np.exp(-np.arange(len(clap)) / (.045 * SR)) * .35
    hat = _noise(int(.05 * SR), rs); hat = (hat - _lp(hat, .5)) * np.exp(-np.arange(len(hat)) / (.012 * SR)) * .16
    shaker = _noise(int(.08 * SR), rs); shaker = (shaker - _lp(shaker, .4)) * np.hanning(len(shaker)) * .07
    nb = int(total / beat) + 2
    for b in range(nb):
        t0 = b * beat
        if t0 < .2: continue
        _add(out, kick, t0)
        if b % 2 == 1: _add(out, clap, t0)
        _add(out, hat * (.6 if style == "praia" else 1), t0 + beat / 2)
        if style == "praia":
            for q in (0, .25, .5, .75): _add(out, shaker * (1.3 if q in (.25, .75) else .7), t0 + q * beat)
        else:
            _add(out, hat * .5, t0)
    # baixo, pluck e pad
    for b in range(nb):
        bar = b // 4; ch = prog[bar % 4]; t0 = b * beat
        root = f(ch[0] - 24)
        for e8 in (0, .5):
            ln = int(beat * .45 * SR); tt = np.arange(ln) / SR
            sig = sum(np.sin(2 * np.pi * root * h * tt) / h for h in (1, 2, 3)) * np.exp(-tt / .25) * .22
            _add(out, sig, t0 + e8 * beat)
        arp = [ch[0], ch[1], ch[2], ch[1] + 12] if style == "tenis" else [ch[0] + 12, ch[2], ch[1] + 12, ch[2] + 12]
        for i16 in range(4):
            fr = f(arp[(b * 4 + i16) % 4]); ln = int(.22 * SR); tt = np.arange(ln) / SR
            if style == "praia":
                sig = (np.sin(2 * np.pi * fr * tt) + .3 * np.sin(2 * np.pi * fr * 4 * tt) * np.exp(-tt / .02)) * np.exp(-tt / .09) * .11
            else:
                sig = (2 / np.pi) * np.arcsin(np.sin(2 * np.pi * fr * tt)) * np.exp(-tt / .07) * .09
            _add(out, sig, t0 + i16 * beat / 4)
        if b % 4 == 0:
            ln = int(4 * beat * SR); tt = np.arange(ln) / SR
            env = np.minimum(1, tt / .6) * np.minimum(1, (4 * beat - tt) / .5)
            pad = sum(np.sin(2 * np.pi * f(m) * tt) + .4 * np.sin(2 * np.pi * f(m) * 2.003 * tt) for m in ch) * env * .035
            _add(out, pad, t0)
    out = out[:n]
    fade = np.ones(n); fi = int(.4 * SR); fo = int(1.6 * SR); fade[:fi] = np.linspace(0, 1, fi)
    end = int(total * SR); fade[end - fo:end] = np.linspace(1, 0, fo); fade[end:] = 0
    return out * fade

def sfx_whoosh(rs, d=.55):
    n = int(d * SR); x = _noise(n, rs); k = np.linspace(0, 1, n)
    a = .02 + .35 * np.sin(np.pi * k) ** 2
    y = _lp(x, a) * np.sin(np.pi * k) ** 1.5
    return y * .55

def sfx_pock():
    n = int(.09 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 950 * tt) * np.exp(-tt / .012) * .5 + np.sin(2 * np.pi * 420 * tt) * np.exp(-tt / .03) * .3)

def sfx_bounce():
    n = int(.14 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(np.linspace(260, 140, n)) / SR) * np.exp(-tt / .04) * .45

def sfx_pop():
    n = int(.12 * SR); tt = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(np.linspace(500, 1300, n)) / SR) * np.exp(-tt / .035) * .28

def sfx_boom(rs):
    n = int(1.2 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 55 * tt) * .6 + _lp(_noise(n, rs), .05) * 2) * np.exp(-tt / .35) * .6

def soundtrack(spec, path):
    rs = np.random.RandomState(spec.get("seed", 1) + 100)
    total = spec["total"]
    mus = music(total, spec.get("bpm", 116), "praia" if spec["sport"] == "bt" else "tenis", spec.get("seed", 1))
    fx = np.zeros_like(mus)
    for c in spec["cuts"]: _add(fx, sfx_whoosh(rs), c - .3)
    for t0, kind in spec.get("sfx", []):
        _add(fx, {"whoosh": lambda: sfx_whoosh(rs), "pop": sfx_pop, "pock": sfx_pock, "bounce": sfx_bounce, "boom": lambda: sfx_boom(rs) * .5}[kind](), t0)
    for sc in spec["scenes"]:
        s0 = sc["start"]
        if sc["type"] == "hook": _add(fx, sfx_whoosh(rs, .7), s0 + .12); _add(fx, sfx_pop(), s0 + 1.25)
        if sc["type"] == "court":
            for a in sc["actions"]:
                if "ball" in a: _add(fx, sfx_pock(), s0 + a["at"]); _add(fx, sfx_bounce(), s0 + a["at"] + a.get("dur", .8))
                if "mark" in a or "zone" in a: _add(fx, sfx_pop() * .7, s0 + a["at"])
        if sc["type"] == "points":
            for i, it in enumerate(sc["items"]): _add(fx, sfx_pop(), s0 + it.get("at", .9 + i * 1.6))
        if sc["type"] == "flip": _add(fx, sfx_whoosh(rs, .35) * .8, s0 + sc.get("fix", 2.3)); _add(fx, sfx_pop(), s0 + sc.get("fix", 2.3) + .25)
        if sc["type"] == "rows":
            for i in range(len(sc["rows"])): _add(fx, sfx_whoosh(rs, .3) * .5, s0 + .8 + i * sc.get("step", .55))
        if sc["type"] == "stat": _add(fx, sfx_pop(), s0 + .1)
        if sc["type"] == "tree":
            for j in range(38): _add(fx, sfx_bounce() * .35, s0 + .25 + j * .055 + .5)
            _add(fx, sfx_pop(), s0 + 2.6)
        if sc["type"] == "countdown":
            st = sc.get("step", .9)
            for i in range(len(sc.get("nums", "321"))): _add(fx, sfx_pock() * 1.2, s0 + i * st)
            endc = len(sc.get("nums", "321")) * st
            for b in range(3): _add(fx, sfx_boom(rs) * .8, s0 + endc + b * .35)
        if sc["type"] == "cta":
            for i in range(4): _add(fx, sfx_pop() * .8, s0 + 1.2 + i * .22)
    mix = mus * .8 + fx
    mix = mix / max(1e-6, np.abs(mix).max()) * .89
    pcm = (mix * 32767).astype(np.int16)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

# ---------------------------------------------------------------- vídeo
def render(spec, outdir, frames_only=None):
    spec = prepare(spec)
    os.makedirs(outdir, exist_ok=True)
    hp = os.path.join(outdir, "_mg.html"); open(hp, "w").write(html(spec))
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + hp)
        pg.wait_for_function("window.__ready===true")
        pg.evaluate("Promise.all([500,600,700,800,900].map(w=>document.fonts.load(w+' 40px M')))")
        pg.evaluate("document.fonts.ready")
        if frames_only is not None:
            for t in frames_only:
                pg.evaluate(f"T({t})"); pg.screenshot(path=os.path.join(outdir, f"_f{t:05.2f}.png"))
            b.close(); return spec
        pg.evaluate(f"T({spec.get('cover_t', 2.4)})"); pg.screenshot(path=os.path.join(outdir, "capa-reel.png"))
        wav = os.path.join(outdir, "_a.wav"); soundtrack(spec, wav)
        n = int(round(spec["total"] * FPS))
        ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                               "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS),
                               "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", os.path.join(outdir, "reel.mp4")], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"T({i / FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        ff.stdin.close(); ff.wait()
        b.close()
    os.remove(wav); os.remove(hp)
    return spec
