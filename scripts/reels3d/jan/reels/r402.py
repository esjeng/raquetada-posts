from guia import *; from reels.r21 import runhit as corre
END=["Tênis ou areia?","*Jogue os dois!*"]
CAPA=dict(t=.95,dy=40,over="TÊNIS X BEACH TENNIS",titulo=["QUAL COMBINA","*COM VOCÊ?*"],chip="3 diferenças")
TAIL={5:1.95}
def scene(X,i,L):
    if i==0:
        t1=1.46; T=["Tênis ou","*beach tennis?*"]; a=Scene(t1,W=slowat(.82,.33,.10,.4)); _,m,B=drive(a,"F","mrios_Derecha",4,(0,11.6),tgt=(-2.6,-9.6),T=1.05); a.ball(B); contact(a,0,B.c); shot(a,[(0,.2,0,205,6,5.2),(t1,.25,0,176,5,4.7)],fix=.8); a.k['shade']=560; a.o('title',lines=T,y=330,size=104)
        b=Scene(L-t1,'bea',W=slowat(.82,.33,.10,.4)); _,m,B=drive(b,"Mb","jpcardona_VDerecha",4,(0,3.4),kind='vol',tgt=(-2.4,-6.0),T=.62,g=9); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,-.3,78,6,5.2),(L-t1,0,-.4,108,6,4.8)],fix=.8); b.k['shade']=560; b.o('title',lines=T,y=330,size=104,t0=-3); return [a,b]
    if i==1:
        tb=X.w(1,'no')-.12; tc=tb-.42; a=Scene(tb,W=slowat(tc,.45,.06,.5)); m,h=corre("F","mrios_Derecha",4,2.2,lead=.30,kv=1.0); c=racketpt(h,"F",0); B=Ball('ten'); B.add(-1.5,V(2.6,1.1,-10.5)); B.add(-.42,V(c[0]-.1,.04,c[2]-3.0),11.); B.add(0,c); B.fly(1.0,V(-1.8,.04,-9.8),12.5); a.act("F",m,face=lambda p:hitface(p)); a.ball(B); contact(a,0,c,1.1); a.orbit([(0,.3,1.1,0,196,6,5.8,42),(tb,.2,1.1,0,176,5,5.0,42)],a=0,sg=.25); a.o('tag',txt="Correr atrás da bola",s=50,bc=LIME); [a.snd('step',.12+q*.28,.9) for q in range(int(tc/.28))]
        b=Scene(L-tb,W=slowat(1.60,.45,.35,.15)); _,m,B=drive(b,"M","jpcardona_Derecha",3,(0,11.7),tgt=(1.6,-9.4),T=1.05,Tin=.46); b.ball(B); bnc(b,-.46,B.E[1][1],r=.8,g=1.1); contact(b,0,B.c); shot(b,[(0,.1,-1.45,108,8,9.3),(L-tb,.1,-1.45,118,7,8.7)],a=[0,0,11.7]); b.o('tag',txt="Tênis: 1 quique",bc=LIME,t0=.03); b.o('call',a=[float(B.E[1][1][0]),.02,float(B.E[1][1][2])],txt="Pode quicar|uma vez",t0=b.t(-.46),dx=-60,dy=-360); return [a,b]
    if i==2:
        tb=X.w(2,'na')-.10; a=Scene(tb,'bea'); troca(a,[.32,.92],cor=(3.9,4.3)); tac(a,[(0,1.0,4.0,11.6,.0,50),(tb,.5,4.3,11.5,.0,49)],4.3); a.o('tag',txt="Jogo no ar")
        b=Scene(L-tb,'bea',W=slowat(1.20,.36,.12,.6)); _,m,B=drive(b,"Fb","lvargas_VDerecha",1,(0,4.4),kind='vol',tgt=(-1.8,-6.4),T=.70,g=9); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,-.3,112,7,5.1),(L-tb,0,-.3,88,6,4.8)],fix=1.2); b.o('tag',txt="Areia: nenhum quique",s=50,t0=.03); return [a,b]
    if i==3:
        tb=X.w(3,'no',1)-.10; a=Scene(tb,W=slowat(1.62,.35,.10,.40)); _,m,B=servo(a,"M","jduribe_Servicio",1,(.9,11.8),tgt=(-2.2,-5.6)); a.ball(B); contact(a,0,B.c); shot(a,[(0,0,0,206,4,5.9),(tb,0,0,170,3,5.6)],fix=1.6); a.o('tag',txt="Tênis: 2 saques",bc=LIME); [a.f('quica',id=f'q{j}',x=float(-.55+j*.32),z=11.2,s=.10,t0=X.w(3,'duas')-.1+j*.22,h=[.6,.22,.08,.02],g=7.) for j in range(0)]
        b=Scene(L-tb,'bea',W=slowat(1.05,.35,.10,.40)); _,m,B=servo(b,"Fb","lvargas_Servicio_21seg",1,(.8,8.45),tgt=(-1.6,-6.2),T=.86,g=9.8); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,0,160,4,5.9),(L-tb,0,0,186,3,5.7)],fix=1.0); b.o('tag',txt="Areia: só 1 saque",s=54,t0=.03); return [a,b]
    if i==4:
        t1=X.w(4,'contra')-.12; a=Scene(t1,'bea'); a.act("Mb",wait("Mb","jpcardona_Derecha",(.95,.70),yaw=0,amp=.10),face=smile); a.f('dim',p=[-.40,0,.12],h=1.70,t0=.45,c='#FFFFFF'); a.orbit([(0,.25,.84,0,-12,7,5.6,42),(t1,.25,.80,0,8,7,5.2,42)],a=[0,0,.4]); a.o('chip',txt="1,70 m",a=[-.40,2.0,.12],t0=X.w(4,'1,70')-.05,s=66); a.o('tag',txt="Rede da areia"); a.o('chip',txt="masculino: 1,80 m",a=[.80,2.02,.12],t0=X.w(4,'1,70')+.45,s=42,c=WHT)
        b=Scene(L-t1); b.act("F",wait("F","mrios_Derecha",(.95,.62),yaw=0,amp=.10),face=smile); b.f('dim',p=[-.35,0,.12],h=.914,t0=.20,c=LIME); b.orbit([(0,.32,.78,0,14,7,5.2,42),(L-t1,.32,.76,0,4,7,4.9,42)],a=[0,0,.4]); b.o('chip',txt="91 cm",a=[-.35,1.20,.12],t0=X.w(4,'91')-t1-.05,s=66,c=LIME); b.o('tag',txt="Rede do tênis",bc=LIME,t0=.03); return [a,b]
    s=Scene(L,'bea'); duo(s,6.0,kF="F",kM="Mb",swap=True); shot(s,[(0,0,0,10,3,7.7),(L,0,0,-8,3,7.3)],a=[0,0,6.0]); s.k['shade']=940; return s.o('versus',na="Tênis",nb="Beach tennis",it=[["Quique","1","NENHUM",.12],["Saques","2","1",.42],["Rede","91 cm","1,70 m",.72]],ts=1.45,h=98,dy=110)
def cena_capa():
    s=Scene(1.2,'bea'); s.k['sky']='dia'; duo(s,6.0,kF="F",kM="Mb",swap=True); s.orbit([(0,0,1.20,0,0,4,5.2,42)],a=[0,0,6.0]); return s
