# alinhamento forçado português (FastConformer CTC): tempo de cada palavra e nota de clareza da pronúncia
import numpy as np, onnxruntime as ort, re, scipy.signal as sg
D="/home/claude/voz/d_ali/"; _s=None; TK=[l.rsplit(" ",1)[0] for l in open(D+"tokens.txt",encoding="utf-8").read().split("\n") if l]; BL=len(TK)-1
def _mel():
    f2m=lambda f: np.where(f<1000,f/(200/3),15+np.log(np.maximum(f,1)/1000)/(np.log(6.4)/27)); m2f=lambda m: np.where(m<15,m*200/3,1000*np.exp((np.log(6.4)/27)*(m-15)))
    fr=np.linspace(0,8000,257); p=m2f(np.linspace(f2m(np.array(0.)),f2m(np.array(8000.)),82)); W=np.zeros((80,257))
    for i in range(80): a,b,c=p[i:i+3]; W[i]=np.maximum(0,np.minimum((fr-a)/(b-a),(c-fr)/(c-b)))*2/(c-a)
    return W
MEL=_mel()
FORA=str.maketrans("üëïñ","uein")
def feats(x):
    x=np.append(x[0],x[1:]-.97*x[:-1]); x=np.pad(x,256); n=1+(len(x)-512)//160; w=np.zeros(512); w[56:456]=np.hanning(400); F=np.lib.stride_tricks.sliding_window_view(x,512)[::160][:n]*w; P=np.abs(np.fft.rfft(F,512))**2; m=np.log(P@MEL.T+2**-24); return ((m-m.mean(0))/(m.std(0,ddof=1)+1e-5)).T.astype(np.float32)
def logp(x):
    global _s
    if _s is None: o=ort.SessionOptions(); o.intra_op_num_threads=1; _s=ort.InferenceSession(D+"model.int8.onnx",o)
    f=feats(x); return _s.run(None,{"audio_signal":f[None],"length":np.array([f.shape[1]],np.int64)})[0][0]
def greedy(L):
    o=[]; p=-1
    for k in L.argmax(1):
        if k!=p and k!=BL: o.append(TK[k])
        p=k
    return "".join(o).replace("▁"," ").strip()
PUN=[TK.index(c) for c in ".,?" if c in TK]
def forced(L,words):
    """Viterbi sobre todas as segmentações das palavras em peças; devolve [(quadro inicial, quadro final, nota)] por palavra"""
    S="".join("▁"+w for w in words).lower().translate(FORA); own=[]; 
    for i,w in enumerate(words): own+=[i]*(len(w)+1)
    n=len(S); arcs=[(i,i+len(t),k) for i in range(n) for k,t in enumerate(TK) if k!=BL and t!="<unk>" and S.startswith(t.lower(),i)]; ends=[[] for _ in range(n+1)]; st=[a[0] for a in arcs]
    for q,a in enumerate(arcs): ends[a[1]].append(q)
    T=len(L); A=np.full(len(arcs),-1e9); B=np.full(n+1,-1e9); B[0]=0; bpA=np.zeros((T,len(arcs)),np.int32); bpB=np.zeros((T,n+1),np.int32); wend={j for j in range(1,n+1) if j==n or S[j]=="▁"}
    for t in range(T):
        nA=np.full(len(arcs),-1e9); nB=np.full(n+1,-1e9)
        for q,(i,j,k) in enumerate(arcs):
            b=A[q]; w=q+1                       # repete
            if B[i]>b: b=B[i]; w=0              # vindo do branco
            for r in ends[i]:
                if arcs[r][2]!=k and A[r]>b: b=A[r]; w=r+1
            nA[q]=b+L[t,k]; bpA[t,q]=w
        for j in range(n+1):
            b=B[j]; w=0
            for r in ends[j]:
                if A[r]>b: b=A[r]; w=r+1
            e=L[t,BL]
            if j in wend: e=max(e,L[t,PUN].max())
            nB[j]=b+e; bpB[t,j]=w
        A,B=nA,nB
    cand=[(B[n],-1)]+[(A[r],r) for r in ends[n]]; tot,cur=max(cand); path=[]; j=n
    for t in range(T-1,-1,-1):
        if cur==-1: path.append((t,-1)); w=bpB[t,j]; cur=-1 if w==0 else w-1
        else:
            path.append((t,cur)); w=bpA[t,cur]; 
            if w==0: j=arcs[cur][0]; cur=-1
            elif w-1!=cur: cur=w-1
    path.reverse(); R=[[None,None,[]] for _ in words]; CT=[None]*n
    for t,q in path:
        if q<0: continue
        i,j,k=arcs[q]; z=own[i]; r=R[z]
        if r[0] is None: r[0]=t
        r[1]=t; r[2].append(L[t,k])
        for c in range(i,j):
            if CT[c] is None: CT[c]=t
    return R,CT
def alinha(a,sr,words,sh=4):
    """tempos em segundos (média de 4 deslocamentos de 20 ms) + nota média e pior palavra"""
    x=sg.resample_poly(a.astype(np.float64),16000,sr) if sr!=16000 else a.astype(np.float64); x=x/np.abs(x).max()*.7; pad=4000; O=[]; Q=[]; C=[]
    for k in range(sh):
        y=np.concatenate([np.zeros(pad-k*320),x,np.zeros(4800)]); L=logp(y); R,CT=forced(L,words); C.append([(c*.08-(pad-k*320)/16000) if c is not None else np.nan for c in CT]); O.append([[r[0]*.08-(pad-k*320)/16000 if r[0] is not None else np.nan,r[1]*.08-(pad-k*320)/16000 if r[1] is not None else np.nan] for r in R]); Q.append([np.mean(r[2]) if r[2] else -20 for r in R])
        if k==0: g=greedy(L)
    return np.nanmean(np.array(O),0),np.mean(np.array(Q),0),g,np.nanmean(np.array(C),0)
