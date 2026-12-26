# confere no GitHub se cada item da agenda aponta para o vídeo final: verifica.py n...
import sys,json,urllib.request,hashlib; sys.path.insert(0,"/home/claude/jan"); from posts import info
A=json.load(urllib.request.urlopen("https://raw.githubusercontent.com/esjeng/raquetada-posts/main/publicacao/agenda.json",timeout=60))["itens"]
for n in map(int,sys.argv[1:]):
    p=info(n)["pasta"]; r=[x for x in A if x["pasta"].strip("/")==p and x["tipo"]=="reels"][0]; b=urllib.request.urlopen(f"https://raw.githubusercontent.com/esjeng/raquetada-posts/{r['sha']}/{p}/reel.mp4",timeout=120).read(); print(n,r["quando"][:16],r["descricao"][:34].ljust(34),r["aprovado"],r.get("ia"),"igual" if hashlib.md5(b).digest()==hashlib.md5(open(f"/home/claude/jan/out/{n:02d}.mp4","rb").read()).digest() else "DIFERENTE")
