from stage import *
END=["128 sonham,","*16 entram!*"]
CAPA=dict(t=1.6,over="AUSTRALIAN OPEN",titulo=["COMO FUNCIONA O","*QUALIFYING?*"],chip="128 jogadores, 16 vagas")
def g(s,T,win=None,t0=.15,st=.006,**k): return s.f('grid',n=128,cols=8,x=0,z=0,dx=1.0,dz=1.0,r=.21,t0=t0,st=st,T=T,win=win,**k)
def scene(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.75,.32,.10,.5)); _,m,B=servo(s,"M","jduribe_Servicio",2,(.9,11.85),tgt=(-2.4,-5.6)); s.ball(B); contact(s,0,B.c,1.2); s.act("Fx",wait("Fx","mrios_Derecha",(-2.6,-12.2),side=-1),look=lambda p:(B(p),.6)); tac(s,[(0,2.9,2.7,18.4,.1,46),(1.7,2.2,2.7,18.2,-.1,46),(L,1.4,3.3,18.6,-.5,46)],11.95); s.k['shade']=600; return s.o('title',lines=["Qualifying do","*Australian Open*"],y=330,size=92)
    if i==1:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(0,30)),vis=[90,91]); g(s,[],st=.011); s.k['net']=0; s.free([(0,0,9.5,17.5,0,0,3.4,54),(L,0,12,17,0,0,1.75,56)]); [s.snd('tick',.2+q*.13,.5) for q in range(10)]; s.o('big',txt="128",y=440,s=170,sub="jogadores em cada chave",t0=X.w(1,'128')); return s
    if i==2:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(0,30)),vis=[90,91]); T=[(X.w(2,'precisa')-.05,64),(X.w(2,'vencer')+.10,32),(X.w(2,'três')+.12,16)]; g(s,T,t0=-3); s.k['net']=0; s.free([(0,0,12,17,0,0,1.75,56),(L,0,11.4,16.4,0,0,1.8,56)]); [s.snd('boom',q[0],.35) for q in T]; [s.o('chip',txt=t,x=540,y=y,t0=q[0],s=54,c=WHT) for (t,y),q in zip((("1º jogo: 64",280),("2º jogo: 32",384),("3º jogo: 16",488)),T)]; return s
    if i==3:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(0,30)),vis=[90,91]); g(s,[(-2,16)],t0=-3,win=X.w(3,'16')); s.k['net']=0; s.free([(0,0,11.4,16.4,0,0,1.8,56),(L,0,9.6,15.2,0,0,2.2,54)]); s.snd('right',X.w(3,'16'),1.); return s.o('big',txt="16",y=440,s=180,sub="vagas na chave principal",t0=X.w(3,'16'))
    s=Scene(L,W=slowat(1.35,.35,.10,.4)); _,m,B=drive(s,"F","jangel_Derecha",2,(0,11.8),tgt=(-1.8,-9.8)); s.ball(B); contact(s,0,B.c,1.2); shot(s,[(0,.2,0,204,6,5.5),(1.3,.28,0,182,4,5.0),(L,.1,0,158,5,5.0)],a=[0,0,11.8]); s.k['shade']=560; s.f('conf',x=0,z=11.4,t0=-.4,sp=2.6,r=2.4,n=180); return s.o('title',lines=["O caminho","*mais duro!*"],y=330,size=104)
