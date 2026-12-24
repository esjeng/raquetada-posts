from stage import *
END=["Centro, margem,","*rotina!*"]
CAPA=dict(t=3.7,dy=80,over="FINAL DO AUSTRALIAN OPEN",titulo=["3 LIÇÕES DOS","*CAMPEÕES*"],chip="leve para o seu jogo")
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.40,.34,.10,.5)); _,m,B=drive(s,"F","mrios_Derecha",3,(0,11.7),tgt=(-1.6,-9.8)); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,.2,0,206,6,5.6),(1.35,.25,0,182,4,5.1),(L,.1,0,156,5,5.0)],a=[0,0,11.7]); s.f('conf',x=0,z=11.2,t0=-2.0,sp=5.5,r=2.6,n=260); s.k['shade']=600; return s.o('title',lines=["3 lições","*dos campeões*"],y=330,size=108)
    if i==1:
        tc=1.05; s=Scene(L,W=Clock([(-9,1.),(tc-.12,1.),(tc,.45),(tc+.12,.45),(tc+.3,1.),(99,1.)])); s.W.p-=s.W(tc); h=hit("M","jpcardona_Derecha",3,(2.35,11.9),1); c=racketpt(h,"M",0); q=h.f(.66)["root"]; w0=shuffle("M",.66,(float(q[0]),float(q[2])),yaw=0.,k=1.05,t0=.95); pe=.66+1.22/1.05; e=w0.f(pe)["root"]; m=seq([(-9,h),(.66,w0),(pe,wait("M","jpcardona_Derecha",(float(e[0]),float(e[2])),amp=.10))],w=.34)
        B=Ball('ten'); B.add(-1.4,V(1.4,1.1,-10.5)); B.add(-.42,V(c[0]-.2,.04,c[2]-3.2),11.); B.add(0,c); B.fly(1.25,V(-2.4,.04,-9.8),11.5); B.bounce(None); B.check('recupera'); s.act("M",m,look=lambda p:(B(p),.6)); s.ball(B); contact(s,0,c); s.act("Fx",wait("Fx","mrios_Derecha",(-1.4,-12.2),side=-1),look=lambda p:(B(p),.7)); tac(s,[(0,2.4,4.2,19.8,1.0,47),(L,1.2,5.4,20.4,.2,47)],11.9); s.f('zone',x=0,z=11.7,w=1.7,d=1.5,c=LIME,t0=X.w(1,'voltam')-.1); s.f('arc',p=[[2.35-.092*q,.05,12.45] for q in range(24)],t0=X.w(1,'voltam'),d=.7,c=LIME,r=.030); [s.snd('squeak',s.t(p),.6) for p in(.9,1.3,1.7)]; s.o('tag',txt="Volte para o centro",n=1); return s
    if i==2:
        s=Scene(L,W=slowat(1.15,.60,.10,3.0)); _,m,B=drive(s,"F","mrios_Derecha",4,(.6,11.8),tgt=(-1.8,-10.0),T=1.35,g=14.5,clr=1.15); s.ball(B); contact(s,0,B.c); s.act("Mx",wait("Mx","jpcardona_Derecha",(-.8,-12.4),side=-1),look=lambda p:(B(p),.7)); tac(s,[(0,4.2,4.6,21.4,.7,48),(L,4.8,5.4,21.2,.5,48)],12.0); trail(s,B,0,B.T,s.t(0)+.05,1.2,LIME,r=.046); bnc(s,B.T,B.E[3][1],r=1.); u=B.c[2]/(B.c[2]+10.0); n=B(u*B.T); s.f('line',a=[float(n[0]),.93,0],b=[float(n[0]),float(n[1]),0],t0=X.w(2,'acima')-.1,c='#FFFFFF',r=.028); s.o('call',a=[float(n[0]),float(n[1]),0],txt="Margem",t0=X.w(2,'acima'),dx=230,dy=50,c=WHT); return s.o('tag',txt="Bem acima da rede",n=2)
    if i==3: # rotina: quica a bola duas vezes, respira e saca
        tk=L-.72; s=Scene(L,W=Clock([(0,1.)],p0=-tk)); m=hit("M","jduribe_Servicio",1,(.7,11.85),1,pre=(1.05,.62)); f=make(m,"M"); pr=tossof(m,"M"); c=racketpt(m,"M",0); B=Ball('ten'); hp=lambda p:HB(f,99,None)(p); P=[-tk+.10,-tk+.95]
        class Q:
            def __call__(z,p):
                for t in P:
                    if t<=p<t+.78:
                        a,b=hp(t),hp(t+.78); g=V((a[0]+b[0])/2+.02,.034,(a[2]+b[2])/2-.12); u=(p-t)/.36 if p<t+.36 else (p-t-.36)/.42
                        return para(a,g,.36,min(u,1)*.36,6.) if p<t+.36 else para(g,b,.42,min(u,1)*.42,9.8)
                return hb(p)
        B.add(pr,hp(pr)); B.add(0,c); B.fly(tfit(c,V(-2.4,.04,-5.6),.55,11.5,'ten',.14),V(-2.4,.04,-5.6),11.5); hb=HB(f,pr,B); bob=lambda p,o: crouch(o,.035*sum(env01(p,t,t+.35,.18) for t in P),.10*sum(env01(p,t,t+.35,.18) for t in P)); s.act("M",m,post=bob); s.ball(Q()); [s.snd('bounce',s.t(t+.36),.9) for t in P]; contact(s,0,c); shot(s,[(0,.05,0,150,6,5.6),(L-1.4,.05,0,166,5,5.4),(L,0,0,176,3,6.1)],a=[.7,0,11.85]); s.o('tag',txt="A mesma rotina",n=3); tg,tp=X.w(3,'ganhando')-.1,X.w(3,'perdendo')-.05; s.o('score',pa="40",pb="0",la="ELE",lb="RIVAL",t0=tg,t1=tp-.12,y=480); return s.o('score',pa="0",pb="40",la="ELE",lb="RIVAL",t0=tp,y=480)
    s=Scene(L); duo(s,11.6); s.f('conf',x=0,z=11.2,t0=-2.6,sp=3.6,r=2.6,n=220); shot(s,[(0,0,0,194,5,5.3),(L,0,0,172,5,4.9)],a=[0,0,11.6]); s.k['shade']=560; s.o('chip',txt="Comente aqui!",x=540,y=560,t0=X.w(4,'campeão'),s=52); return s.o('title',lines=["Você acertou","*o campeão?*"],y=330,size=104)
