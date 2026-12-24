from stage import *
END=["Mão leve,","*bola morta!*"]
CAPA=dict(t=1.6,over="BEACH TENNIS · TOQUE",titulo=["MÃO LEVE:","*A BOLA MORRE*"],chip="como amortecer a bola forte")
def soft(s,kit="Fb",nm="lvargas_VReves",k=1,pos=(0,3.0),tgt=(-.6,-1.1),T=.92,src=(.5,2.35,-4.2),Ti=.40,hitter=False,clr=.16,rec=.10,**o):
    """voleio amortecido: raquete recua um pouco no contato e a bola cai perto da rede"""
    m=hit(kit,nm,k,pos,1,0); g=m.f; q=lambda p: p if p<-.05 else -.05+(p+.05)*.35 if p<.45 else .125+(p-.45); m=M(lambda p:g(q(p)),m.B,m.lh,m.lamax,m.m); m=shift(m,lambda p:(0,rec*env01(p,-.02,.18,.14))); c=racketpt(m,kit,0); B=Ball('bea')
    if hitter: mm=hit("My","jduribe_Remate",3,(.4,-5.0),-1); c0=racketpt(mm,"My",0)
    else: c0=V(*src)
    Ti=tfit(c0,c,Ti,4.,'bea',.10); B.add(-Ti-1.4,V(c0[0]+.4,1.4,3.4)); B.add(-Ti,c0,9.8); B.add(0,c,4.); T=tfit(c,V(tgt[0],.04,tgt[1]),T,9.8,'bea',clr); B.fly(T,V(tgt[0],.04,tgt[1]),9.8); B.add(T+9,B.E[-1][1],0); B.c=c; B.T=T; B.Ti=Ti; B.check("toque"); s.act(kit,m,face=lambda p:[.1,-.2*env01(p,-.3,.4),1],**o)
    if hitter: s.act("My",fmap(mm,lambda p:p+Ti),face=lambda p:hitface(p+Ti)); s.snd('pock',s.t(-Ti),1.3); s.f('burst',p=np.round(c0,3).tolist(),t0=s.t(-Ti),s=1.2)
    s.ball(B); t=s.t(0); s.snd('pock',t,.7); s.snd('sand',s.t(T),1.); s.f('sand',t0=s.t(T),p=[tgt[0],0,tgt[1]],n=14,s=.03,up=.6); return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.75,.45,.12,1.0)); m,B=soft(s,hitter=True); tac(s,[(0,1.6,3.0,9.4,.2,50),(L,.6,3.6,9.8,0,50)],3.2); s.k['shade']=580; return s.o('title',lines=["Bola forte?","*Mão leve!*"],y=330,size=108)
    if i==1:
        s=Scene(L,'bea',W=freeze(1.45,-.01,1.8)); m,B=soft(s); c=B.c; s.orbit([(0,0,1.10,0,292,7,4.7,42),(1.4,0,1.15,0,268,6,3.7,40),(L,0,1.15,0,254,6,3.4,40)],a=[float(c[0]*.5),0,3.0]); s.f('glow',a='hand',t0=X.w(1,'afrouxe'),t1=L,c=ORG,r=.10); s.o('tag',txt="Afrouxe a mão",n=1); return s.o('call',a='hand',txt="Pegada solta",t0=X.w(1,'hora'),dx=130,dy=300)
    if i==2:
        s=Scene(L,'bea',W=slowat(1.35,.09,.05,2.2)); m,B=soft(s,rec=.22); c=B.c; s.orbit([(0,0,1.1,0,286,7,4.7,42),(1.3,0,1.12,0,272,6,4.0,40),(L,0,1.12,0,262,6,3.7,40)],a=[float(c[0]*.5),0,3.0]); s.f('arc',p=[[float(c[0]+.18),float(c[1]+.22),float(c[2]-.30+q*.026)] for q in range(26)],t0=X.w(2,'recuar')-.1,d=.6,c=ORG,r=.018); s.o('tag',txt="Deixe a raquete recuar",n=2); return s.o('call',a='face',txt="Como pegar a bola",t0=X.w(2,'pegasse'),dx=-60,dy=330)
    if i==3:
        s=Scene(L,'bea',W=slowat(1.25,.40,.10,2.2)); m,B=soft(s,pos=(.3,3.0),tgt=(-.8,-1.0),T=1.0,clr=.25); s.act("My",wait("My","jpcardona_VDerecha",(1.8,-5.6),side=-1),look=lambda p:(B(p),.7)); s.act("Fy",wait("Fy","mrios_VDerecha",(-1.7,-5.8),side=-1,ph=1.),look=lambda p:(B(p),.7)); tac(s,[(0,2.0,3.8,10.6,.3,50),(L,1.2,4.8,10.6,-.1,50)],3.2); s.f('zone',x=-.8,z=-1.15,w=2.0,d=1.4,c=ORG,shape='o',t0=.3,hit=s.t(B.T)); trail(s,B,0,B.T,s.t(0)+.05,.7,ORG,r=.026,dash=1); s.o('tag',txt="Abra a face",n=3); return s.o('call',a=[-.8,.05,-1.15],txt="Morre na rede",t0=X.w(3,'morre'),dx=-60,dy=-360)
    s=Scene(L,'bea',W=slowat(1.15,.42,.10,1.4)); m,B=soft(s,"Mb",nm="jarua_VReves",k=3,pos=(0,3.0),tgt=(.7,-1.0),T=.95); s.act("Fy",shift(wait("Fy","mrios_VDerecha",(.9,-5.6),side=-1),lambda p:(0,1.3*float(ss((p-.35)/.9)))),look=lambda p:(B(p),.7)); shot(s,[(0,-.1,-.6,40,9,6.2),(L,0,-.7,20,9,6.0)],a=[0,0,3.0]); s.k['shade']=560; return s.o('title',lines=["Eles esperam pancada.","*Surpreenda!*"],y=330,size=88)
