# Movimento v4: capturas reais de tênis (Tennis-MoCap, CC BY-SA 3.0) + CMU -> dois corpos (ela e ele)
import numpy as np, sys
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation as Ro
from scipy.interpolate import PchipInterpolator as PC
from scipy.signal import find_peaks
sys.path.insert(0,"/home/claude/r3d"); from bvh import fk
LEG,AN=.855,.088
BF=dict(TH=.435,SH=.42,UA=.265,FA=.245,hipw=.092,shw=.158,sp=(.120,.145,.175),nk=.07,k=1.0)
BM=dict(TH=.456,SH=.440,UA=.287,FA=.264,hipw=.086,shw=.188,sp=(.122,.155,.190),nk=.070,k=.896/.855)
J=["Hips","LowerBack","Spine","Spine1","Neck1","Head"]+[s+b for s in("Left","Right") for b in("Shoulder","Arm","ForeArm","Hand","UpLeg","Leg","Foot")]
Ji={n:i for i,n in enumerate(J)}
HEEL=np.array([[0,-AN,-.07],[0,-AN,.125]])
nz=lambda v: v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
ss=lambda x: (lambda c:c*c*c*(c*(6*c-15)+10))(np.clip(x,0,1))
def nlerp(a,b,w): b=np.where((a*b).sum(-1,keepdims=True)<0,-b,b); return nz(a*(1-w)+b*w)
def qrot(q,v): return Ro.from_quat(q).apply(v)
def cont(Q):
    Q=Q.copy()
    for i in range(1,len(Q)): f=(Q[i]*Q[i-1]).sum(-1)<0; Q[i][f]*=-1
    return Q
G=lambda X,s: gaussian_filter1d(X,s,axis=0)
class Take:
    pass
def flatfoot(Q,A,dt,sd):
    v=np.linalg.norm(np.gradient(A,dt,axis=0),axis=1); ok=(v<.30)&(A[:,1]<AN+.03)
    if ok.sum()>6:
        q=Q[:,Ji[sd+"Foot"]]; loc=nz(np.median(Ro.from_quat(q[ok]).inv().apply([0,1,0]),0)); fix,_=Ro.align_vectors([loc],[[0,1,0]]); Q[:,Ji[sd+"Foot"]]=(Ro.from_quat(q)*fix).as_quat()
def lockfeet(A,Q,dt,vmax=1.0,h=.04):
    """a parte da sola que encosta no chão fica parada; fora do apoio a correção se dissolve"""
    R=Ro.from_quat(Q); H,B=[A+R.apply(x) for x in HEEL]; gv=lambda X: np.linalg.norm(np.gradient(G(X,2),dt,axis=0)[:,[0,2]],axis=1); vB,vH=gv(B),gv(H)
    lo=np.minimum(B[:,1],H[:,1]); con=(lo<np.percentile(lo,8)+h)&(np.minimum(vB,vH)<vmax); d=np.zeros_like(A); n=len(A); m=max(4,int(.05/dt)); out=[]; i=0
    while i<n:
        if not con[i]: i+=1; continue
        j=i
        while j<n and con[j]: j+=1
        if j-i>=m:
            wB=ss((H[i:j,1]-B[i:j,1]+.02)/.04)[:,None]; dv=np.gradient(B[i:j],axis=0)*wB+np.gradient(H[i:j],axis=0)*(1-wB); c=np.cumsum(dv,0); c-=c[(j-i)//2]; e=-c; e[:,1]=-np.minimum(B[i:j,1],H[i:j,1]); 
            r=np.linalg.norm(e[:,[0,2]],axis=1,keepdims=True); e[:,[0,2]]*=np.minimum(1,.10/np.maximum(r,1e-6))**.5 if False else 1; d[i:j]=e; out.append((i,j))
        i=j
    f=np.zeros_like(d); w=np.zeros(n,bool)
    for a,b in out: f[a:b]=d[a:b]; w[a:b]=True
    for q,(a,b) in enumerate(out):
        ka=min(int(.16/dt),(a-out[q-1][1])//1 if q else 10**6); kb=min(int(.16/dt),(out[q+1][0]-b) if q+1<len(out) else 10**6)
        for u in range(1,ka+1):
            if a-u>=0 and not w[a-u]: f[a-u]+=d[a]*(1-ss(u/(ka+1)))
        for u in range(1,kb+1):
            if b-1+u<n and not w[b-1+u]: f[b-1+u]+=d[b-1]*(1-ss(u/(kb+1)))
    return A+G(f,1.6)
def finish(root,aL,aR,Q,dt,rest,sm=1.6,lock=True,ex=None):
    c=Take(); c.dt=dt; Q=cont(Q); c.root,c.aL,c.aR=[G(X,sm) for X in(root,aL,aR)]; c.Q=nz(G(Q,sm)); c.rest=rest; c.ex=ex or {}
    if lock: c.aL=lockfeet(c.aL,c.Q[:,Ji["LeftFoot"]],dt); c.aR=lockfeet(c.aR,c.Q[:,Ji["RightFoot"]],dt)
    c.t0=0.; c.org=c.root[0]*[1,0,1]; c.head=0.; c.T=(len(root)-1)*dt; return c
def cmu(name,a=0,b=99,sm=1.6,lock=True,head=None):
    n,p,o,dt,P,R=fk(f"/home/claude/r3d/bvh/{name}.bvh"); ix=n.index; s=LEG/(np.linalg.norm(o[ix("LeftLeg")])+np.linalg.norm(o[ix("LeftFoot")])); P=(P*s)[1:]; R=R[1:]
    rest={k:nz(o[ix(k)]) for k in("LeftLeg","LeftFoot","RightLeg","RightFoot","LeftForeArm","LeftHand","RightForeArm","RightHand","LeftArm","RightArm")}
    P[:,:,1]-=np.percentile(np.minimum(P[4:,ix("LeftFoot"),1],P[4:,ix("RightFoot"),1]),3)-AN
    Q=cont(np.stack([Ro.from_matrix(R[:,ix(k)]).as_quat() for k in J],1)); aL,aR=P[:,ix("LeftFoot")].copy(),P[:,ix("RightFoot")].copy()
    flatfoot(Q,aL,dt,"Left"); flatfoot(Q,aR,dt,"Right"); i0,i1=int(a/dt),min(len(P),int(b/dt)); c=finish(P[:,0],aL,aR,Q,dt,rest,sm,lock); cut(c,i0,i1); 
    d=c.root[-1]-c.root[0]; c.head=-np.arctan2(d[0],d[2]) if head is None and np.hypot(d[0],d[2])>1.2 else (head or 0.); c.t0=a; return c
def cut(c,i0,i1):
    for k in("root","aL","aR","Q"): setattr(c,k,getattr(c,k)[i0:i1])
    c.ex={k:v[i0:i1] for k,v in c.ex.items()}; c.org=c.root[0]*[1,0,1]; c.T=(i1-i0-1)*c.dt
TM="/home/claude/r3d/tmc/repo/data/"
def tennis(name,a=0,b=99,sm=1.3,info=False):
    n,p,o,dt,P,R=fk(TM+name+".bvh"); ix=n.index; s=LEG/(np.linalg.norm(o[ix("LeftKnee")])+np.linalg.norm(o[ix("LeftAnkle")])); P=(P*s)[1:]; R=R[1:]; q=lambda k: Ro.from_matrix(R[:,ix(k)]).as_quat()
    m={"Hips":"Hips","Spine1":"Chest","Neck1":"Neck","Head":"Head"}
    for sd in("Left","Right"):
        for u,v in(("Shoulder","Collar"),("Arm","Shoulder"),("ForeArm","Elbow"),("Hand","Wrist"),("UpLeg","Hip"),("Leg","Knee"),("Foot","Ankle")): m[sd+u]=sd+v
    Q=np.zeros((len(P),len(J),4)); 
    for k,v in m.items(): Q[:,Ji[k]]=q(v)
    Q[:,Ji["LowerBack"]]=nlerp(Q[:,0],Q[:,Ji["Spine1"]],.34); Q[:,Ji["Spine"]]=nlerp(Q[:,0],Q[:,Ji["Spine1"]],.70); Q=cont(Q)
    X=lambda v: np.array(v,float); rest=dict(LeftLeg=X([0,-1,0]),LeftFoot=X([0,-1,0]),RightLeg=X([0,-1,0]),RightFoot=X([0,-1,0]),LeftForeArm=X([1,0,0]),LeftHand=X([1,0,0]),RightForeArm=X([-1,0,0]),RightHand=X([-1,0,0]),LeftArm=X([1,0,0]),RightArm=X([-1,0,0]))
    aL,aR=P[:,ix("LeftAnkle")].copy(),P[:,ix("RightAnkle")].copy(); root=P[:,0].copy(); g=np.percentile(np.minimum(aL[:,1],aR[:,1]),4)-AN
    for A in(aL,aR,root): A[:,1]-=g
    flatfoot(Q,aL,dt,"Left"); flatfoot(Q,aR,dt,"Right")
    # raquete: eixo fixo na mão, medido nos quadros em que a mão esquerda segura a garganta
    rw,re,lw,le=[P[:,ix(k)] for k in("RightWrist","RightElbow","LeftWrist","LeftElbow")]; Rw=R[:,ix("RightWrist")]; v=np.linalg.norm(np.gradient(G(rw,1.5),dt,axis=0),axis=1)
    rc=rw+nz(rw-re)*.06; lc=lw+nz(lw-le)*.07; D=np.linalg.norm(lc-rc,axis=1); near=(v<1.5)&(D<.40)&(D>.09); loc=np.einsum("tji,tj->ti",Rw,nz(lc-rc)); d=nz(loc[near].mean(0)); 
    for _ in range(3): k=(loc@d)>.85; d=nz(loc[near&k].mean(0))
    dW=Rw@d; V=np.gradient(G(rw,1.5),dt,axis=0); pk,_=find_peaks(v,height=4.2,distance=int(.9/dt)); hits=[]; nl=[]
    for c0 in pk:
        h=nz(V[c0]*[1,0,1]); s_=dW[c0-3:c0+16]@h; z=np.where((s_[:-1]<0)&(s_[1:]>=0))[0]
        if len(z): c1=c0-3+z[0]+1; hits.append((c1,h)); nl.append(Rw[c1].T@h)
    nl=np.array(nl); nm=nz(np.median(nl,0)); nm=nz(nm-d*(nm@d)); nW=Rw@nm
    al=np.einsum("ti,ti->t",lc-rc,dW); pe=np.linalg.norm(lc-rc-al[:,None]*dW,axis=1); w=ss((.30-pe)/.14)*ss((al+.02)/.08)*ss((.50-al)/.12)
    c=finish(root,aL,aR,Q,dt,rest,sm,True,dict(rkd=G(dW,.8),rkn=G(nW,.8),lw=G(w,4),la=G(np.clip(al,.10,.30),4)))
    H=[(x*dt,-np.arctan2(h[0],h[2])) for x,h in hits]; c.hits=H; c.disp=np.linalg.norm(loc[near].mean(0)); c.near=near.sum(); c.d=d; c.spread=np.round(np.linalg.norm(nl.mean(0)),2)
    i0,i1=int(a/dt),min(len(P),int(b/dt)); cut(c,i0,i1); c.t0=i0*dt; return c
def at(c,t,yaw=0,pos=(0,0,0),B=BF,org=None):
    x=(t-c.t0)/c.dt; n=len(c.root); x=np.clip(x,0,n-1.001); i=int(x); f=x-i; j=i+1; o=c.org if org is None else org; Y=Ro.from_euler("y",yaw+c.head); pos=np.asarray(pos,float); k=B["k"]; dn=np.array([0,AN*(k-1),0])
    L=lambda X: Y.apply(((X[i]*(1-f)+X[j]*f)-o)*k)+pos-dn; r=dict(root=L(c.root),aL=L(c.aL),aR=L(c.aR),Q=(Y*Ro.from_quat(nlerp(c.Q[i],c.Q[j],f))).as_quat(),rest=c.rest)
    if "rkd" in c.ex: r["rkd"]=Y.apply(nz(c.ex["rkd"][i]*(1-f)+c.ex["rkd"][j]*f)); r["rkn"]=Y.apply(nz(c.ex["rkn"][i]*(1-f)+c.ex["rkn"][j]*f)); r["lw"]=c.ex["lw"][i]*(1-f)+c.ex["lw"][j]*f; r["la"]=c.ex["la"][i]*(1-f)+c.ex["la"][j]*f
    return r
def mix(A,B,w):
    if w<=0: return A
    if w>=1: return B
    o={k:A[k]*(1-w)+B[k]*w for k in("root","aL","aR")}; o["Q"]=nlerp(A["Q"],B["Q"],w); o["rest"]={k:nz(A["rest"][k]*(1-w)+B["rest"][k]*w) for k in A["rest"]}
    for k in("rkd","rkn"):
        if k in A and k in B: o[k]=nz(A[k]*(1-w)+B[k]*w)
    if "lw" in A and "lw" in B: o["lw"]=A["lw"]*(1-w)+B["lw"]*w; o["la"]=A["la"]*(1-w)+B["la"]*w
    return o
def chain(T,w=.17):
    """emenda capturas da mesma pessoa no ponto em que as poses e velocidades mais se parecem"""
    dt=T[0].dt; W=int(w/dt)
    def norm(c): 
        Y=Ro.from_euler("y",c.head); r=Y.apply(c.root-c.org); aL=Y.apply(c.aL-c.org); aR=Y.apply(c.aR-c.org); Q=(np.stack([(Y*Ro.from_quat(c.Q[:,j])).as_quat() for j in range(len(J))],1)); return [r,aL-r*[1,0,1],aR-r*[1,0,1],cont(Q)]
    A=norm(T[0]); rest=T[0].rest; log=[]
    for c in T[1:]:
        B=norm(c); na,nb=len(A[0]),len(B[0]); best=(9,0,0); vA=np.gradient(A[0],dt,axis=0); vB=np.gradient(B[0],dt,axis=0); 
        fa=np.concatenate([A[1],A[2]],1); fb=np.concatenate([B[1],B[2]],1); ga=np.gradient(fa,dt,axis=0)*.07; gb=np.gradient(fb,dt,axis=0)*.07
        for i in range(max(int(na-.66/dt),int(na*.40) if na<1.5/dt else 0),na-W-1,2):
            for j in range(2,int(nb*.42),2):
                e=np.abs(fa[i:i+W:4]-fb[j:j+W:4]).mean()+np.abs(ga[i:i+W:4]-gb[j:j+W:4]).mean()
                if e<best[0]: best=(e,i,j)
        e,i,j=best; log.append((round(float(e),3),round(i*dt,2),round(j*dt,2))); u=ss(np.arange(W)/(W-1))[:,None]
        def cat(x,y,quat=False):
            m=nlerp(x[i:i+W],y[j:j+W],u[...,None]) if quat else x[i:i+W]*(1-u)+y[j:j+W]*u; return np.concatenate([x[:i],m,y[j+W:]])
        v=cat(vA,vB); r=np.cumsum(v,0)*dt; r-=r[0]; r[:,1]=cat(A[0],B[0])[:,1]; A=[r,cat(A[1],B[1]),cat(A[2],B[2]),cont(cat(A[3],B[3],True))]
    r=A[0]; h=r*[1,0,1]; c=finish(r,A[1]+h,A[2]+h,A[3],dt,rest,1.2,True); c.log=log; return c
def mirror(c):
    m=Take(); S=np.array([-1,1,1.]); m.dt,m.t0,m.T=c.dt,c.t0,c.T; m.root=c.root*S; m.aL=c.aR*S; m.aR=c.aL*S; Q=c.Q.copy(); sw=lambda k: k.replace("Left","@").replace("Right","Left").replace("@","Right")
    for k in J: Q[:,Ji[k]]=c.Q[:,Ji[sw(k)]]*[1,-1,-1,1]
    m.Q=Q; m.rest={k:c.rest[sw(k)]*S for k in c.rest}; m.org=m.root[0]*[1,0,1]; m.head=-c.head; m.ex={}; return m
def ik(H,T,pole,a,b,r0=.955,r1=.040):
    """perna/braço de 2 ossos com limite suave: perto da extensão a junta não dá tranco; o osso cede até ~2% (invisível)"""
    d=T-H; L=np.linalg.norm(d); S=a+b; r=L/S; rs=r if r<r0 else r0+r1*(1-np.exp(-(r-r0)/r1)); Ls=max(rs*S,abs(a-b)+.02); u=d/max(L,1e-9)
    st=L/Ls; lim=1.035
    if st>lim: st=lim+.03*(1-np.exp(-(st-lim)/.03)); T=H+u*Ls*st
    x=(a*a-b*b+Ls*Ls)/(2*Ls); h=np.sqrt(max(a*a-x*x,0)); p=pole-H; p=nz(p-u*(p@u)); return H+u*x*st+p*h,T
def carry(Q,ready,w):
    """aproxima o braço da raquete da posição em que o tenista a carrega (relativa ao tronco)"""
    C=Ro.from_quat(Q[Ji["Spine1"]])
    for k,wk in w.items():
        if wk>0: Q[Ji[k]]=nlerp(Q[Ji[k]],(C*Ro.from_quat(ready[k])).as_quat(),wk)
    return Q
class Spin:
    """orientação com inércia (raquete): segue o alvo com atraso e pequeno balanço"""
    def __init__(s,f=5.5,z=.62): s.w=2*np.pi*f; s.z=z; s.q=None
    def step(s,T,dt):
        if s.q is None: s.q=T; s.v=np.zeros(3); return T
        e=(T*s.q.inv()).as_rotvec(); n=max(1,int(np.ceil(dt/.002))); h=dt/n
        for _ in range(n): e=(T*s.q.inv()).as_rotvec(); s.v+=(e*s.w**2-2*s.z*s.w*s.v)*h; s.q=Ro.from_rotvec(s.v*h)*s.q
        return s.q
def rkframe(d,n): d=nz(d); n=nz(n-d*(n@d)); return Ro.from_matrix(np.stack([np.cross(d,n),d,n],1))
def build(ps,B=BF,larm=None,rarm=None,racket=None,lh=0,look=None,rkhand="R"):
    Q=ps["Q"]; q=lambda k: Q[Ji[k]]; r=ps["rest"]; o={}; pel=ps["root"].copy(); ft={}
    for sd,A in(("L",ps["aL"]),("R",ps["aR"])):
        n="Left" if sd=="L" else "Right"; A=A.copy(); R=Ro.from_quat(q(n+"Foot")); fw=R.apply([0,0,1]); pit=np.arcsin(np.clip(-fw[1],-1,1)); ball=A+R.apply(HEEL[1]); bend=np.clip(pit,0,.85)*ss((.09-ball[1])/.07) if pit>0 else 0
        lo=min((A+R.apply(h))[1] for h in HEEL); A[1]+=max(0,-lo); ft[sd]=(A,q(n+"Foot"),bend)
    for sd in "LR":
        n="Left" if sd=="L" else "Right"; x=1 if sd=="L" else -1; H=pel+qrot(q("Hips"),[x*B["hipw"],-.045,0]); K0=H+qrot(q(n+"UpLeg"),r[n+"Leg"])*B["TH"]; A,fq,bend=ft[sd]
        K,A=ik(H,A,K0+qrot(fq,[0,0,.05]),B["TH"],B["SH"]); o["hip"+sd],o["kn"+sd],o["an"+sd],o["fq"+sd],o["bd"+sd]=H,K,A,fq,bend
    w=pel+qrot(q("LowerBack"),[0,B["sp"][0],0]); c=w+qrot(q("Spine"),[0,B["sp"][1],0]); nk=c+qrot(q("Spine1"),[0,B["sp"][2],0]); hb=nk+qrot(q("Neck1"),[0,B["nk"],0]); hq=q("Head")
    if look is not None:
        tgt,wt=look; f=nz(tgt-hb); f=nz(f*[1,.75,1]); x=nz(np.cross([0,1,0],f)); L=Ro.from_matrix(np.stack([x,np.cross(f,x),f],1)); base=Ro.from_quat(q("Spine1")); d=(base.inv()*L).as_rotvec(); a=np.linalg.norm(d); L=base*Ro.from_rotvec(d*min(1,1.15/max(a,1e-6))); hq=nlerp(hq,L.as_quat(),wt)
    o.update(pel=pel,waist=w,chest=c,neck=nk,headb=hb,qp=q("Hips"),qw=nlerp(q("LowerBack"),q("Spine"),.5),qc=q("Spine1"),qh=hq); A_={}
    for sd in "LR":
        n="Left" if sd=="L" else "Right"; x=1 if sd=="L" else -1
        S0=nk+qrot(q("Spine1"),[x*.02,-.045,-.005])+qrot(q(n+"Shoulder"),r[n+"Arm"]*[1,.35,1])*B["shw"]; E=S0+qrot(q(n+"Arm"),r[n+"ForeArm"])*B["UA"]; W=E+qrot(q(n+"ForeArm"),r[n+"Hand"])*B["FA"]; A_[sd]=[S0,E,W,q(n+"Hand")]
    def reach(sd,T,wt,pole=None):
        S0,E,W,h=A_[sd]; W2=W*(1-wt)+T*wt; E2,W2=ik(S0,W2,(E if pole is None else E*(1-wt)+pole*wt),B["UA"],B["FA"]); f0,d=nz(W-E),nz(W2-E2); ax=np.cross(f0,d); s=np.linalg.norm(ax); an=np.arctan2(s,f0@d); A_[sd]=[S0,E2,W2,(Ro.from_rotvec(ax/max(s,1e-9)*an)*Ro.from_quat(h)).as_quat()]
    if rarm is not None: reach("R",*rarm)
    if larm is not None: reach("L",*larm)
    # raquete
    rs=rkhand; S0,E,W,h=A_[rs]; hand=W+nz(W-E)*.055
    if racket is not None: d,nn=racket
    elif "rkd" in ps: d,nn=ps["rkd"],ps["rkn"]
    else: hR=Ro.from_quat(h); mx=1 if rs=="R" else -1; d=hR.apply(nz(np.array([-.42*mx,.12,.9]))); nn=hR.apply([0,1,0])
    d=nz(d); nn=nz(nn-d*(nn@d)); o["rk"],o["rkd"],o["rkn"]=hand,d,nn
    if lh>0 and rs=="R":
        la=ps.get("la",.2); T=hand+d*la; S0L,EL,WL,_=A_["L"]; f=nz(WL-EL); reach("L",T-f*.055,lh); S0L,EL,WL,_=A_["L"]; f=nz(WL-EL); reach("L",T-f*.055,lh); o["lg"]=lh
    else: o["lg"]=0.
    for sd in "LR": o["sh"+sd],o["el"+sd],o["wr"+sd],o["hq"+sd]=A_[sd]
    o["rl"]=1. if rs=="L" else 0.; return o
class Hair:
    N=9; SEG=.043
    def __init__(h): h.p=None
    def step(h,o,dt):
        R=Ro.from_quat(o["qh"]); c=o["headb"]+R.apply([0,.115,.012]); a=c+R.apply([0,.055,-.125]); dr=R.apply(nz(np.array([0,-.12,-1.])))
        if h.p is None: h.p=np.array([a+dr*h.SEG*i+np.array([0,-1,0])*.012*i*i*.35 for i in range(h.N)]); h.v=np.zeros_like(h.p)
        n=2; dt/=n
        for _ in range(n):
            h.v*=np.exp(-5.5*dt); h.v[:,1]-=15.*dt; q=h.p+h.v*dt; q[0]=a; q[1]=a+dr*h.SEG
            for it in range(6):
                for i in range(1,h.N):
                    d=q[i]-q[i-1]; L=np.sqrt(d@d)+1e-9; e=(L-h.SEG)/L*d
                    if i<=1: continue
                    if i==2: q[i]-=e
                    else: q[i]-=e*.5; q[i-1]+=e*.5
                for i in range(2,h.N):
                    r=q[i]-c; L=np.sqrt(r@r)
                    if L<.155: q[i]=c+r/L*.155
                    b=o["chest"]+(o["neck"]-o["chest"])*.6; r=q[i]-b; L=np.sqrt(r@r)
                    if L<.13: q[i]=b+r/L*.13
                up=R.apply([0,1,0])
                for i in range(2,h.N):
                    t=q[i-1]+nz(q[i-1]-q[i-2])*h.SEG; q[i]+=(t-q[i])*.022; r=q[i]-a; e=(r@up)-.12*np.sqrt(r@r)
                    if e>0: q[i]-=up*e*.6
            h.v=(q-h.p)/dt; h.p=q
        return h.p.copy()
class Hem:
    """barra da camisa e do short: atraso elástico em relação ao corpo"""
    def __init__(s): s.x=None
    def step(s,P,dt):
        P=np.array(P)
        if s.x is None: s.x=P.copy(); s.v=np.zeros_like(P); return np.zeros_like(P)
        w=2*np.pi*3.4; n=max(1,int(np.ceil(dt/.003))); h=dt/n
        for _ in range(n): s.v+=(w*w*(P-s.x)-2*.34*w*(s.v-(P-s.p0 if False else 0)/dt*0))*h; s.x+=s.v*h
        return s.x-P
def curve(K):
    K=sorted(K,key=lambda k:k[0]); t=np.array([k[0] for k in K]); v=np.array([np.atleast_1d(k[1]) for k in K],float); f=PC(t,v,axis=0); return lambda x: f(np.clip(x,t[0],t[-1]))
