from stage import *
NATAL=1
END=["Feliz Natal","*da Raquetada!*"]
CAPA=dict(t=2.75,dy=60,over="DE QUEM VIVE O TÊNIS",titulo=["FELIZ","*NATAL!*"],chip="qual é o seu desejo?")
GOLD=['#FFD166','#FFFFFF','#FF5A5A','#3DDC84','#DAFF01']
def scene(X,i,L):
    if i==0: # ela acende a estrela da árvore com uma bola
        tc=.62; T=.86; s=Scene(L,W=Clock([(-9,1.),(tc-.05,1.),(tc+.05,.8),(tc+.5,1.),(99,1.)])); s.W.p-=s.W(tc); tr=(.06,11.0); sc=.84; m=hit("F","mrios_Derecha",3,(-1.30,11.8),1,yaw=6); c=racketpt(m,"F",0); top=V(tr[0],2.46*sc,tr[1]); B=Ball('ten'); B.add(-1.3,V(-.7,2.2,4.5)); B.add(-.45,V(c[0]-.1,.04,c[2]-1.7),9.8); B.add(0,c); B.fly(T,top,9.8); s.act("F",m,look=lambda p:(B(p) if p<T else V(tr[0],1.9,tr[1]),.8),face=lambda p:hitface(p) if p<.5 else [.45,.4,1])
        s.act("M",wait("M","jpcardona_Derecha",(1.32,11.8),yaw=-14,amp=.12),look=lambda p:(B(p) if p<T else V(tr[0],1.9,tr[1]),.8),face=lambda p:[.5*float(ss((p-T)/.2)),.4,1]); ta=s.t(T); s.ball(B,vis=[0,ta]); contact(s,0,c); s.snd('ding',ta,1.6); s.snd('pop',ta,.6); s.f('tree',x=tr[0],z=tr[1],s=sc,on=ta); luzes(s,t0=ta+.08); s.f('conf',x=0,z=10.9,t0=ta-1.3,sp=2.6,r=2.3,n=170,cols=GOLD)
        shot(s,[(0,0,0,192,5,8.9),(ta,0,0,184,4,8.3),(L,.05,0,176,4,7.9)],a=[0,0,11.2]); s.k['shade']=620; return s.o('title',lines=["Feliz","*Natal!*"],y=330,size=132,t0=.05)
    if i==1: # presente cheio de bolas novas
        tb=X.w(1,'bolas')-.12; s=Scene(L); luzes(s); s.f('gift',x=0,z=10.9,s=1.0,t0=tb,n=20,ry=.55,lx=-1.0,lz=.9,bs=1.9,sp=1.05); s.snd('pop',tb,1.2); s.snd('boom',tb,.5); [s.snd('bounce',tb+x,.5) for x in(.95,1.05,1.18,1.55,1.7)]
        for kit,nm,x,yw in(("F","mrios_Derecha",-1.08,16),("M","jpcardona_Derecha",1.12,-16)): s.act(kit,wait(kit,nm,(x*1.08,12.3),yaw=yw,amp=.14,ph=x),look=lambda p: (V(0,.6+1.5*float(ss((p-tb)/.25))*(1-float(ss((p-tb-.7)/.6))),10.9),.85),face=lambda p:[.55*float(ss((p-tb)/.15)),.45,1])
        shot(s,[(0,0,0,190,8,6.4),(tb,0,0,183,7,6.7),(L,0,0,174,8,7.2)],a=[0,0,10.75]); s.o('tag',txt="Nossos desejos",t0=.08,t1=tb-.12); return s.o('tag',txt="Bolas novas",n=1,t0=tb+.05)
    if i==2: # saque que cai dentro
        s=Scene(L,W=Clock([(0,1.)],p0=-.78)); luzes(s,z=-18.7); luzes(s,z=-18.7) if 0 else None; _,m,B=servo(s,"M","jarua_Servicio",2,(.9,11.75),tgt=(-2.3,-5.5),T=.60); s.ball(B); contact(s,0,B.c); s.act("F",wait("F","mrios_Derecha",(-2.6,-12.2),side=-1),look=lambda p:(B(p),.8)); T=B.B0.E[2][0]; tl=s.t(T); tac(s,[(0,2.7,3.7,19.4,.0,45),(L,2.0,4.3,19.0,-.4,43)],11.75); trail(s,B.B0,0,T,s.t(0)+.03,.5,LIME,r=.034); s.f('zone',x=-2.06,z=-4.8,w=4.0,d=3.1,c=LIME,t0=.12,hit=tl); bnc(s,T,B.B0.E[2][1],r=1.0); s.o('tag',txt="Zero dupla falta",n=2); s.o('mark',ok=1,x=840,y=470,t0=tl+.12,r=80); return s
    if i==3: # troca de bolas entre os dois
        tc=.40; s=Scene(L,W=Clock([(0,1.)],p0=-tc)); luzes(s,z=-18.7); _,m,B=drive(s,"F","mrios_Derecha",4,(.4,11.9),tgt=(-1.2,-9.2),T=1.0,g=11.,clr=.5); m2=hit("M","jgacosta_Derecha",4,(-.9,-12.6),-1,off=-(B.T+.55)); c2=racketpt(m2,"M",B.T+.55); B.E=B.E[:4]; B.G=B.G[:4]; B.fly(.55,c2,9.8); B.fly(1.4,V(1.2,.04,9.5),11.); s.act("M",m2,look=lambda p:(B(p),.8),face=lambda p:hitface(p,B.T+.55)); s.ball(B); contact(s,0,B.c); s.snd('pock',s.t(B.T+.55),.9); bnc(s,B.T,B.E[3][1]); tac(s,[(0,-1.9,3.7,19.4,.75,48),(L,-1.1,4.5,19.9,.5,47)],12.0); s.o('tag',txt="Mais horas em quadra",n=3); [s.o('big',txt=x,t0=a,t1=b,y=560,s=200) for x,a,b in(("+1 h",.30,.74),("+2 h",.84,1.28),("+3 h",1.38,99))]; return s
    if i==4: # obrigado: os dois acenam
        s=Scene(L); luzes(s); s.f('tree',x=-.08,z=12.7,s=.90); s.raw=[("F",waver("F",(-.98,11.3),yaw=8,t0=.35)),("M",waver("M",(.80,11.3),yaw=-8,t0=.62))]; s.f('conf',x=0,z=11.0,t0=-2.0,sp=4.2,r=2.4,n=150,cols=GOLD); shot(s,[(0,.12,0,190,5,6.7),(L,.12,0,172,4,6.2)],a=[0,0,11.5]); s.k['shade']=600; return s.o('title',lines=["*Obrigado!*"],y=350,size=132)
    s=Scene(L); luzes(s); s.f('tree',x=1.75,z=13.4,s=1.0); duo(s,11.5); shot(s,[(0,.05,0,170,5,5.2),(L,.05,0,190,5,4.8)],a=[0,0,11.5]); s.k['shade']=580; s.o('chip',txt="Comente aqui!",x=540,y=560,t0=X.w(5,'2027'),s=52); return s.o('title',lines=["Seu desejo","*para 2027?*"],y=330,size=104)
