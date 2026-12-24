from stage import *
END=["Olhou para lá?","*A bola veio para cá!*"]
CAPA=dict(t=1.9,over="BEACH TENNIS · TÁTICA",titulo=["A ARTE","*DA FINTA*"],chip="olhe para um lado, jogue no outro")
P0=(.3,3.2)
def fk(s,tgt=(-3.0,-4.6),pos=P0,yaw=26,T=.62,look=(3.6,1.0,-5.0),pair_=True,mv=True,kit="Fb",nm="lvargas_VDerecha",k=1):
    """corpo e olhar para a direita; bola sai para a esquerda"""
    lkf=lambda p:(V(*look),.85*(1-float(ss((p-.10)/.3)))); _,m,B=drive(s,kit,nm,k,pos,kind='vol',tgt=tgt,T=T,yaw=-yaw,src=(.9,1.2,-4.0),clr=.12,g=9.8,look=lkf); s.ball(B)
    if pair_:
        lk=lambda p:(B(p),.7); d=(lambda x:lambda p:(x*float(ss((p+.42)/.5)),0)) if mv else (lambda x:lambda p:(0,0)); s.act("Fy",shift(wait("Fy","mrios_VDerecha",(-.9,-3.6),side=-1,amp=.10),d(1.15)),look=lk); s.act("My",shift(wait("My","jpcardona_VDerecha",(1.9,-3.6),side=-1,amp=.10,ph=1.),d(.75)),look=lk)
    return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.45,.32,.12,.6)); m,B=fk(s); contact(s,0,B.c,1.2); tac(s,[(0,1.8,3.0,9.0,.3,50),(L,.6,4.0,9.8,-.2,50)],3.2); s.k['shade']=580; return s.o('title',lines=["Olhe para um lado,","*jogue no outro!*"],y=330,size=92)
    if i==1:
        s=Scene(L,'bea',W=Clock([(0,.30)],p0=-1.05)); m,B=fk(s,pair_=False); shot(s,[(0,0,0,40,16,5.4),(L,0,0,22,20,5.0)],a=[P0[0],0,3.2]); f=make(m,"Fb"); o=f(-.45); c=o["chest"]; s.f('arc',p=[[float(c[0]+q*.055),1.25,float(c[2]-.25-q*.075)] for q in range(30)],t0=X.w(1,'ombros'),d=.6,c=ORG,r=.030); s.f('line',a='shoulder',b='shoulderL',t0=X.w(1,'ombros')-.15,c=ORG,r=.022); s.o('tag',txt="Ombros na diagonal",n=1); return s
    if i==2:
        s=Scene(L,'bea',W=Clock([(0,.16)],p0=-.62)); m,B=fk(s); s.free([(0,-.5,1.7,-1.0,.35,1.42,3.2,30),(L,-.1,1.66,-.5,.35,1.45,3.2,30)]); s.k['net']=0; s.f('arc',p=[[.52+q*.038,1.56-.004*q,2.80-q*.040] for q in range(26)],t0=X.w(2,'olhe'),d=.6,c=ORG,r=.016,dash=1); s.o('tag',txt="Olhe para lá",n=2); return s.o('call',a='head',txt="Eles acreditam",t0=X.w(2,'acreditar')-.3,dx=190,dy=330)
    if i==3:
        s=Scene(L,'bea',W=slowat(1.45,.16,.16,1.7)); m,B=fk(s); contact(s,0,B.c,1.2); tac(s,[(0,1.6,3.6,9.6,.2,50),(1.4,1.2,3.9,9.6,0,50),(L,.4,4.6,10.0,-.5,50)],3.2); s.f('glow',a='hand',t0=X.w(3,'punho')-.05,t1=L,c=ORG,r=.12); s.f('zone',x=-2.9,z=-4.7,w=2.0,d=2.6,c=ORG,t0=.2,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.15,.8,ORG,r=.030); T=Ball('bea'); T.add(0,B.c); T.fly(.62,V(3.2,.04,-4.8)); s.f('arc',p=arcpts(T,0,.62),t0=.3,t1=X.w(3,'muda')+.2,d=.5,c=WHT,r=.020,dash=1); s.o('tag',txt="O punho muda tudo",n=3); return s
    s=Scene(L,'bea',W=slowat(1.1,.35,.10,.5)); _,m,B=drive(s,"Mb","jarua_VReves",3,(0,3.4),kind='vol',tgt=(2.8,-4.6),T=.62,yaw=16,look=lambda p:(V(-3,1,-5),.8*(1-float(ss((p-.1)/.3))))); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,-.2,40,8,5.8),(L,0,-.2,14,7,5.5)],a=[0,0,3.4]); s.k['shade']=560; return s.o('title',lines=["Use pouco!","*Surpresa é tudo*"],y=330,size=96)
