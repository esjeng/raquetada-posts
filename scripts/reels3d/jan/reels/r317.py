from guia import *
END=["Teste a mistura,","*sinta a diferença!*"]
CAPA=dict(t=2.4,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA MISTURA,","*UM JOGO*"],chip="já testou a híbrida?")
TAIL={5:1.75}
CON,POT,CAM="#2F7FD1","#D8504D","#A8781A"; Z=11.0; AMA="#FFD166"
POL,MUL,TRI="#3FC1FF","#FF9A2E","#FFE9B8" # poliéster, multifilamento e tripa
def corda(L,id,cv,ch,tv=None,th=None,troca=False,cam=((7,3.5),(-5,3.2)),y=1.0,s=3.2,py=.98,z=6.2,x=1.12,**o):
    q=Scene(L); plateia(q,[0,1.0,Z],z=z,x=x,x0=0,troca=troca); q.f('trama',id=id,p=[0,py,Z],s=s,t0=-1,cv=cv,ch=ch,w=.0056,a0=-6,v=5,**{k:v for k,v in dict(tv=tv,th=th).items() if v},**o); q.orbit([(0,0,y,0,cam[0][0],6,cam[0][1],40),(L,0,y,0,cam[1][0],6,cam[1][1],40)],a=[0,0,Z])
    for v,n in((tv,12),(th,14)):
        if v: [q.snd('tick',v[0]+v[1]*j/n,.55) for j in range(0,n,2)]
    return q
def dupla(s,t1,l1,c1,t2,l2,c2): s.o('chip',x=540,y=430,txt="Vertical: "+l1,t0=t1,s=48,c=c1,t1=t2+.0 if 0 else 99); s.o('chip',x=540,y=1330,txt="Horizontal: "+l2,t0=t2,s=48,c=c2)
def scene(X,i,L):
    if i==0: # duas cordas entram na mesma raquete
        t2=X.w(0,'duas')-.05; s=corda(L,'a',POL,MUL,[.10,1.0],[t2,1.35],cam=((-7,4.0),(6,3.6)),y=.92,s=2.75,py=.80); s.k['shade']=620; return s.o('title',lines=["Cada mistura,","*um jogo*"],y=330,size=112)
    if i==1:
        tb=X.w(1,'poliéster')-.14; a=Scene(tb,W=slowat(.85,.50,.10,.9)); _,m,B=drive(a,"F","mrios_Derecha",4,(.4,11.9),tgt=(-2.6,-9.4),T=.95,clr=.4); a.ball(B); contact(a,0,B.c); a.f('zone',x=-2.6,z=-9.4,w=2.2,d=2.6,c=LIME,t0=.10,hit=a.t(B.T)); tac(a,[(0,1.8,4.4,19.2,.1,42),(tb,1.2,5.0,19.0,-.3,40)],12.0); trail(a,B,0,B.T,a.t(0)+.04,.55,LIME,r=.034); a.o('tag',txt="Controle e conforto",bg=CON,s=54)
        t1=X.w(1,'poliéster')-tb; t2=X.w(1,'multifilamento')-tb; b=corda(L-tb,'b',POL,MUL,[t1,.95],[t2,1.15]); b.o('tag',txt="Controle e conforto",t0=-1,bg=CON,s=54); dupla(b,t1-.02,"poliéster",POL,t2-.02,"multifilamento",MUL); return [a,b]
    if i==2:
        tb=X.w(2,'inverta')-.12; a=Scene(tb,W=slowat(.88,.45,.08,.8)); _,m,B=servo(a,"M","jarua_Servicio",2,(.4,11.75),tgt=(-2.3,-5.5),T=.50); a.ball(B); contact(a,0,B.c,1.5); shot(a,[(0,0,0,30,3,6.6),(tb,0,0,14,3,6.0)],a=[.4,0,11.7]); a.o('tag',txt="Potência e toque",bg=POT,s=58)
        t1=X.w(2,'multifilamento')-tb; t2=X.w(2,'poliéster')-tb; b=corda(L-tb,'c',MUL,POL,[t1,.95],[t2,1.0],troca=True,cam=((-7,3.5),(5,3.2))); b.o('troca',x=540,y=960,r=120,t0=.05,t1=t1-.12); b.snd('swish',.08,1.); b.o('tag',txt="Potência e toque",t0=-1,bg=POT,s=58); dupla(b,t1-.02,"multifilamento",MUL,t2-.02,"poliéster",POL); return [a,b]
    if i==3:
        tb=X.w(3,'tripa')-.14; tc=X.w(3,'é')-.12; a=Scene(tb); duo(a,11.9,yawf=14); a.f('taca',x=.04,z=11.2,ped=.78,s=1.35,t0=.02,v=1.1); a.f('conf',x=0,z=11.3,t0=-1.2,sp=3.0,r=2.2,n=110); shot(a,[(0,0,0,190,4,5.6),(tb,0,0,182,4,5.2)],a=[0,0,11.5]); a.o('tag',txt="A dos campeões",bg=CAM,s=60); a.snd('ding',.10,1.)
        t1=X.w(3,'tripa')-tb; t2=X.w(3,'poliéster')-tb; b=corda(tc-tb,'d',TRI,POL,[t1,.75],[t2,.85]); b.o('tag',txt="A dos campeões",t0=-1,bg=CAM,s=60); dupla(b,t1-.02,"tripa natural",TRI,t2-.02,"poliéster",POL)
        c=corda(L-tc,'d',TRI,POL,cam=((-5,3.2),(-9,3.0))); c.o('tag',txt="É a mais cara",t0=.03,bg=CAM,s=60); [c.o('chip',x=x,y=430,txt="$",t0=.18+q*.14,s=70,c=AMA) for q,x in enumerate((400,540,680))]; [c.snd('ding',.20+q*.14,.7) for q in range(3)]; return [a,b,c]
    if i==4:
        tp=X.w(4,'corda')-.10; s=corda(L,'e',POL,MUL,cam=((-7,3.5),(6,3.0)),pisca=tp); s.o('tag',txt="Quem manda na sensação?",s=48,t1=tp-.05); s.o('tag',txt="A corda da vertical",t0=tp,s=54,c=POL); [s.f('arc',p=[[x*3.2,.62+q*.040,Z+.06] for q in range(26)],t0=tp+j*.08,d=.5,c=POL,r=.012) for j,x in enumerate((-.0530,-.0106,.0318,.0742))]; s.snd('ding',tp+.05,1.); s.o('mark',x=850,y=1230,ok=1,t0=X.w(4,'vertical'),r=66); return s
    s=resumo(L,'ten',[("Poli + multi","Controle e conforto",CON),("Multi + poli","Potência e toque",POT),("Tripa + poli","A dos campeões",CAM)],ts=1.3,wk=390,s=46,y=348,h=88,dy=102); return s.o('chip',x=540,y=166,txt="VERTICAL + HORIZONTAL",t0=.05,s=34,c="#FFFFFF")
def cena_capa():
    s=corda(1.2,'a',POL,MUL,cam=((0,4.0),(0,4.0)),y=1.22,s=2.95,py=.92,z=6.6,x=1.16); return s
