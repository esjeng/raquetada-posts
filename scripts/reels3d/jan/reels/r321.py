from guia import *
END=["Raquete certa,","*jogo mais fácil!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA CABEÇA,","*UMA RAQUETE*"],chip="qual é o número da sua?")
TAIL={5:1.75}
G5,G0,G8="#2FA3B8","#7A5AA6","#D8504D"; Z=11.0; AMA="#FFD166"; BR="#FFFFFF"
def rq(L,id,h,cor,troca=False,cam=((7,3.9),(-5,3.6)),y=.98,s=2.20,a0=-14,v=6,p=(0,.82),z=6.3,x=1.12,**o):
    q=Scene(L); plateia(q,[0,1.0,Z],z=z,x=x,x0=0,troca=troca); q.f('rqh',id=id,h=h,cor=cor,p=[p[0],p[1],Z],s=s,t0=o.pop('t0',-1),a0=a0,v=v,**o); q.orbit([(0,0,y,0,cam[0][0],7,cam[0][1],40),(L,0,y,0,cam[1][0],7,cam[1][1],40)],a=[0,0,Z]); return q
def scene(X,i,L):
    if i==0: # três cabeças lado a lado
        s=Scene(L); plateia(s,[0,1.,Z],z=5.6,x=1.36,x0=0); T=[-.30,X.w(0,'tamanho')-.10,X.w(0,'cabeça')-.02]
        for id,h,c,x,t,a in(("g",1.16,"#35C2D6",-.50,T[0],14),("m",1.0,"#A98BE0",0,T[1],0),("p",.88,"#FF7A6B",.48,T[2],-14)): s.f('rqh',id=id,h=h,cor=c,p=[x,.62,Z+(.0 if x==0 else .10)],s=1.62,t0=t,a0=a,v=5*(-1 if x>0 else 1)); s.snd('pop',max(.03,t+.05),1.)
        s.orbit([(0,0,.86,0,-7,7,4.6,40),(L,0,.86,0,6,7,4.2,40)],a=[0,0,Z]); s.k['shade']=620; return s.o('title',lines=["Cada cabeça,","*uma raquete*"],y=330,size=108)
    if i==1:
        tb=X.w(1,'ideal')-.12; T=[X.w(1,'erro')-.02,X.w(1,'potência')+.10]; a=rq(tb,'g',1.16,"#35C2D6",T=T,A=6,off=.060,vo=4.6,doce=.098,td=X.w(1,'105')); [a.snd('pock',q,1.3) for q in T]; a.o('tag',txt="105 ou mais",bg=G5,s=66); a.o('chip',x=540,y=440,txt="Perdoa o erro",t0=X.w(1,'perdoa')-.05,t1=X.w(1,'dá')-.03,s=56,c=BR); a.o('chip',x=540,y=440,txt="Mais potência",t0=X.w(1,'potência')-.12,s=56,c=BR)
        d=L-tb; b=Scene(d,W=slowat(.62,.55,.10,1.)); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.6),tgt=(-1.6,-9.6)); b.ball(B); contact(b,0,B.c); shot(b,[(0,.1,0,30,4,5.6),(d,0,0,12,4,5.2)],a=[0,0,11.6]); b.o('tag',txt="Para começar",t0=.03,bg=G5,s=62); return [a,b]
    if i==2:
        tb=X.w(2,'para')-.12; T=[X.w(2,'potência')+.05,X.w(2,'controle')+.12]; a=rq(tb,'m',1.0,"#A98BE0",troca=True,cam=((-7,3.9),(5,3.6)),T=T,A=12,off=.035,vo=4.,doce=.072,td=X.w(2,'100')); [a.snd('pock',q,1.3) for q in T]; a.o('tag',txt="100",bg=G0,s=80); a.o('chip',x=300,y=1290,txt="Potência",t0=X.w(2,'potência')-.05,s=52,c=BR); a.o('chip',x=780,y=1290,txt="Controle",t0=X.w(2,'controle')-.05,s=52,c=BR)
        d=L-tb; b=Scene(d,W=slowat(.80,.55,.10,1.)); _,m,B=drive(b,"M","jpcardona_Derecha",4,(.3,11.9),tgt=(-1.4,-9.6)); b.ball(B); contact(b,0,B.c); shot(b,[(0,.1,0,26,4,6.2),(d,0,0,10,4,5.8)],a=[.2,0,11.8]); b.o('semana',t0=.05,ta=X.w(2,'toda')-tb-.15,on=[1,3,5],y=330); return [a,b]
    if i==3:
        tb=X.w(3,'mas')-.10; T=[X.w(3,'controle')+.05]; a=rq(tb,'p',.88,"#FF7A6B",T=T,A=5,off=0.,vo=4.2,doce=.046,td=X.w(3,'98')); a.snd('pock',T[0],1.4); a.o('tag',txt="98 ou menos",bg=G8,s=66); a.o('chip',x=540,y=440,txt="Mais controle",t0=X.w(3,'dá')-.05,s=56,c=BR)
        d=L-tb; T=[.42,X.w(3,'centro')-tb+.05]; b=rq(d,'p',.88,"#FF7A6B",cam=((-5,3.6),(4,3.3)),T=T[:1],A=34,off=.062,vo=2.6,doce=.046,td=-1); b.t_=T; b.snd('pock',T[0],1.2); b.snd('wrong',T[0]+.08,.7); b.o('tag',txt="98 ou menos",t0=-1,bg=G8,s=66); b.o('chip',x=540,y=440,txt="Fora do centro, ela gira",t0=T[0]+.02,s=50,c=RED); b.o('call',a=[0,1.20,Z+.05],txt="Bata aqui",t0=X.w(3,'centro')-tb-.10,x=800,y=1220); b.snd('ding',X.w(3,'centro')-tb,.9); return [a,b]
    if i==4:
        s=rq(L,'m',1.0,"#A98BE0",troca=True,cam=((-6,3.8),(5,3.3)),y=1.0,p=(-.16,.84),x=1.2); s.o('tag',txt="O número está no aro",s=52); s.o('call',a=[.03,1.42,Z+.02],txt="No aro",t0=X.w(4,'escrito')-.05,x=760,y=560); s.o('ficha',it=[["Cabeça","100 pol²",1],["Em cm²","645 cm²"]],x=640,y=1180,w=640,t0=X.w(4,'em')-.10,td=X.w(4,'polegadas')); s.snd('pop',X.w(4,'em'),.9); return s
    return resumo(L,'ten',[("105 ou mais","Perdoa o erro",G5),("100","Equilíbrio",G0),("98 ou menos","Controle",G8)],ts=1.3,wk=430,s=52)
def cena_capa():
    s=Scene(1.2); plateia(s,[0,1.,Z],z=6.4,x=1.24,x0=0)
    for id,h,c,x,a in(("g",1.16,"#35C2D6",-.50,8),("m",1.0,"#A98BE0",0,0),("p",.88,"#FF7A6B",.48,-8)): s.f('rqh',id=id,h=h,cor=c,p=[x,.66,Z+(.0 if x==0 else .10)],s=1.66,t0=-9,a0=a,v=0)
    s.orbit([(0,0,1.30,0,0,7,4.4,40)],a=[0,0,Z]); return s
