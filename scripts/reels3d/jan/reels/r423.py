from guia import *; from reels.r23 import drink
END=["Calor forte?","*Jogue com cabeça!*"]
CAPA=dict(t=2.4,dy=80,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA CALOR,","*UM CUIDADO*"],chip="a escala do Australian Open")
TAIL={5:1.75}
LEV,FOR,EXT="#2E8FD0","#E0651A","#D03A3A"; AMA="#FFD166"
def scene(X,i,L):
    S=scene_(X,i,L); S=S if isinstance(S,list) else [S]
    for s in S: s.k['sky']='hot'
    return S
def cansado(s,kit,nm,pos,**o): s.act(kit,wait(kit,nm,pos,amp=.08,per=1.5,**o),post=lambda p,q:lean(q,[-.05-.03*np.sin(2*PI*p/1.4),0,0],1.),face=lambda p:[-.1,.45+.25*np.sin(2*PI*p/1.4),.9]); s.f('pinga',a='head:%d'%(len(s.A)-1),n=7,t0=-1,s=.030)
def scene_(X,i,L):
    if i==0: # a escala sobe até cinco
        s=Scene(L); cansado(s,"M","jpcardona_Derecha",(.62,11.4),yaw=6); s.f('sunbig',p=[-6,10.5,30],s=8.5,t0=0); s.f('calor',x=.62,z=11.2,t0=-1,n=11,r=1.1,h=.8); shot(s,[(0,-.42,0,188,3,6.9),(L,-.42,0,172,3,6.4)],a=[.62,0,11.4]); s.o('gauge',x=850,y=590,h=620,n=5,t0=.05,lv=[(.35,2),(X.w(0,'um')-.45,3),(X.w(0,'um')+.02,4),(X.w(0,'cinco')-.05,5)]); [s.snd('tick',q,.8) for q in(.45,X.w(0,'um')-.35,X.w(0,'um')+.1)]; s.snd('wrong',X.w(0,'cinco')+.1,.8); s.k['shade']=560; return s.o('title',lines=["Cada calor,","*um cuidado*"],y=330,size=112)
    if i==1:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(0,11.2),yaw=4,amp=.08),post=drink(.85,2.10,Bod("F")),face=smile); s.f('bottle',i=0,t0=0,tilt=[1.10,2.35]); s.orbit([(0,.02,1.18,0,164,4,3.9,42),(L,.04,1.24,0,146,4,3.2,42)],a=[0,0,11.2]); s.o('tag',txt="Calor leve",bg=LEV,s=60); s.o('chip',txt="Água aos poucos",x=540,y=1230,t0=X.w(1,'água')-.05,t1=X.w(1,'antes')-.08,s=52,c="#FFFFFF"); s.o('chip',txt="Antes da sede",x=540,y=1230,t0=X.w(1,'antes')+.02,s=52,c=CYA); [s.snd('tick',1.25+q*.25,.6) for q in range(4)]; return s
    if i==2:
        tb=X.w(2,'faça')-.12; a=Scene(tb); cansado(a,"F","mrios_Derecha",(-.62,11.4),yaw=10); cansado(a,"M","jpcardona_Derecha",(.66,11.4),yaw=-10); a.f('sunbig',p=[-6,10.5,30],s=8.5,t0=0); shot(a,[(0,0,0,188,4,6.6),(tb,0,0,174,4,6.1)],a=[0,0,11.4]); a.o('tag',txt="Calor forte",bg=FOR,s=60); a.o('big',txt="Nível 4",y=520,s=150,t0=X.w(2,'nível')-.05,t1=X.w(2,'dez')-.14,c=ORG); a.o('relogio',x=540,y=560,r=170,txt="10",sub="minutos",t0=X.w(2,'dez')-.10,d=.9,c=ORG); [a.snd('tick',X.w(2,'dez')+q*.12,.7) for q in range(6)]
        b=Scene(L-tb); b.act("F",wait("F","mrios_Derecha",(0,11.2),yaw=4,amp=.10),face=lambda p:[.1,.3,1]); b.f('towel',i=0,t0=0,drops=1); b.orbit([(0,0,1.18,0,190,4,4.0,42),(L-tb,0,1.30,0,172,4,3.1,42)],a=[0,0,11.2]); b.o('tag',txt="Faça a pausa",t0=.03,bg=FOR,s=58); b.o('chip',txt="Sombra",x=300,y=1230,t0=X.w(2,'sombra')-tb-.05,s=54,c="#FFFFFF"); b.o('chip',txt="Toalha com gelo",x=720,y=1230,t0=X.w(2,'toalha')-tb-.05,s=50,c=CYA); return [a,b]
    if i==3:
        tb=X.w(3,'sentiu')-.12; a=Scene(tb); cansado(a,"M","jpcardona_Derecha",(.62,11.4),yaw=6); a.f('sunbig',p=[-6,10.5,30],s=9.5,t0=0); a.f('calor',x=.62,z=11.2,t0=-1,n=11,r=1.1,h=.8); shot(a,[(0,-.42,0,186,3,6.6),(tb,-.42,0,176,3,6.2)],a=[.62,0,11.4]); a.o('gauge',x=850,y=520,h=640,n=5,t0=-1,lv=[(-1,4),(X.w(3,'cinco')-.10,5)]); a.o('tag',txt="Extremo",bg=EXT,s=62); a.o('chip',txt="Jogo suspenso",x=360,y=430,t0=X.w(3,'suspenso')-.08,s=52,c="#FF8A80"); a.snd('wrong',X.w(3,'cinco')+.1,.9)
        d=L-tb; b=Scene(d); b.act("F",wait("F","mrios_Derecha",(0,11.3),yaw=4,amp=.06),post=lambda p,o:lean(o,[-.05,0,.11*np.sin(2*PI*p/1.25)],1.15),face=lambda p:[-.2,-.35,1.02]); b.f('spin',a='head',ax='y',t0=.05,t1=99,c=AMA,r=.27,a0=0,sw=300,w=.022,v=260,dy=.17); b.orbit([(0,0,1.20,0,186,4,4.2,42),(d,0,1.26,0,176,4,3.5,42)],a=[0,0,11.3]); b.o('tag',txt="Tontura?",t0=.03,bg=EXT,s=60); b.o('big',txt="Pare!",y=1190,s=170,t0=X.w(3,'pare')-tb-.05,c="#FFFFFF"); return [a,b]
    if i==4:
        s=Scene(L); duo(s,11.4); s.f('sunbig',p=[-5,10,30],s=9.0,t0=0,op=.9); shot(s,[(0,0,0,186,4,6.0),(L,0,0,174,4,5.6)],a=[0,0,11.4]); s.k['shade']=560; s.o('tag',txt="No verão",s=58); s.o('big',txt="10h às 16h",y=470,s=150,t0=X.w(4,'dez')-.55,c=ORG); s.o('chip',txt="Evite este horário",x=540,y=570,t0=X.w(4,'quatro')-.10,s=50,c="#FFFFFF"); return s
    return resumo(L,'ten',[("Leve","Água aos poucos",LEV),("Forte","Pausa de 10 min",FOR),("Extremo","Pare o jogo",EXT)],ts=1.3,wk=340,s=48)
