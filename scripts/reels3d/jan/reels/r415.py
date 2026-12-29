from guia import *; from reels.r319 import piso
END=["Leia a quadra,","*mude o seu jogo!*"]
CAPA=dict(t=2.75,dy=170,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA QUADRA,","*UM AJUSTE*"],chip="rápida, saibro e grama")
TAIL={5:1.75}
GRA="#3F8F3A"; Z=11.0
def desl(c,dt):
    """o mesmo relógio, começando dt depois"""
    q=Clock(); q.x=c.x; q.p=np.interp(c.x+dt,c.x,c.p); q.r=np.interp(c.x+dt,c.x,c.r); return q
def scene(X,i,L):
    if i==0: # o mesmo golpe, três pisos
        W0=slowat(1.62,.30,.12,.7); o=[]; T=[0,1.02,2.04,L]
        for j,fl in enumerate(('dura','saibro','grama')):
            a,b=T[j],T[j+1]; s=Scene(b-a,floor=fl,W=desl(W0,a)); _,m,B=drive(s,"M","jpcardona_Derecha",3,(0,11.7),tgt=(-1.8,-9.8),T=1.0); s.ball(B)
            if a<=1.62<b: contact(s,0,B.c,1.2)
            az=lambda t: 206-46*t/L; di=lambda t: 5.4-.9*t/L; shot(s,[(0,0,0,az(a),5,di(a)),(b-a,0,0,az(b),5,di(b))],a=[0,0,11.7]); s.k['shade']=590; s.o('title',lines=["Cada quadra,","*um ajuste*"],y=330,size=112,t0=.05 if j==0 else -3); 
            if j: s.snd('swish',0,.9); s.snd('pop',0.02,.7)
            o.append(s)
        return o
    if i==1:
        tb=X.w(1,'prepare')-.12; a=piso(tb,'dura',tb=.10,P=1.42); a.o('tag',txt="Quadra rápida",bg=BLUE,s=60); a.o('chip',a=[.52,1.42,Z],txt="Chega antes",t0=X.w(1,'chega')-.05,s=50,dx=-70)
        d=L-tb; w=lambda q: X.w(1,q)-tb; b=Scene(d,W=through([(0,-1.05),(w('cedo'),-.62),(w('movimento')-.05,-.34),(w('movimento')+.32,0),(d,.30)])); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.7),tgt=(-1.6,-9.8)); b.ball(B); contact(b,0,B.c,1.2); shot(b,[(0,0,0,146,6,5.1),(d*.6,0,0,122,5,4.7),(d,0,0,108,5,4.5)],a=[0,0,11.7]); b.o('tag',txt="Prepare cedo",t0=.03,bg=BLUE); f=make(m,"F"); b.f('arc',p=[np.round(f(p)["rk"]+f(p)["rkd"]*.50,3).tolist() for p in np.linspace(-.42,-.02,24)],t0=w('movimento')-.1,d=.45,c=LIME,r=.022); b.o('call',a='face',txt="Movimento curto",t0=w('encurte'),x=800,y=470,t1=w('movimento')+.45); return [a,b]
    if i==2:
        tb=X.w(2,'tenha')-.12; a=piso(tb,'saibro',troca=True,tb=X.w(2,'sobe')-1.0,P=1.62); a.o('tag',txt="Saibro",bg=CLAY,s=64); a.o('chip',a=[.50,1.70,Z],txt="Sobe e freia",t0=X.w(2,'sobe')-.08,s=50,dx=-60)
        d=L-tb; w=lambda q: X.w(2,q)-tb; b=Scene(d,floor='saibro',W=slowat(.72,.55,.08,1.4)); _,m,B=drive(b,"M","jpcardona_Derecha",3,(1.0,11.8),tgt=(-2.8,-9.4),T=1.45,g=11.5,clr=1.0,yaw=8); b.ball(B); contact(b,0,B.c); b.act("Fx",wait("Fx","mrios_Derecha",(-1.2,-12.2),side=-1),look=lambda p:(B(p),.7)); tac(b,[(0,2.7,3.9,19.6,.7,48),(d,2.0,4.8,20.0,.1,48)],11.8); trail(b,B,0,B.T,b.t(0)+.05,.9,LIME,r=.040); b.o('tag',txt="Paciência",t0=.03,bg=CLAY,t1=w('jogue')-.05); b.o('tag',txt="Jogue mais alto",t0=w('jogue')+.02,bg=CLAY,s=54); b.o('call',a=[-.9,2.0,0],txt="Alto sobre a rede",t0=w('alto')-.25,dx=230,dy=-70); return [a,b]
    if i==3:
        tb,tc=X.w(3,'dobre')-.12,X.w(3,'suba')-.10; a=piso(tb,'grama',tb=X.w(3,'quica')-.80,P=1.32); a.o('tag',txt="Grama",bg=GRA,s=64); a.o('chip',a=[.55,1.16,Z],txt="Quica baixo",t0=X.w(3,'quica')-.08,s=50,dx=-70)
        b=Scene(tc-tb,floor='grama',W=slowat(.50,.25,.10,.6)); _,m,B=drive(b,"M","jarua_Reves",4,(0,11.7),tgt=(1.6,-9.8),post=lambda p,o:crouch(o,.07*env01(p,-.6,.5,.35))); b.ball(B); contact(b,0,B.c); shot(b,[(0,0,0,252,5,4.8),(tc-tb,0,0,272,4,4.2)],a=[0,0,11.7]); [b.f('glow',a=j,t0=X.w(3,'joelhos')-tb-.1+q*.1,t1=9,c=LIME,r=.13) for q,j in enumerate(('knee','kneeL'))]; b.o('tag',txt="Dobre os joelhos",t0=.03,bg=GRA,s=54)
        c=Scene(L-tc,floor='grama',W=slowat(.62,.35,.08,.7,base=1.1)); _,m,B=drive(c,"F","mrios_VDerecha",4,(0,3.4),kind='vol',tgt=(-2.2,-6.4),T=.60,g=9.); c.ball(B); contact(c,0,B.c,1.3); shot(c,[(0,0,0,162,6,5.0),(L-tc,0,0,176,5,4.5)],a=[0,0,3.4]); c.o('tag',txt="Suba à rede",t0=.03,bg=GRA); return [a,b,c]
    if i==4:
        s=Scene(L,W=slowat(1.95,.30,.10,.8)); _,m,B=servo(s,"M","jarua_Servicio",3,(.7,11.85),tgt=(-2.4,-5.6)); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,0,208,5,6.1),(1.9,0,0,180,3,5.8),(L,0,0,156,4,5.6)],a=[.7,0,11.85]); s.k['shade']=580; s.o('title',lines=["Começa o","*Australian Open!*"],y=330,size=96,t0=.15); return s.o('chip',txt="na quadra rápida",x=540,y=560,t0=X.w(4,'quadra')-.05,s=50,c=WHT)
    return resumo(L,'ten',[("Rápida","Prepare cedo",BLUE),("Saibro","Jogue mais alto",CLAY),("Grama","Joelhos e rede",GRA)],ts=1.3,wk=320,s=48)
