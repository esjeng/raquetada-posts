from stage import *
END=["Largo, curto,","*firme!*"]
CAPA=dict(t=2.5,dy=120,over="TÊNIS · MOVIMENTAÇÃO",titulo=["PASSOS DE","*AJUSTE*"],chip="os pés antes do golpe")
def runhit(kit,name,k,xh,zh=11.8,ph=0.,lead=.52,kv=.95,t1=3.2,x0=None):
    """corre de lado até a bola e bate; troca corrida -> golpe com passos da própria captura"""
    h=hit(kit,name,k,(xh,zh),1,hold=True,pre=(1.0,.62)); q=h.f(-lead)["root"]; r=run(kit,ph-lead,(float(q[0]),float(q[2])),head=90. if x0 is None or x0<xh else -90.,k=kv,t1=t1); return seq([(-9,r),(ph-lead,fmap(h,lambda p:p-ph))],w=.34),h
def scene(X,i,L):
    if i==0: # chega travado, longe da bola
        s=Scene(L,W=slowat(1.55,.40,.12,.5)); _,m,B=drive(s,"M","jpcardona_Derecha",5,(0,11.7),tgt=(-4.9,-3.0),T=1.15,g=9.8,clr=.1); s.ball(B); contact(s,0,B.c,.9); shot(s,[(0,.2,0,210,7,5.7),(1.5,.25,0,184,5,5.2),(L,.15,0,162,6,5.2)],a=[0,0,11.7]); s.k['shade']=580; s.f('glow',a='foot',t0=X.w(0,'dos'),t1=L,c=RED,r=.15); s.f('glow',a='footL',t0=X.w(0,'dos')+.1,t1=L,c=RED,r=.15); return s.o('title',lines=["Errou a fácil?","*Olhe seus pés!*"],y=330,size=96)
    if i==1:
        s=Scene(L,W=Clock([(0,1.)],p0=-L+.05)); m,h=runhit("F","mrios_Derecha",4,2.2,lead=.30,kv=1.0); s.act("F",m); s.orbit([(0,.45,1.05,0,150,5,5.6,42),(L,.35,1.05,0,122,5,5.4,42)],a=0,sg=.22); s.o('tag',txt="Passos largos",n=1); [s.snd('step',.18+q*.30,.9) for q in range(int(L/.30))]; return s
    if i==2:
        s=Scene(L); c=shuffle("F",0.,(0,11.7),yaw=0.,k=1.12,t0=.55); s.act("F",c,look=lambda p:(V(1.2,1.0,4.5),.7)); s.orbit([(0,0,1.00,0,166,8,5.5,42),(L,0,.98,0,190,9,5.1,42)],a=0,sg=.35); s.k['det']=.25; s.o('tag',txt="Passos curtos",n=2); [s.f('glow',a=a,t0=X.w(2,'curtos')+q*.1,t1=L,c=LIME,r=.12) for q,a in enumerate(('foot','footL'))]; [s.snd('squeak',t,.6) for t in(.75,1.7,2.6)]; return s.o('chip',txt="Acertam a distância",x=540,y=420,t0=X.w(2,'distância')-.5,s=46)
    if i==3:
        s=Scene(L,W=freeze(1.45,-.005,1.9)); _,m,B=drive(s,"F","mrios_Derecha",4,(0,11.7),tgt=(-2.0,-9.8)); s.ball(B); contact(s,0,B.c); shot(s,[(0,.2,0,206,6,5.3),(1.4,.2,0,186,5,4.9),(L,.15,0,172,6,4.7)],a=[0,0,11.7]); f=make(m,"F")(-.005); a,b=f["anL"],f["anR"]; s.f('dim2',a=[float(a[0]),.02,float(a[2])],b=[float(b[0]),.02,float(b[2])],t0=X.w(3,'base'),c=LIME); s.o('tag',txt="Base larga e firme",n=3); return s.o('mark',ok=1,x=880,y=470,t0=X.w(3,'firme'),r=66)
    s=Scene(L,W=slowat(1.95,.34,.12,.6)); m,h=runhit("M","jpcardona_Derecha",3,1.6,lead=.52,kv=.95,t1=3.0); c=racketpt(h,"M",0); B=Ball('ten'); B.add(-1.4,V(2.6,1.1,-10.5)); B.add(-.42,V(c[0]-.2,.04,c[2]-3.2),11.); B.add(0,c); B.fly(1.0,V(-2.2,.04,-9.8),12.5); B.bounce(None); s.act("M",m,face=lambda p:hitface(p)); s.ball(B); contact(s,0,c,1.2); s.orbit([(0,.3,1.2,0,196,6,6.2,42),(1.9,.2,1.15,0,182,5,5.4,42),(L,.1,1.15,0,164,6,5.2,42)],a=0,sg=.3); w=[X.w(4,'largo'),X.w(4,'curto'),X.w(4,'firme')]; return s.o('list',it=[[t,x] for t,x in zip(("Largo","Curto","Firme"),w)],y=290,dy=112,s=48)
