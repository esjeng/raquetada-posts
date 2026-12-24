# quadros do vídeo final: fr.py n t1 t2 ...
import sys,subprocess; from PIL import Image
n=int(sys.argv[1]); T=sys.argv[2:]; im=[]
for i,t in enumerate(T): f=f"/tmp/fr_{n}_{i}.png"; subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",t,"-i",f"out/{n:02d}.mp4","-frames:v","1","-vf","scale=324:-1",f],check=True); im.append(Image.open(f))
S=Image.new("RGB",(324*min(7,len(im)),576*((len(im)+6)//7)))
for i,a in enumerate(im): S.paste(a,(324*(i%7),576*(i//7)))
S.save("v.png")
