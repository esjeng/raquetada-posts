from guia import *; from reels import r29
END=["Respire, simplifique,","*bola dentro!*"]
CAPA=dict(t=1.7,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA PRESSÃO,","*UMA SAÍDA*"],chip="qual é a sua?")
TAIL={5:1.75}
TRE,ACE,MED="#D0483E","#7A5AA6","#2F7FD1"; AMA="#FFD166"
def treme(m,a=.035,w=17.):
    """mão e raquete tremem de leve"""
    def f(p,o):
        for k in("rkd","rkn"):
            if k in o: o[k]=nz(np.asarray(o[k])+a*np.array([np.sin(w*p),np.cos(w*1.3*p),np.sin(w*.8*p+1)]))
        return o
    return f
def quique(s,p0,n,vel=1.):
    """quica a bola com a mão antes do saque: n quiques a partir de p0"""
    m=hit("M","jduribe_Servicio",1,(.0,11.6),1,pre=(1.05,.62)); f=make(m,"M"); hp=lambda p:HB(f,99,None)(p); P=[p0+q*.85 for q in range(n)]
    class Q:
        E=[(p0-9,hp(p0-9))]
        def __call__(z,p):
            for t in P:
                if t<=p<t+.78:
                    a,b=hp(t),hp(t+.78); g=V((a[0]+b[0])/2+.02,.034,(a[2]+b[2])/2-.12); u=(p-t)/.36 if p<t+.36 else (p-t-.36)/.42
                    return para(a,g,.36,min(u,1)*.36,6.) if p<t+.36 else para(g,b,.42,min(u,1)*.42,9.8)
            return hp(p)
    bob=lambda p,o: crouch(o,.035*sum(env01(p,t,t+.35,.18) for t in P),.10*sum(env01(p,t,t+.35,.18) for t in P)); s.act("M",m,post=bob,look=lambda p:(Q()(p),.7)); s.ball(Q()); [s.snd('bounce',s.t(t+.36),1.) for t in P if 0<s.t(t+.36)<s.dur]; return m
def scene(X,i,L):
    if i==0: s=r29.scene(X,0,L); s.ov=[]; return s.o('title',lines=["Cada pressão,","*uma saída*"],y=330,size=108)
    if i==1:
        tb=X.w(1,'respire')-.12; a=Scene(tb); m=wait("M","jpcardona_Derecha",(0,11.8),amp=.02); a.act("M",m,post=treme(m),face=lambda p:[.0,-.55,1.05]); a.orbit([(0,0,1.04,0,188,3,2.7,42),(tb,0,1.04,0,180,3,2.2,42)],a=[0,0,11.8]); a.f('halo',p=[.02,1.00,11.42],r=.17,c=RED,t0=.02); a.o('tag',txt="Mão treme",bg=TRE,s=62,t0=.02); [a.snd('tick',q*.09,.5) for q in range(1,10)]
        d=L-tb; b=Scene(d); b.act("F",wait("F","mrios_Derecha",(0,11.8),amp=.10,per=3.4),post=lambda p,o:lean(o,[-.045*np.sin(2*PI*p/3.0),0,0],1.),face=lambda p:[.12*max(0,np.sin(2*PI*p/3.0)),.15,.9]); shot(b,[(0,.3,0,186,5,5.3),(d,.3,0,172,5,4.8)],a=[0,0,11.8]); b.f('glow',a='chest',t0=.10,t1=1.7,c=CYA,r=.20); b.o('tag',txt="Respire fundo",t0=.03,bg=TRE,s=58); b.o('timer',x=868,y=480,r=128,n=25,d=max(1.2,L-X.w(1,'25')-.3),t0=X.w(1,'25')-tb-.30,sub="segundos"); return [a,b]
    if i==2:
        tb=X.w(2,'faça')-.12; tc=X.w(2,'quique')-.42; a=Scene(tb); a.act("F",wait("F","mrios_Derecha",(0,11.6),amp=.05,per=.9),face=lambda p:[-.15,-.5,1.05]); a.f('spin',a='head',ax='y',t0=0,t1=99,c=AMA,r=.27,a0=0,sw=300,w=.022,v=420,dy=.17); a.orbit([(0,0,1.36,0,188,4,3.6,42),(tb,0,1.42,0,178,4,2.9,42)],a=[0,0,11.6]); a.o('tag',txt="Cabeça acelera",bg=ACE,s=56,t0=.03)
        d=tc-tb; b=Scene(d); m=wait("M","jpcardona_Derecha",(0,11.6),amp=.05); f=make(m,"M"); b.act("M",m,look=lambda p:((lambda o:o["rk"]+o["rkd"]*.50)(f(p)),1.),face=lambda p:[.05,.05,.75]); b.orbit([(0,0,1.16,0,206,6,3.6,42),(d,0,1.20,0,196,7,2.9,42)],a=[0,0,11.6]); b.o('tag',txt="Faça a sua rotina",t0=.03,bg=ACE,s=54,t1=X.w(2,'olhe')-tb-.05); b.o('tag',txt="Olhe as cordas",t0=X.w(2,'olhe')-tb+.04,bg=ACE,s=56)
        e=L-tc; c=Scene(e,W=Clock([(0,1.)],p0=-3.2)); quique(c,-3.12,2); shot(c,[(0,0,0,152,6,5.2),(e,0,0,166,5,4.9)],a=[0,0,11.6]); c.o('tag',txt="Quique a bola",t0=.03,bg=ACE,s=58); return [a,b,c]
    if i==3:
        s=Scene(L,W=slowat(1.55,.50,.10,2.0)); _,m,B=drive(s,"F","mrios_Derecha",3,(1.0,11.8),tgt=(-2.8,-9.4),T=1.45,g=11.5,clr=1.0,yaw=8); s.ball(B); contact(s,0,B.c); bnc(s,B.T,B.E[3][1],r=.9); s.act("Mx",wait("Mx","jpcardona_Derecha",(-1.2,-12.2),side=-1),look=lambda p:(B(p),.7)); tac(s,[(0,2.9,3.9,19.8,.7,48),(L,2.0,5.0,20.2,0,48)],11.8); trail(s,B,0,B.T,s.t(0)+.05,1.0,LIME,r=.040); s.f('zone',x=-2.8,z=-9.2,w=2.4,d=3.6,c=LIME,t0=X.w(3,'jogue')-.2,hit=s.t(B.T)); s.o('tag',txt="Medo de errar",bg=MED,s=58,t1=X.w(3,'jogue')-.05); s.o('tag',txt="Alto e cruzado",t0=X.w(3,'jogue')+.03,bg=MED,s=58); s.o('call',a=[-.9,2.0,0],txt="Alto",t0=X.w(3,'alto'),dx=230,dy=-60); return s.o('call',a=[-2.8,.05,-9.2],txt="Cruzado",t0=X.w(3,'cruzado'),dx=-190,dy=130)
    if i==4: s=r29.scene(X,4,L); s.ov=[]; return s.o('title',lines=["Pressão pede","*bola dentro!*"],y=330,size=104)
    return resumo(L,'ten',[("Mão treme","Respire fundo",TRE),("Cabeça acelera","Faça a rotina",ACE),("Medo de errar","Alto e cruzado",MED)],ts=1.3,wk=440,s=46)
