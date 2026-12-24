from stage import *
END=["Feliz 2027!","*Nos vemos na areia!*"]
CAPA=dict(t=17.3,dy=40,over="BEACH TENNIS · 31 DE DEZEMBRO",titulo=["ÚLTIMO PONTO","*DE 2026*"],chip="Feliz Ano Novo!")
TAIL={3:.42,4:1.35}
FIM_K=dict(sky='noite',branco=1)
FW=lambda t0,sd,s=1.: dict(k='fire',r=.085,L=[[t0+x,px,py,-27-q%3,sz*s,sd+q] for q,(x,px,py,sz) in enumerate([(0,3.6,9.2,4.2),(.38,-4.9,7.2,4.4),(.80,5.4,6.4,3.8),(1.20,-.6,9.4,4.6),(1.65,6.2,10.4,4.0),(2.05,-6.4,9.6,4.2),(2.50,1.8,7.0,4.0)])])
def fogos(s,t0,sd): s.fx.append(FW(t0,sd)); [s.snd('fire',max(0,t0+x-.42),.8) for x in(0,.45,.95,1.5,2.0,2.6) if t0+x-.42<s.dur-.2]; [s.snd('crk',t0+x,.5) for x in(.35,1.1,1.9) if t0+x<s.dur-.2]; return s
def scene(X,i,L):
    s=cena_(X,i,L); s.k['branco']=1
    if i>=3: s.k['sky']='noite'
    return s
def cena_(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.35,.36,.10,.7)); _,m,B=servo(s,"Mb","jduribe_Servicio",1,(.5,8.4),tgt=(-1.2,-6.0),T=.85,g=9.8); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,0,0,30,6,6.8),(1.35,0,0,10,4,6.5),(L,0,0,-12,5,6.4)],a=[.5,0,8.4]); s.k['shade']=600; return s.o('title',lines=["Último ponto","*de 2026!*"],y=330,size=112)
    if i==1:
        s=Scene(L,'bea'); s.raw=[("Fb",waver("Fb",(.78,6.0),yaw=188,t0=.36)),("Mb",waver("Mb",(-.70,6.0),yaw=172,t0=.60))]; shot(s,[(0,-.10,0,12,5,6.3),(L,-.10,0,-10,5,5.8)],a=[0,0,6.0]); s.k['shade']=600; return s.o('title',lines=["*Obrigado!*"],y=350,size=132)
    if i==2:
        s=Scene(L,'bea'); n=int((L-.7)/.66); troca(s,[.75+q*(L-1.0)/max(1,n-1) for q in range(n)]); tact(s,[(0,2.6,4.6,13.2,.4,.7,55),(L,-2.0,5.2,13.2,0,.5,55)]); s.k['shade']=760; return s.o('list',it=[["Mais horas na areia",X.w(2,'horas')-.12],["Mais torneios",X.w(2,'torneios')-.12],["Mais amigos em quadra",X.w(2,'amigos')-.12]],y=290,dy=112,s=48,num=0)
    if i==3: # contagem: um toque por número
        ts=[X.w(3,w)+.06 for w in('cinco','quatro','três','dois','um')]; s=Scene(L,'bea'); troca(s,ts); tact(s,[(0,1.4,3.6,11.8,.35,.5,54),(L,.4,3.2,10.4,.85,.4,53)]); s.k['shade']=640; [s.o('big',txt=str(5-q),t0=a-.15,t1=(ts+[99])[q+1]-.20,y=560,s=330) for q,a in enumerate(ts)]; [s.snd('tick',a,1.3) for a in ts]; return s
    if i==4: # virada: fogos
        s=Scene(L,'bea'); s.raw=[("Fb",waver("Fb",(.80,6.0),yaw=8,t0=.30,fa=(.7,.5,1))),("Mb",waver("Mb",(-.80,6.0),yaw=-8,t0=.52,fa=(.7,.5,1)))] if 0 else [("Fb",waver("Fb",(.80,6.0),yaw=186,t0=.30,fa=(.7,.5,1))),("Mb",waver("Mb",(-.72,6.0),yaw=174,t0=.52,fa=(.7,.5,1)))]; fogos(s,.05,3); s.f('conf',x=0,z=5.8,t0=-.9,sp=2.8,r=2.6,n=230); s.snd('boom',.05,.9); shot(s,[(0,-.05,0,10,2,7.6),(L,-.05,0,-10,1,7.0)],a=[0,0,6.0]); s.k['shade']=420; return s.o('title',lines=["Feliz","*2027!*"],y=330,size=150)
    s=ask(L,'bt',["Sua meta","*para 2027?*"],size=108); fogos(s,.1,8); s.f('conf',x=0,z=5.8,t0=-2.0,sp=3.6,r=2.4,n=150); return s.o('chip',txt="Comente aqui!",x=540,y=560,t0=X.w(5,'2027')-.1,s=52)
