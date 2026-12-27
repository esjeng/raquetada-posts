# guias de janeiro, 12h (300+dia), nos mesmos dias dos reels das 18h: python3 publica_jan.py midia n... (sobe os arquivos) | agenda n... (entra às 12h, aguardando) | aprova n... (depois do "aprovado")
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); md=sys.argv[1]; N=[int(x) for x in sys.argv[2:]]; SH="/home/claude/jan/guiaj_sha.json"
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip(); S=json.load(open(SH)) if os.path.exists(SH) else {}
dias=", ".join(f"{n-300:02d}/01" for n in N); g("pull","--rebase","github","main"); PS={n:info(n)["pasta"] for n in N}
if md=="midia":
    for n in N:
        d=PS[n]; os.makedirs(d,exist_ok=True); shutil.copy(f"/home/claude/jan/out/{n}.mp4",d+"/reel.mp4")
        for f in("capa-reel.jpg","story.jpg","caption.txt","legenda.txt","meta.txt"): shutil.copy(f"/home/claude/jan/pac/{n}/{f}",d+"/"+f)
    g("add","--",*PS.values()); g("commit","-m",f"Janeiro, 12h ({dias}): guias com avatares e narração, capas e stories (aguardando aprovação)"+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD"); S.update({str(n):sha for n in N}); json.dump(S,open(SH,"w")); print("mídia ok",sha)
else: # agenda n... : entra às 12h com aprovado=False | aprova n... : libera depois do "aprovado"
    A=json.load(open("publicacao/agenda.json")); I=A["itens"]; n0=len(I)
    for n in N:
        d=PS[n]; dia=f"2027-01-{n-300:02d}"; q=dia+"T12:00:00-03:00"; b=f"{dia}-{d.split('/')[1]}"
        if md=="agenda":
            t=open(d+"/meta.txt",encoding="utf-8").read().strip().split("\n")[0]; c=dict(sha=S[str(n)],pasta=d,aprovado=any(x["id"]==b and x["aprovado"] for x in I))
            novo=[dict(id=b,quando=q,tipo="reels",descricao=t,**c,legenda="caption.txt",video="reel.mp4",capa="capa-reel.jpg",ia=True),dict(id=b+"-story",quando=q,tipo="story",descricao="Story: "+t,**c,imagem="story.jpg")]
            I=[x for x in I if x["id"] not in(b,b+"-story")]; assert not [x for x in I if x["quando"].startswith(dia+"T12")],n; k=next(k for k,x in enumerate(I) if x["quando"].startswith(dia+"T18")); I[k:k]=novo
        else:
            Z=[x for x in I if x["id"] in(b,b+"-story")]; assert len(Z)==2,n
            for x in Z: x["aprovado"]=True
    A["itens"]=I; json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",(f"Agenda: guias às 12h em {dias}, aguardando aprovação; reels das 18h mantidos" if md=="agenda" else f"Agenda: guias das 12h de {dias} aprovados")+ATR); g("push","github","HEAD:main"); print("agenda ok",n0,"->",len(I),"itens",g("rev-parse","--short","HEAD"))
    for x in I:
        if any(x["quando"].startswith(f"2027-01-{n-300:02d}T") for n in N): print(x["quando"][5:16],x["tipo"],x["pasta"],x["sha"][:7],"ia" if x.get("ia") else "","aprovado" if x["aprovado"] else "AGUARDANDO")
