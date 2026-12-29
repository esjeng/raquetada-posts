from guia import *
END=["Com ou sem,","*o importante é jogar!*"]
CAPA=dict(t=2.4,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA ANTIVIBRADOR,","*UMA SENSAÇÃO*"],chip="com ou sem?")
TAIL={5:1.75}
SEM,BOT,LON="#2F7FD1","#E0651A","#D83A5C"; Z=11.0; AMA="#FFD166"; BR="#FFFFFF"
def perto(L,id,tipo,T=(),am=1.2,A=.0055,poe=None,troca=False,cam=((8,3.5),(-6,3.2)),y=1.0,s=3.9,py=.80,z=6.2,x=1.12,som=None,a0=-8,v=5,**o):
    q=Scene(L); plateia(q,[0,1.0,Z],z=z,x=x,x0=0,troca=troca); k=dict(poe=poe) if poe is not None else {}; q.f('corz',id=id,tipo=tipo,p=[0,py,Z],s=s,t0=-1,T=list(T),am=am,A=A,a0=a0,v=v,**k,**o); q.orbit([(0,0,y,0,cam[0][0],6,cam[0][1],40),(L,0,y,0,cam[1][0],6,cam[1][1],40)],a=[0,0,Z])
    for t in T: q.snd('pock',t,1.4)
    if som=='tim':
        q.o('onoma',txt="TIIIIM!",x=790,y=560,T=list(T),d=1.05,trem=1,s=112,c=AMA); [q.snd('ding',t+.02,1.1) for t in T]
    if som=='toc': q.o('onoma',txt="TOC!",x=800,y=560,T=list(T),d=.62,s=118,c=BR); [q.snd('pad',t+.01,1.2) for t in T]
    if poe is not None: q.snd('pop',poe+.32,1.); q.f('burst',p=[0,py+(.505-.1235-.40)*s,Z+.12],t0=poe+.32,s=1.1,c=AMA)
    return q
def scene(X,i,L):
    if i==0: # o antivibrador entra na corda gigante
        s=perto(L,'a','botao',poe=X.w(0,'antivibrador')-.30,cam=((-8,4.1),(7,3.7)),y=.92,s=3.0,py=.72); s.k['shade']=620; return s.o('title',lines=["Cada antivibrador,","*uma sensação*"],y=330,size=92)
    if i==1:
        T=[X.w(1,'ouve')-.12,X.w(1,'vibrar')-.02]; s=perto(L,'n','none',T=T,am=1.1,A=.0070,som='tim'); s.o('tag',txt="Sem antivibrador",bg=SEM,s=58); s.o('chip',x=540,y=1300,txt="Batida inteira na mão",t0=X.w(1,'sente')-.05,s=50,c=BR); return s
    if i==2:
        T=[X.w(2,'tira')-.02,X.w(2,'seco')-.06]; s=perto(L,'b','botao',T=T,am=11.,A=.0050,poe=X.w(2,'botão')-.05,troca=True,cam=((-8,3.5),(6,3.2)),som='toc'); s.o('tag',txt="Botão",bg=BOT,s=68); s.o('chip',x=540,y=1300,txt="Pequeno e leve",t0=X.w(2,'pequeno')-.05,t1=X.w(2,'tira')-.08,s=50,c=BR); s.o('chip',x=540,y=1300,txt="Som seco",t0=X.w(2,'som')-.05,s=54,c=BR); return s
    if i==3:
        T=[X.w(3,'quase')+.02,X.w(3,'escapa')+.12]; s=perto(L,'c','longo',T=T,am=13.,A=.0045,poe=X.w(3,'comprido')-.05,cam=((8,3.4),(-6,3.1))); s.o('tag',txt="Comprido",bg=LON,s=66); s.o('call',a=[-.18,.80-.018*3.9,Z+.05],txt="6 a 12 cordas",t0=X.w(3,'seis')-.10,t1=X.w(3,'quase')-.05,x=280,y=1300); s.o('chip',x=540,y=1300,txt="Quase não escapa",t0=X.w(3,'quase'),s=52,c=BR); s.o('mark',x=850,y=1180,ok=1,t0=X.w(3,'escapa'),r=62); return s
    if i==4:
        tb=X.w(4,'ele')-.12; a=Scene(tb,W=slowat(X.w(4,'milagre'),.22,.12,1.6)); _,m,B=drive(a,"M","jpcardona_Derecha",4,(.2,11.8),tgt=(-1.6,-9.6)); a.ball(B); contact(a,0,B.c); t0=X.w(4,'cotovelo')-.10; a.f('glow',a='elbow',t0=t0,t1=tb,c=RED,r=.15); shot(a,[(0,0,0,146,5,5.2),(tb,0,.05,166,5,4.5)],a=[.1,0,11.7]); a.o('tag',txt="Milagre no cotovelo?",s=52,bc=RED); a.o('mark',x=850,y=460,ok=0,t0=t0+.15,r=70); a.snd('wrong',t0+.15,.8)
        d=L-tb; T=(); b=perto(d,'b','botao',T=T,am=11.,A=.0050,troca=True,cam=((-6,3.4),(5,3.1))); b.o('tag',txt="O que ele muda?",t0=.03,s=56); b.o('chip',x=430,y=1240,txt="Muda o som",t0=X.w(4,'som')-tb-.10,s=52,c=BR); b.o('mark',x=780,y=1240,ok=1,t0=X.w(4,'som')-tb,r=46); b.o('chip',x=430,y=1350,txt="Impacto no braço",t0=X.w(4,'impacto')-tb-.05,s=46,c=BR); b.o('mark',x=780,y=1350,ok=0,t0=X.w(4,'impacto')-tb+.05,r=46); return [a,b]
    return resumo(L,'ten',[("Sem","Sente cada batida",SEM),("Botão","Som seco",BOT),("Comprido","Quase não escapa",LON)],ts=1.3,wk=350,s=50)
def cena_capa():
    s=perto(1.2,'b','botao',cam=((0,3.9),(0,3.9)),y=1.24,s=3.3,py=.86,z=6.6,x=1.18,v=0,a0=0); return s
