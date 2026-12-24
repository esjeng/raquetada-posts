# gera várias tomadas de cada fala: gera.py <parte> <de quantas> <tomadas> [chaves...]
import sys,os,json,hashlib,time; sys.path[:0]=["/home/claude/voz"]; import numpy as np, soundfile as sf, scipy.signal as sg, re
import motores as mt, ali; from amostra import corta; from fala4 import *; from medir import *
os.makedirs("/home/claude/voz/tk",exist_ok=True); SID=5; VEL=1.08; PAS=16
def itens():
    o=[(1,"C",CTA)]
    for n in sorted(R): o+=[(n,i,l) for i,l in enumerate(R[n][1])]
    return o
def cod(t,vel=VEL): return hashlib.md5(f"{t}|{SID}|{vel}|{PAS}".encode()).hexdigest()[:12]
def mede(a,sr,P):
    W=[p[0] for p in P]; T,Q,g,C=ali.alinha(a,sr,W,2); e=env10(a,sr); x10=sg.resample_poly(a,10000,sr); d=len(a)/sr; k=0; V=[]; pau=[]
    for i,w in enumerate(W):
        z=tonica(w); V.append([round(float(q),1) for q in f1f2(x10,C[k+1+z]-.05,C[k+1+z]+.13)] if z is not None and not np.isnan(C[k+1+z]) else None); k+=len(w)+1
        if i<len(W)-1: (u,v),ok=vale(e,T[i][1],T[i+1][0]+.12); pau.append([round((v-u)/100,2) if ok else 0,round(float(e[u:v+1].min()) if v>=u and u<len(e) else 1,3)])
    return dict(dur=round(d,3),ini=[round(float(t[0]),3) for t in T],fim=[round(float(t[1]),3) for t in T],nota=[round(float(q),2) for q in Q],ouvido=g,vog=V,pau=pau)
VJ='/home/claude/voz/vels.json'
def vel_de(l): return (json.load(open(VJ)) if os.path.exists(VJ) else {}).get(l,VEL)
def tomada(t,P,vel=VEL):
    a,sr=mt.st3(t,SID,vel,PAS); a=corta(a,sr); return a,sr,mede(a,sr,P)
if __name__=="__main__":
    p,q,K=map(int,sys.argv[1:4]); SO=set(sys.argv[4:]); I=[x for x in itens() if not SO or f'{x[0]}.{x[1]}' in SO]; t0=time.time()
    for z,(n,i,l) in enumerate(I):
        if z%q!=p: continue
        G=grupos(l); t=falado(G); P=palavras(G); vl=vel_de(l); h=cod(t,vl); f=f"tk/{h}.json"; D=json.load(open(f)) if os.path.exists(f) else []
        while len(D)<K: a,sr,m=tomada(t,P,vl); np.save(f"tk/{h}_{len(D)}.npy",a.astype(np.float32)); D.append(m); json.dump(D,open(f,"w"),ensure_ascii=False)
        print(n,i,h,len(D),round(time.time()-t0),"s",flush=True)
