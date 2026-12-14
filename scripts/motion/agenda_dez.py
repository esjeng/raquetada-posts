import sys, json, os
sys.path.insert(0, "/home/claude/work")
import build_dez as B, dez_carr as D
SHA = sys.argv[1]; APPROVE = len(sys.argv) > 2 and sys.argv[2] == "aprovar"
REPO = "/home/claude/raquetada-posts"; P = f"{REPO}/publicacao/agenda.json"
a = json.load(open(P))
if APPROVE:
    n = 0
    for x in a["itens"]:
        if x["sha"] == SHA and not x["aprovado"]: x["aprovado"] = True; n += 1
    json.dump(a, open(P, "w"), ensure_ascii=False, indent=1); print("aprovados", n); sys.exit()
ids = {x["id"] for x in a["itens"]}; new = []
for f in B.folders():
    for kind, pasta, meta, hh in (("car", f["car"], D.C[f["k"]], "12"), ("reel", f["reel"], D.R[f["k"]], "18")):
        quando = f"2026-12-{f['dd']:02d}T{hh}:00:00-03:00"; base = f"2026-12-{f['dd']:02d}-{os.path.basename(pasta)}"
        it = {"id": base, "quando": quando, "tipo": "carrossel" if kind == "car" else "reels", "descricao": meta["curto"], "sha": SHA, "pasta": pasta, "aprovado": False, "legenda": "caption.txt"}
        if kind == "car": it["imagens"] = sorted(x for x in os.listdir(f"{REPO}/{pasta}") if x.startswith("slide-"))
        else: it.update(video="reel.mp4", capa="capa-reel.jpg")
        st = {"id": base + "-story", "quando": quando, "tipo": "story", "descricao": "Story: " + meta["curto"], "sha": SHA, "pasta": pasta, "aprovado": False, "imagem": "story.jpg"}
        for x in (it, st): assert x["id"] not in ids, x["id"]; new.append(x)
a["itens"] += new
json.dump(a, open(P, "w"), ensure_ascii=False, indent=1); print("novos", len(new), "total", len(a["itens"]))
