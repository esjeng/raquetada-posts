# folha de quadros de vários reels prontos: confere.py n... -> v.png (2 linhas de 8 por reel) + duração, volume e transcrição
import sys,subprocess,os,json; from PIL import Image; from concurrent.futures import ThreadPoolExecutor as X
N=[int(x) for x in sys.argv[1:]]; W,H,C=(236,420,8) if not os.environ.get("CURTO") else (190,338,10); RW=2 if not os.environ.get("CURTO") else 1; S=Image.new("RGB",(W*C,H*RW*len(N)))
def q(a): f,t,o=a; subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf",f"scale={W}:{H}",o]); return Image.open(o).convert("RGB")
for r,n in enumerate(N):
    f=f"/home/claude/jan/out/{n:02d}.mp4"; d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout); T=[.5+(d-(1.3 if RW==2 else 4.2))*i/(RW*C-1) for i in range(RW*C)]
    with X(2) as x: I=list(x.map(q,[(f,t,f"/tmp/cf_{n}_{i}.png") for i,t in enumerate(T)]))
    for i,a in enumerate(I): S.paste(a,((i%C)*W,(RW*r+i//C)*H))
    e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",f,"-af","ebur128=peak=true","-vn","-f","null","-"],capture_output=True,text=True).stderr; L=[z.split()[1] for z in e.splitlines() if z.strip().startswith(("I:","Peak:"))][-2:]; print(n,round(d,1),"s",L,flush=True)
S.save("/home/claude/jan/v.png")
