# leva os reels prontos para o repositório: python3 publica.py n1 n2 ...  (mídia em um commit, agenda em outro; aprovado: false)
import sys,os,json,shutil,subprocess; sys.path.insert(0,"/home/claude/jan"); from posts import info
REPO="/home/claude/raquetada-posts"; os.chdir(REPO); N=[int(x) for x in sys.argv[1:]]
ATR="\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01Jg2tTDkYTabe2mk6LqtkME"
g=lambda *a: subprocess.run(["git","-c","core.compression=0",*a],check=True,capture_output=True,text=True).stdout.strip()
rot=f"{N[0]:02d}–{N[-1]:02d}/01" if len(N)>1 else f"{N[0]:02d}/01"
g("pull","--rebase","github","main"); P=[]
for n in N:
    i=info(n); d=i["pasta"]; os.makedirs(d,exist_ok=True); shutil.copy(f"/home/claude/jan/out/{n:02d}.mp4",d+"/reel.mp4")
    for f in("capa-reel.jpg","story.jpg","caption.txt","legenda.txt","meta.txt"): shutil.copy(f"/home/claude/jan/pac/{n:02d}/{f}",d+"/"+f)
    P.append(d)
g("add","--",*P); g("commit","-m",f"Janeiro ({rot}): reels 3D com avatares e narração + capas e stories"+ATR); g("push","github","HEAD:main"); sha=g("rev-parse","HEAD")
A=json.load(open("publicacao/agenda.json")); ids={f"{info(n)['data']}-{os.path.basename(info(n)['pasta'])}" for n in N}; ids|={x+"-story" for x in ids}; A["itens"]=[x for x in A["itens"] if x["id"] not in ids]
for n in N:
    i=info(n); b=f"{i['data']}-{os.path.basename(i['pasta'])}"; q=i["data"]+"T18:00:00-03:00"
    A["itens"]+=[dict(id=b,quando=q,tipo="reels",descricao=i["desc"],sha=sha,pasta=i["pasta"],aprovado=False,ia=True,legenda="caption.txt",video="reel.mp4",capa="capa-reel.jpg"),dict(id=b+"-story",quando=q,tipo="story",descricao="Story: "+i["desc"],sha=sha,pasta=i["pasta"],aprovado=False,imagem="story.jpg")]
A["itens"].sort(key=lambda x:(x["quando"],x["id"])) if False else None
json.dump(A,open("publicacao/agenda.json","w"),ensure_ascii=False,indent=1); g("add","publicacao/agenda.json"); g("commit","-m",f"Agenda: janeiro ({rot}) aguardando aprovação"+ATR); g("push","github","HEAD:main"); print("ok",sha,len(A["itens"]))
