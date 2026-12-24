import sys,re,difflib,json; sys.path[:0]=["/home/claude/voz"]
import motores as mt, numpy as np, soundfile as sf, scipy.signal as sg, subprocess, os; from motores import so; from texto import *
W="/home/claude/tts/sherpa-onnx-whisper-small/small-"; rec=so.OfflineRecognizer.from_whisper(encoder=W+"encoder.int8.onnx",decoder=W+"decoder.int8.onnx",tokens=W+"tokens.txt",language="pt",num_threads=2)
N=lambda s: re.sub(r"[^\w ]"," ",s.lower()).split(); NUM={"1":"um","2":"dois","3":"três","4":"quatro"}
def erro(a,sr,ref):
    b=sg.resample_poly(a,16000,sr).astype(np.float32); s=rec.create_stream(); s.accept_waveform(16000,b/np.abs(b).max()*.7); rec.decode_stream(s); H=[NUM.get(x,x) for x in N(s.result.text)]; T=N(limpo(ref)); q=difflib.SequenceMatcher(None,T,H); return sum(max(j-i,y-x) for o,i,j,x,y in q.get_opcodes() if o!="equal"),s.result.text
def corta(a,sr,th=.006):
    e=np.where(np.abs(a)>th)[0]; return a[max(0,e[0]-int(.03*sr)):e[-1]+int(.06*sr)]
def ger(v,t,sp):
    t=pra(falado(ordinal(t)))
    if v[:3]=="st3": a,sr=mt.st3(t,int(v[4:]),sp,16)
    else: a,sr=mt.piper2(mt.espeak(t),v,sp)[:2]
    return corta(a,sr),sr
FX={"st3":"highpass=f=70,equalizer=f=260:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1:g=2,highshelf=f=9500:g=1.5,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120:makeup=1.6,loudnorm=I=-16:TP=-1.5:LRA=7",
    "pip":"aresample=44100,highpass=f=75,equalizer=f=280:t=q:w=1.1:g=-2,equalizer=f=3200:t=q:w=1:g=2.5,aexciter=amount=1.4:drive=6:freq=6000:ceil=14500,highshelf=f=8000:g=3,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120:makeup=1.6,loudnorm=I=-16:TP=-1.5:LRA=7"}
LN=[R[4][1][0],R[4][1][1],R[4][1][-1],CTA] if __name__=="__main__" else []
if __name__=="__main__":
    print(LN)
    for v,sp in (("st3-6",1.08),("st3-5",1.08),("st3-7",.90),("st3-9",1.08),("faber",.84),("cadu",1.0)):
        out=[]; txt=[]; T=[]
        for l in LN:
            C=[]
            for k in range(4): a,sr=ger(v,l,sp); C.append((erro(a,sr,pra(ordinal(l))),len(a)/sr,a))
            C.sort(key=lambda c:(c[0][0],abs(c[1]-np.median([x[1] for x in C])))); out+=[C[0][2],np.zeros(int(.28*sr),np.float32)]; txt.append((C[0][0][0],C[0][0][1])); T.append(len(C[0][2])/sr+.28)
        a=np.concatenate(out); sf.write(f"am_{v}.wav",a/np.abs(a).max()*.8,sr); subprocess.run(["ffmpeg","-loglevel","error","-y","-i",f"am_{v}.wav","-af",FX["st3" if v[:3]=="st3" else "pip"],"-ar","44100","-ac","1",f"amx_{v}.wav"],check=True)
        json.dump(T,open(f'amx_{v}.json','w')); print(v,round(len(a)/sr,1),"s |",round(sum(len(limpo(l)) for l in LN)/(len(a)/sr-1.1),1),"car/s |",txt,flush=True)
