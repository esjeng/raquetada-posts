import sys,re,subprocess,difflib,numpy as np; sys.path.insert(0,"/home/claude/jan"); from roteiro import R,CTA; import sherpa_onnx as so
W="/home/claude/tts/sherpa-onnx-whisper-small/small-"; r=so.OfflineRecognizer.from_whisper(encoder=W+"encoder.int8.onnx",decoder=W+"decoder.int8.onnx",tokens=W+"tokens.txt",language="pt",num_threads=1)
T=lambda s: re.sub(r"[^\w ]"," ",re.sub(r"\{([^|}]*)\|[^}]*\}",r"\1",s).lower()).split()
for n in map(int,sys.argv[1:]):
    a=np.frombuffer(subprocess.run(["ffmpeg","-loglevel","error","-i",f"out/{n:02d}.mp4","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32); txt=""
    cut=[0,len(a)] if len(a)<28*16000 else [0,len(a)//2,len(a)]
    for i in range(len(cut)-1): s=r.create_stream(); s.accept_waveform(16000,a[cut[i]:cut[i+1]]); r.decode_stream(s); txt+=" "+s.result.text
    A=T(" ".join(R[n][1]+[CTA])); B=T(txt); q=difflib.SequenceMatcher(None,A,B); print(n,round(q.ratio(),2),[" ".join(A[i:j])+" > "+" ".join(B[k:l]) for o,i,j,k,l in q.get_opcodes() if o!='equal'],flush=True)
