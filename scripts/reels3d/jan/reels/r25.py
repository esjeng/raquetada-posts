from stage import *
END=["Bate-pronto é","*tempo de bola!*"]
CAPA=dict(t=2.2,over="TÊNIS · TÉCNICA",titulo=["O TAL DO","*BATE-PRONTO*"],chip="bola nos pés? resolva assim")
NM,K="adorozco_VReves",3
def bp(s,kit="M",nm=NM,k=K,pos=(0,7.2),low=.03,fwd=.0,tgt=(-1.4,-8.6),T=1.15,g=9.2,**o):
    """bate-pronto: contato baixo, logo depois do quique"""
    m=post(hit(kit,nm,k,pos,1,0),lambda p,q: crouch(q,low*env01(p,-.75,.55,.45))); c=racketpt(m,kit,0); B=Ball('ten'); b0=V(c[0]-.04,.04,c[2]-.62); B.add(-.95,V(c[0]-.7,1.9,-3.6)); B.add(-.085,b0,8.); B.add(0,c,4.); T=tfit(c,V(tgt[0],.04,tgt[1]),T,g,'ten',.25); B.fly(T,V(tgt[0],.04,tgt[1]),g); B.bounce(None,k=.75,e=.6); B.c=c; B.T=T; B.b0=b0; B.check("bate-pronto"); s.act(kit,m,face=lambda p:hitface(p),**o); s.ball(B); s.snd('bounce',s.t(-.085),1.); s.f('ring',p=[float(b0[0]),0,float(b0[2])],t0=s.t(-.085),d=.5,r=.5,c=LIME); return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.75,.30,.14,.6)); m,B=bp(s); contact(s,0,B.c,1.1); shot(s,[(0,-.1,-.1,300,8,5.7),(1.7,-.1,-.2,276,6,5.2),(L,-.1,-.2,256,6,5.1)],a=[0,0,7.2]); s.k['shade']=580; return s.o('title',lines=["Bola nos pés?","*Bate-pronto!*"],y=330,size=104)
    if i==1:
        s=Scene(L,W=freeze(1.45,-.03,2.0)); m,B=bp(s); shot(s,[(0,-.1,0,288,7,5.2),(1.4,-.05,0,270,5,4.7),(L,-.05,0,254,5,4.5)],a=[0,0,7.2]); [s.f('glow',a=a,t0=X.w(1,'joelhos')+q*.12,t1=L,c=LIME,r=.13) for q,a in enumerate(('knee','kneeL'))]; s.f('line',a='hip',b='chest',t0=X.w(1,'costas')-.1,c=LIME,r=.024); s.o('tag',txt="Desça com os joelhos",n=1); return s.o('call',a='chest',txt="Costas firmes",t0=X.w(1,'costas'),dx=-190,dy=-300)
    if i==2:
        s=Scene(L,W=slowat(1.35,.03,.05,2.2,p=-.03)); m,B=bp(s); c=B.c; shot(s,[(0,-.1,-.2,294,9,5.2),(1.3,-.1,-.42,276,8,4.5),(L,-.1,-.45,262,8,4.3)],a=[0,0,7.2]); s.f('glow',a='face',t0=X.w(2,'raquete'),t1=L,c=LIME,r=.20); s.o('tag',txt="Raquete perto do chão",n=2); return s.o('call',a='face',txt="Sem puxar para trás",t0=X.w(2,'puxar')-.2,dx=60,dy=-380)
    if i==3:
        s=Scene(L,W=through([(0,-.60),(X.w(3,'logo'),-.150),(X.w(3,'quique')-.10,-.088),(X.w(3,'quique')+.42,-.006),(X.w(3,'acompanhe')+.05,.022),(X.w(3,'frente')+.2,.24),(L,.42)])); m,B=bp(s); c=B.c; s.f('burst',p=np.round(c,3).tolist(),t0=s.t(0),s=1.); s.snd('pock',s.t(0),1.4); shot(s,[(0,-.1,-.62,288,9,5.7),(L*.55,-.1,-.62,274,8,5.0),(L,-.1,-.55,260,7,5.3)],a=[0,0,7.2]); s.o('call',a=[float(B.b0[0]),.05,float(B.b0[2])],txt="Quique",t0=s.t(-.088),t1=X.w(3,'acompanhe')+.1,dx=-70,dy=-400); f=make(m,"M"); s.f('arc',p=[np.round(f(p)["rk"]+f(p)["rkd"]*.50,3).tolist() for p in np.linspace(-.02,.30,26)],t0=X.w(3,'acompanhe'),d=.8,c=LIME,r=.020); s.o('tag',txt="Logo depois do quique",n=3); return s
    s=Scene(L,W=slowat(1.0,.42,.12,1.1)); m,B=bp(s,"F",nm="adorozco_VReves",k=8,low=.02,pos=(0,7.0)); contact(s,0,B.c,1.2); shot(s,[(0,-.1,-.3,232,8,5.8),(L,-.15,-.2,206,7,5.5)],a=[0,0,7.0]); s.k['shade']=560; return s.o('title',lines=["Não é força,","*é tempo!*"],y=330,size=108)
