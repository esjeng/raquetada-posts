# escolhe a melhor tomada de cada fala, acerta pausas, trata o som e grava jan/voz4/<h>.wav + .json (tempo por palavra mostrada)
import sys,json,os,hashlib,subprocess; sys.path[:0]=["/home/claude/voz"]; import numpy as np, soundfile as sf
from fala4 import *; from gera import itens,cod,vel_de,SID,VEL,PAS; from medir2 import certo; from vogais import AE,FE,AO,FO
OUT="/home/claude/jan/voz4/"; os.makedirs(OUT,exist_ok=True); SR=44100
FXV="highpass=f=70,equalizer=f=260:t=q:w=1.1:g=-2,equalizer=f=3400:t=q:w=1:g=2,highshelf=f=9500:g=1.5,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120:makeup=1.6"
PAUSA={"Cinco! Quatro! Três! Dois! Um!":.40}
ALVO={".":.27,"?":.30,"!":.28,";":.18}
ING={x for v in EN.values() for x in v.split()}|{"pra","pro","pras","pros","quê"}|set(FIX.values())
def chave(l): return hashlib.md5(("st3-5|"+l).encode()).hexdigest()[:14]
def quieto(e,t0,t1,th):
    """trecho mais longo abaixo de th entre t0 e t1 (quadros de 5 ms) ou o ponto mais baixo"""
    a,b=max(0,int(t0*200)),min(len(e)-1,int(t1*200)); best=None; i=a
    while i<=b:
        if e[i]<th:
            j=i
            while j<len(e) and e[j]<th: j+=1
            k=i
            while k>0 and e[k-1]<th: k-=1
            if best is None or j-k>best[1]-best[0]: best=(k,j)
            i=j
        else: i+=1
    if best: return best[0]/200,best[1]/200,0.
    k=a+int(np.argmin(e[a:b+1])); return k/200,k/200,float(e[k])
def env5(a): h=SR//200; m=np.abs(a).max(); return np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a)-h//2,h)])/m
def carrega(l):
    G=grupos(l); t=falado(G); P=palavras(G); h=cod(t,vel_de(l)); D=json.load(open(f"tk/{h}.json")); F=json.load(open(f"tk/{h}.fon.json")); return G,t,P,h,D,F
def limites(f,i,e):
    p,q=f[i],f[i+1]; a=max(p["b"]-.14,(p["a"]+p["b"])/2); b=min(q["a"]+.14,(q["a"]+q["b"])/2); return quieto(e,a,max(a+.02,b),.035)
def pontua(l):
    G,t,P,h,D,F=carrega(l); N=len(P); med=np.median([d["dur"] for d in D]); Q=np.array([d["nota"] for d in D]); bq=Q.max(0); R_=[]
    pt=re.findall(r"[\wÀ-ÿ-]+(\W*)",t)
    for k,(d,f) in enumerate(zip(D,F)):
        if f is None: R_.append((99,k,["contagem"])); continue
        a=np.load(f"tk/{h}_{k}.npy"); e=env5(a); s=0; o=[]
        for i,(w,_,_) in enumerate(P):
            r=min(4,max(0,bq[i]-Q[k][i]-.15)); ab=0 if w.lower() in ING else min(4,max(0,-Q[k][i]-1.0)); s+=r*.8+ab*.5
            if r>1 or ab>1: o.append(f"{w}:{Q[k][i]:.1f}")
            v=f[i].get("ton"); x=w.lower()
            if v and v[1] and v[1]<900:
                er=0
                if x in AE and v[1]<455: er=(455-v[1])/60
                if x in AO and v[1]<470: er=(470-v[1])/60
                if x in FE and v[1]>515: er=(v[1]-515)/60
                if x in FO and v[1]>(560 if x in('força','corpo') else 520): er=(v[1]-520)/60
                if er>0: s+=min(2.5,er+.4); o.append(f"{x}~{v[1]}")
        for i in range(N-1):
            p=pt[i].strip(); u,v,b=limites(f,i,e)
            if any(c in ".?!" for c in p):
                if b>.10: s+=1.6; o.append(f"sem pausa após {P[i][0]}")
                elif v-u<.05: s+=.4
            elif not p and v-u>.13: s+=(v-u)/.13; o.append(f"pausa {v-u:.2f} após {P[i][0]}")
        q=abs(np.log(d["dur"]/med)); s+=max(0,q-.05)*12
        R_.append((round(float(s),2),k,o))
    return sorted(R_),(G,t,P,h,D,F,pt)
def monta(l,k,X):
    G,t,P,h,D,F,pt=X; a=np.load(f"tk/{h}_{k}.npy"); f=F[k]; e=env5(a); ins=[]
    S=[[r["a"],r["b"]] for r in f]; S[0][0]=0.; S[-1][1]=len(a)/SR-.05
    for i in range(len(P)-1):
        u,v,b=limites(f,i,e); p=[c for c in pt[i] if c in ALVO]
        if v-u>=.04: S[i][1],S[i+1][0]=u,v            # palavra termina onde o silêncio começa
        elif S[i+1][0]<S[i][1]: S[i][1]=S[i+1][0]
        if not p: continue
        al=PAUSA.get(l,ALVO[p[-1]])
        if b<=.10 and v-u<al: ins.append(((u+v)/2,al-(v-u),i))
    o=[]; c=0
    for m,g,i in ins:
        j=int(m*SR); x=a[c:j].copy(); n=min(len(x),int(.012*SR)); x[-n:]*=np.linspace(1,0,n)**.5; o+=[x,np.zeros(int(g*SR),np.float32)]; a[j:j+n]*=np.linspace(0,1,n)**.5; c=j
        for z in range(i+1,len(S)): S[z]=[S[z][0]+g,S[z][1]+g]
    o.append(a[c:]); a=np.concatenate(o); d=len(a)/SR; W=[]; j=0
    for g,(ws,_) in enumerate(G):
        z=[i for i,p in enumerate(P) if p[1]==g]; t0,t1=max(0,S[z[0]][0]),min(d,S[z[-1]][1])
        for q,w in enumerate(ws): W.append([round(t0+(t1-t0)*q/len(ws),3),round(t0+(t1-t0)*(q+1)/len(ws),3),w])
    H=OUT+chave(l); sf.write("/tmp/_v.wav" if 0 else H+"_b.wav",np.concatenate([a,np.zeros(int(.25*SR),np.float32)])/np.abs(a).max()*.8,SR); subprocess.run(["ffmpeg","-loglevel","error","-y","-i",H+"_b.wav","-af",FXV,"-ar","44100","-ac","1","-t",str(d+.02),H+".wav"],check=True); os.remove(H+"_b.wav"); json.dump(dict(f=H+".wav",dur=round(d,3),words=W,text=l,tomada=k),open(H+".json","w"),ensure_ascii=False); return d,W
if __name__=="__main__":
    tot=0; car=0; SO=set(sys.argv[1:])
    for n,i,l in itens():
        if SO and f'{n}.{i}' not in SO: continue
        try: R_,X=pontua(l)
        except FileNotFoundError: print(n,i,"falta"); continue
        s,k,o=R_[0]; d,W=monta(l,k,X); tot+=d; car+=len(X[1]); print(n,i,f"nota {s} t{k} {d:.2f}s {len(X[1])/d:.1f}c/s",o if s>.8 else "","|",X[1] if s>1.5 else "",[r[0] for r in R_] if s>1.5 else "")
    print("total",round(tot,1),"s",round(car/tot,1),"car/s")
