from guia import *; from reels.r322 import fundo
END=["Jogue no seu nível,","*e suba jogando!*"]
CAPA=dict(t=.9,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA CATEGORIA,","*UM NÍVEL*"],chip="em qual você joga?")
TAIL={5:1.75}
CC,CB,CA="#2F7FD1","#E0651A","#7A5AA6"; Z=5.2; AMA="#FFD166"
def escada(L,on,T=(-9,-9,-9),troca=False,cam=((-7,4.5),(6,4.2)),y=.74,**o):
    s=fundo(L,troca=troca,z=1.9,x=1.22,cam=cam,y=y,alvo=.8,el=9); s.f('degraus',L=o.pop('let',["C","B","A"]),p=[0,0,Z],T=list(T),on=on,**o); return s
def scene(X,i,L):
    if i==0: # os três degraus sobem
        T=(-.12,.55,1.05); s=escada(L,[],T,cam=((-8,4.9),(6,4.5)),y=.80); [s.snd('pop',max(.04,q+.05),1.) for q in T]; s.k['shade']=620; return s.o('title',lines=["Cada categoria,","*um nível*"],y=330,size=104)
    if i==1:
        tb=X.w(1,'e')-.02; a=escada(tb,[[X.w(1,'c')-.05,0]],cam=((-14,4.6),(-5,4.2)),y=.70); a.snd('ding',X.w(1,'c'),.9); a.o('tag',txt="Categoria C",bg=CC,s=62); a.o('chip',txt="Entrando nos torneios",x=540,y=430,t0=X.w(1,'entrando')-.05,s=48,c="#FFFFFF")
        d=L-tb; b=Scene(d,'bea'); b.k['sky']='dia'; T=[.30,.85,1.40]; troca(b,T,cor=(3.9,4.3)); tac(b,[(0,1.3,4.0,11.8,.0,50),(d,.5,4.4,11.4,.0,49)],4.3); b.o('tag',txt="Manter a bola em jogo",t0=.03,bg=CC,s=50); [b.o('big',txt=str(q+1),t0=t-.02,t1=(T+[99])[q+1]-.06,y=500,s=170) for q,t in enumerate(T)]; return [a,b]
    if i==2:
        ta=X.w(2,'ataca')-.12; tc=X.w(2,'e')-.06; a=Scene(ta,'bea'); a.k['sky']='dia'; ts=X.w(2,'saca')+.05; a.W=slowat(ts,.60,.06,.5); _,m,B=servo(a,"Fb","lvargas_Servicio_21seg",1,(.9,8.5),tgt=(-2.4,-6.2),T=.72,g=9.8); a.ball(B); contact(a,0,B.c); a.act("My",wait("My","jpcardona_VDerecha",(1.5,-5.2),side=-1,ph=1.),look=lambda p:(B(p),.6)); T=B.B0.E[2][0]; tac(a,[(0,1.9,4.6,15.2,.0,50),(ta,1.2,5.6,15.0,-.3,49)],8.6); a.f('zone',x=-2.4,z=-6.1,w=2.2,d=2.4,c=ORG,t0=.10,hit=a.t(T)); trail(a,B.B0,0,T,a.t(0)+.03,.45,ORG,r=.034); a.o('tag',txt="Categoria B",bg=CB,s=62); a.o('chip',txt="Saque com direção",x=540,y=430,t0=ts-.10,s=48,c="#FFFFFF")
        d=tc-ta; b=Scene(d,'bea',W=slowat(X.w(2,'smash')-ta+.03,.45,.08,.7)); b.k['sky']='dia'; _,m,B=drive(b,"Mb","jduribe_Remate",3,(0,4.3),kind='sm',tgt=(1.6,-5.4),T=.42,g=9.8); b.ball(B); contact(b,0,B.c,1.5); trail(b,B,0,B.T,b.t(0)+.03,.35,ORG,r=.045); shot(b,[(0,0,0,30,4,5.9),(d,0,0,14,3,5.4)],a=[0,0,4.3]); b.o('tag',txt="Ataca no smash",t0=.03,bg=CB,s=58)
        c=escada(L-tc,[[-1,1]],cam=((6,4.2),(-3,3.9)),y=.68,troca=True); c.o('tag',txt="Erra bem menos",t0=.03,bg=CB,s=58); c.o('mark',x=540,y=440,ok=1,t0=X.w(2,'menos')-tc-.10,r=66); return [a,b,c]
    if i==3:
        tb=X.w(3,'acima')-.12; tm=X.w(3,'fortes')+.02; a=Scene(tb,'bea',W=slowat(tm,.40,.10,.8)); a.k['sky']='dia'; _,m,B=drive(a,"Fb","mrios_Remate",3,(-.4,4.4),kind='sm',tgt=(-1.7,-5.0),T=.40,g=9.8); a.ball(B); contact(a,0,B.c,1.7); trail(a,B,0,B.T,a.t(0)+.03,.32,ORG,r=.05); a.act("Mb",wait("Mb","jpcardona_VDerecha",(1.7,4.0),amp=.12),look=lambda p:(B(p),.7)); tac(a,[(0,1.2,3.0,11.6,.2,52),(tb,.5,3.7,11.2,.1,50)],4.4); a.o('tag',txt="Categoria A",bg=CA,s=62); a.o('chip',txt="Amadores mais fortes",x=540,y=430,t0=X.w(3,'amadores')-.05,s=48,c="#FFFFFF")
        d=L-tb; b=escada(d,[[-1,1],[X.w(3,'profissional')-tb-.08,2]],T=(-9,-9,X.w(3,'só')-tb-.10),let=["B","A","PRO"],cs=[CB,CA,"#C2901A"],id='p',cam=((8,4.9),(-4,4.6)),y=.76); b.snd('pop',X.w(3,'só')-tb,1.1); b.snd('ding',X.w(3,'profissional')-tb,1.); b.o('tag',txt="Acima, só a profissional",t0=.03,bg=CA,s=48); b.f('burst',p=[.56,1.20,Z+.3],t0=X.w(3,'profissional')-tb,s=1.6,c=AMA); return [a,b]
    if i==4:
        s=escada(L,[[-1,0],[X.w(4,'sobe')+.02,1]],cam=((-5,5.0),(5,4.6)),y=.92); s.o('rank',y=400,t0=.12,ta=X.w(4,'oito')-.30,ts=X.w(4,'sobe')-.05,l1="RANKING NACIONAL DO ANO",l2="SOBE DE CATEGORIA"); [s.snd('tick',X.w(4,'oito')-.30+q*.09,.9) for q in range(8)]; s.snd('ding',X.w(4,'sobe'),1.1); s.f('conf',x=0,z=Z,t0=X.w(4,'sobe')-.5,sp=1.0,r=1.6,n=110); return s
    s=resumo(L,'bt',[("Categoria C","Entrando em torneios",CC),("Categoria B","Erra menos e ataca",CB),("Categoria A","Topo dos amadores",CA)],ts=1.3,wk=330,s=44); s.k['sky']='dia'; return s
def cena_capa():
    s=Scene(1.2,'bea'); s.k['sky']='dia'; plateia(s,[0,.95,Z],z=2.1,x=1.16,x0=0); s.f('degraus',L=["C","B","A"],p=[0,0,Z],T=[-9]*3,on=[]); s.orbit([(0,0,1.12,0,0,5,4.5,40)],a=[0,0,Z]); return s
