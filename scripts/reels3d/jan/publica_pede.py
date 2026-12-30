# versões que pedem comentário, depois do "aprovado": python3 publica_pede.py quando1 quando2 ... | tudo   (quando = 2027-01-04T12)
# troca reel.mp4 (só nas 29 editadas) e as legendas na mesma pasta, sobe e aponta a agenda para o novo commit; data, hora, capa, story e id não mudam
import sys,os,json,shutil,subprocess
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); O=json.load(open("/home/claude/jan/pede_legendas.json")); K=list(O) if sys.argv[1]=="tudo" else sys.argv[1:]; assert all(k in O for k in K)
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip(); g("pull","--rebase","github","main"); A=json.load(open("publicacao/agenda.json")); R={x["quando"][:13]:x for x in A["itens"] if x["tipo"]=="reels"}
for k in K:
    d=O[k]["pasta"]; n=O[k]["n"]; assert R[k]["pasta"]==d and R[k]["aprovado"],k; open(d+"/caption.txt","w",encoding="utf-8").write(O[k]["caption"]); open(d+"/legenda.txt","w",encoding="utf-8").write(O[k]["legenda"])
    if n: shutil.copy(f"/home/claude/jan/out/{n}.mp4",d+"/reel.mp4")
P=[O[k]["pasta"] for k in K]; L=[P[i:i+20] for i in range(0,len(P),20)]
for q,p in enumerate(L): g("add","--",*p); g("commit","-m",f"Reels de 31/12 a 31/01: pergunta na primeira linha da legenda e \"Comente aqui\" no fim ({q+1}/{len(L)})"+ATR); g("push","github","HEAD:main")
sha=g("rev-parse","HEAD")
for k in K: R[k]["sha"]=sha
json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",f"Agenda: {len(K)} reels com a versão que pede comentário (aprovada)"+ATR); g("push","github","HEAD:main"); print("ok",len(K),"reels; mídia",sha[:7],"agenda",g("rev-parse","--short","HEAD"))
