from guia import *
END=["Material em dia,","*jogo em dia!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA PEÇA,","*UM PRAZO*"],chip="o seu já venceu?")
TAIL={5:1.75}
BOL,COR,TEN="#8FA800","#2F7FD1","#D8504D"; Z=11.0; AMA="#FFD166"
def base(L,troca=False,y=.92,cam=((6,4.0),(-4,3.7)),el=8,alvo=.9,x=1.14,z=6.2):
    s=Scene(L); plateia(s,[0,alvo,Z],z=z,x=x,x0=-.02,troca=troca); s.orbit([(0,0,y,0,cam[0][0],el,cam[0][1],40),(L,0,y,0,cam[1][0],el,cam[1][1],40)],a=[0,0,Z]); return s
def scene(X,i,L):
    if i==0: # lata, raquete e tênis
        s=base(L,cam=((-6,4.7),(6,4.3)),z=5.4,x=1.34); T=[-.30,X.w(0,'última')-.10,X.w(0,'trocou')-.15]; s.f('podio',p=[0,0,Z],r=.92,h=.30); s.f('lata',p=[-.50,.32,Z+.15],s=.86,t0=T[0],a0=-20,v=16); s.f('rqt',id='z',cor=LIME,p=[.02,.86,Z-.10],s=1.65,t0=T[1],a0=-22,v=14); s.f('tenisq',p=[.50,.36,Z+.20],s=2.05,t0=T[2],a0=50,v=16); [s.snd('pop',max(.03,q+.05),.9) for q in T]; s.k['shade']=600; return s.o('title',lines=["Cada peça,","*um prazo*"],y=330,size=122)
    if i==1:
        tb=X.w(1,'perde')-.12; ab=X.w(1,'aberta')-.02; a=base(tb,troca=True); a.f('podio',p=[0,0,Z],r=.42,h=.34); a.f('lata',p=[0,.35,Z],s=1.12,t0=-1,a0=-14,v=10,abre=ab); a.o('tag',txt="Bola",bg=BOL,s=64); a.snd('pop',ab,1.2); a.snd('swish',ab+.03,1.3)
        d=L-tb; b=base(d,cam=((5,4.0),(-4,3.8)),el=10); H=[1.05,.72,.40,.19,.08]; b.f('quica',id='m',x=0,z=Z,s=.185,t0=.02,h=H,g=7.0); u=.02+np.sqrt(2*H[0]/7.); T=[u]; [T.append(T[-1]+2*np.sqrt(2*h/7.)) for h in H[1:]]; [b.snd('bounce',q,1.1-.2*j) for j,q in enumerate(T) if q<d-.05]; b.o('tag',txt="Perde a pressão",t0=.03,bg=BOL,s=56); b.o('relogio',x=850,y=500,r=138,txt="2",sub="semanas",t0=X.w(1,'umas')-tb-.05,d=.8,ate=1.); return [a,b]
    if i==2:
        tb=X.w(2,'jogou')-.12; a=Scene(tb); plateia(a,[0,1.,Z],z=6.0,x=1.3,x0=0); a.f('rqt',id='k',cor=LIME,p=[0,.92,Z],s=2.35,t0=-1,a0=-14,v=12); a.orbit([(0,0,1.0,0,-3,6,3.6,40),(tb,0,1.0,0,3,6,3.4,40)],a=[0,0,Z]); a.o('tag',txt="Corda",bg=COR,s=64)
        d=L-tb; b=Scene(d); duo(b,11.6); shot(b,[(0,0,.34,190,3,6.9),(d,0,.34,172,3,6.5)],a=[0,0,11.6]); b.k['shade']=980; b.o('regra',t0=.05,a1=X.w(2,'três')-tb-.05,t2=X.w(2,'troque')-tb-.12,a2=X.w(2,'três',1)-tb-.05,l1="JOGA *3 VEZES* POR SEMANA?",l2="TROQUE *3 VEZES* POR ANO",y=360); return [a,b]
    if i==3:
        tb=X.w(3,'mesmo')-.12; P=[X.w(3,'50')+q*.42 for q in range(6)]; a=base(tb,troca=True,cam=((8,3.7),(-6,3.3)),y=.84,alvo=.6); a.f('podio',p=[0,0,Z],r=.62,h=.36); a.f('tenisq',id='p',p=[0,.44,Z],s=4.0,t0=-1,a0=58,v=5,pisa=[.35]+P); [a.snd('pad',q,.7) for q in [.35]+P if q<tb-.1]; a.o('tag',txt="Tênis",bg=TEN,s=64); a.o('relogio',x=230,y=500,r=136,txt="50 h",sub="de jogo",t0=X.w(3,'50')-.10,d=1.2,ate=1.,c=ORG); a.o('call',a=[-.06,.47,Z+.16],txt="Amortecimento",t0=X.w(3,'amortecimento')-.05,x=730,y=1230); a.o('mark',a=[.44,.98,Z],ok=0,t0=X.w(3,'acaba')-.02,r=66)
        b=base(L-tb,troca=True,cam=((-4,3.5),(4,3.2)),y=.90,alvo=.8); b.f('tenisq',id='s',p=[0,.86,Z],s=4.0,t0=-1,a0=72,v=4,sola=.02); b.o('tag',txt="Sola ainda inteira",t0=.03,bg=TEN,s=54); b.snd('swish',.05,.9); return [a,b]
    if i==4:
        t2=X.w(4,'então')-.10; s=base(L,cam=((6,3.9),(-5,3.5)),y=.90,alvo=.7); s.f('podio',p=[0,0,Z],r=.62,h=.36); s.f('tenisq',id='n',p=[0,.44,Z],s=4.0,t0=t2,a0=40,v=22,cor='#FF8A3D'); s.o('semana',t0=.05,ta=X.w(4,'uma')-.05,on=[2],y=330,t1=t2-.05); s.o('big',txt="1 par por ano",y=400,s=130,t0=t2+.02,c=LIME); s.snd('pop',X.w(4,'uma'),.8); s.snd('ding',t2+.1,1.); s.f('burst',p=[0,.7,Z+.2],t0=t2+.12,s=1.7,c=AMA); return s
    return resumo(L,'ten',[("Bola","2 semanas",BOL),("Corda","3x semana = 3x ano",COR),("Tênis","50 horas",TEN)],ts=1.3,wk=290,s=50)
def cena_capa():
    s=Scene(1.2); plateia(s,[0,.9,Z],z=6.6,x=1.16,x0=0); s.f('podio',p=[0,0,Z],r=.92,h=.30); s.f('lata',p=[-.46,.32,Z+.15],s=.86,t0=-9,a0=-14,v=0); s.f('rqt',id='z',cor=LIME,p=[.04,.86,Z-.10],s=1.65,t0=-9,a0=-16,v=0); s.f('tenisq',p=[.46,.36,Z+.20],s=2.05,t0=-9,a0=62,v=0); s.orbit([(0,0,1.10,0,0,6,4.7,40)],a=[0,0,Z]); return s
