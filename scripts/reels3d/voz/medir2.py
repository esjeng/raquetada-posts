# mede todas as tomadas prontas: limites de palavra por fonema e formantes das vogais tônicas e finais -> tk/<h>.fon.json
import sys,json,os; sys.path[:0]=["/home/claude/voz"]; import numpy as np, scipy.signal as sg, fone; from fala4 import *; from gera import itens,cod,vel_de; from medir import f1f2
NOR={"raquéte":"raquete","dêsça":"desça","gêlo":"gelo","devôlva":"devolva","escôlha":"escolha","désce":"desce","conséguem":"conseguem","méde":"mede","péde":"pede","móre":"more"}
def certo(t):
    """grafia normal para o fonetizador (as formas com acento forçado só servem à voz)"""
    return re.sub(r"[\wÀ-ÿ]+",lambda m: (lambda w: (NOR[w.lower()].capitalize() if w[0].isupper() else NOR[w.lower()]) if w.lower() in NOR else w)(m.group(0)),t)
def mede2(a,t,P):
    x16=sg.resample_poly(a,16000,44100); x10=sg.resample_poly(a,10000,44100); W=fone.separa(fone.casa(x16,fone.fonemas(certo(t)))); O=[]
    if len(W)!=len(P): return None
    for (w,_,_),q in zip(P,W):
        s=[k for k,p in enumerate(q) if p[0]=="ˈ"]; r=dict(w=w,a=q[0][1],b=q[-1][2]); V=[p for p in q if p[0] in fone.VOG]
        F=lambda v: [None if np.isnan(z) else round(float(z)) for z in f1f2(x10,(v[1]+v[2])/2-max(.03,(v[2]-v[1])*.4),(v[1]+v[2])/2+max(.03,(v[2]-v[1])*.4))]
        if s:
            v=next((p for p in q[s[0]:] if p[0] in fone.VOG),None)
            if v: r["ton"]=[v[0]]+F(v)+[round(v[2]-v[1],3)]
            if V and v is not V[-1] and w[-1].lower() in "oe": r["fin"]=[w[-1].lower()]+F(V[-1])
        O.append(r)
    return O
if __name__=="__main__":
    p,q=(int(x) for x in sys.argv[1:3]) if len(sys.argv)>2 else (0,1); SO=set(sys.argv[3:])
    for z,(n,i,l) in enumerate(itens()):
        if z%q!=p or (SO and f'{n}.{i}' not in SO): continue
        G=grupos(l); P=palavras(G); t=falado(G); h=cod(t,vel_de(l)); k=0; f=f"tk/{h}.fon.json"; D=json.load(open(f)) if os.path.exists(f) else []
        while os.path.exists(f"tk/{h}_{len(D)}.npy"): D.append(mede2(np.load(f"tk/{h}_{len(D)}.npy"),t,P)); k=1
        if k: json.dump(D,open(f,"w"),ensure_ascii=False)
        if any(d is None for d in D): print("contagem",n,i,t)
