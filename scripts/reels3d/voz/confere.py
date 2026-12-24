# confere as falas montadas: transcrição (whisper) e tempo das palavras (CTC x fonemas)
import sys,json,difflib; sys.path[:0]=["/home/claude/voz"]; import numpy as np, soundfile as sf, ali; from amostra import rec,N,NUM; from fala4 import *; from gera import itens; from monta4 import OUT,chave,SR; import scipy.signal as sg
p,q=map(int,sys.argv[1:3]); DT=[]; I={v:k for k,v in EN.items()}
for z,(n,i,l) in enumerate(itens()):
    if z%q!=p: continue
    J=json.load(open(OUT+chave(l)+".json")); a,_=sf.read(J["f"],dtype="float32"); b=sg.resample_poly(a,16000,SR).astype(np.float32); s=rec.create_stream(); s.accept_waveform(16000,b/np.abs(b).max()*.7); rec.decode_stream(s); h=s.result.text
    T=N(" ".join(w for g in grupos(l) for w in ([x for x in g[0]] if g[0][0].lower()=="para" or len(g[0])>1 or g[1].split()[0].strip(".,!?:").lower() in I else g[1].split()))); H=[NUM.get(x,x) for x in N(h)]; dif=[" ".join(T[a0:a1])+">"+" ".join(H[b0:b1]) for o,a0,a1,b0,b1 in difflib.SequenceMatcher(None,T,H).get_opcodes() if o!="equal"]
    P=palavras(grupos(l)); C=ali.alinha(a,SR,[w[0] for w in P],4)[0]; W=J["words"]; G=grupos(l); g0=[]; k=0
    for g in G: g0.append(k); k+=len(g[0])
    first={}
    for j,(w,g,_) in enumerate(P): first.setdefault(g,j)
    d=[W[g0[g]][0]-C[first[g]][0] for g in range(1,len(G))]; DT+=d; w=[f"{W[g0[g+1]][2]}{x:+.2f}" for g,x in enumerate(d) if abs(x-.0)>.22]
    if dif or w: print(n,i,dif,w,flush=True)
DT=np.array(DT); print("diferença fonema-CTC: mediana %.3f, dp %.3f, |x|>0.2: %d de %d"%(np.median(DT),DT.std(),(np.abs(DT-np.median(DT))>.2).sum(),len(DT)))
