# sílaba tônica, formantes e pausas
import re,numpy as np,scipy.signal as sg; from scipy.linalg import solve_toeplitz
VO="aeiouáéíóúâêôãõàü"
def tonica(w):
    """índice da vogal tônica na palavra escrita"""
    w=w.lower(); v=[]; i=0
    while i<len(w):
        c=w[i]
        if c in VO:
            if c=="u" and i>0 and w[i-1] in "qg" and i+1<len(w) and w[i+1] in "eiéíêao" and w[i-1]=="q" or (c=="u" and i>0 and w[i-1]=="g" and i+1<len(w) and w[i+1] in "eiéíê"): i+=1; continue
            j=i
            if i+1<len(w) and ((c in "aeoáéóâêô" and w[i+1] in "iu") or (w[i:i+2] in("ão","õe","ãe"))): j=i+1
            v.append(i); i=j+1
        else: i+=1
    for i in v:
        if w[i] in "áéíóúâêôãõ": return i
    if not v: return None
    if re.search(r"(a|e|o|as|es|os|em|ens|am)$",w) and len(v)>1 and not re.search(r"(ai|ei|oi|ou|eu|au)s?$",w): return v[-2]
    return v[-1]
def f1f2(x10,t0,t1):
    s=x10[max(0,int(t0*10000)):max(0,int(t1*10000))]; n=300
    if len(s)<n+100: return np.nan,np.nan
    p=np.append(s[0],s[1:]-.97*s[:-1]); E=sorted((np.sum(s[i:i+n]**2),i) for i in range(0,len(s)-n,50))[-5:]; O=[]
    for _,i in E:
        w=p[i:i+n]*np.hamming(n); r=np.correlate(w,w,"full")[n-1:n+11]
        try: c=solve_toeplitz(r[:10]+np.r_[r[0]*1e-6,np.zeros(9)],r[1:11])
        except Exception: continue
        z=np.roots(np.r_[1,-c]); z=z[np.imag(z)>.01]; f=np.angle(z)*10000/2/np.pi; b=-np.log(np.abs(z)+1e-9)*10000/np.pi; g=sorted(f[(f>200)&(b<450)]); 
        if len(g)>1: O.append(g[:2])
    return tuple(np.median(np.array(O),0)) if O else (np.nan,np.nan)
def env10(a,sr): h=sr//100; return np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a),h)])
def vale(e,t0,t1,th=.02):
    """maior trecho silencioso entre t0 e t1: (início, fim) em quadros de 10 ms, ou o quadro mais baixo"""
    a,b=max(0,int(t0*100)),min(len(e),int(t1*100)+1); best=None; i=a
    while i<b:
        if e[i]<th:
            j=i
            while j<len(e) and e[j]<th: j+=1
            k=i
            while k>0 and e[k-1]<th: k-=1
            if best is None or j-k>best[1]-best[0]: best=(k,j)
            i=j
        else: i+=1
    if best: return best,True
    if b<=a: return (a,a),False
    k=a+int(np.argmin(e[a:b])); return (k,k),False
