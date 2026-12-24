# dezembro refeito: python3 publica_dez.py midia n...  (sobe os arquivos, sem mexer na agenda) | python3 publica_dez.py agenda n...  (depois do "aprovado": troca o sha e marca ia)
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); md=sys.argv[1]; N=[int(x) for x in sys.argv[2:]]; SH="/home/claude/jan/dez_sha.json"
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip(); S=json.load(open(SH)) if os.path.exists(SH) else {}
dias=", ".join(f"{n-100}/12" for n in N); g("pull","--rebase","github","main")
if md=="midia":
    P=[]
    for n in N:
        i=info(n); d=i["pasta"]; shutil.copy(f"/home/claude/jan/out/{n}.mp4",d+"/reel.mp4"); P.append(d)
        for f in("capa-reel.jpg","story.jpg","caption.txt","legenda.txt","meta.txt"): shutil.copy(f"/home/claude/jan/pac/{n}/{f}",d+"/"+f)
    g("add","--",*P); g("commit","-m",f"Dezembro ({dias}): reels refeitos com avatares e narração, capas e stories"+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD"); S.update({str(n):sha for n in N}); json.dump(S,open(SH,"w")); print("mídia ok",sha)
else:
    A=json.load(open("publicacao/agenda.json")); k=0; PS={n:info(n)["pasta"] for n in N}
    for x in A["itens"]:
        for n in N:
            if x["pasta"]==PS[n]: x["sha"]=S[str(n)]; x["aprovado"]=True; k+=1
            if x["pasta"]==PS[n] and x["tipo"]=="reels": x["ia"]=True
    json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",f"Agenda: reels de {dias} com avatares e narração (aprovados)"+ATR); g("push","github","HEAD:main"); print("agenda ok",k,"itens",g("rev-parse","--short","HEAD"))
