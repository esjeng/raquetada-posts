from guia import *; from reels import r24; from reels.r24 import bk
END=["Uma ou duas mãos?","*Conta para a gente!*"]
CAPA=dict(t=1.0,dy=110,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA ESQUERDA,","*UMA FUNÇÃO*"],chip="uma mão ou duas?")
TAIL={5:1.75}
UMA,DUA,AMB="#2F7FD1","#E0651A","#2E9E63"
def scene(X,i,L):
    if i==0:
        t1=L*.52; T=["Uma mão","*ou duas?*"]; a=Scene(t1,'bea',W=slowat(.86,.30,.10,.5)); bk(a,"Fb","astrejos_Reves",4,(0,4.8),(1.6,-6.2),T=.8); shot(a,[(0,0,0,250,6,5.2),(t1,0,0,284,5,4.8)],a=[0,0,4.8]); a.k['shade']=580; a.o('title',lines=T,y=330,size=118); b=Scene(L-t1,'bea',W=slowat(.78,.30,.10,.5)); bk(b,"Mb","jarua_Reves",4,(0,4.8),(1.4,-6.4),T=.85); shot(b,[(0,0,0,284,6,5.2),(L-t1,0,0,256,5,4.8)],a=[0,0,4.8]); b.k['shade']=580; b.o('title',lines=T,y=330,size=118,t0=-3); return [a,b]
    if i==1:
        s=Scene(L,'bea',W=freeze(1.05,0,2.5)); m,B=bk(s,"Fb","astrejos_Reves",4,(.4,3.6),(1.6,-5.8),T=.75); shot(s,[(0,0,0,306,8,5.4),(1.05,-.1,0,328,7,5.0),(L,-.2,0,348,7,4.7)],a=[.2,0,3.6]); s.f('line',a='shoulder',b='face',t0=X.w(1,'mais')-.05,c=ORG,r=.024); s.o('tag',txt="Uma mão",bg=UMA,s=62); s.o('call',a='face',txt="Alcança mais longe",t0=X.w(1,'mais')-.05,t1=X.w(1,'reage')+.25,dx=20,dy=-300); s.o('chip',txt="Reage mais rápido",x=540,y=1230,t0=X.w(1,'reage'),t1=X.w(1,'ótima')-.08,s=50,c="#FFFFFF"); return s.o('chip',txt="Ótima na rede",x=540,y=1230,t0=X.w(1,'ótima')+.04,s=54,c=ORG)
    if i==2:
        s=Scene(L,'bea',W=freeze(1.20,0,2.7)); m,B=bk(s,"Mb","jarua_Reves",4,(0,7.0),(1.4,-6.2),T=.95,src=(.6,2.3,-6.0)); shot(s,[(0,0,0,240,7,5.2),(1.2,0,0,218,6,4.7),(L,0,0,200,6,4.4)],a=[0,0,7.0]); [s.f('glow',a=a,t0=X.w(2,'firmeza')+q*.12,t1=L,c=ORG,r=.10) for q,a in enumerate(('hand','handL'))]; s.o('tag',txt="Duas mãos",bg=DUA,s=62); s.o('call',a='hand',txt="Mais firmeza",t0=X.w(2,'firmeza'),t1=X.w(2,'saque')-.05,x=860,y=940); s.o('chip',txt="Para receber o saque",x=540,y=1230,t0=X.w(2,'receber')-.02,t1=X.w(2,'segurar')-.05,s=48,c="#FFFFFF"); return s.o('chip',txt="E segurar a bola forte",x=540,y=1230,t0=X.w(2,'segurar')+.06,s=48,c="#FFFFFF")
    if i==3: s=r24.scene(X,3,L); s.o('tag',txt="As duas",bg=AMB,s=62); return s
    if i==4:
        tb=X.w(4,'solte')-.12; a=Scene(tb,'bea',W=slowat(.98,.28,.10,.6)); bk(a,"Fb","jarua_Reves",4,(0,4.8),(1.4,-6.2),T=.85); shot(a,[(0,0,0,236,6,5.0),(tb,0,0,212,5,4.6)],a=[0,0,4.8]); a.o('tag',txt="Na dúvida, duas",s=56)
        d=L-tb; b=Scene(d,'bea',W=slowat(1.02,.22,.10,.9)); m,B=bk(b,"Mb","jpcardona_VReves",4,(-.5,3.6),(1.5,-5.6),T=.8,src=(-2.2,1.4,-5.2)); shot(b,[(0,-.2,0,318,7,5.4),(d,-.3,0,344,6,4.9)],a=[-.5,0,3.6]); b.o('tag',txt="Bola longe? Solte uma",s=50,t0=.03); b.f('line',a='shoulder',b='face',t0=.80,c=ORG,r=.024); return [a,b]
    return resumo(L,'bt',[("Uma mão","Rede e alcance",UMA),("Duas mãos","Saque e bola forte",DUA),("As duas","Rede e fundo",AMB)],ts=1.3,wk=370,s=46)
