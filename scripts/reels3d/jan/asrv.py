import sys,re,json,hashlib,difflib,numpy as np,soundfile as sf,scipy.signal as sg; sys.path.insert(0,"/home/claude/jan"); from roteiro import R; import sherpa_onnx as so
W="/home/claude/tts/sherpa-onnx-whisper-small/small-"; r=so.OfflineRecognizer.from_whisper(encoder=W+"encoder.int8.onnx",decoder=W+"decoder.int8.onnx",tokens=W+"tokens.txt",language="pt",num_threads=2)
N=lambda s: re.sub(r"[^\w ]"," ",re.sub(r"\{([^|}]*)\|[^}]*\}",r"\1",s).lower()).split()
for n in map(int,sys.argv[1:]):
    d=0
    for i,l in enumerate(R[n][1]):
        h="/home/claude/jan/voz_alex/"+hashlib.md5(("alex|"+l).encode()).hexdigest()[:14]; a,sr=sf.read(h+".wav"); d+=len(a)/sr; a=sg.resample_poly(a,2,3) if sr==24000 else a; a=np.concatenate([np.zeros(3000),a,np.zeros(6000)]).astype(np.float32); s=r.create_stream(); s.accept_waveform(16000,a); r.decode_stream(s); A,B=N(l),N(s.result.text); q=difflib.SequenceMatcher(None,A,B)
        if q.ratio()<.999: print(n,i,round(q.ratio(),2),[" ".join(A[a_:b_])+" > "+" ".join(B[c_:d_]) for o,a_,b_,c_,d_ in q.get_opcodes() if o!='equal'],flush=True)
    print(n,'fala %.1f s'%d,flush=True)
