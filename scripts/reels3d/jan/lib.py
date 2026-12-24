# Biblioteca de movimento, bola e cenas (janeiro) — física em tempo "p"; relógio da cena W(t)->p
import sys,os,json,functools,numpy as np; sys.path.insert(0,"/home/claude/r3d")
from mot4 import *; import mot4
SR=120; PI=np.pi; D2R=PI/180
LAY=[('pel',3),('waist',3),('chest',3),('neck',3),('headb',3),('qp',4),('qw',4),('qc',4),('qh',4),('hipL',3),('knL',3),('anL',3),('fqL',4),('bdL',1),('hipR',3),('knR',3),('anR',3),('fqR',4),('bdR',1),('shL',3),('elL',3),('wrL',3),('hqL',4),('shR',3),('elR',3),('wrR',3),('hqR',4),('rk',3),('rkd',3),('rkn',3),('lg',1),('rl',1),('hair',27),('hs',3),('hl',3),('hr',3),('fa',3)]
KEY={'waist':'waist','headb':'headb'}
LIME,ORG,WHT,NAV,RED,GRN,CYA='#DAFF01','#FF8A3D','#F4F6F8','#0B2D49','#FF4D4D','#3DDC84','#5BC8FF'
Bod=lambda kit: BF if kit[0]=='F' else BM
Rk=lambda kit: .262 if kit[-1] in 'by' and len(kit)>1 else .505
@functools.lru_cache(None)
def T_(name): return tennis(name)
@functools.lru_cache(None)
def C_(name,a=0,b=99,head=None,hz=0,lock=True,sm=1.6):
    c=cmu(name,a,b,sm=sm,lock=lock,head=head)
    if hz: c.dt=1/hz; c.t0=0; c.T=(len(c.root)-1)*c.dt
    return c
# ---------------------------------------------------------------- relógio
class Clock:
    """K: [(t, velocidade)] interpolação suave; p0 = instante físico em t=0"""
    def __init__(s,K=((0,1.),),p0=0.):
        K=sorted(K); s.x=np.linspace(-2,40,42*240+1); t=np.array([k[0] for k in K],float); v=np.array([k[1] for k in K],float)
        r=np.interp(s.x,t,v) if len(K)>1 else np.full_like(s.x,v[0]); r=gaussian_filter1d(r,240*.045); I=np.concatenate([[0],np.cumsum((r[1:]+r[:-1])/2*np.diff(s.x))]); s.r=r; s.p=I-np.interp(0,s.x,I)+p0
    def __call__(s,t): return float(np.interp(t,s.x,s.p))
    def rate(s,t): return float(np.interp(t,s.x,s.r))
    def inv(s,p): return float(np.interp(p,s.p,s.x))
def slowat(tc,rate=.18,a=.18,b=.55,ramp=.10,base=1.,p=0.):
    """relógio com câmera lenta em volta do instante de cena tc, onde o tempo físico vale p"""
    K=[(-9,base),(tc-a-ramp,base),(tc-a,rate),(tc+b,rate),(tc+b+ramp*1.6,base),(99,base)]; c=Clock(K); c.p+=p-c(tc); return c
def through(M,K=None):
    """relógio que passa por pares (t cena, p físico), suave"""
    c=Clock(); M=sorted(M); t=np.array([m[0] for m in M],float); p=np.array([m[1] for m in M],float)
    for i in range(1,len(t)): t[i]=max(t[i],t[i-1]+.12); p[i]=max(p[i],p[i-1]+.0015)
    f=PC(t,p); y=np.where(c.x<t[0],p[0]+(c.x-t[0])*float(f(t[0],1)),np.where(c.x>t[-1],p[-1]+(c.x-t[-1])*float(f(t[-1],1)),f(np.clip(c.x,t[0],t[-1])))); y=gaussian_filter1d(y,240*.04); c.p=y; c.r=np.maximum(np.gradient(y,c.x),1e-3); return c
# ---------------------------------------------------------------- movimentos: função p -> pose crua (dict do mot4)
def rootat(c,t): return c.root[int(np.clip(round((t-c.t0)/c.dt),0,len(c.root)-1))]*[1,0,1]
class M:
    """movimento: pose(p) crua + ajustes; kit define corpo/raquete"""
    def __init__(s,f,B,lh=True,la=None,meta=None): s.f=f; s.B=B; s.lh=lh; s.lamax=la; s.m=meta or {}
    def pose(s,p): return s.f(p)
@functools.lru_cache(None)
def calmcurve(name):
    c=T_(name); v=np.linalg.norm(np.gradient(G(c.root,3),c.dt,axis=0),axis=1); va=np.linalg.norm(np.gradient(G(c.aL,3),c.dt,axis=0),axis=1)+np.linalg.norm(np.gradient(G(c.aR,3),c.dt,axis=0),axis=1); d=c.ex['rkd']; w=np.linalg.norm(np.gradient(G(d,3),c.dt,axis=0),axis=1); return G(1/(.3+v+.35*va+.25*w)*(.35+c.ex['lw'])*(.4+(d[:,1]>-.1)),7)
def osc(x,A=.075,T=2.5): return .10*(1-np.exp(-x/.10))+A*np.sin(2*PI*x/T)*(1-np.exp(-x/.8))
def holdmap(name,tH,pre=(1.7,.62),post=(.52,1.7)):
    """antes e depois do golpe o jogador fica na posição de espera, sem golpes fantasmas"""
    c=T_(name); C=calmcurve(name); t=c.t0+np.arange(len(C))*c.dt
    def best(a,b): m=(t>=a)&(t<=b); return float(t[m][np.argmax(C[m])]) if m.any() else (a+b)/2
    pb=best(max(c.t0+.05,tH-pre[0]),tH-pre[1])-tH; pa=best(tH+post[0],min(c.t0+c.T-.05,tH+post[1]))-tH
    return lambda p: pa+osc(p-pa) if p>pa else pb-osc(pb-p) if p<pb else p
def hit(kit,name,k,pos=(0,8),side=1,yaw=0.,mir=False,off=0.,hold=True,pre=(1.7,.62),post=(.52,1.7)):
    """golpe k da captura; contato em p=0 com o quadril em pos (x,z). side=+1: lado de cá (olha para -z)"""
    c=T_(name) if not mir else mirt(name); B=Bod(kit); tH,h=c.hits[k]; org=rootat(c,tH); Y=h+(PI if side>0 else 0)+yaw*D2R; pos3=(pos[0],0,pos[1]); g=holdmap(name,tH,pre,post) if hold else (lambda p:p); return M(lambda p: at(c,tH+off+g(p),Y,pos3,B,org),B,la=.15 if Rk(kit)<.4 else None,meta=dict(c=c,tH=tH,mir=mir,side=side,hm=g))
# ---------------------------------------------------------------- ajustes de pose
UP=["Spine1","Neck1","Head"]+[s_+b for s_ in("Left","Right") for b in("Shoulder","Arm","ForeArm","Hand")]
def lean(o,rv,head=1.):
    """inclina o tronco (vetor de rotação no mundo, rad), distribuindo pela coluna; braços e raquete acompanham"""
    rv=np.asarray(rv,float); R_=lambda k: Ro.from_rotvec(rv*k); Q=o["Q"]; Q[Ji["LowerBack"]]=(R_(.35)*Ro.from_quat(Q[Ji["LowerBack"]])).as_quat(); Q[Ji["Spine"]]=(R_(.7)*Ro.from_quat(Q[Ji["Spine"]])).as_quat()
    for k in UP: Q[Ji[k]]=(R_(head if k in("Head","Neck1") else 1.)*Ro.from_quat(Q[Ji[k]])).as_quat()
    for k in("rkd","rkn"):
        if k in o: o[k]=R_(1.).apply(o[k])
    return o
def raise_(o,d):
    """braço da raquete mais alto (bola na altura do ombro): gira ombro/braço para cima em torno do eixo do tronco"""
    if d<=0: return o
    Q=o["Q"]; C=Ro.from_quat(Q[Ji["Spine1"]]); ax=C.apply([0,0,1]); R=Ro.from_rotvec(-ax*d*1.55)
    for k in("RightShoulder","RightArm","RightForeArm","RightHand"): Q[Ji[k]]=((Ro.from_rotvec(-ax*d*(.4 if k=="RightShoulder" else 1.55)))*Ro.from_quat(Q[Ji[k]])).as_quat()
    for k in("rkd","rkn"):
        if k in o: o[k]=R.apply(o[k])
    return o
def up2(o,th):
    """mãos e raquete mais altas, na frente do peito (posição de espera, jogador de frente para -z)"""
    if abs(th)<1e-4: return o
    R_=lambda k: Ro.from_rotvec(np.array([th*k,0,0])); Q=o["Q"]
    for sd in("Right","Left"):
        for k,w in((sd+"Arm",.45),(sd+"ForeArm",1.),(sd+"Hand",1.)): Q[Ji[k]]=(R_(w)*Ro.from_quat(Q[Ji[k]])).as_quat()
    for k in("rkd","rkn"):
        if k in o: o[k]=R_(1.).apply(o[k])
    return o
def armback(o,th):
    """leva o braço da raquete para trás (gira em torno do eixo x do mundo), para contato atrás da cabeça"""
    if abs(th)<1e-4: return o
    R_=lambda k: Ro.from_rotvec(np.array([th*k,0,0])); Q=o["Q"]
    for k,w in(("RightShoulder",.35),("RightArm",1.),("RightForeArm",1.),("RightHand",1.)): Q[Ji[k]]=(R_(w)*Ro.from_quat(Q[Ji[k]])).as_quat()
    for k in("rkd","rkn"):
        if k in o: o[k]=R_(1.).apply(o[k])
    return o
def crouch(o,d,fwd=0.): o["root"]=o["root"]+np.array([0,-d,0]); return lean(o,[fwd,0,0]) if fwd else o
def post(m,fn):
    def f(p): o=m.f(p); r=fn(p,o); return o if r is None else r
    return M(f,m.B,m.lh,m.lamax,m.m)
def backstep(o,p,a,b,dist,ph,n=4,h=.10):
    """pés dão passos de verdade enquanto o corpo anda para trás: cada pé fica plantado e salta para a próxima marca"""
    k=float(ss((p-a)/(b-a))); 
    if p<=a-.02 or p>=b+.30: return o
    pos=dist*k; st=dist/n
    for sd,f0 in(("aL",ph),("aR",ph+.5)):
        x=pos/st+f0; i=np.floor(x); u=x-i; go=float(ss(np.clip((u-.45)/.5,0,1))); foot=(i+go-f0)*st-pos; foot=np.clip(foot,-abs(st)*.62,abs(st)*.62)*float(ss((p-a)/.2)*(1-ss((p-b)/.28))); o[sd]=o[sd]+np.array([0,h*np.sin(PI*np.clip((u-.45)/.5,0,1))*float(ss((p-a)/.15)*(1-ss((p-b)/.2))),foot])
    o["root"]=o["root"]+np.array([0,-.035*float(ss((p-a)/.2)*(1-ss((p-b)/.3))),0]); return o
# ---------------------------------------------------------------- corrida e deslocamento (CMU) com raquete na mão
@functools.lru_cache(None)
def runclip(sex): return chain([cmu(m) for m in (("35_21","35_19","35_24","35_22","35_26","35_23","35_20","35_25") if sex=='F' else ("09_05","09_01","09_07","09_09","09_04","09_06","09_03","09_11"))])
@functools.lru_cache(None)
def readyof(sex,pad=False):
    c=T_("mrios_Derecha" if sex=='F' else "jpcardona_Derecha"); t=calm(c); p=at(c,t); q=p["Q"]; C0=Ro.from_quat(q[Ji["Spine1"]]).inv(); r={k:(C0*Ro.from_quat(q[Ji[k]])).as_quat() for k in UP if k not in("Spine1","Neck1","Head")}; r["rk"]=(C0*rkframe(p["rkd"],p["rkn"])).as_quat(); r["la"]=p["la"]; r["rest"]={k:c.rest[k] for k in c.rest if "Arm" in k or "Hand" in k}; return r
RKRUN={'F':rkframe(np.array([.30,.10,.95]),np.array([-.15,1,.05])),'M':rkframe(np.array([.42,.30,.86]),np.array([.75,.25,-.55]))}
def withracket(m,kit,w=.40,mode='run'):
    """põe a raquete na mão de quem corre/anda: braço direito perto da posição de espera, raquete presa ao tronco"""
    r=readyof(kit[0]); K=RKRUN[kit[0]]
    def f(p):
        o=m.f(p); Q=o["Q"]; C=Ro.from_quat(Q[Ji["Spine1"]])
        if mode=='ready':
            for k in r:
                if k in Ji: Q[Ji[k]]=(C*Ro.from_quat(r[k])).as_quat()
            o["rest"]={**o["rest"],**r["rest"]}; q=C*Ro.from_quat(r["rk"]); o["lw"]=1.; o["la"]=r["la"]
        else:
            carry(Q,r,{"RightArm":w*.8,"RightForeArm":w*1.15,"RightHand":min(1,w*1.6)}); q=C*K; o["lw"]=0.; o["la"]=.2
        o["rkd"]=q.apply([0,1,0]); o["rkn"]=q.apply([0,0,1]); return o
    return M(f,m.B,True,.15 if Rk(kit)<.4 else None,m.m)
def run(kit,p1,pos1,head=180.,k=1.,t1=3.2):
    """corre na direção head (graus; 180 = para a rede no lado de cá) e chega em pos1 no instante p1"""
    c=runclip(kit[0]); B=Bod(kit); org=c.root[int(t1/c.dt)]*[1,0,1]; return withracket(M(lambda p: at(c,t1+(p-p1)*k,head*D2R,(pos1[0],0,pos1[1]),B,org),B),kit)
def shuffle(kit,p0,pos0,yaw=180.,k=1.,t0=.74,mir=False):
    """passos laterais com freada (102_28), mãos na raquete; em p0 está em pos0"""
    c=C_("102_28",head=0.); B=Bod(kit); c=mirrorc("102_28") if mir else c; org=c.root[int(t0/c.dt)]*[1,0,1]; return withracket(M(lambda p: at(c,t0+(p-p0)*k,yaw*D2R,(pos0[0],0,pos0[1]),B,org),B),kit,mode='ready')
@functools.lru_cache(None)
def mirrorc(n): m=mirror(C_(n,head=0.)); m.head=0.; return m
@functools.lru_cache(None)
def mirt(name):
    c=T_(name); m=mirror(c); S=np.array([-1,1,1.]); m.ex={}; m.ex['rkd']=c.ex['rkd']*S; m.ex['rkn']=c.ex['rkn']*S; m.ex['lw']=c.ex['lw']*0; m.ex['la']=c.ex['la']; m.hits=[(t,-h) for t,h in c.hits]; m.org=m.root[0]*[1,0,1]; m.head=0.; return m
def calm(c,a=.0,b=99,lo=.0,low=None):
    """instante de espera: mãos juntas na raquete, corpo quieto"""
    n=len(c.root); t=c.t0+np.arange(n)*c.dt; v=np.linalg.norm(np.gradient(G(c.root,3),c.dt,axis=0),axis=1); va=np.linalg.norm(np.gradient(G(c.aL,3),c.dt,axis=0),axis=1)+np.linalg.norm(np.gradient(G(c.aR,3),c.dt,axis=0),axis=1); d=c.ex['rkd']; s=(c.ex['lw']+.05)*(d[:,1]>.05)*(d[:,1]<.95)/(.25+v+.35*va); s=G(s,10)*((t>=a)&(t<=b)); i=int(np.argmax(s)); return float(t[i])
def faceyaw(c,t): q=Ro.from_quat(c.Q[int(np.clip(round((t-c.t0)/c.dt),0,len(c.Q)-1)),Ji["Spine1"]]).apply([0,0,1]); return -np.arctan2(q[0],q[2])
def wait(kit,name,pos=(0,8),side=1,yaw=0.,t=None,amp=.16,per=2.6,ph=0.,mir=False,bob=.0):
    """posição de espera viva: vai e volta em volta do instante mais calmo"""
    c=T_(name) if not mir else mirt(name); B=Bod(kit); tc=calm(T_(name)) if t is None else t; org=rootat(c,tc); Y=faceyaw(c,tc)+(PI if side>0 else 0)+yaw*D2R; w=2*PI/per; return M(lambda p: at(c,tc+amp*np.sin(w*p+ph)+amp*.35*np.sin(w*1.7*p+ph*2),Y,(pos[0],0,pos[1]),B,org),B,la=.15 if Rk(kit)<.4 else None,meta=dict(c=c))
def shift(m,fn):
    """desloca o corpo no plano: fn(p)->(dx,dz)"""
    def f(p):
        o=m.f(p); d=np.array([fn(p)[0],0,fn(p)[1]]); 
        for k in("root","aL","aR"): o[k]=o[k]+d
        return o
    return M(f,m.B,m.lh,m.lamax,m.m)
def turn(m,fn,about=None):
    """gira o corpo (graus) em torno do quadril"""
    def f(p):
        o=m.f(p); a=fn(p)*D2R; Y=Ro.from_euler("y",a); c=o["root"]*[1,0,1] if about is None else np.array([about[0],0,about[1]])
        for k in("root","aL","aR"): o[k]=Y.apply(o[k]-c)+c
        o["Q"]=(Y*Ro.from_quat(o["Q"])).as_quat()
        for k in("rkd","rkn"):
            if k in o: o[k]=Y.apply(o[k])
        return o
    return M(f,m.B,m.lh,m.lamax,m.m)
def seq(L,w=.30):
    """L=[(p_inicio, mov)]: troca de um movimento para outro com fusão de w segundos centrada em p_inicio"""
    def f(p):
        i=0
        while i<len(L)-1 and p>=L[i+1][0]-w/2: i+=1
        o=L[i][1].f(p)
        if i and p<L[i][0]+w/2: o=mix(L[i-1][1].f(p),o,float(ss((p-(L[i][0]-w/2))/w)))
        return o
    return M(f,L[0][1].B,L[0][1].lh,L[0][1].lamax,L[-1][1].m)
def fmap(m,g): return M(lambda p:m.f(g(p)),m.B,m.lh,m.lamax,m.m)
def rally(kit,name,ks,times,pos=(0,11.5),side=1,yaw=0.):
    """captura contínua com os golpes ks caindo nos instantes físicos times (ajuste suave de velocidade)"""
    c=T_(name); B=Bod(kit); h=np.mean([np.unwrap([c.hits[ks[0]][1],c.hits[k][1]])[1] for k in ks]); T=[c.hits[k][0] for k in ks]; cl_=through([(t,q) for t,q in zip([times[0]-3]+list(times)+[times[-1]+3],[T[0]-3]+T+[T[-1]+3])]); org=np.mean([rootat(c,t) for t in T],0); Y=h+(PI if side>0 else 0)+yaw*D2R; return M(lambda p: at(c,float(np.interp(p,cl_.x,cl_.p)),Y,(pos[0],0,pos[1]),B,org),B,la=.15 if Rk(kit)<.4 else None,meta=dict(c=c))
# ---------------------------------------------------------------- montagem do ator
def make(m,kit,look=None,face=None,post=None,rate=None):
    B=m.B; pad=Rk(kit)<.4
    def f(p):
        o_=m.f(p); 
        if post: o_=post(p,o_) or o_
        kw={}
        if look is not None: L=look(p); kw["look"]=L if L is not None else None
        if m.lamax and "la" in o_: o_["la"]=min(o_["la"],m.lamax)
        o=build(o_,B,lh=float(o_.get("lw",0)) if m.lh and "rkd" in o_ else 0,rkhand="L" if m.m.get("mir") else "R",rarm=o_.get("rarm"),larm=o_.get("larm"),**{k:v for k,v in kw.items() if v is not None}); o["fa"]=list(face(p)) if face else [0,.12,1]; return o
    return f
def racketpt(m,kit,p,look=None): o=make(m,kit)(p); return o["rk"]+o["rkd"]*Rk(kit)
def record(f,W,dur,B,hair,pre=.9):
    h=Hair() if hair else None; hem=Hem(); N=int(np.ceil(dur*SR))+3; out=[]
    for i in range(-int(pre*SR),N):
        t=i/SR; r=max(W.rate(t),.02); o=f(W(t)); dt=r/SR
        if h: o["hair"]=h.step(o,dt)
        else: o["hair"]=np.zeros(27)
        P=[o["pel"]+qrot(o["qp"],[0,.04,0]),o["hipL"]*.55+o["knL"]*.45,o["hipR"]*.55+o["knR"]*.45]; L=hem.step(P,dt); L=L/np.maximum(1,np.linalg.norm(L,axis=1,keepdims=True)/np.array([[.032],[.016],[.016]])); o["hs"],o["hl"],o["hr"]=L
        if i>=0: out.append(np.concatenate([np.atleast_1d(np.asarray(o[k],float)).ravel() for k,_ in LAY]))
    return np.array(out,np.float32)
# ---------------------------------------------------------------- bola
def para(A,B_,T,x,g=9.8): return A+(B_-A)*(x/T)+np.array([0,.5*g*x*(T-x),0])
class Ball:
    """eventos em tempo físico: [(p,pos)], g por trecho; checa rede e linhas"""
    def __init__(s,sport): s.E=[]; s.G=[]; s.sport=sport; s.nh=.914 if sport=='ten' else 1.70
    def add(s,p,pos,g=9.8): s.E.append((p,np.asarray(pos,float))); s.G.append(g); return s
    def __call__(s,p):
        E=s.E
        if p<=E[0][0]: return E[0][1] if len(E)<2 or getattr(s,'hold',True) else E[0][1]
        for i in range(len(E)-1):
            if p<=E[i+1][0]: return para(E[i][1],E[i+1][1],E[i+1][0]-E[i][0],p-E[i][0],s.G[i+1])
        return E[-1][1]
    def fly(s,T,pos,g=9.8): return s.add(s.E[-1][0]+T,pos,g)
    def bounce(s,T,k=.62,e=.72,n=1,g=9.8,mu=None):
        """continua depois do quique com perda de velocidade"""
        for _ in range(n):
            (p0,a),(p1,b)=s.E[-2],s.E[-1]; Tt=p1-p0; v=(b-a)/Tt; vy=v[1]+.5*s.G[-1]*Tt-s.G[-1]*Tt; vh=np.array([v[0],0,v[2]])*k; vy2=-vy*e; T2=2*vy2/g if T is None else T; end=b+vh*T2+np.array([0,vy2*T2-.5*g*T2*T2,0]); end[1]=max(end[1],.04); s.add(p1+T2,end,g)
        return s
    def check(s,tag=''):
        o=[]
        for i in range(len(s.E)-1):
            (p0,a),(p1,b)=s.E[i],s.E[i+1]
            if a[2]*b[2]<0: u=a[2]/(a[2]-b[2]); q=para(a,b,p1-p0,u*(p1-p0),s.G[i+1]); nh=s.nh+(.156*min(1,abs(q[0])/5.0) if s.sport=='ten' else 0); o.append(f"rede {q[1]-nh:+.2f}m v {np.linalg.norm(b-a)/(p1-p0)*3.6:.0f}km/h")
            if b[1]<.06: o.append(f"cai ({b[0]:.1f},{b[2]:.1f})")
        if o: print("   bola",tag,"; ".join(o)) if any("rede -" in q for q in o) or os.environ.get("BV") else None
def arcpts(ball,p0,p1,n=40): return [np.round(ball(p0+(p1-p0)*i/(n-1)),3).tolist() for i in range(n)]
# ---------------------------------------------------------------- cena
class Scene:
    def __init__(s,dur,env='ten',floor='dura',W=None,**k): s.dur=dur; s.env=env; s.floor=floor; s.W=W or Clock(); s.A=[]; s.fx=[]; s.ov=[]; s.cam=None; s.b=None; s.k=k; s.sfx=[]
    def act(s,kit,m,look=None,face=None,post=None,**o): s.A.append(dict(kit=kit,m=m,look=look,face=face,post=post,o=o)); return len(s.A)-1
    def ball(s,b,vis=None,**o): s.b=(b,vis,o); return b
    def orbit(s,K,a=0,**o): s.cam=dict(m='orbit',a=a,k=[list(map(float,k)) for k in K],**o); return s
    def free(s,K): s.cam=dict(m='free',k=[list(map(float,k)) for k in K]); return s
    def f(self,k,**o): self.fx.append(dict(k=k,**o)); return self
    def o(self,k,**o): self.ov.append(dict(k=k,**o)); return self
    def t(s,p): return s.W.inv(p)
    def snd(s,k,t,g=1.): s.sfx.append((k,float(t),g)); return s
J1=lambda x: x.tolist() if isinstance(x,np.ndarray) else (float(x) if isinstance(x,(np.floating,np.integer)) else str(x))
def pack(scenes,out,meta):
    os.makedirs(out,exist_ok=True); D=[]; off=0; S=[]; t0=0.
    for s in scenes:
        A=[]
        for a in s.A+[dict(kit=r[0],raw=r[1],o=r[2] if len(r)>2 else {}) for r in getattr(s,"raw",[])]: X=record(a["raw"] if "raw" in a else make(a["m"],a["kit"],a["look"],a["face"],a["post"]),s.W,s.dur,Bod(a["kit"]),a["kit"][0]=="F"); A.append(dict(kit=a['kit'],off=off,n=len(X),**a['o'])); D.append(X.ravel()); off+=X.size
        d=dict(t0=round(t0,4),dur=round(s.dur,4),env=s.env,floor=s.floor,act=A,fx=s.fx,ov=s.ov,cam=s.cam,**s.k)
        if s.b: b,vis,o=s.b; n=int(np.ceil(s.dur*SR))+3; X=np.array([b(s.W(i/SR)) for i in range(n)],np.float32); d['ball']=dict(off=off,n=n,**({'vis':vis} if vis else {}),**o); D.append(X.ravel()); off+=X.size
        S.append(d); t0+=s.dur
    np.concatenate(D).astype(np.float32).tofile(out+"/tracks.f32"); json.dump(dict(scenes=S,total=round(t0,4),**meta),open(out+"/scene.json","w"),default=J1,ensure_ascii=False); return t0
