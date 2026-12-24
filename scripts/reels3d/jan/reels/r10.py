from stage import *
END=["Raquete alta,","*punho firme!*"]
CAPA=dict(t=1.5,over="BEACH TENNIS · REDE",titulo=["BLOQUEIO:","*PARE O ATAQUE*"],chip="3 passos na rede")
def atk(s,kit="Mb",name="jpcardona_VReves",k=4,pos=(0,3.0),T=.55,tgt=(-1.2,-4.8),src=(.3,2.55,-4.2),Ti=.36,ax=.3,hitter=True,clr=.14,**o):
    """smash do adversário (My) e bloqueio na rede"""
    m=hit(kit,name,k,pos,1,0); c=racketpt(m,kit,0); B=Ball('bea'); mm=hit("My","jduribe_Remate",3,(ax,-4.4),-1); c0=racketpt(mm,"My",0) if hitter else V(*src); Ti=tfit(c0,c,Ti,4.,'bea',.10); B.add(-Ti-1.55,V(c0[0]+.4,1.3,3.6)); B.add(-Ti,c0,9.8); B.add(0,c,4.); T=tfit(c,V(tgt[0],.04,tgt[1]),T,9.8,'bea',clr); B.fly(T,V(tgt[0],.04,tgt[1]),9.8); B.add(T+9,B.E[-1][1],0); B.c=c; B.T=T; B.Ti=Ti; B.check("bloqueio"); s.act(kit,m,face=lambda p:hitface(p),**o)
    if hitter: s.act("My",fmap(mm,lambda p:p+Ti),face=lambda p:hitface(p+Ti)); s.snd('pock',s.t(-Ti),1.2); s.f('burst',p=np.round(c0,3).tolist(),t0=s.t(-Ti),s=1.1)
    s.ball(B); return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.95,.35,.14,.5)); m,B=atk(s,name="lvargas_VDerecha",kit="Fb",k=1); contact(s,0,B.c,1.2); tact(s,[(0,1.5,2.6,9.0,.2,-1.2,50),(1.9,.9,2.5,8.4,.1,-.8,50),(L,-.6,2.5,8.4,0,-.8,50)]); s.k['shade']=600; return s.o('title',lines=["Eles vão atacar?","*Bloqueie!*"],y=330,size=96)
    if i==1:
        s=Scene(L,'bea'); s.act("Fb",wait("Fb","lvargas_VDerecha",(0,3.0),amp=.10),post=lambda p,o:up2(o,.72)); shot(s,[(0,0,0,64,6,5.0),(L,0,0,92,5,4.6)],a=[0,0,3.0]); s.f('glow',a='face',t0=X.w(1,'raquete'),t1=L,c=ORG,r=.20); s.f('line',a=[0,1.70,.1],b=[0,1.70,3.4],t0=X.w(1,'alta'),c='#FFFFFF',r=.013,dash=1); s.o('tag',txt="Raquete alta",n=1); return s.o('call',a='face',txt="Na frente do corpo",t0=X.w(1,'frente'),dx=60,dy=330)
    if i==2:
        s=Scene(L,'bea',W=freeze(1.55,0,2.4)); m,B=atk(s,hitter=False,src=(.3,2.4,-3.6)); contact(s,0,B.c,1.1); shot(s,[(0,0,0,56,6,5.0),(1.5,0,0,76,5,4.6),(L,0,0,98,4,4.3)],a=[0,0,3.0]); s.f('glow',a='hand',t0=X.w(2,'punho'),t1=L,c=ORG,r=.11); s.o('tag',txt="Punho firme",n=2); s.o('call',a='hand',txt="Sem balanço",t0=X.w(2,'balanço'),dx=-60,dy=300); return trail(s,B,-B.Ti,0,X.w(2,'força'),.5,WHT,r=.024) or s
    if i==3:
        s=Scene(L,'bea',W=slowat(1.55,.40,.12,1.4)); m,B=atk(s,pos=(.3,3.0),tgt=(-2.4,-4.6),ax=.9); contact(s,0,B.c,1.1); s.act("Fy",wait("Fy","mrios_VDerecha",(2.6,-5.0),side=-1),look=lambda p:(B(p),.7)); tact(s,[(0,1.6,4.4,12.0,.0,-.6,52),(L,.6,5.0,11.6,-.6,-1.6,52)]); s.f('zone',x=-2.3,z=-4.7,w=2.3,d=2.6,c=ORG,t0=X.w(3,'espaço')-.35); trail(s,B,0,B.T,s.t(0)+.1,.6,ORG,r=.026,dash=1); s.o('tag',txt="Mire no vazio",n=3); return s.o('call',a=[-2.3,.05,-4.7],txt="Espaço vazio",t0=X.w(3,'vazio'),dx=60,dy=-230)
    s=Scene(L,'bea',W=slowat(1.75,.35,.12,.5)); m,B=atk(s,pos=(0,3.0),tgt=(-1.6,-5.2),ax=.5); contact(s,0,B.c,1.3); shot(s,[(0,.1,0,34,8,6.4),(1.7,.05,-.2,18,7,6.0),(L,.1,-.2,-4,7,6.0)],a=[0,0,3.0]); s.k['shade']=560; return s.o('title',lines=["O ataque deles","*vira ponto seu!*"],y=330,size=92)
