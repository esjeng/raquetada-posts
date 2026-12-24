from stage import *
END=["Bom jogo","*em 2027!*"]
CAPA=dict(t=1.75,over="FELIZ 2027",titulo=["5 GOLPES","*DO TÊNIS*"],chip="qual você quer melhorar?")
FW=lambda t0,sd,s=1.: dict(k='fire',L=[[t0+.0,-6,11,-26,3.0*s,sd],[t0+.55,5.5,12,-28,3.6*s,sd+1],[t0+1.15,-1.5,13,-30,3.8*s,sd+2],[t0+1.9,7,10.5,-26,3.2*s,sd+3],[t0+2.5,-7,12.5,-29,3.6*s,sd+4],[t0+3.2,1,11.5,-27,3.4*s,sd+5]])
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=Clock(p0=-1.75)); _,m,B=servo(s,"F","lvargas_Servicio_21seg",1,(-.75,11.2),tgt=(1.2,-5.4)); s.act("M",wait("M","jpcardona_Derecha",(1.05,10.7),yaw=-8,amp=.12),look=lambda p:(V(-.6,2.6,10.6),.55),face=smile); s.ball(B); contact(s,0,B.c); s.fx.append(FW(.15,3)); [s.snd('fire',.15+x-.42,.8) for x in(.45,1.1,1.8,2.5)]; [s.snd('crk',.5+x,.5) for x in(.4,1.2,2.2)]
        shot(s,[(0,.35,0,18,4,6.6,44),(L*.5,.2,0,2,3,6.9,44),(L,.1,0,-14,2,7.4,44)],a=[0,0,11]); s.k['shade']=640; return s.o('title',lines=["Feliz 2027!","*5 golpes*","*do tênis*"],y=330,size=108,t0=.05)
    if i==1:
        s=Scene(L,W=slowat(1.75,.30,.10,.42)); _,m,B=servo(s,"M","jarua_Servicio",2,(.9,11.75),tgt=(-2.4,-5.6)); s.ball(B); contact(s,0,B.c); shot(s,[(0,0,0,205,5,5.9),(1.6,0,0,172,2,5.7),(L,0,0,150,4,5.7)],fix=1.75); return s.o('tag',txt="Saque",n=1)
    if i==2:
        s=Scene(L,W=slowat(1.55,.30,.12,.35)); _,m,B=drive(s,"F","mrios_Derecha",4,(0,11.9),tgt=(-2.6,-9.6),T=1.05); s.ball(B); contact(s,0,B.c); shot(s,[(0,.2,0,215,6,5.0),(1.5,.28,0,180,5,4.8),(L,.15,0,152,7,4.9)],fix=1.5); return s.o('tag',txt="Forehand",n=2)
    if i==3:
        s=Scene(L,floor='saibro',W=slowat(1.6,.30,.12,.35)); _,m,B=drive(s,"M","jarua_Reves",4,(0,11.6),tgt=(2.4,-9.8),T=1.05); s.ball(B); contact(s,0,B.c); shot(s,[(0,-.15,0,150,6,5.0),(1.55,-.25,0,188,5,4.8),(L,-.1,0,214,7,4.9)],fix=1.5); return s.o('tag',txt="Backhand",n=3)
    if i==4:
        s=Scene(L,W=slowat(1.35,.32,.10,.35)); _,m,B=drive(s,"F","lvargas_VDerecha",1,(0,2.7),kind='vol',tgt=(-2.9,-5.2),T=.55,g=8); s.ball(B); contact(s,0,B.c); shot(s,[(0,.0,-.3,62,8,5.0),(1.35,.0,-.4,84,6,4.7),(L,.0,-.5,112,8,4.9)],fix=1.35); return s.o('tag',txt="Voleio",n=4)
    if i==5:
        s=Scene(L,floor='grama',W=slowat(1.45,.30,.10,.35)); _,m,B=drive(s,"M","jduribe_Remate",3,(0,4.2),kind='sm',tgt=(1.8,-7.2),T=.42,g=9.8); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,.1,0,212,3,5.7),(1.4,.0,0,176,1,5.5),(L,.0,0,150,5,5.4)],fix=1.45); return s.o('tag',txt="Smash",n=5)
    if i==6:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(-.62,11.6),yaw=16,amp=.14),face=smile); s.act("M",wait("M","jpcardona_Derecha",(.72,11.6),yaw=-16,amp=.14,ph=1.4),face=smile); shot(s,[(0,0,0,196,5,5.2),(L,0,0,168,5,4.8)],a=[0,0,11.6]); s.k['shade']=560; return s.o('title',lines=["Qual você quer","*melhorar?*"],y=330,size=92)
