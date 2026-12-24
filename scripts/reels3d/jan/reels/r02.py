from stage import *
END=["Tênis ou areia?","*Jogue os dois!*"]
CAPA=dict(t=1.2,over="TÊNIS X BEACH TENNIS",titulo=["O QUE","*MUDA?*"],chip="4 diferenças")
def scene(X,i,L):
    if i==0:
        t1=X.w(0,'mas')-.08; T=["Tênis x","*beach tennis*"]; a=Scene(t1,W=slowat(1.15,.35,.10,.3)); _,m,B=drive(a,"F","mrios_Derecha",4,(0,11.6),tgt=(-2.6,-9.6),T=1.05); a.ball(B); contact(a,0,B.c); shot(a,[(0,.2,0,205,6,5.6),(t1,.25,0,176,5,5.1)],fix=1.1); a.k['shade']=560; a.o('title',lines=T,y=330,size=100)
        b=Scene(L-t1,'bea',W=slowat(.95,.35,.10,.3)); _,m,B=drive(b,"Mb","jpcardona_VDerecha",4,(0,3.4),kind='vol',tgt=(-2.4,-6.0),T=.62,g=9); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,-.3,78,6,5.5),(L-t1,0,-.4,108,6,5.1)],fix=.9); b.k['shade']=560; b.o('title',lines=T,y=330,size=100,t0=-3); return [a,b]
    if i==1:
        t1=X.w(1,'na')-.10; a=Scene(t1,W=slowat(1.55,.45,.35,.15)); _,m,B=drive(a,"M","jpcardona_Derecha",3,(0,11.7),tgt=(1.6,-9.4),T=1.05,Tin=.46); a.ball(B); bnc(a,-.46,B.E[1][1],r=.8,g=1.1); contact(a,0,B.c); shot(a,[(0,.1,-1.75,106,8,8.3),(t1,.1,-1.75,116,7,7.9)],a=[0,0,11.7]); a.o('tag',txt="Quica 1 vez"); a.o('call',a=[float(B.E[1][1][0]),.02,float(B.E[1][1][2])],txt="1 quique",t0=a.t(-.46),dx=-60,dy=-360)
        b=Scene(L-t1,'bea',W=slowat(1.30,.40,.12,.35)); _,m,B=drive(b,"Fb","lvargas_VDerecha",1,(0,4.4),kind='vol',tgt=(-1.8,-6.4),T=.70,g=9); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,-.3,112,7,5.2),(L-t1,0,-.3,88,6,4.9)],fix=1.3); b.o('tag',txt="Nenhum quique",bc=ORG); return [a,b]
    if i==2:
        tc=X.w(2,'a',1)-.05; s=Scene(L,'bea'); s.act("Fb",wait("Fb","mrios_Derecha",(0,3.0)),vis=[90,91]); z=3.0; s.f('rack',w='t',p=[-.44,.80,z],s=1.95,t0=.12,a0=-28,v=22,rz=.10); s.f('rack',w='F',p=[.50,.90,z],s=1.95,t0=tc,a0=28,v=-22,rz=-.10); s.orbit([(0,0,1.32,0,0,3,4.3,42),(L,0,1.32,0,6,4,4.1,42)],a=[0,0,z])
        s.o('call',a=[-.44,1.80,z],txt="Cordas",t0=X.w(2,'cordas'),x=290,y=390,c=LIME); s.o('call',a=[.50,1.44,z],txt="Sólida,|com furos",t0=X.w(2,'sólida'),x=790,y=430); s.o('tag',txt="A raquete",bc=ORG); return s
    if i==3:
        t1=X.w(3,'na')-.12; a=Scene(t1); a.act("F",wait("F","mrios_Derecha",(.95,.62),yaw=0,amp=.10),face=smile); a.f('dim',p=[-.35,0,.12],h=.914,t0=.55,c=LIME); a.orbit([(0,.32,.78,0,14,7,5.2,42),(t1,.32,.76,0,4,7,5.0,42)],a=[0,0,.4]); a.o('chip',txt="91 cm",a=[-.35,1.20,.12],t0=X.w(3,'91'),s=62,c=LIME); a.o('tag',txt="Rede do tênis")
        b=Scene(L-t1,'bea'); b.act("Mb",wait("Mb","jpcardona_Derecha",(.95,.70),yaw=0,amp=.10),face=smile); b.f('dim',p=[-.40,0,.12],h=1.70,t0=.30,c='#FFFFFF'); b.orbit([(0,.25,.84,0,-12,7,5.6,42),(L-t1,.25,.80,0,8,7,5.3,42)],a=[0,0,.4]); b.o('chip',txt="1,70 m",a=[-.40,2.0,.12],t0=X.w(3,'1,70')-t1,s=62); b.o('tag',txt="Rede da areia",bc=ORG); b.o('chip',txt="masculino: 1,80 m",a=[.72,1.97,.12],t0=X.w(3,'masculino')-t1,s=46,c=WHT); return [a,b]
    if i==4:
        t1=X.w(4,'no',1)-.12; a=Scene(t1,W=slowat(1.6,.35,.10,.30)); _,m,B=servo(a,"M","jduribe_Servicio",1,(.9,11.8),tgt=(-2.2,-5.6)); a.ball(B); contact(a,0,B.c); shot(a,[(0,0,0,206,4,6.0),(t1,0,0,170,3,5.7)],fix=1.6); a.o('tag',txt="2 saques")
        b=Scene(L-t1,'bea',W=slowat(1.05,.35,.10,.30)); _,m,B=servo(b,"Fb","lvargas_Servicio_21seg",1,(.8,8.45),tgt=(-1.6,-6.2),T=.86,g=9.8); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,0,160,4,6.0),(L-t1,0,0,186,3,5.8)],fix=1.0); b.o('tag',txt="Só 1 saque!",bc=ORG); return [a,b]
    return ask(L,'bea',["Qual dos dois","*você joga?*"])
