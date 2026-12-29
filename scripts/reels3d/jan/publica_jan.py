# guias de janeiro: 300+dia = guia novo às 12h; 400+dia = versão em guia de um reel já programado (mesma data e hora)
# python3 publica_jan.py midia n... (sobe os arquivos) | agenda n... (300+: entra às 12h, aguardando) | aprova n... (300+: libera depois do "aprovado") | troca n... (400+: depois do "aprovado", entra no lugar da versão antiga)
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); md=sys.argv[1]; N=[int(x) for x in sys.argv[2:]]; SH="/home/claude/jan/guiaj_sha.json"
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip(); S=json.load(open(SH)) if os.path.exists(SH) else {}
D={n:info(n)["data"] for n in N}; H={n:info(n).get("hora","12h")[:2] for n in N}; dm=lambda n: D[n][8:]+"/"+D[n][5:7]; dias=", ".join(dm(n) for n in N); g("pull","--rebase","github","main"); PS={n:info(n)["pasta"] for n in N}
if md=="midia":
    for n in N:
        d=PS[n]; os.makedirs(d,exist_ok=True); shutil.copy(f"/home/claude/jan/out/{n}.mp4",d+"/reel.mp4")
        for f in("capa-reel.jpg","story.jpg","caption.txt","legenda.txt","meta.txt"): shutil.copy(f"/home/claude/jan/pac/{n}/{f}",d+"/"+f)
    g("add","--",*PS.values()); g("commit","-m",f"Janeiro ({dias}): guias com avatares e narração, capas e stories (aguardando aprovação)"+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD"); S.update({str(n):sha for n in N}); json.dump(S,open(SH,"w")); print("mídia ok",sha)
else:
    A=json.load(open("publicacao/agenda.json")); I=A["itens"]; n0=len(I)
    for n in N:
        d=PS[n]; dia=D[n]; q=f"{dia}T{H[n]}:00:00-03:00"; b=f"{dia}-{d.split('/')[1]}"; assert (md=="troca")==(n>400),n
        novo=lambda ap: [dict(id=b,quando=q,tipo="reels",descricao=t,sha=S[str(n)],pasta=d,aprovado=ap,legenda="caption.txt",video="reel.mp4",capa="capa-reel.jpg",ia=True),dict(id=b+"-story",quando=q,tipo="story",descricao="Story: "+t,sha=S[str(n)],pasta=d,aprovado=ap,imagem="story.jpg")]
        if md!="aprova": t=open(d+"/meta.txt",encoding="utf-8").read().strip().split("\n")[0]
        if md=="agenda":
            ap=any(x["id"]==b and x["aprovado"] for x in I); I=[x for x in I if x["id"] not in(b,b+"-story")]; assert not [x for x in I if x["quando"].startswith(dia+"T12")],n; k=next(k for k,x in enumerate(I) if x["quando"].startswith(dia+"T18")); I[k:k]=novo(ap)
        elif md=="troca": # sai o reel e o story daquele horário, entram os novos já aprovados
            V=[k for k,x in enumerate(I) if x["quando"]==q]; assert len(V)==2 and V[1]==V[0]+1 and {I[k]["tipo"] for k in V}=={"reels","story"},(n,[I[k]["id"] for k in V]); print("troca",I[V[0]]["pasta"],"->",d); I[V[0]:V[1]+1]=novo(True)
        else:
            Z=[x for x in I if x["id"] in(b,b+"-story")]; assert len(Z)==2,n
            for x in Z: x["aprovado"]=True
    A["itens"]=I; json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",{"agenda":f"Agenda: guias às 12h em {dias}, aguardando aprovação; reels das 18h mantidos","aprova":f"Agenda: guias das 12h de {dias} aprovados","troca":f"Agenda: {dias} com a versão em formato de guia (aprovada)"}[md]+ATR); g("push","github","HEAD:main"); print("agenda ok",n0,"->",len(I),"itens",g("rev-parse","--short","HEAD"))
    for x in I:
        if any(x["quando"].startswith(D[n]+"T") for n in N): print(x["quando"][5:16],x["tipo"],x["pasta"],x["sha"][:7],"ia" if x.get("ia") else "","aprovado" if x["aprovado"] else "AGUARDANDO")
