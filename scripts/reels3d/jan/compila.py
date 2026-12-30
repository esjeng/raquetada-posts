# vídeo único com os finais novos, na ordem das datas, com data e tema: python3 compila.py saida.mp4
import sys,json,subprocess,os,datetime; from PIL import Image,ImageDraw,ImageFont
O=json.load(open("/home/claude/jan/pede_legendas.json")); T="/tmp/comp"; os.makedirs(T,exist_ok=True); DS=["SEG","TER","QUA","QUI","SEX","SÁB","DOM"]; F=lambda s: ImageFont.truetype("/home/claude/jan/fonts/M900.ttf",s); L=[]
for k in sorted(O):
    n=O[k]["n"]
    if not n: continue
    J=json.load(open(f"/home/claude/jan/r/{n}/mix.json")); a,b=J["wip"][-2],J["wip"][-1]; d=datetime.date.fromisoformat(k[:10]); ac="#FF8A3D" if O[k]["pasta"].endswith("-bt") else "#DAFF01"
    im=Image.new("RGBA",(720,150),(0,0,0,0)); g=ImageDraw.Draw(im); g.rounded_rectangle((20,8,700,142),26,fill=(7,28,46,240)); g.text((44,24),f"{DS[d.weekday()]} {d.day:02d}/{d.month:02d} · {k[11:]}h",font=F(34),fill=ac); s=30; t=O[k]["desc"]
    while F(s).getlength(t)>630: s-=1
    g.text((44,78),t,font=F(s),fill="#FFFFFF"); im.save(f"{T}/{n}.png")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a+.25:.3f}","-t",f"{b-a-.55:.3f}","-i",f"/home/claude/jan/out/{n}.mp4","-i",f"{T}/{n}.png","-filter_complex","[0:v]scale=720:1280,fps=30[v];[v][1:v]overlay=0:1118[o]","-map","[o]","-map","0:a","-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","44100",f"{T}/{n}.mp4"],check=True); L.append(f"file '{T}/{n}.mp4'")
open(T+"/l.txt","w").write("\n".join(L)); subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",T+"/l.txt","-c","copy","-movflags","+faststart",sys.argv[1]],check=True); print(len(L),"finais",subprocess.run(["ffprobe","-v","error","-show_entries","format=duration,size","-of","csv=p=0",sys.argv[1]],capture_output=True,text=True).stdout.strip())
