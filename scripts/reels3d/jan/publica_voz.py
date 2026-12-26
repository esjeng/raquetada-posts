# troca só o vídeo (nova narração) de reels já aprovados: python3 publica_voz.py n...  -> sobe reel.mp4 na mesma pasta e aponta a agenda para a nova versão
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); N=[int(x) for x in sys.argv[1:]]
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip()
g("pull","--rebase","--autostash","github","main"); PS={n:info(n)["pasta"] for n in N}
for n,d in PS.items(): assert os.path.exists(d+"/capa-reel.jpg"),d; shutil.copy(f"/home/claude/jan/out/{n:02d}.mp4",d+"/reel.mp4")
g("add","--",*[d+"/reel.mp4" for d in PS.values()]); g("commit","-m","Reels com a voz do \"Cada quadra, um solado\": "+", ".join(d.split("/")[1] for d in PS.values())+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD")
A=json.load(open("publicacao/agenda.json")); k=0
for x in A["itens"]:
    if x["pasta"].strip("/") in PS.values(): x["sha"]=sha; k+=1
assert k==2*len(N),(k,len(N)); json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",f"Agenda: {len(N)} reels apontam para a versão com a nova voz"+ATR); g("push","github","HEAD:main"); print("ok",sha[:7],k,"itens")
