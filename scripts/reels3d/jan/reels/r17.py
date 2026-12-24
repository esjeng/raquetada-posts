from stage import *
END=["E o seu palpite?","*Conta para a gente!*"]
CAPA=dict(t=1.25,dy=110,over="GRAND SLAM",titulo=["AUSTRALIAN OPEN:","*4 CURIOSIDADES*"],chip="você sabia?")
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.45,.32,.10,.5)); _,m,B=servo(s,"F","lvargas_Servicio_21seg",1,(.7,11.85),tgt=(-2.4,-5.6)); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,0,206,5,6.4),(1.4,0,0,178,3,6.0),(L,0,0,156,4,5.9)],a=[.7,0,11.85]); s.k['shade']=600; return s.o('title',lines=["Australian Open:","*4 curiosidades*"],y=330,size=96)
    if i==1: # críquete: campo de grama aberto, sem rede de tênis moderna
        s=Scene(L,floor='grama',W=slowat(2.1,.40,.12,1.2)); _,m,B=drive(s,"M","jarua_Derecha_18seg",3,(0,11.7),tgt=(-1.6,-9.6)); s.ball(B); contact(s,0,B.c); s.f('wicket',x=1.15,z=10.9,t0=X.w(1,'críquete')-.35); shot(s,[(0,.35,0,154,7,6.4),(L,.55,-.1,182,6,6.0)],a=[0,0,11.6]); s.o('tag',txt="Um campo de críquete",n=1); return s.o('big',txt="1905",y=520,s=180,t0=X.w(1,'1905'),t1=X.w(1,'críquete')-.1)
    if i==2:
        s=Scene(L,floor='grama',W=slowat(1.5,.40,.12,1.2)); _,m,B=drive(s,"F","mrios_Derecha",3,(0,11.6),tgt=(1.4,-9.6)); s.ball(B); contact(s,0,B.c); s.act("Mx",wait("Mx","jpcardona_Derecha",(-.6,-12.0),side=-1),look=lambda p:(B(p),.7)); tac(s,[(0,1.8,3.8,18.6,0,48),(L,1.2,4.4,19.4,-.2,48)],11.6); s.o('tag',txt="Na Nova Zelândia",n=2); return s.o('big',txt="1906 e 1912",y=500,s=130,t0=X.w(2,'duas'))
    if i==3: # grama vira quadra rápida
        tw=X.w(3,'1987')+.35; s=Scene(L,floor='grama',W=slowat(1.4,.40,.12,1.0),sweep=dict(b='dura',t0=tw,d=.95,x=0,z=11.7)); _,m,B=drive(s,"M","jgacosta_Derecha",3,(0,11.7),tgt=(-1.4,-9.8)); s.ball(B); contact(s,0,B.c); shot(s,[(0,.2,0,212,7,5.8),(L,.25,0,168,8,5.8)],a=[0,0,11.7]); s.snd('whoosh',tw,.9); s.o('tag',txt="Era na grama",n=3); return s.o('big',txt="até 1987",y=520,s=140,t0=X.w(3,'1987')-.1)
    if i==4:
        s=Scene(L); duo(s,6.0); td=X.w(4,'teto')-.15; s.f('roof',t0=td,d=2.3,y=12.5); s.snd('boom',td,.3); s.snd('boom',td+1.9,.6); s.free([(0,9,17,31,0,0,2,46),(td,7,24,30,0,0,1,46),(L,3,33,24,0,0,0,46)]); s.o('tag',txt="Teto retrátil",n=4); return s.o('chip',txt="3 arenas",x=540,y=400,t0=X.w(4,'três'),s=56)
    return ask(L,'ten',["Quem vai ser","*campeão?*"],size=104)
