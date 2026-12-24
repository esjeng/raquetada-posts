from stage import *
END=["Bola no corpo?","*Bloqueie e saia!*"]
CAPA=dict(t=1.2,over="BEACH TENNIS · DEFESA",titulo=["BOLA NO","*CORPO?*"],chip="saia do aperto")
def body(s,kit="Mb",name="jpcardona_VReves",k=4,pos=(0,4.6),T=.62,tgt=(.9,-3.4),src=(-.4,2.3,-3.6),Ti=.42,**o):
    """ataque vem no peito; bloqueio curto de backhand"""
    m=hit(kit,name,k,pos,1,0); c=racketpt(m,kit,0); B=Ball('bea'); B.add(-Ti,V(*src)); B.add(0,c,3.); T=tfit(c,V(tgt[0],.04,tgt[1]),T,9.8,'bea',.14); B.fly(T,V(tgt[0],.04,tgt[1]),9.8); B.add(T+9,B.E[-1][1],0); B.c=c; B.T=T; B.check("bloqueio"); s.act(kit,m,face=lambda p:hitface(p),**o); s.ball(B,vis=[max(0,s.t(-Ti)-.0),99]); return m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(1.5,.25,.14,.6)); m,B=body(s,src=(-.3,2.4,-4.6),Ti=.50); contact(s,0,B.c); s.act("My",hit("My","jduribe_Remate",3,(-.3,-4.4),-1),face=smile); shot(s,[(0,.1,-.2,28,9,6.6),(1.45,.1,-.4,14,8,5.8),(L,.1,-.3,-14,8,5.6)],a=[0,0,4.6]); s.k['shade']=600; return s.o('title',lines=["Bola no corpo?","*Saia do aperto!*"],y=330,size=96)
    if i==1:
        s=Scene(L,'bea'); s.act("Mb",wait("Mb","jpcardona_VDerecha",(0,4.6),amp=.10),post=lambda p,o:up2(o,.55)); shot(s,[(0,0,0,118,6,5.0),(L,0,0,146,5,4.6)],a=[0,0,4.6]); s.o('tag',txt="Raquete no peito",n=1); s.f('glow',a='face',t0=X.w(1,'raquete'),t1=L,c=ORG,r=.20); return s.o('call',a='face',txt="Sempre à frente",t0=X.w(1,'frente'),dx=90,dy=300)
    if i==2:
        s=Scene(L,'bea',W=freeze(1.55,-.01,2.0)); m,B=body(s); contact(s,0,B.c); shot(s,[(0,0,0,112,5,4.9),(1.5,0,0,138,5,4.6),(L,0,0,156,5,4.4)],a=[0,0,4.6]); s.o('tag',txt="Defenda de backhand",n=2); s.f('wall',x=0,z=4.6-.52,w=.95,h=1.75,ry=0,t0=X.w(2,'cobre'),c=ORG,op=.34); return s.o('call',a=[-.40,1.3,4.08],txt="Cobre o|corpo quase todo",t0=X.w(2,'corpo'),dx=150,dy=470)
    if i==3:
        t1=X.w(3,'sem')-.10; b=Scene(t1,'bea',W=slowat(.78,.30,.1,.5)); m,B=body(b,pos=(0,4.8)); contact(b,0,B.c); shot(b,[(0,0,0,84,5,4.8),(t1,0,0,100,5,4.6)],a=[0,0,4.8]); b.o('tag',txt="Só bloqueie",n=3); b.o('mark',ok=1,x=820,y=520,t0=.72); a=Scene(L-t1,'bea',W=slowat(.86,.30,.2,.35)); m,B=drive(a,"Mb","jpcardona_Derecha",3,(0,4.8),kind='vol',tgt=(3.6,-9.6),T=.55,clr=.1)[1:]; a.ball(B); shot(a,[(0,0,0,68,6,5.2),(L-t1,0,0,84,5,4.9)],a=0,sg=.30); a.o('tag',txt="Balanço grande",bc=RED); a.o('mark',ok=0,x=820,y=520,t0=.62); return [b,a]
    s=Scene(L,'bea',W=slowat(1.05,.42,.10,1.2)); m,B=body(s,pos=(.8,5.0),tgt=(1.7,-2.6),src=(1.7,2.25,-2.8),Ti=.50,T=.7); contact(s,0,B.c); s.act("Fb",wait("Fb","mrios_VDerecha",(-1.9,4.8)),look=lambda p:(B(p),.7)); s.act("My",wait("My","jpcardona_VDerecha",(1.7,-2.7),side=-1),look=lambda p:(B(p),.7)); s.act("Fy",wait("Fy","mrios_VDerecha",(-1.7,-2.7),side=-1,ph=1.),look=lambda p:(B(p),.7)); tact(s,[(0,1.4,4.4,13.2,.6,.6,52),(L,.9,4.9,12.6,.7,-.2,52)]); s.f('zone',x=1.7,z=-2.7,w=1.5,d=1.2,c=ORG,shape='o',t0=X.w(4,'baixo')); trail(s,B,0,B.T,X.w(4,'pés')-.25,.6,ORG,r=.026,dash=1); s.o('tag',txt="Devolva nos pés",bc=ORG); return s
