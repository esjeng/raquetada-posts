from guia import *
END=["Cada piso,","*um jeito de jogar!*"]
CAPA=dict(t=2.5,dy=60,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA PISO,","*UM GRAND SLAM*"],chip="qual é o seu?")
TAIL={5:1.75}
GRA="#3F8F3A"; Z=11.0; CB={'dura':'#9CCBFF','saibro':'#FFB48C','grama':'#C6F5A8'}; BOLA=dict(dura=(.60,.76),saibro=(.86,.50),grama=(.22,.94))
def piso(L,tp,t0=-1,troca=False,passa=True,tb=.55,**o):
    s=Scene(L,floor=tp); plateia(s,[0,.9,Z],z=6.2,x=1.12,x0=-.02,troca=troca); s.f('bloco',tipo=tp,p=[0,.76,Z],s=1.06,t0=t0,a0=o.get('a0',36),v=o.get('v',5))
    if passa: h1,fr=BOLA[tp]; s.f('passa',p=[0,.78+(.035 if tp=='grama' else 0),Z],t0=tb,h0=.80,h1=h1,fr=fr,r=.068,c=CB[tp],v=1.95,P=o.get('P'),po=None if tp=='dura' else tp,gr=1.1); [s.snd('bounce',tb+.46+q*o.get('P',1.45),1.) for q in range(int((L-tb)/o.get('P',1.45))+1) if tb+.46+q*o.get('P',1.45)<L-.05]
    s.orbit([(0,0,.92,0,5,13,3.85,40),(L,0,.92,0,-4,13,3.55,40)],a=[0,0,Z]); return s
def scene(X,i,L):
    if i==0: # três blocos de quadra
        s=Scene(L); plateia(s,[0,1.,Z],z=5.6,x=1.30,x0=0); T=[-.25,X.w(0,'slams')-.10,X.w(0,'três')-.05]
        for j,(tp,p,sc) in enumerate((('dura',[-.42,1.16,Z-.55],.70),('saibro',[.46,1.05,Z-.35],.70),('grama',[-.02,.60,Z+.30],.70))): s.f('bloco',tipo=tp,p=p,s=sc,t0=T[j],a0=30-j*8,v=12,bob=.012,ph=j*1.5); s.snd('pop',max(.02,T[j]+.05),.9); s.snd('bounce',max(.05,T[j]+.1),.6)
        s.orbit([(0,0,.82,0,-6,13,4.7,40),(L,0,.82,0,6,13,4.2,40)],a=[0,0,Z]); s.k['shade']=600; return s.o('title',lines=["Cada piso,","*um Grand Slam*"],y=330,size=108)
    if i==1:
        tb=X.w(1,'e',1)-.10; ta=X.w(1,'o')-.15; a=piso(ta,'dura',tb=.10,P=1.42); a.o('tag',txt="Quadra rápida",bg=BLUE,s=60); a.o('chip',x=290,y=1235,txt="Australian Open",t0=X.w(1,'australian')-.05,s=50,c="#FFFFFF"); a.o('chip',x=790,y=1235,txt="US Open",t0=X.w(1,'us')-.05,s=50,c="#FFFFFF")
        b=Scene(L-ta,W=slowat(1.15,.40,.08,.6,base=1.15)); _,m,B=drive(b,"M","mrios_Derecha",3,(0,11.5),tgt=(1.9,-9.8),T=.85,Tin=.36,bd=4.0); b.ball(B); contact(b,0,B.c,1.4); shot(b,[(0,0,0,150,5,5.0),(L-ta,0,0,170,5,4.4)],a=_); b.o('tag',txt="Quique regular",t0=.05,s=58,t1=X.w(1,'jogo')-ta-.12); b.o('tag',txt="Jogo veloz",t0=X.w(1,'jogo')-ta+.02,s=62); return [a,b]
    if i==2:
        ta=X.w(2,'e')-.10; a=piso(ta,'saibro',troca=True,tb=X.w(2,'a')-.62-1.62,P=1.62); a.o('tag',txt="Saibro",bg=CLAY,s=64); a.o('chip',x=540,y=1290,txt="Roland Garros",t0=X.w(2,'roland')-.05,s=54,c="#FFFFFF"); a.o('chip',a=[.50,1.72,Z],txt="Sobe mais",t0=X.w(2,'sobe')-.08,s=50,dx=-60)
        b=Scene(L-ta,floor='saibro',W=slowat(.80,.42,.08,.7,base=1.1)); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.4),tgt=(-1.8,-9.6),T=1.1); b.ball(B); contact(b,0,B.c,1.1); shot(b,[(0,0,0,156,5,5.0),(L-ta,0,0,172,5,4.5)],a=_); b.o('tag',txt="Ponto longo",t0=.05,s=62); return [a,b]
    if i==3:
        ta=X.w(3,'e')-.10; a=piso(ta,'grama',tb=X.w(3,'desliza')-.52-1.32,P=1.32); a.o('tag',txt="Grama",bg=GRA,s=64); a.o('chip',x=540,y=1290,txt="Wimbledon",t0=X.w(3,'wimbledon')-.05,s=54,c="#FFFFFF"); a.o('chip',a=[.55,1.16,Z],txt="Quica baixo",t0=X.w(3,'quica')-.08,s=50,dx=-70)
        b=Scene(L-ta,floor='grama',W=slowat(.62,.45,.08,.7,base=1.1)); _,m,B=drive(b,"M","jpcardona_VDerecha",4,(0,3.4),kind='vol',tgt=(-2.2,-6.4),T=.60,g=9.); b.ball(B); contact(b,0,B.c,1.3); shot(b,[(0,0,0,164,6,5.2),(L-ta,0,0,176,5,4.6)],a=[0,0,3.4]); b.o('tag',txt="Ponto rápido",t0=.05,s=62); return [a,b]
    if i==4: # Brasil campeão em Paris e em Londres
        t1,t2=X.w(4,'guga')-.12,X.w(4,'maria')-.10; a=Scene(t1); plateia(a,[0,1.4,Z],z=8.2,x=1.16,x0=-.02); a.f('bandeira',p=[-.62,.82,Z],s=.86,t0=-1,h=2.0,a0=4); a.orbit([(0,0,.98,0,6,7,4.2,40),(t1,0,.98,0,-2,7,3.8,40)],a=[0,0,Z]); a.o('tag',txt="Brasil campeão"); a.snd('ding',.1,.9)
        def tr(L,tp,nm,an,idt,troca):
            s=piso(L,tp,passa=False,a0=40,v=10,troca=troca); s.f('taca',id=idt,x=0,z=Z,y=.76 if tp=='saibro' else .78,s=1.25,t0=.02,v=1.3); s.f('conf',x=0,z=Z,t0=-2.6,sp=3.6,r=1.7,n=120,cols=['#009739','#FEDD00','#FFFFFF','#2F7FD1']); s.o('tag',txt=nm,t0=.02,s=62 if len(nm)<14 else 52); s.o('chip',x=540,y=430,txt=an,t0=.18,s=50,c="#FFFFFF"); s.snd('ding',.05,1.); return s
        b=tr(t2-t1,'saibro',"Guga em Paris","1997 · 2000 · 2001",'g',False); c=tr(L-t2,'grama',"Maria Esther em Londres","1959 · 1960 · 1964",'m',True); return [a,b,c]
    return resumo(L,'ten',[("Rápida","Austrália e US Open",BLUE),("Saibro","Roland Garros",CLAY),("Grama","Wimbledon",GRA)],ts=1.3,wk=320,s=46)
