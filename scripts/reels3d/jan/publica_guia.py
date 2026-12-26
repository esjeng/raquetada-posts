# guias das 12h (26 a 31/12): python3 publica_guia.py midia n...  (sobe os arquivos, sem mexer na agenda) | agenda n...  (depois do "aprovado": troca o carrossel das 12h pelo reel + story)
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); md=sys.argv[1]; N=[int(x) for x in sys.argv[2:]]; SH="/home/claude/jan/guia_sha.json"
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
VELHO={226:"2026-12-26-5-sab-26-retrospectiva-finais-tenis",227:"2026-12-27-6-dom-27-dicas-do-ano-bt",228:"2026-12-28-7-seg-28-metas-2027-tenis",229:"2026-12-29-1-ter-29-metas-2027-bt",230:"2026-12-30-2-qua-30-2026-em-numeros-tenis",231:"2026-12-31-3-qui-31-resolucoes-2027-bt"}
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip(); S=json.load(open(SH)) if os.path.exists(SH) else {}
dias=", ".join(f"{n-200}/12" for n in N); g("pull","--rebase","github","main"); PS={n:info(n)["pasta"] for n in N}
if md=="midia":
    for n in N:
        d=PS[n]; os.makedirs(d,exist_ok=True); shutil.copy(f"/home/claude/jan/out/{n}.mp4",d+"/reel.mp4")
        for f in("capa-reel.jpg","story.jpg","caption.txt","legenda.txt","meta.txt"): shutil.copy(f"/home/claude/jan/pac/{n}/{f}",d+"/"+f)
    g("add","--",*PS.values()); g("commit","-m",f"Dezembro, 12h ({dias}): reels guia com avatares e narração, capas e stories"+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD"); S.update({str(n):sha for n in N}); json.dump(S,open(SH,"w")); print("mídia ok",sha)
else:
    A=json.load(open("publicacao/agenda.json")); I=A["itens"]
    for n in N:
        d=PS[n]; q=f"2026-12-{n-200}T12:00:00-03:00"; b=f"2026-12-{n-200}-{d.split('/')[1]}"; t=open(d+"/meta.txt",encoding="utf-8").read().strip().split("\n")[0]; c=dict(sha=S[str(n)],pasta=d,aprovado=True)
        novo=[dict(id=b,quando=q,tipo="reels",descricao=t,**c,legenda="caption.txt",video="reel.mp4",capa="capa-reel.jpg",ia=True),dict(id=b+"-story",quando=q,tipo="story",descricao="Story: "+t,**c,imagem="story.jpg")]
        fora=[k for k,x in enumerate(I) if x["id"] in (VELHO[n],VELHO[n]+"-story",b,b+"-story")]; assert fora,n; k=fora[0]; I=[x for j,x in enumerate(I) if j not in fora]; I[k:k]=novo
    A["itens"]=I; json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",f"Agenda: 12h de {dias} passa a ser reel com avatares e narração (aprovado)"+ATR); g("push","github","HEAD:main"); print("agenda ok",len(I),"itens",g("rev-parse","--short","HEAD"))
    for x in I:
        if any(x["quando"].startswith(f"2026-12-{n-200}T12") for n in N): print(x["quando"][5:16],x["tipo"],x["pasta"],x["sha"][:7],x.get("ia"),x["aprovado"])
