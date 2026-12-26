from guia import *
END=["Ache a sua tensão,","*jogue melhor!*"]
CAPA=dict(t=2.0,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA TENSÃO,","*UM EFEITO*"],chip="quantas libras você usa?")
TAIL={5:1.75}
LOW,MID,HIG="#2F8FD1","#5E8F1E","#E07A2F"
def cama(L,A,H,v,tag,bg,**o):
    s=Scene(L); z=10.6; s.f('cama',p=[0,.62,z],s=3.6,A=A,h=H,t0=.0,at=o.get('at',.25),dir=62,D=o.get('D',.30)); plateia(s,lambda p:V(0,1.1,z),z=7.6,x=.72,x0=-.30,troca=o.get('troca',False)); s.orbit([(0,-.14,1.11,0,4,20,4.4,42),(L,-.14,1.10,0,-4,19,4.15,42)],a=[0,0,z]); s.o('tag',txt=tag,bg=bg,s=62); s.o('libras',x=935,y=560,h=520,lo=40,hi=70,v=v,t0=.15); return s
def quedas(H,at=.25,g=6.5,D=.30,n=5):
    """instantes em que a bola toca a cama"""
    t=at+np.sqrt(2*H[0]/g); o=[t]
    for i in range(1,n): t+=D+2*np.sqrt(2*H[min(i,len(H)-1)]/g); o.append(t)
    return o
def scene(X,i,L):
    if i==0:
        tc=1.0; s=Scene(L,W=slowat(tc,.10,.16,1.4)); _,m,B=drive(s,"F","mrios_Derecha",4,(0,11.6),tgt=(-1.6,-9.8),T=.95,g=13); s.ball(B); contact(s,0,B.c,1.2); c=B.c; s.orbit([(0,.1,.05,0,150,6,4.4,42),(tc-.1,0,0,0,126,4,2.9,42),(L,0,-.02,0,110,3,2.4,42)],a=[float(c[0]),float(c[1]),float(c[2])]); s.k['shade']=600; s.o('call',a='face',txt="? libras",t0=X.w(0,'libras')-.05,dx=-40,dy=330); return s.o('title',lines=["Cada tensão,","*um efeito*"],y=330,size=116)
    if i==1:
        H=[1.0,1.55,1.55]; s=cama(L,.26,H,[(0,55),(.35,45)],"Tensão baixa",LOW); [s.snd('pock',t,1.1) for t in quedas(H) if t<L]; s.o('call',a=[0,.40,10.6],txt="Afunda mais",t0=X.w(1,'afunda')-.05,t1=X.w(1,'mais',1)-.25,x=330,y=1300); return s.o('chip',txt="potência e conforto",x=470,y=384,t0=X.w(1,'potência')-.10,s=46)
    if i==2:
        H=[1.0,.62,.62]; s=cama(L,.075,H,[(0,55),(.35,65)],"Tensão alta",HIG,troca=True); [s.snd('pock',t,1.1) for t in quedas(H) if t<L]; s.o('call',a=[0,.56,10.6],txt="Afunda menos",t0=X.w(2,'afunda')-.05,t1=X.w(2,'mais')-.25,x=330,y=1300); return s.o('chip',txt="mais controle",x=470,y=384,t0=X.w(2,'mais')-.10,s=46)
    if i==3:
        H=[1.0,1.02,1.02]; s=cama(L,.15,H,[(0,65),(.35,55)],"No meio",MID); [s.snd('pock',t,1.1) for t in quedas(H) if t<L]; return s.o('chip',txt="comece por aqui",x=470,y=384,t0=X.w(3,'melhor')-.10,s=46)
    if i==4: # a faixa escrita na raquete e os testes de duas em duas
        s=Scene(L); z=10.8; s.f('rack',w='t',p=[-.30,-.02,z],s=3.2,t0=.05,a0=-14,v=6,rz=-.16); plateia(s,[0,1.2,z],z=6.6,x=1.05,x0=-.05); s.orbit([(0,-.02,1.28,0,6,5,4.6,42),(L,-.02,1.28,0,0,5,4.3,42)],a=[0,0,z]); s.o('tag',txt="Olhe na raquete",t1=X.w(4,'mude')-.15); s.o('tag',txt="Mude 2 libras por vez",t0=X.w(4,'mude')-.02,s=52); t=X.w(4,'mude'); s.o('libras',x=935,y=560,h=520,lo=40,hi=70,v=[(0,55),(t+.05,53),(t+.85,55),(t+1.55,57)],t0=.3); return s.o('chip',txt="ex.: 50 a 60 lbs",x=330,y=1270,t0=X.w(4,'escrita')-.1,t1=t-.1,s=54)
    return resumo(L,'ten',[("Baixa","Mais potência",LOW),("Média","Equilíbrio",MID),("Alta","Mais controle",HIG)],ts=1.3)
