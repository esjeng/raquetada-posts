from guia import *; from reels.r322 import fundo
END=["Bem alimentado,","*você rende mais!*"]
CAPA=dict(t=.9,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA HORA,","*UM LANCHE*"],chip="o que você come antes?")
TAIL={5:1.75}
H3,H1,DEP="#2F7FD1","#B9851A","#E0651A"; Z=5.2; AMA="#FFD166"; BR="#FFFFFF"
def scene(X,i,L):
    if i==0: # os três lanches
        s=fundo(L,cam=((-6,4.6),(6,4.2)),y=.92,el=10); T=[-.30,X.w(0,'come')-.12,X.w(0,'antes')-.02]
        for tp,p,sc,t,a in(("prato",[0,.42,Z+.25],.74,T[0],-12),("banana",[-.40,.98,Z-.05],.62,T[1],-10),("paoovo",[.42,.98,Z-.05],.64,T[2],12)): s.f('comida',tipo=tp,p=p,s=sc,t0=t,a0=a,v=7,rx=.30 if tp=="prato" else .12,bob=.012,ph=p[0]*3); s.snd('pop',max(.03,t+.05),1.)
        s.k['shade']=620; return s.o('title',lines=["Cada hora,","*um lanche*"],y=330,size=122)
    if i==1:
        tb=X.w(1,'refeição')-.12; a=fundo(tb,troca=True,cam=((-5,4.6),(3,4.4)),z=3.4,x=.62,x0=0,y=.98); a.o('relogio',x=540,y=440,r=178,txt="3 h",sub="antes do jogo",t0=.03,d=.9,ate=1.,c=H3); a.snd('tick',.25,1.); a.snd('tick',.75,1.)
        d=L-tb; b=fundo(d,troca=True,cam=((-7,4.0),(6,3.5)),y=.88,el=14); b.f('comida',tipo='prato',id='g',p=[0,.62,Z],s=1.22,t0=-.05,a0=-7,v=3,rx=.34,vapor=1); b.o('tag',txt="Refeição completa",t0=.03,bg=H3,s=56)
        b.o('chip',x=540,y=430,txt="Sem fritura",t0=X.w(1,'sem')-tb-.05,t1=X.w(1,'arroz')-tb-.12,s=54,c=BR)
        for w,tx,p,x,y in(("arroz","Arroz",[-.24,.86,Z-.10],230,640),("feijão","Feijão",[.22,.80,Z-.12],850,640),("carne","Carne",[-.16,.62,Z+.34],250,1300),("salada","Salada",[.26,.66,Z+.30],830,1300)): t=X.w(1,w)-tb-.06; b.o('call',a=p,txt=tx,t0=t,x=x,y=y); b.snd('pop',t+.03,.8)
        return [a,b]
    if i==2:
        tb=X.w(2,'banana')-.12; tc=X.w(2,'e')-.04; a=fundo(tb,cam=((5,4.6),(-3,4.4)),z=3.4,x=.62,x0=0,y=.98); a.o('relogio',x=540,y=440,r=178,txt="1 h",sub="antes do jogo",t0=.03,d=.8,ate=1.,c="#FFC83D"); a.snd('tick',.25,1.); a.snd('tick',.65,1.)
        d=tc-tb; b=fundo(d,cam=((7,4.0),(-6,3.6)),y=.98); b.f('comida',tipo='banana',id='g',p=[0,.92,Z],s=1.45,t0=-.05,a0=-14,v=10,bob=.02); b.o('tag',txt="Banana",t0=.03,bg=H1,s=66); [b.o('chip',x=x,y=y,txt=tx,t0=X.w(2,w)-tb-.05,s=52,c=BR) for w,tx,x,y in(("leve","Leve",300,560),("fácil","Fácil de digerir",700,1230))]
        d=L-tc; c=Scene(d,'bea',W=slowat(.62,.50,.08,.8)); c.k['sky']='dia'; _,m,B=drive(c,"Fb","mrios_Remate",3,(0,4.3),kind='sm',tgt=(-1.6,-5.4),T=.42,g=9.8); c.ball(B); contact(c,0,B.c,1.5); trail(c,B,0,B.T,c.t(0)+.03,.35,ORG,r=.045); shot(c,[(0,0,0,26,4,6.0),(d,0,0,10,3,5.6)],a=[0,0,4.3]); c.f('halo',a='hip',r=.62,c=AMA,t0=.05) if 0 else None; c.o('tag',txt="Vira energia!",t0=.03,bg=H1,s=62); return [a,b,c]
    if i==3:
        tb=X.w(3,'junte')-.12; a=Scene(tb,'bea'); a.k['sky']='dia'; a.raw=[("Fb",waver("Fb",(-.42,5.6),yaw=188,t0=.55)),("Mb",waver("Mb",(.44,5.5),yaw=172,t0=.80))]; shot(a,[(0,0,0,8,5,4.9),(tb,0,0,2,5,4.6)],a=[0,0,5.5]); a.o('tag',txt="Depois do jogo",bg=DEP,s=58)
        d=L-tb; b=fundo(d,troca=True,cam=((-7,4.0),(6,3.6)),y=.90,el=11); b.f('comida',tipo='paoovo',id='g',p=[0,.78,Z],s=1.42,t0=X.w(3,'como')-tb-1.45 if 0 else -.05,a0=-12,v=8,rx=.10,vapor=1); b.o('call',a=[-.30,.98,Z+.18],txt="Carboidrato",t0=X.w(3,'carboidrato')-tb-.05,x=290,y=560); b.o('call',a=[.22,.90,Z+.34],txt="Proteína",t0=X.w(3,'proteína')-tb-.05,x=800,y=1240); b.o('tag',txt="Depois do jogo",t0=-1,bg=DEP,s=58,t1=X.w(3,'pão')-tb-.10); b.o('tag',txt="Pão com ovo",t0=X.w(3,'pão')-tb,bg=DEP,s=64); b.snd('pop',X.w(3,'pão')-tb,1.); return [a,b]
    if i==4:
        tb=X.w(4,'teste')-.12; T=[X.w(4,'comida')-.05,X.w(4,'torneio')]; a=fundo(tb,cam=((6,4.2),(-6,3.8)),y=.90,el=11); a.f('cloche',p=[0,.55,Z],s=1.24,t0=-1,a0=-10,v=8,T=T); a.o('chip',a=[0,.80,Z+.55],txt="?",t0=.15,s=130); a.o('tag',txt="Comida nova",t0=.05,s=60,t1=X.w(4,'dia')-.10); a.o('tag',txt="Dia de torneio",t0=X.w(4,'dia'),s=60,bc=RED); a.o('mark',x=850,y=560,ok=0,t0=X.w(4,'torneio')-.05,r=74); a.snd('wrong',X.w(4,'torneio'),.9); [a.snd('tick',q,.8) for q in T]
        d=L-tb; b=Scene(d,'bea'); b.k['sky']='dia'; troca(b,[.35,.95],cor=(3.9,4.3)); tac(b,[(0,1.3,4.0,11.8,.0,50),(d,.6,4.4,11.4,.0,49)],4.3); b.o('tag',txt="Teste antes, no treino",t0=.03,s=52); b.o('mark',x=540,y=440,ok=1,t0=X.w(4,'treino')-tb,r=66); b.snd('ding',X.w(4,'treino')-tb,.8); return [a,b]
    s=resumo(L,'bt',[("3 h antes","Refeição completa",H3),("1 h antes","Banana",H1),("Depois","Pão com ovo",DEP)],ts=1.3,wk=340,s=50); s.k['sky']='dia'; return s
def cena_capa():
    s=Scene(1.2,'bea'); s.k['sky']='dia'; plateia(s,[0,.95,Z],z=2.3,x=1.10,x0=0)
    for tp,p,sc,a in(("prato",[0,.44,Z+.25],.78,-6),("banana",[-.40,1.02,Z-.05],.64,-6),("paoovo",[.42,1.02,Z-.05],.66,8)): s.f('comida',tipo=tp,p=p,s=sc,t0=-9,a0=a,v=0,rx=.30 if tp=="prato" else .12)
    s.orbit([(0,0,1.12,0,0,6,4.5,40)],a=[0,0,Z]); return s
