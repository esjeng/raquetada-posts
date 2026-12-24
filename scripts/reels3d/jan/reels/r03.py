from stage import *
END=["Congele a pose,","*solte o saque!*"]
CAPA=dict(t=2.3,over="TÊNIS · SAQUE",titulo=["POSIÇÃO","*DE TROFÉU*"],chip="o segredo do saque")
WIPE=lambda i: i in(1,5)
NM,KK="jarua_Servicio",2; PT=-.335  # instante físico da pose
def pose_scene(L,kit="M",cam=None,rate=.02,p=PT,pos=(0,11.75),name=NM,k=KK):
    s=Scene(L,W=Clock([(0,rate)],p0=p)); _,m,B=servo(s,kit,name,k,pos,tgt=(-2.4,-5.6),face=False); s.ball(B); s.c=B; shot(s,cam,a=[pos[0],0,pos[1]]); return s
def scene(X,i,L):
    if i==0: # entra no movimento e congela
        s=Scene(L,W=Clock([(0,1.),(.98,1.),(1.18,.02),(9,.02)])); s.W.p+=PT-s.W(1.35); _,m,B=servo(s,"M",NM,KK,(0,11.75),tgt=(-2.4,-5.6),face=False); s.ball(B); shot(s,[(0,0,0,214,5,6.4),(1.1,0,0,186,4,6.0),(L,0,0,150,3,5.6)],a=[0,0,11.75]); s.k['shade']=560; s.snd('boom',1.15,.5); s.snd('whoosh',.9,.6); return s.o('title',lines=["O segredo","*do saque*"],y=330,size=104)
    if i==1:
        s=pose_scene(L,cam=[(0,0,0,150,3,5.6),(L,0,0,92,5,5.3)]); s.o('tag',txt="Posição de troféu"); [s.f('glow',a=a,t0=X.w(1,'três')+q*.18,t1=L,c=LIME,r=.13) for q,a in enumerate(('handL','elbow','kneeL'))]; return s
    if i==2:
        s=pose_scene(L,cam=[(0,-.1,0,128,6,5.9),(L,-.1,0,104,4,5.6)]); s.f('line',a='shoulderL',b='handL',t0=X.w(2,'braço'),c=LIME,r=.022); s.f('glow',a='handL',t0=X.w(2,'braço')+.3,t1=L,c=LIME,r=.12); s.o('tag',txt="Braço da bola",n=1); return s.o('call',a='handL',txt="Esticado,|para cima",t0=X.w(2,'esticado'),dx=250,dy=40)
    if i==3:
        s=pose_scene(L,cam=[(0,.1,0,238,6,5.9),(L,.1,0,212,4,5.6)]); s.f('glow',a='elbow',t0=X.w(3,'cotovelo'),t1=L,c=LIME,r=.12); s.f('line',a='shoulder',b='elbow',t0=X.w(3,'cotovelo')-.1,c=LIME,r=.020); s.o('tag',txt="Raquete alta",n=2); s.o('call',a='face',txt="Raquete alta",t0=X.w(3,'raquete'),dx=-150,dy=-110); return s.o('call',a='elbow',txt="Cotovelo na altura|do ombro",t0=X.w(3,'cotovelo'),dx=-120,dy=300)
    if i==4:
        s=pose_scene(L,cam=[(0,0,0,96,4,5.7),(L,0,0,66,8,5.5)]); s.f('glow',a='knee',t0=X.w(4,'joelhos'),t1=L,c=LIME,r=.13); s.f('glow',a='kneeL',t0=X.w(4,'joelhos')+.15,t1=L,c=LIME,r=.13); s.o('tag',txt="Joelhos flexionados",n=3); s.o('call',a='kneeL',txt="A força sobe|do chão",t0=X.w(4,'força'),dx=-250,dy=-150); s.f('arc',p=[[.62,.05+q*.05,11.4] for q in range(28)],t0=X.w(4,'força'),d=.8,c=LIME,r=.024); return s
    s=Scene(L,W=Clock([(0,.10),(.7,.45),(1.0,.9),(1.35,.9),(1.55,.24),(2.2,.24),(2.6,1.)],p0=PT)); _,m,B=servo(s,"M",NM,KK,(0,11.75),tgt=(-2.4,-5.6)); s.ball(B); contact(s,0,B.c,1.3); s.snd('whoosh',max(0,s.t(0)-.45),.7); shot(s,[(0,0,0,150,4,5.9),(s.t(0),0,0,176,2,5.9),(L,0,0,204,4,5.7)],a=[0,0,11.75]); return s.o('tag',txt="Empurre o chão e suba!")
