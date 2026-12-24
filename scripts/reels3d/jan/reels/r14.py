from stage import *
END=["Escolha o alvo","*antes de bater!*"]
CAPA=dict(t=1.7,over="BEACH TENNIS · VOLEIO",titulo=["3 ALVOS","*DO VOLEIO*"],chip="pés, meio e ângulo")
def pair(s,B,fx=1.75,fz=-3.0,r1=None,r2=None,lookb=True):
    lk=lambda p:(B(p),.75); a=wait("Fy","mrios_VDerecha",(-fx,fz),side=-1,amp=.10); b=wait("My","jpcardona_VDerecha",(fx,fz),side=-1,amp=.10,ph=1.2); s.act("Fy",shift(a,r1) if r1 else a,look=lk); s.act("My",shift(b,r2) if r2 else b,look=lk); s.act("Mb",wait("Mb","jpcardona_VDerecha",(-1.9,3.3),amp=.10),look=lk)
def vol(s,tgt,kit="Fb",nm="lvargas_VDerecha",k=1,pos=(1.1,3.2),T=.55,src=(1.6,1.2,-3.6),clr=.12): return drive(s,kit,nm,k,pos,kind='vol',tgt=tgt,T=T,src=src,clr=clr,g=9.8)
CAM=lambda L,x1=.2:[(0,2.2,4.4,11.4,.5,50),(L,1.0,5.0,11.2,x1,50)]
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.55,.35,.10,.6)); _,m,B=vol(s,(0,-4.6)); s.ball(B); contact(s,0,B.c,1.2); pair(s,B); tac(s,[(0,2.0,3.2,9.6,.5,50),(L,1.0,4.4,10.4,.2,50)],3.2); s.k['shade']=560; [s.f('zone',x=x,z=z,w=w,d=d,c=ORG,shape=sh,t0=.9+q*.35) for q,(x,z,w,d,sh) in enumerate(((1.75,-3.0,1.3,1.1,'o'),(0,-4.6,1.3,2.2,'r'),(-3.3,-1.4,1.2,1.2,'o')))]; return s.o('title',lines=["3 alvos","*do voleio*"],y=330,size=112)
    if i==1:
        s=Scene(L,'bea',W=slowat(1.25,.42,.10,1.6)); _,m,B=vol(s,(1.75,-2.75)); s.ball(B); contact(s,0,B.c); pair(s,B,r2=lambda p:(0,0)); tac(s,CAM(L,.7),3.2); s.f('zone',x=1.75,z=-2.85,w=1.4,d=1.1,c=ORG,shape='o',t0=.2,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.5,ORG,r=.030); s.snd('sand',s.t(B.T),1.); s.o('tag',txt="Nos pés",n=1); return s.o('call',a=[1.75,.35,-2.9],txt="Só dá para levantar",t0=X.w(1,'levantar')-.4,dx=-60,dy=-330)
    if i==2:
        s=Scene(L,'bea',W=slowat(1.20,.42,.10,1.5)); _,m,B=vol(s,(0,-5.0)); s.ball(B); contact(s,0,B.c); pair(s,B,r1=lambda p:(.35*env01(p,.12,.5,.25),0),r2=lambda p:(-.35*env01(p,.12,.5,.25),0)); tac(s,CAM(L,.1),3.2); s.f('zone',x=0,z=-4.8,w=1.4,d=2.6,c=ORG,t0=.2,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.5,ORG,r=.030); s.snd('sand',s.t(B.T),1.); s.o('tag',txt="No meio",n=2); s.o('chip',a='head:1',txt="Minha?",t0=X.w(2,'hesitam')-.2,dx=-20,dy=-70,s=38,c=WHT); return s.o('chip',a='head:2',txt="Sua?",t0=X.w(2,'hesitam')+.05,dx=20,dy=-70,s=38,c=WHT)
    if i==3:
        s=Scene(L,'bea',W=slowat(1.25,.42,.10,1.6)); _,m,B=vol(s,(-3.45,-1.7),T=.75); s.ball(B); contact(s,0,B.c); pair(s,B); tac(s,CAM(L,-.7),3.2); s.f('zone',x=-3.35,z=-1.6,w=1.2,d=1.6,c=ORG,t0=.2,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.55,ORG,r=.030); s.snd('sand',s.t(B.T),1.); s.o('tag',txt="Ângulo curto",n=3); return s.o('call',a=[-3.35,.05,-1.6],txt="Longe dos dois",t0=X.w(3,'longe'),dx=130,dy=-420)
    s=Scene(L,'bea',W=slowat(1.05,.35,.10,.5)); _,m,B=drive(s,"Mb","jpcardona_VDerecha",4,(0,3.4),kind='vol',tgt=(-1.4,-4.6),T=.6); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,-.3,74,6,5.4),(L,0,-.3,104,6,5.1)],a=[0,0,3.4]); s.k['shade']=560; return s.o('title',lines=["Alvo primeiro,","*golpe depois!*"],y=330,size=92)
