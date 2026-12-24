# blocos de cena: golpes com bola, saques com lançamento, trocas, jogadas em dupla
from lib import *; from voice import say,toks; from roteiro import R,CTA
TEN=dict(sx=4.115,bz=11.885,sv=6.4); BTC=dict(sx=4.0,bz=8.0)
FHF,FHM,BHF,BHM="mrios_Derecha","jpcardona_Derecha","mrios_Reves","jarua_Reves"
def V(*a): return np.array(a,float)
def lerp(a,b,u): return a+(b-a)*u
def env01(p,a,b,r=.25): return float(ss((p-a)/r)*(1-ss((p-b)/r)))
def hitface(p,t0=0.): u=p-t0; a=float(ss((u+.16)/.12)*(1-ss((u-.14)/.3))); return [.62*a,-.55*float(ss((u+.6)/.3)*(1-ss((u-.4)/.4))),1]
def smile(p): return [0,.25,1]
def tfit(a,b,T,g,env,clr):
    """aumenta o tempo de voo até a bola passar pela rede com folga clr"""
    a,b=np.asarray(a,float),np.asarray(b,float)
    if a[2]*b[2]>=0: return T
    for _ in range(80):
        u=a[2]/(a[2]-b[2]); q=para(a,b,T,u*T,g); nh=(.914+.156*min(1,abs(q[0])/5.0)) if env=='ten' else 1.70
        if q[1]-nh>=clr: return T
        T*=1.02
    return T
class HB:
    """bola que sai da mão esquerda (lançamento) e segue o caminho B depois de prel"""
    def __init__(s,mf,prel,B): s.mf,s.prel,s.B=mf,prel,B
    def __call__(s,p):
        if p>=s.prel: return s.B(p)
        o=s.mf(p); d=nz(o["wrL"]-o["elL"]); u=Ro.from_quat(o["hqL"]).apply([0,1,0]); return o["wrL"]+d*.085+np.array([0,.045,0])
def tossof(m,kit,lo=-1.25,hi=-.45):
    """instante em que a mão esquerda solta a bola: subindo rápido, perto de 1,75 m"""
    f=make(m,kit); P=np.arange(lo,hi,.02); y=np.array([f(p)["wrL"][1] for p in P]); v=np.gradient(y,P); k=int(np.argmax(v)); i=k
    while i<len(P)-1 and y[i]<1.62 and v[i]>.6: i+=1
    return float(P[i])
def servo(s,kit,name,k,pos,side=1,yaw=0.,tgt=(-2.5,-5.6),T=.52,g=11.5,cont=1,face=True,mir=False,post=None,clr=.14,**o):
    """ator sacando: contato em p=0; bola lançada, golpe até tgt e quique"""
    m=hit(kit,name,k,pos,side,yaw,mir=mir); f=make(m,kit); pr=tossof(m,kit); c=racketpt(m,kit,0); B=Ball(s.env); B.add(pr,HB(f,99,None)(pr)); B.add(0,c); T=tfit(c,V(tgt[0],.04,tgt[1]),T,g,s.env,clr); B.fly(T,V(tgt[0],.04,tgt[1]),g)
    if cont: B.bounce(None,k=.70,e=.74)
    B.check("saque"); i=s.act(kit,m,face=(lambda p:hitface(p)) if face else None,post=post,**o); hb=HB(f,pr,B); hb.B0=B; hb.c=c; hb.pr=pr; return i,m,hb
def drive(s,kit,name,k,pos,side=1,yaw=0.,src=None,tgt=(0,-10),T=.95,g=12.5,kind='gs',inb=None,Tin=.42,cont=1,look=None,mir=False,post=None,ball=True,bd=3.3,clr=None,**o):
    """golpe em movimento: bola chega (gs: quica antes; vol: direto; sm: alta) e sai para tgt"""
    m=hit(kit,name,k,pos,side,yaw,mir=mir); c=racketpt(m,kit,0); sg=1 if side>0 else -1; B=Ball(s.env)
    if ball:
        if kind=='gs': b0=V(*(inb or (c[0]-.25*sg,.04,c[2]-bd*sg))); s0=V(*(src or (c[0]-1.2*sg,1.0,-sg*10.5))); B.add(-Tin-.92,s0); B.add(-Tin,b0,11.); B.add(0,c,9.8)
        elif kind=='vol': s0=V(*(src or (c[0]-1.0*sg,1.1,-sg*(8.5 if s.env=='ten' else 5.5)))); Ti=tfit(s0,c,.80 if s.env=='ten' else .60,8.5,s.env,.12); B.add(-Ti,s0); B.add(0,c,8.5)
        elif kind=='sm': s0=V(*(src or (c[0]-1.0*sg,1.2,-sg*(9 if s.env=='ten' else 6.5)))); B.add(-1.75,s0); B.add(0,c,9.8)
        T=tfit(c,V(tgt[0],.04,tgt[1]),T,g,s.env,(.35 if kind=='gs' else .15) if clr is None else clr); B.T=T; B.fly(T,V(tgt[0],.04,tgt[1]),g)
        if cont and s.env=='ten': B.bounce(None,k=.72,e=.70)
        elif s.env!='ten': B.add(T+.12,V(tgt[0],.035,tgt[1])+nz(V(tgt[0],0,tgt[1])-c*[1,0,1])*.10,3.); B.add(T+9,B.E[-1][1],0)
        B.check(name)
    i=s.act(kit,m,look=look,face=lambda p:hitface(p),post=post,**o); B.c=c; return i,m,B
def contact(s,p,pos,big=1.,snd='pock',g=1.35): t=s.t(p); s.f('burst',p=np.round(pos,3).tolist(),t0=t,s=big); s.snd(snd,t,g); s.snd('swish',t-.12,.55); return t
def bnc(s,p,pos,col=None,r=.55,g=.7): t=s.t(p); s.f('ring',p=[float(pos[0]),0,float(pos[2])],t0=t,d=.55,r=r,c=col or (LIME if s.env=='ten' else ORG)); s.snd('bounce' if s.env=='ten' else 'sand',t,g); return t
def trail(s,B,p0,p1,t0,d,col,**o): s.f('arc',p=arcpts(B,p0,p1),t0=t0,d=d,c=col,**o)
def shot(s,K,a=0,up=.238,**o):
    """câmera em órbita com o corpo acima da legenda: K=[t, dx, dz, azimute, elevação, distância, (fov, giro, dy)]"""
    L=[]
    for k in K: k=list(k)+[42,0,0][len(k)-6:] if len(k)<9 else list(k); t,dx,dz,az,el,di,fo,ro,dy=k; L.append((t,dx,up*2*di*np.tan(fo*D2R/2)+dy,dz,az,el,di,fo,ro))
    return s.orbit(L,a=a,**o)
def tact(s,K):
    """visão tática por trás: K=[(t, x, altura, z, alvo x, alvo z, fov)]"""
    return s.free([(t,x,h,z,lx,0,lz,fo,0) for t,x,h,z,lx,lz,fo in K])
def tac(s,K,zn,y=1395):
    """visão por trás e de cima com os pés em z=zn logo acima da legenda: K=[(t, x, altura, z, alvo x, fov)]"""
    L=[]
    for k in K: t,x,h,z,lx,fo=k[:6]; zz=k[6] if len(k)>6 else zn; q=(y-960)/960*np.tan(fo*D2R/2); a=np.arctan2(h,z-zz)-np.arctan(q); L.append((t,x,h,z,lx,0,z-h/np.tan(a),fo,0))
    return s.free(L)
def freeze(tc,p=-.004,dur=2.2,rate=.0022,a=.10,ramp=.14,after=1.):
    """corre até tc e quase congela em p por dur segundos"""
    c=Clock([(-9,1.),(tc-a-ramp,1.),(tc-a,.30),(tc,rate),(tc+dur,rate),(tc+dur+.25,after),(99,after)]); c.p+=p-c(tc+.04); return c
# ---------------------------------------------------------------- narração e tempo
class Tex:
    def __init__(s,n): s.n=n; s.sport,s.L=R[n]; s.v=[say(l) for l in s.L]; s.lead=.20; s.tail=.30
    tails={}
    def D(s,i,lead=None,tail=None): return (s.lead if lead is None else lead)+s.v[i]["dur"]+(s.tails.get(i,s.tail) if tail is None else tail)
    def w(s,i,word,k=0,lead=None):
        N=lambda x:x[2].lower().strip('.,:;!?'); W=[x for x in s.v[i]["words"] if N(x)==word.lower()] or [x for x in s.v[i]["words"] if N(x).startswith(word.lower())]; return (s.lead if lead is None else lead)+W[k][0]
# ---------------------------------------------------------------- encerramento "toca aqui" (tênis e areia)
def endscene(sport,dur,var=0,tc=2.35):
    s=Scene(dur,'ten' if sport=='ten' else 'bea','dura',W=Clock()); kM,kF=("M","F") if sport=='ten' else ("Mb","Fb"); s.W=Clock([(-9,.86),(tc-.05,.86),(tc+.65,.66),(99,.66)]); s.W.p-=s.W(tc)
    a=C_("141_22",hz=60,sm=1.0); b=C_("141_24",hz=60,sm=1.0); ca=cb=2.03; oa=build(at(a,ca,0,(0,0,0),BM),BM); ob=build(at(b,cb,0,(0,0,0),BF),BF); ha=oa["wrR"]+nz(oa["wrR"]-oa["elR"])*.07; hb=ob["wrR"]+nz(ob["wrR"]-ob["elR"])*.07; zc=9.6 if sport=='ten' else 4.6; YM,YF=PI/2,-PI/2; rot=lambda y,v: Ro.from_euler("y",y).apply(v)
    M0=V(0,0,zc)-rot(YM,ha*[1,0,1]); F0=V(0,0,zc)-rot(YF,hb*[1,0,1]); hh=(ha[1]+hb[1])/2; Pc=V(0,hh,zc)
    def one(c,c0,yaw,pos,B,sg,kit):
        st=dict(sp=Spin(3.6,.6),lp=None)
        def f(p):
            u=p; pp=at(c,c0+u,yaw,pos+np.array([-sg*.25*(1-float(ss((u+1.9)/.95))),0,0]),B); q=Ro.from_quat(pp["Q"][Ji["LeftHand"]]); T=rkframe(q.apply([.30,-.10,.92]),q.apply([0,1,0])); dt=.02 if st['lp'] is None else max(1e-4,p-st['lp']); st['lp']=p; e=st['sp'].step(T,min(dt,.05)); w=float(ss((u+.26)/.22)*(1-ss((u-.05)/.22))); o=build(pp,B); f0=nz(o["wrR"]-o["elR"]); tg=Pc-f0*.075+np.array([-.012*sg,0,0])
            o=build(pp,B,rarm=(tg,w) if w>0 else None,racket=(e.apply([0,1,0]),e.apply([0,0,1])),rkhand="L"); o["fa"]=[.35*float(ss((u+.7)/.4)),.3,1]; return o
        return f
    s.raw=[(kM,one(a,ca,YM,M0,BM,1,kM)),(kF,one(b,cb,YF,F0,BF,-1,kF))]; s.f('burst',p=Pc.tolist(),t0=tc,s=1.25); s.snd('clap',tc,1.); s.snd('pop',tc,.5)
    az0=180 if sport!='ten' else 0
    K=[[(0,0,0,0,166,5,10.4,42),(tc,0,0,0,178,5,7.7,42),(dur,0,0,0,193,6,7.4,42)],[(0,0,0,0,200,6,10.4,42),(tc,0,0,0,186,5,7.8,42),(dur,0,0,0,170,6,7.4,42)],[(0,0,.1,0,154,8,10.6,42),(tc,0,0,0,172,6,7.8,42),(dur,0,0,0,184,5,7.3,42)]][var%3]
    s.orbit([(k[0],k[1],k[2]+.232*2*k[6]*np.tan(k[7]*D2R/2),k[3],k[4]+az0,*k[5:]) for k in K],a=[0,0,zc]); s.k['net']=1; return s

def duo(s,z=11.6,yawf=16,kF="F",kM="M",swap=False,front=None):
    """ela e ele lado a lado olhando para a câmera"""
    sd=1 if s.env=='ten' else -1; q=-1 if swap else 1; s.act(kF,wait(kF,"mrios_Derecha",(-.64*sd*q,z),side=sd,yaw=yawf*q,amp=.14),face=smile); s.act(kM,wait(kM,"jpcardona_Derecha",(.72*sd*q,z),side=sd,yaw=-yawf*q,amp=.14,ph=1.4),face=smile); return s
def ask(L,sport,lines,size=92,swap=False,z=None):
    """pergunta final: os dois de frente"""
    s=Scene(L,'ten' if sport=='ten' else 'bea'); z=z or (11.6 if sport=='ten' else 6.0); duo(s,z,kF="F" if sport=='ten' else "Fb",kM="M" if sport=='ten' else "Mb",swap=swap); a0=180 if sport=='ten' else 0; q=-1 if swap else 1
    shot(s,[(0,0,0,a0+16*q,5,5.3),(L,0,0,a0-12*q,5,4.9)],a=[0,0,z]); s.k['shade']=560; return s.o('title',lines=lines,y=330,size=size)
# ---------------------------------------------------------------- aceno para a câmera (CMU 141_16), raquete na mão esquerda
def waver(kit,pos,yaw=0.,t0=.40,k=.92,fa=(.35,.35,1)):
    c=C_("141_16",hz=60,sm=1.0); B=Bod(kit); org=rootat(c,1.5); st=dict(sp=Spin(3.6,.6),lp=None)
    def f(p):
        pp=at(c,float(np.clip(t0+p*k,.02,c.T-.05)),-.80+yaw*D2R,(pos[0],0,pos[1]),B,org); q=Ro.from_quat(pp["Q"][Ji["LeftHand"]]); T=rkframe(q.apply([.30,-.10,.92]),q.apply([0,1,0])); dt=.02 if st['lp'] is None else max(1e-4,p-st['lp']); st['lp']=p; e=st['sp'].step(T,min(dt,.05)); o=build(pp,B,racket=(e.apply([0,1,0]),e.apply([0,0,1])),rkhand="L"); o["fa"]=list(fa); return o
    return f
def luzes(s,z=18.7,y=3.05,x=16.,n=8,t0=-9,sag=.45):
    """pisca-pisca no alto da lona do fundo"""
    P=[[float(-x+2*x*i/n),y,z] for i in range(n+1)]; s.f('pisca',P=P,t0=t0,sag=sag,r=.10,dx=.62); return s
def runhit(kit,nm,k,pos,lead=.55,kv=.95,t1=3.2,head=180.,side=1,yaw=0.,pre=(1.1,.62)):
    """chega correndo na direção head e bate em pos (contato em p=0); devolve (movimento, golpe)"""
    h=hit(kit,nm,k,pos,side,yaw,pre=pre); q=h.f(-lead)["root"]; r=run(kit,-lead,(float(q[0]),float(q[2])),head=head,k=kv,t1=t1); return seq([(-9,r),(-lead,h)],w=.36),h
# ---------------------------------------------------------------- troca no ar entre os quatro, com contatos em instantes escolhidos da cena
def troca(s,tt,cor=(3.9,4.3),lk=True):
    """tt: instantes de cena dos contatos (até 6); devolve os contatos [(p,posição)]"""
    n=len(tt); K=[("Fb","lvargas_VDerecha",1,(-.6,cor[0]),1),("My","jpcardona_VDerecha",4,(.4,-cor[0]),-1),("Mb","jarua_VReves",3,(1.7,cor[1]),1),("Fy","mrios_VDerecha",3,(-1.6,-cor[0]),-1)]; H=[hit(k,nm,q,p,sd) for k,nm,q,p,sd in K]; C=[racketpt(h,k[0],0) for h,k in zip(H,K)]; f=lambda a,b: tfit(a,b,.62,9.8,'bea',.14)
    P=[0.]
    for i in range(1,n): P.append(P[-1]+f(C[(i-1)%4],C[i%4]))
    s0=V(-.4,1.3,-4.6); Ti=f(s0,C[0]); B=Ball('bea'); B.add(-Ti,s0); [B.add(0.,C[0]) if i==0 else B.fly(P[i]-P[i-1],C[i%4]) for i in range(n)]; B.fly(f(C[(n-1)%4],V(0,1.2,5*(-1)**(n))) if 0 else .8,V(0,1.4,5.2 if (n-1)%2 else -5.2)); s.W=through([(tt[0]-1.2,-1.2)]+[(t,p) for t,p in zip(tt,P)]+[(tt[-1]+1.,P[-1]+.9)])
    for j,(k,h) in enumerate(zip(K,H)):
        q=[P[i] for i in range(j,n,4)] or [99.]; m=fmap(h,(lambda a: lambda p:p-a)(q[0])) if len(q)==1 else seq([(-99,fmap(h,(lambda a: lambda p:p-a)(q[0])))]+[(b-.95,fmap(h,(lambda a: lambda p:p-a)(b))) for b in q[1:]],w=.40); s.act(k[0],m,look=(lambda p:(B(p),.75)) if lk else None)
    s.ball(B); CT=[(P[i],C[i%4]) for i in range(n)]; [contact(s,p,c,.9) for p,c in CT]; return CT
