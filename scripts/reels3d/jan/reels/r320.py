from guia import *; from reels.r322 import fundo
END=["Conheça a sua raquete,","*jogue melhor!*"]
CAPA=dict(t=2.4,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA EQUILÍBRIO,","*UM JOGO*"],chip="faça o teste do dedo")
TAIL={5:1.75}
CAB,MEI,PON="#2F7FD1","#3F8F3A","#D8504D"; Z=5.2; AMA="#FFD166"; BR="#FFFFFF"; S=2.55
def equil(L,ex,id,T=(),troca=False,cam=((-6,3.9),(5,3.6)),y=.92,cor=None,t0=-1,tl=None,**o):
    """raquete deitada sobre o dedo; ex = ponto de equilíbrio (y da raquete)"""
    q=fundo(L,troca=troca,z=1.9,x=1.12,cam=cam,y=y,alvo=1.0,el=8); xf=-(ex-.155)*S; q.f('dedo',p=[xf,1.0,Z],s=1.65,t0=-1); q.f('pad',id=id,p=[xf,1.018,Z],s=S,t0=t0,rz=1.5708,rx=-.80,eixo=ex,bate=list(T),**o); q.xf=xf
    if cor: q.f('halo',p=[xf,1.03,Z+.10],r=.17,c=cor,t0=.10 if tl is None else tl)
    return q
def scene(X,i,L):
    if i==0: # a raquete balança no dedo até parar
        T=[.05,X.w(0,'equilibre'),X.w(0,'dedo'),X.w(0,'onde')]; s=equil(L,.165,'a',T,cam=((-7,4.3),(6,3.9)),y=.84); [s.snd('tick',q,1.) for q in T]; s.o('chip',a=[s.xf,1.42,Z],txt="?",t0=X.w(0,'para')-.08,s=96); s.k['shade']=620; return s.o('title',lines=["Cada equilíbrio,","*um jogo*"],y=330,size=104)
    if i==1:
        tb=X.w(1,'boa')-.12; a=equil(tb,.108,'b',[.05,X.w(1,'cabo')],cor=CYA,cam=((-5,3.8),(4,3.5))); a.o('tag',txt="Perto do cabo",bg=CAB,s=60); a.o('chip',x=540,y=440,txt="Raquete ágil",t0=X.w(1,'raquete')-.05,s=56,c=BR); a.snd('tick',.05,1.)
        d=L-tb; b=Scene(d,'bea',W=slowat(X.w(1,'reflexo')-tb+.02,.50,.08,.9)); b.k['sky']='dia'; _,m,B=drive(b,"Fb","lvargas_VDerecha",1,(0,3.0),kind='vol',tgt=(-1.4,-4.6),T=.62,g=9.8,src=(.7,1.7,-3.4)); b.ball(B); contact(b,0,B.c,1.3); trail(b,B,0,B.T,b.t(0)+.03,.4,ORG,r=.034); b.act("Mb",wait("Mb","jpcardona_VDerecha",(-1.9,3.2),amp=.12,ph=1.),look=lambda p:(B(p),.7)); b.act("My",wait("My","jpcardona_VDerecha",(.9,-3.4),side=-1),look=lambda p:(B(p),.7)); tac(b,[(0,1.4,2.9,10.4,.1,52),(d,.7,3.5,10.2,0,50)],3.4); b.o('tag',txt="Defesa e reflexo",t0=.03,bg=CAB,s=58); return [a,b]
    if i==2:
        tb=X.w(2,'faz')-.12; a=equil(tb,.165,'c',[.05,X.w(2,'meio')],troca=True,cor='#6FE07A',cam=((5,3.8),(-2,3.6))); a.o('tag',txt="No meio",bg=MEI,s=66); a.o('chip',x=540,y=440,txt="Versátil",t0=X.w(2,'versátil')-.05,s=56,c=BR); a.snd('tick',.05,1.)
        d=L-tb; b=Scene(d,'bea'); b.k['sky']='dia'; troca(b,[.28,.80,1.30],cor=(3.9,4.3)); tac(b,[(0,1.3,4.0,11.8,.0,50),(d,.6,4.4,11.4,.0,49)],4.3); b.o('tag',txt="Um pouco de tudo",t0=.03,bg=MEI,s=58); return [a,b]
    if i==3:
        tb=X.w(3,'potência')-.12; tc=X.w(3,'e')-.05; a=equil(tb,.232,'d',[.05,X.w(3,'ponta')],cor='#FF6B6B',cam=((-5,3.8),(4,3.5))); a.o('tag',txt="Perto da ponta",bg=PON,s=60); a.o('chip',x=540,y=440,txt="Mais peso na cabeça",t0=X.w(3,'peso')-.10,s=52,c=BR); a.snd('tick',.05,1.)
        d=tc-tb; b=Scene(d,'bea',W=slowat(X.w(3,'smash')-tb+.03,.45,.08,.7)); b.k['sky']='dia'; _,m,B=drive(b,"Mb","jduribe_Remate",3,(0,4.3),kind='sm',tgt=(1.6,-5.4),T=.38,g=9.8); b.ball(B); contact(b,0,B.c,1.8); trail(b,B,0,B.T,b.t(0)+.03,.32,ORG,r=.05); shot(b,[(0,0,0,30,4,5.9),(d,0,0,14,3,5.4)],a=[0,0,4.3]); b.o('tag',txt="Potência no smash",t0=.03,bg=PON,s=56)
        d=L-tc; c=Scene(d,'bea',W=slowat(.45,.22,.12,1.2)); c.k['sky']='dia'; _,m,B=drive(c,"Mb","jpcardona_VDerecha",4,(0,4.5),kind='vol',tgt=(1.2,-5.2),T=1.0,g=9.8); c.ball(B); contact(c,0,B.c); c.f('glow',a='elbow',t0=.10,t1=d,c=RED,r=.14); c.f('glow',a='hand',t0=.30,t1=d,c=RED,r=.09); shot(c,[(0,0,0,30,5,4.6),(d,0,.08,14,5,4.3)],a=[0,0,4.5]); c.o('tag',txt="Mais esforço do braço",t0=.03,bg=PON,s=50); return [a,b,c]
    if i==4: # overgrip a mais desloca o equilíbrio
        tb=X.w(4,'traz')-.12; P0=[.08,.30,Z]; a=fundo(tb,troca=True,z=1.9,x=1.16,x0=.2,cam=((6,4.0),(-2,3.7)),y=.95,alvo=.95); a.f('cabo',id='og',areia=1,tipo='seco',p=P0,s=1.28,rz=-.13,t0=-1,e=[X.w(4,'overgrip')-.15,.85],v=0); a.o('tag',txt="Quer mudar?",t1=X.w(4,'um')-.05,s=62); a.o('tag',txt="+1 overgrip",t0=X.w(4,'um'),s=66); a.snd('swish',X.w(4,'overgrip')-.10,.9); a.snd('swish',X.w(4,'overgrip')+.35,.8)
        d=L-tb; b=equil(d,.120,'e',[.05,X.w(4,'cabo')-tb],troca=True,cor=CYA,cam=((-4,3.8),(5,3.5)),tl=.75); x0=-(.232-.155)*S; x1=b.xf; b.f('arc',p=[[x0+(x1-x0)*q/24,1.34+.10*np.sin(q/24*PI),Z+.12] for q in range(25)],t0=.22,d=.55,c=CYA,r=.030); b.o('tag',txt="Equilíbrio perto do cabo",t0=.03,s=48); b.o('mark',x=850,y=1240,ok=1,t0=X.w(4,'cabo')-tb,r=66); b.snd('swish',.25,.9); return [a,b]
    s=resumo(L,'bt',[("Perto do cabo","Defesa",CAB),("No meio","Versátil",MEI),("Perto da ponta","Potência",PON)],ts=1.3,wk=470,s=52); s.k['sky']='dia'; return s
def cena_capa():
    s=Scene(1.2,'bea'); s.k['sky']='dia'; plateia(s,[0,.95,Z],z=2.1,x=1.14,x0=0); s.f('dedo',p=[-.02,.98,Z],s=1.75,t0=-9); s.f('pad',id='cp',p=[-.02,.998,Z],s=2.65,t0=-9,rz=1.5708,rx=-.80,eixo=.165); s.orbit([(0,0,1.02,0,0,5,4.1,40)],a=[0,0,Z]); return s
