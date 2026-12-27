from guia import *; from reels.r23 import drink
END=["Hidratado,","*você joga melhor!*"]
CAPA=dict(t=2.2,dy=150,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA JOGO,","*UMA BEBIDA*"],chip="o que vai na sua garrafa?")
TAIL={5:1.75}
AGU,ISO,COC="#2E8FD0","#E0651A","#3F8F3A"; Z=5.2
def fundo(L,troca=False,z=2.0,x=1.05,x0=0,cam=((-5,4.3),(5,4.0)),el=9,y=1.0,alvo=1.0):
    s=Scene(L,'bea'); s.k['sky']='dia'; plateia(s,[0,alvo,Z],z=z,x=x,x0=x0,troca=troca); s.orbit([(0,0,y,0,cam[0][0],el,cam[0][1],40),(L,0,y,0,cam[1][0],el,cam[1][1],40)],a=[0,0,Z]); return s
def bebe(L,kit,t0,t1,**o):
    """avatar de perto bebendo da garrafa"""
    s=Scene(L,'bea'); s.k['sky']='dia'; F=kit=="Fb"; s.act(kit,wait(kit,"mrios_Derecha" if F else "jpcardona_Derecha",(0,Z),side=-1,yaw=4,amp=.08),post=drink(t0,t1,Bod(kit)),face=smile); s.f('bottle',i=0,t0=0,tilt=[t0+.25,t1+.25]); s.orbit([(0,.02,1.22,0,-14,4,3.3,42),(L,.02,1.30,0,8,4,2.7,42)],a=[0,0,Z]); return s
def scene(X,i,L):
    if i==0: # as três bebidas
        s=fundo(L,cam=((-6,4.5),(6,4.1)),y=1.02); T=[-.30,X.w(0,'leva')-.12,X.w(0,'bebida')-.12]
        s.f('garrafa',tipo='agua',p=[-.46,.44,Z],s=1.02,t0=T[0],a0=-20,v=22,bob=.012); s.f('garrafa',tipo='iso',p=[0,.44,Z],s=1.02,t0=T[1],a0=-14,v=12,bob=.012,ph=1.4); s.f('coco',p=[.47,.50,Z],s=1.06,t0=T[2],a0=-40,v=18,bob=.012,ph=2.8); [s.snd('pop',max(.03,q+.05),.9) for q in T]; s.k['shade']=600; return s.o('title',lines=["Cada jogo,","*uma bebida*"],y=330,size=118)
    if i==1:
        ta=X.w(1,'água')-.12; a=Scene(ta,'bea'); a.k['sky']='dia'; troca(a,[.40,1.02],cor=(3.9,4.3)); tac(a,[(0,1.0,4.0,11.6,.0,50),(ta,.5,4.3,11.5,.0,49)],4.3); a.o('tag',txt="Até 1 h de jogo",bg=AGU,s=56); a.o('relogio',x=880,y=470,r=112,txt="1 h",sub="de jogo",t0=.10,d=1.0,ate=1.)
        tb=X.w(1,'cada')-ta-.10; b=bebe(tb,"Fb",.35,1.15); b.o('tag',txt="Água em pequenos goles",s=50,t0=.03); [b.snd('tick',.55+q*.22,.6) for q in range(3)]
        c=fundo(L-ta-tb,troca=True); c.f('garrafa',tipo='agua',id='g',p=[-.10,.28,Z],s=1.46,t0=-.05,a0=-12,v=20,n=[[0,.90],[.35,.62,.5],[.95,.34,.5]]); c.o('troca',x=820,y=560,r=92,t0=.12); c.o('tag',txt="A cada troca de lado",t0=.03,s=52); c.snd('swish',.12,.9); [c.snd('sand',.4+q*.6,.6) for q in range(2)]; return [a,b,c]
    if i==2:
        ta=X.w(2,'isotônico')-.12; a=Scene(ta,'bea',W=slowat(.95,.40,.10,.6)); a.k['sky']='dia'; j,m,B=drive(a,"Mb","jpcardona_VDerecha",4,(0,4.4),kind='vol',tgt=(1.2,-5.2),T=1.0,g=9.8); a.ball(B); contact(a,0,B.c); a.f('sunbig',p=[-1.7,6.4,-20],s=11.,op=1.); a.f('calor',x=0,z=3.9,t0=-1,n=11,r=1.2,h=.8); a.f('pinga',a='head',n=7,t0=-1,s=.030); shot(a,[(0,0,0,12,3,5.1),(ta,0,0,3,3,4.7)],a=[0,0,4.4]); a.o('tag',txt="Mais de 1 h ou calor",bg=ISO,s=52); a.o('relogio',x=880,y=470,r=112,txt="+1 h",sub="de jogo",t0=.10,d=.9,ate=1.,c=ORG)
        b=fundo(L-ta,cam=((-6,4.2),(5,3.8))); b.f('garrafa',tipo='iso',id='i',p=[0,.24,Z],s=1.55,t0=-.05,a0=-24,v=17); b.o('tag',txt="Isotônico",t0=.03,s=64); T=[X.w(2,w)-ta-.08 for w in('água','sódio','energia')]
        for (tx,p),t in zip((("Água",[-.52,1.52,Z]),("Sódio",[.54,1.20,Z]),("Energia",[-.50,.80,Z])),T): b.o('chip',a=p,txt=tx,t0=t,s=54,c="#FFFFFF"); b.f('burst',p=[p[0]*.62,p[1],Z+.2],t0=t,s=.9,c="#FFD166")
        b.f('gotinhas',p=[0,.45,Z],r=.40,h=1.1,n=6,s=.045,t0=T[0],cs=['#4DB8F0','#FFFFFF','#FFB066']); return [a,b]
    if i==3:
        ta=X.w(3,'água')-.12; tb=X.w(3,'como')-.10; a=Scene(ta,'bea'); a.k['sky']='dia'; a.raw=[("Fb",waver("Fb",(-.42,5.6),yaw=188,t0=.45)),("Mb",waver("Mb",(.44,5.5),yaw=172,t0=.75))]; shot(a,[(0,0,0,8,5,4.9),(ta,0,0,2,5,4.6)],a=[0,0,5.5]); a.o('tag',txt="Depois do jogo",bg=COC,s=58)
        b=fundo(tb-ta,troca=True,cam=((-6,4.2),(3,3.9)),el=12); b.f('coco',id='c',p=[0,.38,Z],s=1.62,t0=-.05,a0=-46,v=16); b.o('tag',txt="Água de coco",t0=.03,s=60); [b.o('chip',a=p,txt=tx,t0=t,s=60,c="#FFFFFF") for tx,p,t in(("Líquido",[0,.98,Z+.45],X.w(3,'líquido')-ta-.08),("Potássio",[0,.66,Z+.45],X.w(3,'potássio')-ta-.08))]
        tc=X.w(3,'coma')-tb-.10; c=fundo(L-tb,troca=True,cam=((3,3.9),(-4,3.8)),el=12); c.f('coco',id='c',p=[-.30,.38,Z-.1],s=1.35,t0=-1,a0=6,v=10); c.f('paoq',p=[.33,.52,Z+.25],s=1.05,t0=tc-.05,a0=0,v=24,rx=.16); c.o('tag',txt="Pouco sódio",t0=.03,s=58,bc=RED,t1=tc-.05); c.o('tag',txt="Coma algo junto",t0=tc+.12,s=56); c.snd('pop',tc+.05,1.); return [a,b,c]
    if i==4: # chegue hidratado
        tb=X.w(4,'beba')-.12; a=bebe(tb,"Mb",.25,.95); a.o('tag',txt="Chegue hidratado",s=56); b=fundo(L-tb,cam=((6,4.2),(-5,3.9))); b.f('garrafa',tipo='agua',id='h',p=[-.12,.26,Z],s=1.50,t0=-.05,a0=-18,v=15,n=[[0,.90],[X.w(4,'água')-tb,.06,1.35]]); b.o('chip',a=[.40,.86,Z],txt="500 ml",t0=X.w(4,'meio')-tb-.05,s=64); b.o('relogio',x=850,y=500,r=126,txt="2 h",sub="antes",t0=X.w(4,'duas')-tb-.10,d=.9,ate=1.,c=ORG); b.o('tag',txt="Antes do jogo",t0=.03,s=58); b.snd('sand',X.w(4,'água')-tb,.7); return [a,b]
    s=resumo(L,'bt',[("Até 1 h","Água",AGU),("Mais de 1 h","Isotônico",ISO),("Depois","Água de coco",COC)],ts=1.3,wk=400,s=50); s.k['sky']='dia'; return s
