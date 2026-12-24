import numpy as np
def load(f):
    L=open(f).read().split("\n"); names=[];par=[];off=[];ch=[];st=[];cur=-1;i=0;end=False
    while "MOTION" not in L[i]:
        t=L[i].split()
        if not t: i+=1; continue
        if t[0] in("ROOT","JOINT"): names.append(t[1]);par.append(st[-1] if st else -1);off.append(None);ch.append(None);cur=len(names)-1
        elif t[0]=="End": names.append(names[cur]+"_end");par.append(cur);off.append(None);ch.append([]);cur=len(names)-1
        elif t[0]=="{": st.append(cur)
        elif t[0]=="}": st.pop(); cur=st[-1] if st else -1
        elif t[0]=="OFFSET": off[cur]=[float(x) for x in t[1:]]
        elif t[0]=="CHANNELS": ch[cur]=t[2:]
        i+=1
    n=int(L[i+1].split()[1]); dt=float(L[i+2].split()[-1]); D=np.array([[float(x) for x in l.split()] for l in L[i+3:i+3+n]])
    return names,np.array(par),np.array(off),ch,dt,D
def rot(ax,a):
    a=np.radians(a); c,s=np.cos(a),np.sin(a); o=np.zeros_like(a); e=np.ones_like(a)
    m={"X":[[e,o,o],[o,c,-s],[o,s,c]],"Y":[[c,o,s],[o,e,o],[-s,o,c]],"Z":[[c,-s,o],[s,c,o],[o,o,e]]}[ax]
    return np.moveaxis(np.array(m),-1,0)
def fk(f):
    names,par,off,ch,dt,D=load(f); T=len(D); P=np.zeros((T,len(names),3)); R=np.zeros((T,len(names),3,3)); k=0; LR=[];LT=[]
    for j in range(len(names)):
        r=np.tile(np.eye(3),(T,1,1)); t=np.tile(off[j],(T,1))
        for c in ch[j]:
            if c.endswith("position"): t[:,"XYZ".index(c[0])]=D[:,k]+(0 if par[j]>=0 else 0)
            else: r=r@rot(c[0],D[:,k])
            k+=1
        if par[j]<0: P[:,j]=t;R[:,j]=r
        else: P[:,j]=P[:,par[j]]+np.einsum("tij,tj->ti",R[:,par[j]],t); R[:,j]=R[:,par[j]]@r
    return names,par,off,dt,P,R
