from guia import *
END=["Corda certa,","*jogo mais fácil!*"]
CAPA=dict(t=1.7,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA CORDA,","*UM JOGO*"],chip="qual combina com o seu?")
TAIL={5:1.75}
STE,CRE,AMB="#6F8CA6","#C9A24A","#B8742F"
def perto(X,L,tipo,tag,**o):
    """a corda grande com os dois atrás"""
    b=Scene(L); p=[.06,1.02,11.0]; b.f('corda',tipo=tipo,p=p,s=1.0,t0=.0,a0=28,v=-3.2,el=-9,gz=9); plateia(b,[0,1.0,10.6],z=5.2,x=1.45,x0=-.35,troca=o.get('troca',False)); b.orbit([(0,0,.98,0,4,6,3.55,40),(L,0,.98,0,0,6,3.2,40)],a=[0,0,11.0]); b.o('tag',txt=tag,t0=.02,s=62); return b
def scene(X,i,L):
    if i==0: # a bola amassa nas cordas, bem de perto
        tc=1.05; s=Scene(L,W=slowat(tc,.10,.16,1.5)); _,m,B=drive(s,"M","jpcardona_Derecha",3,(0,11.6),tgt=(-1.5,-10),T=.9,g=13.); s.ball(B); contact(s,0,B.c,1.2); c=B.c; s.orbit([(0,.1,.22,0,150,6,4.8,42),(tc-.1,0,.30,0,128,4,3.5,42),(L,0,.34,0,112,3,3.1,42)],a=[float(c[0]),float(c[1]),float(c[2])]); s.k['shade']=600; return s.o('title',lines=["Cada corda,","*um jogo*"],y=330,size=118)
    if i==1:
        tp=X.w(1,'poliéster')-.12; a=Scene(tp,W=slowat(.95,.45,.10,2.)); _,m,B=drive(a,"M","jgacosta_Derecha",4,(0,11.8),tgt=(-1.6,-10.4),T=1.0,g=16); a.ball(B); contact(a,0,B.c,1.3); trail(a,B,0,B.T,a.t(0)+.04,.8,LIME,r=.032); a.f('spin',a='ball',ax='x',t0=a.t(0)+.05,t1=tp,c=LIME,r=.16,a0=30,sw=-250,w=.014,v=-500); shot(a,[(0,0,0,150,6,5.6),(tp,0,-.2,168,7,5.0)],a=[0,0,11.8]); a.o('tag',txt="Bate forte")
        b=perto(X,L-tp,'poli',"Poliéster"); b.o('call',a=[.06,1.02,11.02],txt="Um fio só,|rígido",t0=.35,x=300,y=1240); return [a,b]
    if i==2:
        tp=X.w(2,'multifilamento')-.12; a=Scene(tp,W=slowat(.80,.30,.12,1.2)); _,m,B=drive(a,"F","mrios_Derecha",4,(0,11.6),tgt=(-1.6,-9.8),T=.95,g=13); a.ball(B); contact(a,0,B.c); a.f('glow',a='elbow',t0=a.t(0)-.02,t1=tp,c=RED,r=.13); shot(a,[(0,0,0,140,6,4.8),(tp,.05,0,120,5,4.2)],a=[0,0,11.6]); a.o('tag',txt="Poupar o braço")
        b=perto(X,L-tp,'multi',"Multifilamento",troca=True); b.o('call',a=[.12,1.06,11.08],txt="Centenas|de fibras",t0=X.w(2,'centenas')-tp-.1,x=300,y=1240); return [a,b]
    if i==3:
        tp=X.w(3,'tripa')-.12; a=Scene(tp,W=slowat(1.05,.40,.10,1.5)); _,m,B=servo(a,"M","jpcardona_Saque",0,(.4,11.95),tgt=(-2.4,-5.4)) if 0 else drive(a,"M","jarua_Derecha_18seg",3,(.2,11.6),tgt=(1.4,-10.2),T=.85,g=12.); a.ball(B); contact(a,0,B.c,1.2); trail(a,B,0,B.T,a.t(0)+.04,.8,LIME,r=.040); shot(a,[(0,0,0,205,6,5.4),(tp,0,-.2,190,7,4.9)],a=[.2,0,11.6]); a.o('tag',txt="Potência e conforto",s=52)
        b=perto(X,L-tp,'tripa',"Tripa natural"); b.o('call',a=[.06,1.02,11.02],txt="Fibras naturais|torcidas",t0=.40,x=320,y=1240); b.o('chip',txt="a mais cara",x=800,y=420,t0=X.w(3,'cara')-tp-.1,s=48,c="#FFD166"); return [a,b]
    if i==4: # regra prática da troca
        s=Scene(L); duo(s,11.6); shot(s,[(0,0,.34,190,3,6.9),(L,0,.34,172,3,6.5)],a=[0,0,11.6]); s.k['shade']=980; a1=X.w(4,'três',0); a2=X.w(4,'três',1); return s.o('regra',t0=.12,a1=a1-.05,t2=X.w(4,'troque')-.12,a2=a2-.05,l1="JOGA *3 VEZES* POR SEMANA?",l2="TROQUE *3 VEZES* POR ANO",y=360)
    return resumo(L,'ten',[("Poliéster","Controle",STE),("Multifilamento","Poupa o braço",CRE),("Tripa natural","Potência",AMB)],ts=1.3,wk=440,s=46)
