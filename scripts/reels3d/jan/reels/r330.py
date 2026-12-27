from guia import *
END=["Pele protegida,","*jogo tranquilo!*"]
CAPA=dict(t=2.6,dy=150,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA PROTETOR,","*UM LUGAR*"],chip="onde usar cada um")
TAIL={5:1.75}
ROS,COR,COS="#D9661B","#2F7FD1","#2E9E63"; Z=5.2
def fundo(L,troca=False,z=2.0,x=1.05,x0=0,cam=((-5,4.3),(5,4.0)),el=9,y=1.0):
    s=Scene(L,'bea'); s.k['sky']='dia'; plateia(s,[0,1.0,Z],z=z,x=x,x0=x0,troca=troca); s.orbit([(0,0,y,0,cam[0][0],el,cam[0][1],40),(L,0,y,0,cam[1][0],el,cam[1][1],40)],a=[0,0,Z]); return s
def scene(X,i,L):
    if i==0: # os três produtos
        s=fundo(L,cam=((-6,4.5),(6,4.1)),y=1.0); T=[-.30,X.w(0,'creme')-.12,X.w(0,'spray')-.12]
        s.f('bastao',p=[-.46,.44,Z],s=1.05,t0=T[0],a0=-14,v=8,sobe=.25,bob=.012); s.f('bisnaga',p=[0,.44,Z],s=.98,t0=T[1],a0=-10,v=6,bob=.012,ph=1.4); s.f('sprei',p=[.46,.44,Z],s=1.05,t0=T[2],a0=16,v=-8,bob=.012,ph=2.8,jato=[[T[2]+.5,T[2]+1.1]]); [s.snd('pop',max(.03,q+.05),.9) for q in T]; s.snd('swish',T[2]+.5,.6); s.k['shade']=600; return s.o('title',lines=["Cada protetor,","*um lugar*"],y=330,size=112)
    if i==1:
        ta=X.w(1,'escorre')-.12; a=fundo(ta,cam=((-5,3.9),(4,3.6))); a.f('bastao',id='g',p=[0,.26,Z],s=1.55,t0=-.05,a0=-16,v=14,sobe=.35); a.o('tag',txt="Rosto",bg=ROS,s=66); a.snd('swish',.35,.7)
        b=Scene(L-ta,'bea'); b.k['sky']='dia'; b.act("Fb",wait("Fb","mrios_Derecha",(0,Z),side=-1,yaw=6,amp=.08),face=smile,look=lambda p:(V(.1,1.56,Z+2.4),.95),sch=1); b.f('cobre',i=0,tipo='viseira',id='p'); b.f('marcas',i=0,t0=.10,dt=.16); [b.snd('tick',.10+q*.16,.7) for q in range(5)]; tm=X.w(1,'não')-ta; b.orbit([(0,0,1.45,0,-12,4,1.62,42),(tm-.15,0,1.46,0,6,4,1.42,42),(tm+.55,.05,1.16,.06,16,7,1.95,42),(L-ta,.05,1.14,.06,12,7,1.82,42)],a=[0,0,Z]); b.o('chip',x=540,y=1290,txt="Escorre menos",t0=.12,t1=tm-.10,s=54); b.f('halo',p=[.0,1.0,Z+.3],r=.01,c=ORG,t0=99); b.o('chip',x=540,y=1290,txt="Mão da raquete limpa",t0=X.w(1,'mão')-ta-.10,s=54); return [a,b]
    if i==2:
        ta=X.w(2,'é')-.12; a=fundo(ta,troca=True,cam=((5,4.1),(-3,3.8))); a.f('podio',p=[-.06,0,Z],r=.34,h=.42,c=ORG); a.f('bisnaga',id='g',p=[.08,.82,Z],s=.92,t0=-.05,a0=-6,v=8,ap=[.25,1.0],y=.43); a.o('tag',txt="Corpo",bg=COR,s=66); a.snd('sand',.35,.7)
        tp=X.w(2,'passar')-ta-.10; b=Scene(L-ta,'bea'); b.k['sky']='dia'; b.act("Mb",wait("Mb","jpcardona_Derecha",(0,Z),side=-1,yaw=-4,amp=.10),face=smile,look=lambda p:(V(.1,1.6,Z+3.),.9),norack=1); b.f('creme',i=0,t0=.10,dt=.05,te=tp+.05,j=[['shL','elL',2,.062,.66,1],['elL','wrL',5,.050],['shR','elR',2,.062,.66,1],['elR','wrR',4,.050,0,.8],['hipL','knL',2,.090,.74,1],['hipR','knR',2,.090,.74,1],['knL','anL',6,.060],['knR','anR',6,.060]]); [b.snd('tick',.12+q*.09,.55) for q in range(8)]; b.f('escudo',a='hip',t0=tp+.55,r=[.58,1.02],dy=-.05); b.snd('swish',tp+.05,.8); b.orbit([(0,0,.98,0,-10,5,3.6,42),(L-ta,0,.98,0,8,5,3.3,42)],a=[0,0,Z]); b.o('tag',txt="Quantidade certa",t0=.05,s=56); b.snd('right',tp+.65,.7); return [a,b]
    if i==3: # costas: perto da pele e longe do vento
        ta=X.w(3,'borrife')-.12; tv=X.w(3,'longe')-.10; te=X.w(3,'espalhe')-.12; a=fundo(ta,cam=((-5,4.0),(4,3.7))); a.f('sprei',id='g',p=[-.12,.22,Z],s=1.52,t0=-.05,a0=18,v=6,jato=[[.55,1.4]],L=.75); a.o('tag',txt="Costas",bg=COS,s=66); a.snd('swish',.55,.9); a.snd('swish',.95,.8)
        def costas(L,**o):
            s=Scene(L,'bea'); s.k['sky']='dia'; s.act("Mb",wait("Mb","jpcardona_Derecha",(.17,Z),side=1,yaw=-10,amp=.06),norack=1,kt='Mbn',look=lambda p:(V(.1,1.4,-6),.6)); s.orbit([(0,0,1.18,0,-6,5,2.7,42),(L,0,1.18,0,4,5,2.5,42)],a=[0,0,Z]); return s
        b=costas(tv-ta); b.f('sprei',id='p',p=[-.40,.93,Z+.36],s=.46,t0=-1,a0=112,jato=[[.0,tv-ta]],L=.62); b.f('nevoa',i=0,t0=.18,dt=.09,te=99); b.o('tag',txt="Perto da pele",t0=.03,s=58); b.o('mark',x=880,y=470,ok=1,t0=.25,r=60); b.snd('swish',.0,.9); b.snd('swish',.5,.8)
        c=costas(te-tv); c.f('sprei',id='p',p=[-.42,.93,Z+.36],s=.46,t0=-1,a0=112,jato=[[-.4,te-tv]],L=.62,vx=1.7); c.f('vento',t0=-1,an=-35,c=[0,1.30,Z+.3],d=[1.6,.45,.7],n=14,D=4.4,v=6,L=1.0,r=.010,volta=0); c.o('tag',txt="Longe do vento",t0=.03,s=58,bc=RED); c.o('mark',x=880,y=470,ok=0,t0=.20,r=60); c.snd('brisa',0,1.2)
        d=costas(L-te); d.f('nevoa',i=0,t0=-2,te=.22); d.f('escudo',a='chest',t0=.55,r=[.40,.52],dy=.02); d.o('tag',txt="Espalhe com a mão",t0=.03,s=56); d.snd('swish',.12,.8); d.snd('right',.6,.7); return [a,b,c,d]
    if i==4:
        ta=X.w(4,'reaplique')-.12; tb=X.w(4,'suou')-.12; a=fundo(ta,troca=True,cam=((-4,4.2),(3,4.0))); a.f('bastao',p=[-.40,.50,Z],s=.95,t0=-1,a0=-14,v=8); a.f('bisnaga',p=[.0,.50,Z],s=.90,t0=-1,a0=-10,v=6); a.f('sprei',p=[.40,.50,Z],s=.95,t0=-1,a0=16,v=-8); a.o('big',txt="30+",sub="fator de proteção",t0=X.w(4,'30')-.10,y=470,s=190); a.snd('pop',X.w(4,'30')-.05,1.)
        b=Scene(tb-ta,'bea'); b.k['sky']='dia'; duo(b,5.6,kF="Fb",kM="Mb"); shot(b,[(0,0,0,10,5,5.2),(tb-ta,0,0,2,5,4.9)],a=[0,0,5.6]); b.f('sunbig',p=[-1.6,7.6,-20],s=9.); b.o('relogio',x=540,y=520,r=170,txt="2 h",sub="reaplique",t0=.05,d=1.1,ate=1.); [b.snd('tick',.3+q*.15,.5) for q in range(7)]
        c=Scene(L-tb,'bea',W=slowat(.60,.42,.08,.8)); c.k['sky']='dia'; j,m,B=drive(c,"Mb","jpcardona_VDerecha",4,(0,4.7),kind='vol',tgt=(1.2,-5.2),T=1.0,g=9.8); c.ball(B); contact(c,0,B.c); c.f('pinga',a='head',n=8,t0=-1,s=.030); shot(c,[(0,0,0,166,4,4.0),(L-tb,0,0,182,4,3.8)],a=[0,0,4.7]); c.o('tag',txt="Suou? Antes disso",t0=.03,s=58); return [a,b,c]
    s=resumo(L,'bt',[("Rosto","Bastão",ROS),("Corpo","Creme",COR),("Costas","Spray",COS)],ts=1.3,wk=330,s=52); s.k['sky']='dia'; [s.f('marcas',i=q,t0=-9) for q in(0,1)]; return s
