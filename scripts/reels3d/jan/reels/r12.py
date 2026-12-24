from stage import *
END=["Um passo atrás","*salva o ponto!*"]
CAPA=dict(t=3.0,over="BEACH TENNIS · REGRA",titulo=["PÉ NA LINHA:","*PONTO DELES!*"],chip="cuidado com a falta de pé")
NM,K="lvargas_Servicio_21seg",1
def srv(s,z,kit="Fb",tgt=(-1.2,-6.6),x=.6,**o): return servo(s,kit,NM if kit=="Fb" else "jduribe_Servicio",K if kit=="Fb" else 1,(x,z),tgt=tgt,T=.95,g=9.8,**o)
def footz(kit,z): # onde o pé da frente toca no contato
    m=hit(kit,NM if kit=="Fb" else "jduribe_Servicio",K if kit=="Fb" else 1,(.6,z)); o=make(m,kit)(-.06); return min(o["anL"][2],o["anR"][2]),(o["anL"] if o["anL"][2]<o["anR"][2] else o["anR"])
def scene(X,i,L):
    zf,ft=footz("Fb",8.0); zin=8.0+(8.0-zf)-.16  # pé da frente em cima da linha (z=8)
    zok=zin+.62
    if i==0:
        s=Scene(L,'bea',W=slowat(1.65,.38,.10,.5)); _,m,B=srv(s,zin); s.ball(B); contact(s,0,B.c); shot(s,[(0,-.1,0,34,7,6.4),(1.6,-.1,0,16,5,6.2),(L,-.1,0,-8,6,6.2)],a=[.6,0,zin]); s.k['shade']=600; s.o('title',lines=["Bom saque...","*ponto deles?*"],y=330,size=100); s.o('mark',ok=0,x=880,y=720,t0=X.w(0,'deles')-.1,r=66); return s
    if i==1: # perto do pé
        s=Scene(L,'bea',W=Clock([(0,.55),(1.35,.55),(1.6,.05),(9,.03)],p0=-.92)); _,m,B=srv(s,zin); s.ball(B); f=make(m,"Fb"); p=s.W(1.7); o=f(p); a=o["anL"] if o["anL"][2]<o["anR"][2] else o["anR"]; toe=[float(a[0]),.03,8.0]; s.orbit([(0,0,.55,0,66,14,3.0,40),(1.6,0,.34,0,78,16,1.75,40),(L,0,.30,0,92,20,1.55,40)],a=[float(a[0]),0,8.02]); s.f('glow',a=toe,t0=1.65,t1=L,c=RED,r=.13); s.k['det']=.5; s.snd('wrong',1.75,1.); s.f('line',a=[float(a[0])-1.6,.02,8.0],b=[float(a[0])+1.6,.02,8.0],t0=1.65,c=RED,r=.018); s.o('tag',txt="Falta de pé",bc=RED,t0=1.7); return s.o('call',a=toe,txt="Tocou a linha",t0=X.w(1,'tocou')+1.0,dx=-60,dy=-400,c=RED)
    if i==2:
        s=Scene(L,'bea'); duo(s,6.2,kF="Fy",kM="My"); shot(s,[(0,0,0,10,5,5.4),(L,0,0,-8,5,5.0)],a=[0,0,6.2]); s.k['shade']=300; s.o('score',pa="0",pb="15",la="VOCÊS",lb="ELES",t0=X.w(2,'falta'),y=470); s.o('tag',txt="Não há 2º saque",bc=RED); return s
    if i==3:
        s=Scene(L,'bea',W=Clock([(0,.45)],p0=-1.9)); _,m,B=srv(s,zok); s.ball(B); shot(s,[(0,0,-.2,60,9,5.4),(L,0,-.2,78,8,5.0)],a=[.6,0,8.3]); s.f('dim2',a=[1.35,.02,8.0],b=[1.35,.02,8.62],t0=X.w(3,'passo')-.1,c=ORG); s.f('line',a=[-1.2,.02,8.0],b=[2.4,.02,8.0],t0=.2,c='#FFFFFF',r=.016); s.o('tag',txt="Comece mais atrás"); return s.o('call',a=[1.35,.03,8.31],txt="1 passo",t0=X.w(3,'passo'),dx=30,dy=-300)
    s=Scene(L,'bea',W=slowat(1.25,.38,.10,.7)); _,m,B=srv(s,zok); s.ball(B); contact(s,0,B.c); shot(s,[(0,0,-.2,82,7,6.0),(1.2,0,-.2,70,5,5.8),(L,0,-.3,54,6,5.6)],a=[.6,0,8.2]); s.f('line',a=[-1.4,.02,8.0],b=[2.6,.02,8.0],t0=.1,c='#FFFFFF',r=.016); s.o('tag',txt="Contato, depois quadra"); s.o('mark',ok=1,x=880,y=470,t0=s.t(.12),r=66); return s
