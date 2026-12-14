"""Monta as pastas de dezembro no repo: carrosséis (slides + story), reels (vídeo + capa + story), legendas."""
import sys, os, base64, shutil, glob
sys.path.insert(0, "/home/claude/raquetada-posts/scripts"); sys.path.insert(0, "/home/claude/work")
from slides import carousel_pages, story
from PIL import Image
from playwright.sync_api import sync_playwright
import dez_carr as D

REPO = "/home/claude/raquetada-posts"
WEEK = lambda dd: "semana-7" if dd <= 21 else ("semana-8" if dd <= 28 else "semana-9")
MOD = {"bt": "Beach tennis", "tenis": "Tênis"}

def shot(pg, html, path, w, h):
    tmp = "/home/claude/work/_tmp.html"; open(tmp, "w").write(html)
    pg.set_viewport_size({"width": w, "height": h}); pg.goto("file://" + tmp)
    pg.wait_for_function("window.__fit===true"); pg.wait_for_timeout(120)
    pg.screenshot(path=path + ".png"); Image.open(path + ".png").convert("RGB").save(path, quality=92); os.remove(path + ".png")

def folders():
    out = []
    for i, (k, dia, sp) in enumerate(D.DAYS):
        dd = int(k[2:]); wk = WEEK(dd)
        n = (i % 7) + 1 if wk != "semana-9" else i - 13
        dsl = dia.lower().replace("á", "a")
        sfx = "bt" if sp == "bt" else "tenis"
        out.append(dict(k=k, dia=dia, sp=sp, dd=dd, wk=wk,
                        car=f"{wk}/{n}-{dsl}-{dd:02d}-{D.C[k]['slug']}-{sfx}", reel=f"{wk}/{n}b-{dsl}-{dd:02d}-{D.R[k]['slug']}-{sfx}"))
    return out

def write_texts(d, meta, hora, fmt, sp, dia, dd):
    open(f"{d}/caption.txt", "w").write(meta["caption"] + "\n")
    open(f"{d}/legenda.txt", "w").write(f"{dia} {dd:02d}/12 · {hora} · {fmt} · {MOD[sp]} · Story às {hora}\nAdesivo no story: {meta['adesivo']}\n\n{meta['caption']}\n")
    open(f"{d}/meta.txt", "w").write(meta["curto"] + "\n")

if __name__ == "__main__":
    only = sys.argv[1:]  # 'car' e/ou 'reel'
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for f in folders():
            k, sp = f["k"], f["sp"]
            if not only or "car" in only:
                d = f"{REPO}/{f['car']}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
                post = dict(D.C[k]); post.update(esporte=sp, tipo="carrossel", pasta=f["car"])
                for i, h in enumerate(carousel_pages(post), 1): shot(pg, h, f"{d}/slide-{i:02d}.jpg", 1080, 1350)
                thumb = "data:image/jpeg;base64," + base64.b64encode(open(f"{d}/slide-01.jpg", "rb").read()).decode()
                shot(pg, story(post, thumb), f"{d}/story.jpg", 1080, 1920)
                write_texts(d, D.C[k], "12h", "Carrossel", sp, f["dia"], f["dd"]); print("car", k, flush=True)
            if not only or "reel" in only:
                src = f"/home/claude/dez/reels/{k}"
                if not os.path.exists(f"{src}/reel.mp4"): print("SEM REEL", k); continue
                d = f"{REPO}/{f['reel']}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
                shutil.copy(f"{src}/reel.mp4", f"{d}/reel.mp4")
                Image.open(f"{src}/capa-reel.png").convert("RGB").save(f"{d}/capa-reel.jpg", quality=92)
                post = dict(esporte=sp, tipo="reels", story=D.R[k]["story"])
                thumb = "data:image/jpeg;base64," + base64.b64encode(open(f"{d}/capa-reel.jpg", "rb").read()).decode()
                shot(pg, story(post, thumb), f"{d}/story.jpg", 1080, 1920)
                write_texts(d, D.R[k], "18h", "Reel", sp, f["dia"], f["dd"]); print("reel", k, flush=True)
        b.close()
