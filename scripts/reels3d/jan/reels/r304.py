from guia import *; from reels.r322 import fundo
END=["Cuide da raquete,","*ela cuida do seu jogo!*"]
CAPA=dict(t=.9,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA DESCUIDO,","*UM ESTRAGO*"],chip="qual é o seu?")
TAIL={5:1.75}
HOT,SAL,BAT="#D8504D","#2F7FD1","#7A5AA6"; Z=5.2; AMA="#FFD166"
def cena(L,id,troca=False,cam=((-6,4.0),(5,3.7)),a0=-14,v=6,s=2.75,y=.95,**o):
    q=fundo(L,troca=troca,z=2.0,x=1.10,cam=cam,y=.98,alvo=.95,el=8); q.f('pad',id=id,p=[0,y,Z],s=s,t0=o.pop('t0',-1),a0=a0,v=v,**o); return q
def scene(X,i,L):
    if i==0: # a raquete vai se estragando
        T=[.42,.92,1.42]; s=cena(L,'h',lasca=T,bate=T,mole=[1.85,.7],cam=((-6,4.4),(6,4.0))); [(s.snd('pock',q,1.1),s.f('burst',p=[.02+.06*j,1.40,Z+.10],t0=q,s=1.1,c=AMA)) for j,q in enumerate(T)]; s.snd('wrong',1.95,.7); s.k['shade']=600; return s.o('title',lines=["Cada descuido,","*um estrago*"],y=330,size=108)
    if i==1:
        ta=X.w(1,'o')-.10; tb=X.w(1,'leve')-.12
        a=Scene(ta,'bea'); a.k['sky']='dia'; plateia(a,[0,.6,Z],z=2.6,x=1.0,x0=0); a.f('carro',p=[0,0,Z-.5],s=.70,t0=-1,a0=-24,v=5,sua=1); a.f('calor',x=0,z=Z-.3,t0=-1,n=13,r=1.0,h=.9); a.f('sunbig',p=[-3.2,7.6,-20],s=10.,op=1.); a.orbit([(0,0,.86,0,-6,9,4.6,40),(ta,0,.86,0,2,9,4.3,40)],a=[0,0,Z-.4]); a.o('tag',txt="Carro quente",bg=HOT,s=60,t0=.02)
        b=cena(tb-ta,'q',a0=-34,v=5,mole=[X.w(1,'amolece')-ta-.10,1.5]); b.f('calor',x=0,z=Z+.1,t0=-1,n=11,r=.75,h=1.0); b.o('tag',txt="Carro quente",bg=HOT,s=60,t0=-1); b.o('call',a=[.10,1.05,Z+.05],txt="Miolo amolece",t0=X.w(1,'amolece')-ta,t1=X.w(1,'pode')-ta+.1,x=280,y=560); b.o('call',a=[-.16,1.22,Z+.08],txt="Camadas|descolam",t0=X.w(1,'descolar')-ta-.05,x=270,y=600); b.snd('wrong',X.w(1,'descolar')-ta+.1,.8)
        c=Scene(L-tb,'bea'); c.k['sky']='dia'; c.raw=[("Fb",waver("Fb",(-.42,5.6),yaw=188,t0=.55))]; c.act("Mb",wait("Mb","jpcardona_Derecha",(.62,5.5),side=-1,yaw=-14,amp=.14),face=smile); shot(c,[(0,0,0,6,5,4.9),(L-tb,0,0,0,5,4.5)],a=[0,0,5.5]); c.o('tag',txt="Leve com você",t0=.03,s=60); c.o('mark',x=540,y=430,ok=1,t0=.25,r=66); return [a,b,c]
    if i==2:
        tb=X.w(2,'passe')-.12; a=cena(tb,'s',troca=True,areia=[420,90,91],a0=-16,v=6); a.o('tag',txt="Areia e sal",bg=SAL,s=62); a.o('call',a=[-.10,1.10,Z+.05],txt="Riscam|a face",t0=X.w(2,'riscam')-.08,x=250,y=560); [a.snd('sand',q,.7) for q in(.1,.7,1.75)]
        d=L-tb; b=cena(d,'s',troca=True,areia=[420,.12,d-.35],a0=-16+6*tb,v=6,cam=((3,3.75),(-3,3.4))); b.o('tag',txt="Pano úmido",t0=.03,bg=SAL,s=62,t1=X.w(2,'seque')-tb-.10); b.o('tag',txt="E seque bem",t0=X.w(2,'seque')-tb,bg=SAL,s=60); [b.snd('swish',.15+q*.32,.7) for q in range(4)]; b.f('burst',p=[.18,1.30,Z+.10],t0=d-.32,s=.9,c="#FFFFFF"); b.snd('ding',d-.32,.8); return [a,b]
    if i==3:
        tb=X.w(3,'cole')-.12; T=[X.w(3,'chão')+.02,X.w(3,'rede')+.02,X.w(3,'lasca')+.02]; a=cena(tb,'l',w='M',lasca=T,bate=T,a0=-14,v=5); [(a.snd('pock',q,1.2),a.f('burst',p=[-.02+.07*j,1.40,Z+.10],t0=q,s=1.2,c=AMA)) for j,q in enumerate(T)]; a.o('tag',txt="Batidas",bg=BAT,s=64); a.o('call',a=[.02,1.38,Z+.04],txt="Borda lascada",t0=X.w(3,'borda')-.05,x=790,y=480)
        d=L-tb; b=cena(d,'lf',w='M',lasca=[-5,-4,-3],fita=[.15,.95],a0=-14+5*tb,v=5,cam=((4,3.8),(-4,3.5))); b.o('tag',txt="Fita de proteção",t0=.03,bg=BAT,s=56); b.snd('swish',.15,.9); b.snd('swish',.65,.8); b.o('mark',a=[.36,1.42,Z],ok=1,t0=1.18,r=62); return [a,b]
    if i==4:
        t=X.w(4,'capa')-.30; s=cena(L,'c',capa=[t,.45],a0=-12,v=5,cam=((-4,4.0),(4,3.7))); s.o('tag',txt="Na capa, na sombra",s=54); s.snd('swish',t,1.); s.snd('pad',t+.42,1.); s.f('burst',p=[0,1.0,Z+.2],t0=t+.42,s=1.4,c=AMA); return s
    s=resumo(L,'bt',[("Carro quente","Leve com você",HOT),("Areia e sal","Pano úmido",SAL),("Batidas","Fita na borda",BAT)],ts=1.3,wk=400,s=48); s.k['sky']='dia'; return s
def cena_capa():
    s=Scene(1.2,'bea'); s.k['sky']='dia'; plateia(s,[0,.95,Z],z=2.2,x=1.02,x0=0); s.f('pad',id='cp',p=[0,.98,Z],s=2.9,t0=-9,a0=-30,v=0,lasca=[-9,-9,-9],mole=[-9,.5]); s.orbit([(0,0,1.18,0,0,5,4.3,40)],a=[0,0,Z]); return s
