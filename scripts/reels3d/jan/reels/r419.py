from guia import *; from reels import r319; from reels.r319 import piso
END=["Cada jogo,","*um Grand Slam!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["QUAL GRAND SLAM","*É O SEU?*"],chip="3 pisos, 3 estilos")
TAIL={5:1.75}
GRA="#3F8F3A"; Z=11.0
def scene(X,i,L):
    if i==0: # três blocos de quadra
        s=Scene(L); plateia(s,[0,1.,Z],z=5.6,x=1.30,x0=0); T=[-.25,X.w(0,'slam')-.10,X.w(0,'combina')+.10]
        for j,(tp,p,sc) in enumerate((('dura',[-.42,1.16,Z-.55],.70),('saibro',[.46,1.05,Z-.35],.70),('grama',[-.02,.60,Z+.30],.70))): s.f('bloco',tipo=tp,p=p,s=sc,t0=T[j],a0=30-j*8,v=12,bob=.012,ph=j*1.5); s.snd('pop',max(.02,T[j]+.05),.9); s.snd('bounce',max(.05,T[j]+.1),.6)
        s.orbit([(0,0,.82,0,-6,13,4.7,40),(L,0,.82,0,6,13,4.2,40)],a=[0,0,Z]); s.k['shade']=600; return s.o('title',lines=["Qual Grand Slam","*é o seu?*"],y=330,size=104)
    if i==1:
        tb=X.w(1,'quadra')-.12; a=Scene(tb,W=slowat(.60,.28,.08,.6,base=1.1)); q_,m,B=drive(a,"M","mrios_Derecha",3,(0,11.5),tgt=(1.9,-9.8),T=.85,Tin=.36,bd=4.0); a.ball(B); contact(a,0,B.c,1.7); shot(a,[(0,0,0,150,5,4.9),(tb,0,0,168,5,4.3)],a=q_); a.o('tag',txt="Bate forte e cedo",s=54)
        b=piso(L-tb,'dura',tb=.10,P=1.42); b.o('tag',txt="Quadra rápida",bg=BLUE,s=60,t0=.03); b.o('chip',x=290,y=1235,txt="Australian Open",t0=X.w(1,'australian')-tb-.05,s=50,c="#FFFFFF"); b.o('chip',x=790,y=1235,txt="US Open",t0=X.w(1,'us')-tb-.05,s=50,c="#FFFFFF"); return [a,b]
    if i==2:
        tb=X.w(2,'saibro')-.12; a=Scene(tb,floor='saibro',W=slowat(.95,.45,.08,.6)); j,m,B=drive(a,"F","mrios_Derecha",4,(.6,11.8),tgt=(-1.8,-9.6),T=1.15); a.ball(B); contact(a,0,B.c); a.act("Mx",wait("Mx","jpcardona_Derecha",(-1.0,-12.0),side=-1),look=lambda p:(B(p),.7)); tac(a,[(0,1.9,3.8,19.2,.3,48),(tb,1.3,4.2,19.0,.1,47)],11.8); trail(a,B,0,B.T,a.t(0)+.05,.6,LIME,r=.036); a.o('tag',txt="Gosta de trocar bola",s=50)
        b=piso(L-tb,'saibro',troca=True,tb=.12,P=1.62); b.o('tag',txt="Saibro",bg=CLAY,s=64,t0=.03); b.o('chip',x=540,y=1290,txt="Roland Garros",t0=X.w(2,'roland')-tb-.05,s=54,c="#FFFFFF"); b.o('chip',a=[.50,1.72,Z],txt="Pontos longos",t0=X.w(2,'pontos')-tb-.08,s=48,dx=-135); return [a,b]
    if i==3:
        tb=X.w(3,'grama')-.12; a=Scene(tb,floor='grama',W=slowat(1.02,.35,.08,.6)); _,m,B=servo(a,"M","jarua_Servicio",3,(.7,11.85),tgt=(-2.4,-5.6)); a.ball(B); contact(a,0,B.c,1.2); shot(a,[(0,0,0,204,5,6.0),(tb,0,0,176,3,5.6)],a=[.7,0,11.85]); a.o('tag',txt="Saca e sobe à rede",s=52)
        b=piso(L-tb,'grama',tb=.12,P=1.32); b.o('tag',txt="Grama",bg=GRA,s=64,t0=.03); b.o('chip',x=540,y=1290,txt="Wimbledon",t0=X.w(3,'wimbledon')-tb-.05,s=54,c="#FFFFFF"); b.o('chip',a=[.55,1.16,Z],txt="Baixa e rápida",t0=X.w(3,'baixa')-tb-.08,s=48,dx=-145); return [a,b]
    if i==4: return r319.scene(X,4,L)
    return resumo(L,'ten',[("Bate forte","Austrália e US Open",BLUE),("Troca bola","Roland Garros",CLAY),("Saca e sobe","Wimbledon",GRA)],ts=1.3,wk=380,s=46)
def cena_capa():
    s=Scene(1.2); s.act("F",wait("F","mrios_Derecha",(0,-3.)),vis=[90,91])
    for j,(tp,p,sc) in enumerate((('dura',[-.40,1.12,Z-.55],.72),('saibro',[.44,1.00,Z-.35],.72),('grama',[-.02,.50,Z+.30],.74))): s.f('bloco',tipo=tp,p=p,s=sc,t0=-9,a0=30-j*8,v=0)
    s.orbit([(0,0,1.04,0,0,13,4.5,40)],a=[0,0,Z]); return s
