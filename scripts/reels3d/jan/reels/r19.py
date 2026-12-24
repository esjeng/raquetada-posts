from stage import *
END=["Ele subiu?","*Você passa!*"]
CAPA=dict(t=1.8,over="TÊNIS · TÁTICA",titulo=["ELE SUBIU","*À REDE: E AGORA?*"],chip="3 passadas")
def ps(s,tgt,T=.85,g=12.5,ox=0.,om=lambda p:0,oz=-2.6,kit="M",nm="jpcardona_Derecha",k=3,pos=(1.6,11.7),clr=.18,yaw=0,onm="mrios_VDerecha",src=None): 
    _,m,B=drive(s,kit,nm,k,pos,tgt=tgt,T=T,g=g,clr=clr,yaw=yaw,src=src or (pos[0]-1.0,1.0,-2.8),Tin=.42); s.ball(B); s.act("Mx",shift(wait("Mx",onm,(ox,oz),side=-1,amp=.12),lambda p:(om(p),0)),look=lambda p:(B(p),.7)); contact(s,0,B.c,1.15); return m,B
C0=lambda L:[(0,2.9,3.8,19.6,.9,47),(1.2,2.6,4.2,19.8,.6,47),(L,2.0,5.0,20.2,.5,46)]
def scene(X,i,L):
    if i==0: # o adversário corre para a rede
        s=Scene(L,W=Clock([(0,.80)],p0=-1.6)); r=run("Mx",.9,(0,-3.0),head=0.,t1=2.6); s.act("Mx",seq([(-9,r),(.75,wait("Mx","mrios_VDerecha",(0,-2.7),side=-1))],w=.4),face=smile); s.act("M",wait("M","jpcardona_Derecha",(1.2,11.7)),look=lambda p:(V(0,1.2,-3-8*max(0,.9-p)*.4),.6)); tac(s,[(0,2.4,2.6,17.6,.5,46),(L,2.0,3.0,18.2,.3,44)],11.7); s.k['shade']=580; return s.o('title',lines=["Ele subiu à rede.","*E agora?*"],y=330,size=96)
    if i==1:
        s=Scene(L,W=slowat(1.35,.50,.10,2.4)); m,B=ps(s,(3.35,-9.6),T=.80,ox=-.3,om=lambda p:.9*float(ss((p-.2)/.5))); tac(s,C0(L),11.7); s.f('zone',x=3.35,z=-9.3,w=1.3,d=3.4,c=LIME,t0=.25,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.6,LIME,r=.036); s.snd('bounce',s.t(B.T),.8); s.o('tag',txt="Paralela",n=1); return s.o('call',a='chest:1',txt="Ele cobre o meio",t0=X.w(1,'cobrir')-.2,dx=-250,dy=40,c=WHT)
    if i==2:
        s=Scene(L,W=slowat(1.30,.50,.10,2.2)); m,B=ps(s,(-3.5,-4.6),T=.86,g=14,ox=.2,om=lambda p:-1.1*float(ss((p-.15)/.5)),yaw=10); tac(s,[(0,2.7,3.8,19.6,.6,47),(L,1.4,5.0,20.2,-.3,46)],11.7); s.f('zone',x=-3.4,z=-4.7,w=1.4,d=2.4,c=LIME,t0=.25,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.6,LIME,r=.036); s.snd('bounce',s.t(B.T),.8); s.o('tag',txt="Cruzada curta",n=2); return s.o('call',a=[-3.4,.05,-4.7],txt="Baixa, no ângulo",t0=X.w(2,'baixa'),dx=-60,dy=170)
    if i==3:
        s=Scene(L,W=slowat(1.05,.62,.10,2.4)); m,B=ps(s,(.6,-10.2),T=1.75,g=9.8,ox=.2,om=lambda p:0,oz=-2.0,clr=2.2); tac(s,[(0,2.6,3.6,19.2,.6,50),(L,2.0,4.0,19.8,.4,52)],11.7); s.f('zone',x=.6,z=-10.1,w=2.6,d=2.4,c=LIME,t0=.25,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,1.0,LIME,r=.036); s.snd('bounce',s.t(B.T),.8); s.o('tag',txt="Lob",n=3); return s.o('call',a='head:1',txt="Grudou na rede",t0=X.w(3,'grudou'),dx=-190,dy=-190,c=WHT)
    s=Scene(L,W=slowat(1.25,.50,.10,2.0)); m,B=ps(s,(.1,-3.2),T=.80,g=15,ox=.1,oz=-3.4,clr=.10); tac(s,C0(L),11.7); s.f('zone',x=.1,z=-3.2,w=1.5,d=1.2,c=LIME,shape='o',t0=X.w(4,'baixo')-.1); trail(s,B,0,B.T,s.t(0)+.05,.6,LIME,r=.036); s.o('tag',txt="Na dúvida: nos pés"); return s
