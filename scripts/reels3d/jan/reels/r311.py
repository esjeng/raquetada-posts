from guia import *
END=["Leve o que precisa,","*jogue tranquilo!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA RAQUETEIRA,","*UMA ROTINA*"],chip="qual é a sua?")
TAIL={5:1.75}
R3,R6,R12="#2FA3B8","#7A5AA6","#3A5672"; Z=11.0; AMA="#FFD166"
def base(L,troca=False,y=.92,cam=((7,4.0),(-4,3.7)),el=7,alvo=.9,x=1.14,z=6.2,x0=-.02):
    s=Scene(L); plateia(s,[0,alvo,Z],z=z,x=x,x0=x0,troca=troca); s.orbit([(0,0,y,0,cam[0][0],el,cam[0][1],40),(L,0,y,0,cam[1][0],el,cam[1][1],40)],a=[0,0,Z]); return s
def scene(X,i,L):
    if i==0: # as três lado a lado
        s=base(L,cam=((-7,4.9),(6,4.5)),x=1.40,z=5.4,y=.82); T=[-.30,X.w(0,'raquetes')-.10,X.w(0,'leva')-.10]
        for n,x,t,sc in((3,-.52,T[0],.88),(6,0,T[1],.94),(12,.54,T[2],1.0)): s.f('raqueteira',n=n,p=[x,.02,Z+(.12 if x else 0)],s=sc,t0=t,a0=(-18 if x>0 else 18 if x else -6),v=8*(-1 if x<0 else 1)); s.snd('pop',max(.03,t+.05),1.)
        s.k['shade']=620; return s.o('title',lines=["Cada raqueteira,","*uma rotina*"],y=330,size=100)
    if i==1:
        tb=X.w(1,'basta')-.10; tr=X.w(1,'raqueteira')-.12; a=base(tb,y=.72); a.f('raqueteira',n=3,id='a',p=[0,.02,Z],s=1.18,t0=-1,a0=-16,v=8,cb=X.w(1,'uma')-.02); a.snd('swish',X.w(1,'uma'),.8); a.snd('swish',X.w(1,'duas'),.8); a.o('tag',txt="1 ou 2 raquetes",bg=R3,s=58,t1=tr); a.o('tag',txt="Raqueteira de 3",t0=tr+.05,bg=R3,s=58); a.o('chip',a=[.42,.90,Z],txt="Leve",t0=X.w(1,'leve')-.05,s=56,c="#FFFFFF")
        d=L-tb; b=Scene(d,W=slowat(.72,.55,.10,1.)); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.6),tgt=(-1.6,-9.6)); b.ball(B); contact(b,0,B.c); shot(b,[(0,.1,0,30,4,5.6),(d,0,0,10,4,5.2)],a=[0,0,11.6]); b.o('tag',txt="Por lazer",t0=.03,bg=R3,s=62); return [a,b]
    if i==2:
        tb=X.w(2,'a')-.10; a=Scene(tb,W=slowat(.95,.45,.08,.8)); _,m,B=servo(a,"M","jarua_Servicio",2,(.4,11.75),tgt=(-2.3,-5.5),T=.55); a.ball(B); contact(a,0,B.c,1.3); shot(a,[(0,0,0,30,3,6.6),(tb,0,0,14,3,6.0)],a=[.4,0,11.7]); a.o('tag',txt="Disputa torneio",bg=R6,s=58)
        d=L-tb; T=[X.w(2,w)-tb for w in('reserva','tênis','toalha')]; b=base(d,troca=True,cam=((6,4.1),(-6,3.7)),y=.73); b.f('raqueteira',n=6,id='b',p=[0,.02,Z],s=1.10,t0=-1,a0=-14,v=8,T=[t+.55 for t in T]); b.f('entra',a=[0,1.00,Z],it=[["raq",-.50,1.12,T[0]+.05],["tenis",.46,1.12,T[1]+.05],["toalha",-.46,1.10,T[2]+.05]],s=1.45); [(b.snd('swish',t+.05,.8),b.snd('pad',t+.55,.9)) for t in T]; b.o('tag',txt="Raqueteira de 6",t0=.03,bg=R6,s=58); [b.o('chip',x=540,y=430,txt=w,t0=t-.05,t1=(T+[99])[q+1]-.08,s=52,c="#FFFFFF") for q,(w,t) in enumerate(zip(("Raquete reserva","Tênis","Toalha"),T))]; return [a,b]
    if i==3:
        tb=X.w(3,'a')-.10; a=Scene(tb,W=slowat(.85,.55,.10,1.)); _,m,B=drive(a,"F","mrios_Derecha",4,(.5,11.9),tgt=(-1.6,-9.6)); a.ball(B); contact(a,0,B.c); a.act("M",wait("M","jpcardona_Derecha",(-1.35,11.2),yaw=16,amp=.12),look=lambda p:(B(p),.7)); shot(a,[(0,-.25,0,16,4,6.6),(tb,-.25,0,4,4,6.2)],a=[-.2,0,11.6]); a.o('semana',t0=.05,ta=X.w(3,'todo')-.15,on=[0,1,2,3,4,5,6],y=330)
        d=L-tb; b=base(d,cam=((8,4.1),(-7,3.7)),y=.73); b.f('raqueteira',n=12,id='c',p=[0,.02,Z],s=1.10,t0=-1,a0=-24,v=13,cb=.12); [b.snd('swish',.14+q*.10,.7) for q in range(4)]; b.o('tag',txt="Raqueteira de 12",t0=.03,bg=R12,s=56); b.o('call',a=[.05,.76,Z+.18],txt="Mais divisões",t0=X.w(3,'mais')-tb-.05,t1=X.w(3,'leva')-tb-.05,x=300,y=560); b.o('chip',x=540,y=430,txt="Leva tudo",t0=X.w(3,'leva')-tb,s=60); b.f('burst',p=[0,1.1,Z+.3],t0=X.w(3,'tudo')-tb,s=1.8,c=AMA); return [a,b]
    if i==4:
        tb=X.w(4,'no')-.12; a=base(tb,troca=True,cam=((-7,3.9),(4,3.4)),y=.70); a.f('raqueteira',n=6,term=1,id='d',p=[0,.02,Z],s=1.16,t0=-1,a0=-10,v=8); a.o('tag',txt="Bolso térmico",s=62); a.o('call',a=[0,.50,Z+.16],txt="Isola do calor",t0=X.w(4,'térmico')-.10,x=790,y=520); a.snd('ding',X.w(4,'térmico'),.9)
        d=L-tb; b=base(d,troca=True,cam=((6,3.7),(-4,3.4)),y=1.0,alvo=1.1); b.f('sunbig',p=[-4.6,8.6,-26],s=9.5,t0=-1); b.f('rqt',id='q',cor=LIME,p=[0,.90,Z],s=2.25,t0=-1,a0=-10,v=9); b.f('calor',x=0,z=Z+.15,t0=-1,n=12,r=.7,h=1.1); b.o('tag',txt="Corda no calor",t0=.03,bc=RED,s=56); b.o('chip',x=540,y=430,txt="Perde tensão",t0=X.w(4,'perde')-tb-.05,s=58,c=RED); b.snd('wrong',X.w(4,'perde')-tb,.8); return [a,b]
    return resumo(L,'ten',[("De 3","Joga por lazer",R3),("De 6","Disputa torneio",R6),("De 12","Treina todo dia",R12)],ts=1.3,wk=300,s=52)
def cena_capa():
    s=Scene(1.2); plateia(s,[0,.95,Z],z=6.2,x=1.24,x0=0)
    for n,x,sc in((3,-.50,.90),(6,0,.96),(12,.52,1.02)): s.f('raqueteira',n=n,p=[x,.02,Z+(.12 if x else 0)],s=sc,t0=-9,a0=(-10 if x>0 else 10 if x else 0),v=0)
    s.orbit([(0,0,1.10,0,0,5,4.5,40)],a=[0,0,Z]); return s
