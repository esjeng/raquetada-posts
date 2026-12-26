from guia import *
END=["Raquete certa,","*evolução mais rápida!*"]
CAPA=dict(t=2.0,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA NÍVEL,","*UMA RAQUETE*"],chip="qual combina com você?")
TAIL={5:1.75}
GLA,MIX,CAR="#2FA3B8","#7A5AA6","#3A4653"
def perto(L,tipo,tag,flex,T,**o):
    b=Scene(L,'bea'); p=[.14,1.02,5.2]; b.f('raq',tipo=tipo,p=p,s=3.3,t0=.0,a0=-56,v=3,rz=.0,T=T,flex=flex,D=o.get('D',.16),bend=o.get('bend',2.),vo=o.get('vo',2.4),vi=2.2); plateia(b,[0,1.0,5.2],z=.95,x=1.15,x0=-.15,troca=o.get('troca',False)); b.orbit([(0,0,1.0,0,10,7,3.7,40),(L,0,1.0,0,3,7,3.4,40)],a=[0,0,5.2]); b.o('tag',txt=tag,t0=.02,s=62); [b.snd('pad',t,1.2) for t in T if t<L]; return b
def scene(X,i,L):
    if i==0: # as três raquetes
        s=Scene(L,'bea'); z=5.3
        for j,(tp,x,a) in enumerate((("vidro",-.50,14),("mista",.0,0),("carbono",.50,-14))): s.f('raq',tipo=tp,p=[x,.86-(.0 if j==1 else .03),z-(.0 if j==1 else .12)],s=2.25,t0=.10+j*.28,a0=a,v=(8,6,-8)[j],T=[99.],flex=0.); s.snd('pop',.12+j*.28,.8)
        plateia(s,[0,1.,z],z=2.0,x=1.05,x0=0); s.orbit([(0,0,1.02,0,-7,6,4.5,40),(L,0,1.02,0,6,6,4.1,40)],a=[0,0,z]); s.k['shade']=600; return s.o('title',lines=["Cada nível,","*uma raquete*"],y=330,size=112)
    if i==1:
        tp=X.w(1,'fibra')-.12; a=Scene(tp,'bea',W=slowat(.75,.55,.10,1.)); _,m,B=drive(a,"Fb","lvargas_VDerecha",1,(0,4.4),kind='vol',tgt=(-1.2,-5.2),T=1.0,g=9.8); a.ball(B); contact(a,0,B.c); shot(a,[(0,0,0,20,6,5.0),(tp,0,0,6,6,4.6)],a=[0,0,4.4]); a.o('tag',txt="Começando",bg=GLA)
        b=perto(L-tp,'vidro',"Fibra de vidro",.040,[.62,1.75,2.88,4.0],bend=3.2,vo=3.0,D=.24); b.o('call',a=[.10,1.10,5.2],txt="Cede e|devolve",t0=X.w(1,'flexível')-tp-.1,x=300,y=1230); return [a,b]
    if i==2:
        tp=X.w(2,'mista')-.12; a=Scene(tp,'bea'); CT=troca(a,[.45,1.05],cor=(3.9,4.3)); tac(a,[(0,1.2,4.0,11.4,.0,50),(tp,.6,4.4,11.4,.0,49)],4.3); a.o('tag',txt="Joga toda semana",bg=MIX,s=52)
        b=perto(L-tp,'mista',"Vidro com carbono",.020,[.62,1.65,2.68,3.7],bend=2.4,vo=2.5,D=.17,troca=True); b.o('call',a=[.10,1.10,5.2],txt="Conforto|e firmeza",t0=X.w(2,'conforto')-tp-.1,x=300,y=1230); return [a,b]
    if i==3:
        tp=X.w(3,'carbono')-.12; a=Scene(tp,'bea',W=slowat(.72,.50,.10,1.)); _,m,B=drive(a,"Mb","jduribe_Remate",3,(0,4.4),kind='sm',tgt=(-1.4,-6.2),T=.42,g=9.8); a.ball(B); contact(a,0,B.c,1.3); trail(a,B,0,B.T,a.t(0)+.03,.4,ORG,r=.04); shot(a,[(0,0,0,24,5,5.4),(tp,0,0,8,4,5.0)],a=[0,0,4.4]); a.o('tag',txt="Avançado",bg=CAR)
        b=perto(L-tp,'carbono',"Carbono",.006,[.55,1.45,2.35,3.25,4.15],bend=1.4,vo=2.2,D=.10); b.o('call',a=[.10,1.10,5.2],txt="Mais rígido",t0=X.w(3,'rígido')-tp-.1,x=300,y=1230); return [a,b]
    if i==4:
        s=Scene(L,'bea',W=slowat(1.0,.22,.12,1.6)); _,m,B=drive(s,"Fb","lvargas_VDerecha",1,(0,4.6),kind='vol',tgt=(-1.2,-5.2),T=1.0,g=9.8); s.ball(B); contact(s,0,B.c); t0=X.w(4,'cansa')-.15; s.f('glow',a='elbow',t0=t0,t1=L,c=RED,r=.13); s.f('glow',a='hand',t0=t0+.25,t1=L,c=RED,r=.09); shot(s,[(0,0,0,30,6,4.6),(L,0,.10,10,5,4.3)],a=[0,0,4.6]); s.o('tag',txt="Cuidado!",bc=RED); s.o('call',a='elbow',txt="Raquete dura|demais",t0=t0-.35,dx=290,dy=190,c=RED); return s
    return resumo(L,'bt',[("Iniciante","Fibra de vidro",GLA),("Intermediário","Mista",MIX),("Avançado","Carbono",CAR)],ts=1.3,wk=430,s=46)
