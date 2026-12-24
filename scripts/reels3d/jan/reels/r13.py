from stage import *
END=["Varie o saque,","*mande no ponto!*"]
CAPA=dict(t=2.4,over="TÊNIS · SAQUE",titulo=["ABERTO, CORPO","*OU NO T?*"],chip="onde sacar")
SX=.7
def sv(s,tgt,kit="M",nm="jarua_Servicio",k=2,T=.50,rx=None,rnm="mrios_Derecha",rk=3,rkit="Fx",ryaw=0,rmove=0.,rz=-12.0,Tr=.40,hitr=True):
    """saque de (SX,11.85) na diagonal; devolvedor reage"""
    _,m,B=servo(s,kit,nm,k,(SX,11.85),tgt=tgt,T=T); s.ball(B); contact(s,0,B.c,1.15); b=B.B0; T1=b.E[2][0]; land=b.E[2][1]; bnc(s,T1,land,r=.8); s.T1=T1
    s.act(rkit,shift(hit(rkit,rnm,rk,(rx,rz),-1,ryaw,off=-(T1+Tr)),lambda p:(rmove*float(ss((p-.18)/.65)),0)),look=lambda p:(B(p),.6)); return m,B,b
def scene(X,i,L):
    Z=dict(aberto=(-3.45,-5.3),corpo=(-2.35,-5.6),t=(-.55,-5.7))
    if i==0:
        s=Scene(L,W=slowat(1.75,.32,.10,.6)); m,B,b=sv(s,Z['t'],rx=-2.6); tac(s,[(0,2.2,3.6,19.0,0,48),(L,1.5,4.6,20.4,-.4,48)],11.85); s.k['shade']=560; [s.f('zone',x=x,z=-5.5,w=.95,d=1.6,c=c,t0=t) for (x,c),t in zip(((-3.55,LIME),(-2.05,CYA),(-.55,ORG)),(X.w(0,'aberto'),X.w(0,'corpo'),X.w(0,'t')))]; return s.o('title',lines=["Onde","*sacar?*"],y=330,size=112)
    def st(i,key,tag,n,lab,c,rx,rm,rnm,rk,lt,cam,**k):
        s=Scene(L,W=slowat(1.55,.42,.10,1.7)); m,B,b=sv(s,Z[key],rx=rx,rmove=rm,rnm=rnm,rk=rk,**k); tac(s,cam,11.85); s.f('zone',x=Z[key][0],z=Z[key][1],w=1.15,d=1.7,c=c,t0=.25,hit=s.t(s.T1)); trail(s,b,0,s.T1,s.t(0)+.05,.55,c,r=.036); s.o('tag',txt=tag,n=n); return s
    if i==1:
        s=st(1,'aberto',"Aberto",1,None,LIME,-2.7,-1.7,"mrios_Reves",1,None,[(0,2.4,3.8,19.6,-.1,47),(1.6,1.9,4.4,19.9,-.6,47),(L,1.4,5.2,20.3,-.7,46)]); s.f('zone',x=1.6,z=-8.6,w=3.4,d=4.4,c=WHT,t0=X.w(1,'abre')); return s.o('call',a=[1.6,.05,-8.6],txt="Quadra aberta",t0=X.w(1,'outro'),dx=40,dy=170,c=WHT)
    if i==2:
        s=st(2,'corpo',"No corpo",2,None,CYA,-2.75,.15,"mrios_VReves",1,None,[(0,2.4,3.8,19.6,-.1,47),(1.6,1.9,4.2,19.7,-.6,46),(L,1.3,4.8,20.0,-.9,44)],Tr=.34); return s.o('call',a='chest:1',txt="Travou!",t0=X.w(2,'trava'),dx=240,dy=-30,c=CYA)
    if i==3:
        s=st(3,'t',"No T",3,None,ORG,-2.5,1.35,"mrios_Derecha",3,None,[(0,2.4,3.8,19.6,-.1,47),(1.6,2.0,4.2,19.7,-.3,46),(L,1.6,4.8,20.0,-.3,44)]); s.f('dim',p=[.05,0,0],h=.914,t0=X.w(3,'parte')-.1,c='#FFFFFF'); return s.o('call',a=[.05,.92,0],txt="Rede mais baixa",t0=X.w(3,'baixa')-.2,dx=230,dy=150,c=WHT)
    s=Scene(L,W=slowat(1.6,.32,.10,.5)); _,m,B=servo(s,"F","lvargas_Servicio_21seg",1,(.7,11.85),tgt=(-2.6,-5.6)); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,0,206,5,6.2),(1.5,0,0,176,3,5.9),(L,0,0,154,4,5.8)],a=[.7,0,11.85]); s.k['shade']=560; return s.o('title',lines=["Varie","*os três!*"],y=330,size=112)
