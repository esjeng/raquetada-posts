import sys,json,os; sys.path[:0]=["/home/claude/voz"]; import numpy as np, fone; from fala4 import *; from gera import itens,cod; from medir2 import certo; from medir import env10
def taxa(l,vel=1.08):
    """fonemas por segundo de fala efetiva (sem pausas), média das tomadas"""
    G=grupos(l); t=falado(G); h=cod(t,vel); nf=len(re.findall(r"[^\sˈˌ,.!?̃ː]",fone.fonemas(certo(t)))); r=[]
    for k in range(6):
        if not os.path.exists(f"tk/{h}_{k}.npy"): continue
        a=np.load(f"tk/{h}_{k}.npy"); e=env10(a,44100); e=e/e.max(); q=e<.03; s=0; i=0
        while i<len(q):
            if q[i]:
                j=i
                while j<len(q) and q[j]: j+=1
                if j-i>=7: s+=j-i
                i=j
            else: i+=1
        r.append(nf/((len(e)-s)/100))
    return np.mean(r) if r else None,nf
if __name__=="__main__":
    T=[(taxa(l)[0],n,i,l) for n,i,l in itens()]; v=np.array([t[0] for t in T]); print("média %.1f mediana %.1f dp %.1f"%(v.mean(),np.median(v),v.std())); print("amostra",[round(t[0],1) for t in T if (t[1],t[2]) in ((4,0),(4,1),(4,4),(1,"C"))])
    for t in sorted(T,key=lambda t:t[0])[:14]+sorted(T,key=lambda t:t[0])[-34:]: print(round(t[0],1),t[1],t[2],t[3][:70])
