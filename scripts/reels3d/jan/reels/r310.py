from guia import *
END=["Leia o vento,","*antes da bola!*"]
CAPA=dict(t=.9,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA VENTO,","*UMA JOGADA*"],chip="qual é a sua?")
TAIL={5:1.75}
CON,FAV,LAT="#D8504D","#2E9E63","#2F7FD1"
def rajada(s,an,n=9,**o): s.f('vento',t0=-1,an=an,c=o.get('c',[0,1.5,-1]),d=[4,1.3,4.2],n=n,D=15,v=9,L=3.0,r=.018,areia=46,op=.62,volta=0,t1=o.get('t1',99))
def quadra(L,an,W=None,rivais=True,par=None):
    cor={90:'#F0776F',-90:'#4CC489',0:'#5FA6F0'}[an]
    s=Scene(L,'bea',W=W); s.k['sky']='dia'; s.f('cheve',x=0,z=.5,an=an,t0=-1,n=6 if abs(an)==90 else 4,m=3,dl=2.5 if abs(an)==90 else 4.2,st=2.4,w=1.0,cor=cor,op=.92); rajada(s,an)
    if rivais:
        for k,nm,x,z in(("Fy","mrios_VDerecha",-1.7,-4.6),("My","jpcardona_VDerecha",1.6,-4.4)): s.act(k,wait(k,nm,(x,z),side=-1,amp=.16,ph=x),look=(lambda p:(s.b[0](p),.8)) if s.b else None)
    if par: k,nm,x,z=par; s.act(k,wait(k,nm,(x,z),side=1,amp=.16))
    return s
def bate(s,kit,nm,k,pos,w,tgt,T,g=9.8,big=1.,s0=None):
    """golpe com vento w: chega uma bola, contato em p=0, cai em tgt depois de T"""
    m=hit(kit,nm,k,pos,1); c=racketpt(m,kit,0); B=BV('bea',w); B.liga=1; a=V(*(s0 or (c[0]-1.0,1.3,-5.0))); Ti=tfit(a,c,.66,9.8,'bea',.12); B.add(-Ti,a); B.add(0,c); B.fly(T,V(tgt[0],.04,tgt[1]),g); B.add(T+.12,V(tgt[0],.035,tgt[1]-.08),3.); B.add(T+9,V(tgt[0],.035,tgt[1]-.08),0); B.c=c; B.T=T; s.act(kit,m,look=lambda p:(B(p),.7),face=lambda p:hitface(p)); s.ball(B); contact(s,0,c,big); return B
DG=lambda L: [(0,3.7,4.9,12.2,-.3,52),(L,3.3,4.9,11.9,-.4,50)]   # diagonal por trás: separa o caminho com e sem vento
def scene(X,i,L):
    if i==0: # a biruta vira
        z=5.2; t1=X.w(0,'vento')-.55; s=Scene(L,'bea'); s.k['sky']='dia'; plateia(s,[0,1.5,z],z=2.4,x=.98,x0=.0); s.f('biruta',p=[-.02,0,z-.35],s=1.0,h=1.62,L=.80,t0=-1,F=[[0,28,.95],[t1,152,.95,.75]]); s.f('vento',t0=-1,an=8,c=[0,1.1,z-1.4],d=[3,1.0,1.4],n=14,areia=44,D=8,t1=t1+.25); s.f('vento',t0=t1+.35,an=172,c=[0,1.1,z-1.4],d=[3,1.0,1.4],n=16,areia=44,D=8); s.orbit([(0,0,1.02,0,-6,5,4.3,42),(L,0,1.02,0,6,5,4.0,42)],a=[0,0,z]); s.snd('brisa',0,1.); s.snd('brisa',t1,1.2); s.k['shade']=600; return s.o('title',lines=["Cada vento,","*uma jogada*"],y=330,size=118)
    if i==1:
        tb,tc=X.w(1,'bata')-.12,X.w(1,'use')-.10; w=(0,6.2)
        a=quadra(tb,90,W=slowat(.78,.75,.04,.4)); B=bate(a,"Fb","lvargas_VDerecha",1,(-.2,4.4),w,(-.9,-2.9),1.15); a.act("Mb",wait("Mb","jpcardona_VDerecha",(1.7,4.6),side=1,amp=.16)); P,e=B.sem(1); t0=a.t(0); a.f('arc',p=P,t0=t0+.05,d=.5,c="#FFFFFF",r=.030,dash=1,op=.75); trail(a,B,0,B.T,t0+.05,a.t(B.T)-t0-.05,ORG,r=.055); a.f('zone',shape='o',x=float(e[0]),z=float(e[2]),w=1.4,d=1.4,t0=t0+.35,c="#FFFFFF"); a.f('ring',p=[-.9,0,-2.9],t0=a.t(B.T),d=.6,r=.9,c=ORG); a.snd('sand',a.t(B.T),1.); a.snd('brisa',0,1.1); tac(a,DG(tb),4.4); a.o('tag',txt="Vento contra",bg=CON); a.o('chip',a=[float(e[0]),.05,float(e[2])],dx=120,dy=-58,txt="Sem vento",t0=t0+.45,s=38,c="#FFFFFF"); a.o('chip',a=[-.9,.05,-2.9],dx=60,dy=84,txt="Cai curta",t0=X.w(1,'curta')-.12,s=48)
        b=quadra(tc-tb,90,W=slowat(.30,.8,.03,.3)); B=bate(b,"Mb","jpcardona_VDerecha",4,(.2,4.4),w,(-1.0,-7.0),.92,big=1.6); t0=b.t(0); trail(b,B,0,B.T,t0+.03,b.t(B.T)-t0-.03,ORG,r=.055); b.f('ring',p=[-1.0,0,-7.0],t0=min(tc-tb-.15,b.t(B.T)),d=.6,r=1.,c=ORG); tac(b,[(0,-.3,4.3,11.4,.0,49),(tc-tb,-.2,4.3,11.1,-.2,48)],4.4); b.o('tag',txt="Bata mais forte",t0=.02)
        c=quadra(L-tc,90,W=slowat(.30,.75,.03,.3)); B=bate(c,"Fb","lvargas_VDerecha",1,(-.2,3.6),w,(.5,-1.5),.80); t0=c.t(0); trail(c,B,0,B.T,t0+.03,c.t(B.T)-t0-.03,ORG,r=.050); c.f('ring',p=[.5,0,-1.5],t0=c.t(B.T),d=.6,r=.8,c=ORG); c.snd('sand',c.t(B.T),1.); tac(c,[(0,.5,3.9,10.6,.1,48),(L-tc,.4,3.9,10.2,.2,47)],3.8); c.o('tag',txt="Use a curtinha",t0=.02); return [a,b,c]
    if i==2:
        tb=X.w(2,'tire')-.12; w=(0,-6.2)
        a=quadra(tb,-90,W=slowat(.78,.75,.04,.4)); B=bate(a,"Mb","jpcardona_VDerecha",4,(.2,4.4),w,(-.8,-10.2),1.12); a.act("Fb",wait("Fb","lvargas_VDerecha",(-1.7,4.6),side=1,amp=.16)); P,e=B.sem(1); t0=a.t(0); a.f('arc',p=P,t0=t0+.05,d=.5,c="#FFFFFF",r=.030,dash=1,op=.75); trail(a,B,0,B.T,t0+.05,a.t(B.T)-t0-.05,RED,r=.055); a.f('zone',shape='o',x=float(e[0]),z=float(e[2]),w=1.4,d=1.4,t0=t0+.35,c="#FFFFFF"); a.snd('brisa',0,1.1); tac(a,DG(tb),4.4); a.o('tag',txt="Vento a favor",bg=FAV); a.o('chip',a=[float(e[0]),.05,float(e[2])],dx=100,dy=70,txt="Sem vento",t0=t0+.45,s=38,c="#FFFFFF"); a.o('chip',a=[-.8,.05,-10.2],dy=-66,txt="Fora!",t0=X.w(2,'mais')-.05,s=50,c=RED)
        b=quadra(L-tb,-90,W=slowat(.62,.55,.05,1.1)); z0=-5.6; b.f('zone',x=-.8,z=z0,w=2.6,d=1.7,t0=X.w(2,'mire')-tb-.1,c=ORG); B=bate(b,"Mb","jpcardona_VDerecha",4,(.2,4.4),w,(-.8,z0),1.15,big=.7); t0=b.t(0); trail(b,B,0,B.T,t0+.05,b.t(B.T)-t0-.05,ORG,r=.050); b.f('ring',p=[-.8,0,z0],t0=b.t(B.T),d=.6,r=1.,c=ORG); b.snd('sand',b.t(B.T),1.); tac(b,DG(L-tb),4.4); b.o('tag',txt="Menos força",t0=.02); b.o('chip',a=[-.8,.05,z0],dy=84,txt="Mire antes da linha",t0=X.w(2,'mire')-tb,s=44); return [a,b]
    if i==3:
        tb=X.w(3,'mire')-.12; z=5.2
        a=Scene(tb,'bea'); a.k['sky']='dia'; plateia(a,[0,1.5,z],z=2.4,x=.98,x0=.0,troca=True); a.f('biruta',id='l',p=[-.30,0,z],s=1.0,h=1.55,L=.80,t0=-1,F=[[0,14,.95]]); a.f('vento',t0=-1,an=2,c=[0,1.1,z-1.4],d=[3,1.0,1.4],n=16,areia=44,D=8); a.orbit([(0,0,1.02,0,4,5,4.2,42),(tb,0,1.02,0,0,5,4.0,42)],a=[0,0,z]); a.snd('brisa',0,1.2); a.o('tag',txt="Vento de lado",bg=LAT)
        w=(6.0,0); b=quadra(L-tb,0,W=slowat(.62,.50,.05,1.3,base=1.)); B=bate(b,"Fb","lvargas_VDerecha",1,(.2,4.4),w,(.6,-5.8),1.20); P,e=B.sem(1); t0=b.t(0); b.f('line',a=[float(B.c[0]),.05,float(B.c[2])],b=[float(e[0]),.05,float(e[2])],t0=.10,c="#FFFFFF",r=.030,dash=1); b.f('zone',shape='o',x=float(e[0]),z=float(e[2]),w=1.5,d=1.5,t0=.10,c="#FFFFFF",t1=L-tb-.1); trail(b,B,0,B.T,t0+.05,b.t(B.T)-t0-.05,ORG,r=.055); b.f('ring',p=[.6,0,-5.8],t0=b.t(B.T),d=.6,r=1.,c=ORG); b.snd('sand',b.t(B.T),1.); tac(b,[(0,.1,4.8,11.8,-.1,50),(L-tb,.1,4.8,11.3,-.1,48)],4.4); b.o('tag',txt="Mire contra o vento",t0=.02,s=52); b.o('chip',a=[float(e[0]),.05,float(e[2])],dy=-70,txt="Mira",t0=.15,s=46,c="#FFFFFF"); b.o('chip',a=[.6,.05,-5.8],dy=74,txt="Cai aqui",t0=b.t(B.T)-.05,s=46); return [a,b]
    if i==4: # trocou de lado, o vento trocou
        tb=X.w(4,'quadra')+.42
        a=quadra(tb,90,rivais=False); [a.act(k,wait(k,nm,(x,z),side=sd,amp=.18,ph=x)) for k,nm,x,z,sd in(("Fb","lvargas_VDerecha",-1.5,4.4,1),("Mb","jpcardona_VDerecha",1.5,4.4,1),("Fy","mrios_VDerecha",-1.6,-4.4,-1),("My","jpcardona_VDerecha",1.6,-4.4,-1))]; tac(a,[(0,.5,4.6,11.8,.0,50),(tb,.2,4.6,11.4,.0,49)],4.4); a.o('tag',txt="Vento contra",bg=CON); a.snd('brisa',0,.9); a.o('troca',x=540,y=640,r=96,t0=X.w(4,'trocou')-.05); a.snd('swish',X.w(4,'trocou'),.9)
        b=quadra(L-tb,-90,rivais=False); [b.act(k,wait(k,nm,(x,z),side=sd,amp=.18,ph=x)) for k,nm,x,z,sd in(("Fb","lvargas_VDerecha",-1.5,4.4,1),("Mb","jpcardona_VDerecha",1.5,4.4,1),("Fy","mrios_VDerecha",-1.6,-4.4,-1),("My","jpcardona_VDerecha",1.6,-4.4,-1))]; tac(b,[(0,-.2,4.6,11.8,.0,50),(L-tb,-.5,4.6,11.4,.0,49)],4.4); b.o('tag',txt="Agora, a favor",bg=FAV,t0=.02); b.snd('brisa',0,1.1); return [a,b]
    s=resumo(L,'bt',[("Contra","Força e curtinha",CON),("A favor","Menos força",FAV),("De lado","Mire contra ele",LAT)],ts=1.3,wk=340,s=48); s.k['sky']='dia'; s.f('vento',t0=-1,an=0,c=[0,1.4,3.4],d=[3,1.2,1.4],n=10,areia=30,D=8); s.snd('brisa',0,.7); return s
def cena_capa():
    z=5.2; s=Scene(1.2,'bea'); s.k['sky']='dia'; plateia(s,[0,1.5,z],z=2.6,x=.95,x0=0); s.f('biruta',p=[-.30,0,z-.35],s=1.0,h=1.62,L=.80,t0=-9,F=[[0,24,.95]]); s.f('vento',t0=-9,an=10,c=[0,1.1,z-1.4],d=[3,1.0,1.4],n=16,areia=44,D=8); s.orbit([(0,0,1.42,0,-3,5,4.5,42)],a=[0,0,z]); return s
