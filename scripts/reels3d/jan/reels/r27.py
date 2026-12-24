from stage import *
END=["Escove para cima,","*deixe pular!*"]
CAPA=dict(t=1.68,dy=215,over="TÊNIS · SAQUE",titulo=["SAQUE KICK:","*QUICA E SOBE*"],chip="ideal no segundo saque")
def kick(s,kit="M",nm="jsgiraldo_Servicio",k=3,pos=(.7,11.85),tgt=(-2.3,-5.7),T=.80,g=17.,cont=True,**o):
    """bola lançada acima da cabeça, arco alto e quique que sobe"""
    m=post(hit(kit,nm,k,pos,1,0),lambda p,q: armback(lean(q,[.15*env01(p,-.7,.0,.35),0,.10*env01(p,-.7,.0,.35)],.6),.42*float(ss((p+.30)/.28)*(1-ss((p-.03)/.35))))); f=make(m,kit); pr=tossof(m,kit); c=racketpt(m,kit,0); B=Ball('ten'); B.add(pr,HB(f,99,None)(pr)); B.add(0,c); T=tfit(c,V(tgt[0],.04,tgt[1]),T,g,'ten',.62); B.fly(T,V(tgt[0],.04,tgt[1]),g)
    e=V(tgt[0]-1.75,1.55,tgt[1]-6.4); B.fly(.62,e,9.8); B.fly(.5,V(e[0]-1.1,.9,e[2]-4.6),9.8); B.check("kick"); s.act(kit,m,face=lambda p:hitface(p),**o); hb=HB(f,pr,B); hb.c=c; hb.B0=B; hb.T=T; hb.e=e; hb.pr=pr; s.ball(hb); return m,hb
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.65,.34,.10,.6)); m,B=kick(s); contact(s,0,B.c,1.2); shot(s,[(0,0,0,206,5,6.4),(1.6,0,0,178,3,6.1),(L,0,0,156,4,6.0)],a=[.7,0,11.85]); s.k['shade']=600; return s.o('title',lines=["O saque que","*quica e pula*"],y=330,size=104)
    if i==1:
        s=Scene(L,W=through([(0,-1.25),(1.2,-.62),(X.w(1,'acima'),-.36),(X.w(1,'frente')+.1,-.17),(L,-.15)])); m,B=kick(s); shot(s,[(0,0,.1,118,4,6.4),(L,0,.1,92,3,6.2)],a=[.7,0,11.85]); s.f('line',a='head',b='ball',t0=X.w(1,'acima'),c=LIME,r=.016,dash=1); s.o('tag',txt="Lance acima da cabeça",n=1); return s.o('call',a='ball',txt="Não à frente",t0=X.w(1,'não')-.1,dx=230,dy=120)
    if i==2:
        s=Scene(L,W=freeze(1.25,0,2.0)); m,B=kick(s); contact(s,0,B.c); c=B.c; s.orbit([(0,0,1.9,0,196,2,5.2,42),(1.2,0,2.05,0,176,0,4.4,42),(L,0,2.10,0,164,-2,4.0,42)],a=[.7,0,11.85]); f=make(m,"M"); s.f('arc',p=[np.round(f(p)["rk"]+f(p)["rkd"]*.50,3).tolist() for p in np.linspace(-.075,.006,24)],t0=X.w(2,'escove'),d=.7,c=LIME,r=.020); s.o('tag',txt="Escove para cima",n=2); return s.o('call',a=np.round(c,3).tolist(),txt="De baixo|para cima",t0=X.w(2,'baixo'),dx=-250,dy=170)
    if i==3:
        s=Scene(L,W=slowat(.95,.62,.10,3.4)); m,B=kick(s); contact(s,0,B.c); b=B.B0; s.act("Mx",shift(hit("Mx","jpcardona_Derecha",3,(-4.0,-13.0),-1,off=-(B.T+.62)),lambda p:(0,0)),look=lambda p:(B(p),.7)); tac(s,[(0,3.0,4.4,20.0,.2,46),(L,2.4,5.0,20.2,-.6,44)],11.85); trail(s,b,0,B.T,s.t(0)+.05,1.0,LIME,r=.040); trail(s,b,B.T,B.T+.62,s.t(B.T),.7,ORG,r=.040); bnc(s,B.T,b.E[2][1],r=.9); s.o('tag',txt="Alta, dentro e sobe",n=3); return s.o('call',a=[-3.3,1.3,-9.0],txt="Pula!",t0=X.w(3,'sobe'),dx=230,dy=-60,c=ORG)
    s=Scene(L,W=freeze(1.55,-.01,1.9)); mm=post(hit("Mx","jgacosta_Derecha",4,(0,-12.2),-1),lambda p,o: raise_(o,.66*env01(p,-.5,.4,.35))); c=racketpt(mm,"Mx",0); B=Ball('ten'); B.add(-1.45,V(1.4,2.7,11.4)); B.add(-.62,V(.9,.04,-5.8),17.); B.add(0,c,9.8); B.fly(1.4,V(1.0,.04,6.5),9.8); s.act("Mx",mm,face=lambda p:[.3,-.8*env01(p,-.4,.5),1]); s.ball(B); s.snd('pock',s.t(0),1.); shot(s,[(0,0,0,62,6,5.4),(1.5,0,.1,36,4,5.0),(L,0,.1,20,4,4.9)],a=[float(c[0])*.42,0,-12.1]); s.f('line',a=[float(c[0])-.55,float(c[1]),float(c[2])],b=[float(c[0])+.75,float(c[1]),float(c[2])],t0=X.w(4,'altura')-.1,c=ORG,r=.014,dash=1); s.o('tag',txt="Na altura do ombro",bc=ORG); return s.o('mark',ok=0,x=880,y=480,t0=X.w(4,'nada'),r=66)
