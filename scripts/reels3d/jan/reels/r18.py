from stage import *
END=["Pés, quadril, ombro,","*raquete!*"]
CAPA=dict(t=1.15,dy=150,over="BEACH TENNIS · TÉCNICA",titulo=["A FORÇA VEM","*DO QUADRIL*"],chip="não é do braço")
NM,K="jduribe_Remate",3
def sm(s,kit="Mb",pos=(0,4.4),nm=NM,k=K): _,m,B=drive(s,kit,nm,k,pos,kind='sm',tgt=(1.6,-6.6),T=.48); s.ball(B); return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.75,.30,.12,.6)); m,B=sm(s); contact(s,0,B.c,1.2); shot(s,[(0,0,0,66,5,6.0),(1.7,0,0,84,3,5.8),(L,0,0,104,4,5.6)],a=[0,0,4.4]); s.k['shade']=600; s.o('title',lines=["A força não vem","*do braço!*"],y=330,size=96); return s
    if i==1:
        s=Scene(L,'bea',W=Clock([(0,.12)],p0=-.52)); m,B=sm(s); s.orbit([(0,0,.95,0,72,8,5.3,42),(L,0,.88,0,92,10,4.8,42)],a=[0,0,4.5]); s.k['det']=.4; [s.f('glow',a=a,t0=X.w(1,'pés')+q*.12,t1=L,c=ORG,r=.13) for q,a in enumerate(('foot','footL'))]; s.o('tag',txt="Pés firmes",n=1); return s.o('call',a='footL',txt="A base",t0=X.w(1,'firmes'),dx=-150,dy=-330)
    if i==2:
        s=Scene(L,'bea',W=through([(0,-.52),(X.w(2,'gira'),-.40),(X.w(2,'gira')+1.1,-.17),(L,-.13)])); m,B=sm(s); shot(s,[(0,0,0,112,20,4.8),(L,0,0,84,24,4.6)],a=[0,0,4.4]); s.f('glow',a='hip',t0=X.w(2,'quadril'),t1=L,c=ORG,r=.17); s.f('spin',a='hip',t0=X.w(2,'gira')-.1,t1=L,c=ORG,r=.50,a0=-60,sw=240,w=.024,dy=.02); s.f('line',a='hip',b='chest',t0=X.w(2,'puxa'),c=ORG,r=.024); return s.o('tag',txt="O quadril gira",n=2)
    if i==3:
        s=Scene(L,'bea',W=through([(0,-.17),(X.w(3,'braço')-.2,-.085),(X.w(3,'acelera')+.15,0),(X.w(3,'acelera')+.6,.10),(L,.55)])); m,B=sm(s); contact(s,0,B.c,1.3); shot(s,[(0,0,0,84,3,5.6),(L,0,0,104,4,5.4)],a=[0,0,4.4]); s.f('glow',a='shoulder',t0=X.w(3,'ombro'),t1=X.w(3,'braço')+.3,c=ORG,r=.13); s.f('line',a='shoulder',b='hand',t0=X.w(3,'braço'),t1=X.w(3,'acelera')+.4,c=ORG,r=.022); s.f('glow',a='face',t0=X.w(3,'acelera')-.3,t1=X.w(3,'acelera')+.45,c=ORG,r=.17); return s.o('tag',txt="Ombro, braço, raquete",n=3)
    s=Scene(L,'bea',W=slowat(1.35,.32,.12,.6)); m,B=sm(s,"Fb",nm="lvargas_Remate",k=2); contact(s,0,B.c,1.3); shot(s,[(0,0,0,56,5,6.0),(L,0,0,100,4,5.6)],a=[0,0,4.4]); w=[X.w(4,'nessa'),X.w(4,'você'),X.w(4,'forte'),X.w(4,'menos')]; s.o('list',it=[[t,x] for t,x in zip(("Pés","Quadril","Ombro","Raquete"),w)],y=262,dy=92,s=38); return s
