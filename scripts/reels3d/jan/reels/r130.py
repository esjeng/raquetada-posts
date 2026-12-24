from stage import *
END=["Que venha","*2027!*"]
CAPA=dict(t=2.0,dy=60,over="TÊNIS · OS CAMPEÕES",titulo=["RETROSPECTIVA","*2026*"],chip="qual foi o seu destaque?")
ITA=['#2FA05A','#FFFFFF','#E0423A']; OURO=['#FFD166','#FFFFFF','#DAFF01']
def nomes(s,X,i,tag,N,bc=None,y=400): s.o('tag',txt=tag,bc=bc or LIME); return s.o('list',it=[[n,X.w(i,w)-.06] for n,w in N],y=y,dy=108,s=54,num=0)
def scene(X,i,L):
    if i==0:
        s=Scene(L); duo(s,11.9,yawf=14); s.f('taca',x=.04,z=11.2,ped=.78,s=1.35,t0=.10,v=1.1); s.f('conf',x=0,z=11.3,t0=-1.4,sp=4.2,r=2.4,n=190,cols=OURO); s.snd('ding',.20,1.2); shot(s,[(0,0,0,193,6,6.6),(L,0,0,170,5,5.9)],a=[0,0,11.5]); s.k['shade']=600; return s.o('title',lines=["Retrospectiva","*2026*"],y=330,size=112)
    if i==1:
        s=Scene(L,W=slowat(.95,.34,.10,.6)); _,m,B=drive(s,"M","jpcardona_Derecha",3,(0,11.8),tgt=(-2.4,-9.8)); s.ball(B); contact(s,0,B.c,1.1); shot(s,[(0,0,0,206,5,6.0),(.95,0,0,186,4,5.7),(L,0,0,160,5,5.7)],a=[0,0,11.8]); s.k['shade']=700; return nomes(s,X,1,"Australian Open",[("Alcaraz",'alcaraz'),("Rybakina",'rybakina')])
    if i==2:
        s=Scene(L,floor='saibro',W=slowat(.95,.34,.10,.6)); _,m,B=drive(s,"F","mrios_Reves",3,(0,11.8),tgt=(2.2,-9.8)); s.ball(B); contact(s,0,B.c,1.1); shot(s,[(0,0,0,156,5,6.0),(.95,0,0,176,4,5.7),(L,0,0,202,5,5.7)],a=[0,0,11.8]); s.k['shade']=700; return nomes(s,X,2,"Roland Garros",[("Zverev",'zverev'),("Andreeva",'andreeva')],bc=ORG)
    if i==3:
        s=Scene(L,floor='grama',W=slowat(.90,.34,.10,.6)); _,m,B=drive(s,"M","jpcardona_VDerecha",4,(0,2.9),kind='vol',tgt=(-2.8,-6.0),T=.6); s.ball(B); contact(s,0,B.c,1.1); shot(s,[(0,0,-.2,206,5,6.1),(.9,0,-.2,186,4,5.8),(L,0,-.2,162,5,5.8)],a=[0,0,2.9]); s.k['net']=0; s.k['shade']=700; return nomes(s,X,3,"Wimbledon",[("Sinner",'sinner'),("Nosková",'nosková')],bc=GRN)
    if i==4:
        s=Scene(L,W=slowat(1.05,.34,.10,.6)); _,m,B=servo(s,"F","lvargas_Servicio_21seg",1,(.4,11.6),tgt=(-1.4,-5.4)); s.ball(B); contact(s,0,B.c,1.1); shot(s,[(0,0,0,202,4,6.6),(1.05,0,0,182,2,6.4),(L,0,0,160,4,6.4)],a=[.4,0,11.6]); s.k['shade']=700; return nomes(s,X,4,"US Open",[("Zverev",'zverev'),("Rybakina",'rybakina')])
    if i==5:
        t1=X.w(5,'andreeva')-.18; a=Scene(t1,W=slowat(1.15,.36,.10,.5)); _,m,B=drive(a,"M","jduribe_Remate",3,(0,4.6),kind='sm',tgt=(1.8,-7.2),T=.42,g=9.8); a.ball(B); contact(a,0,B.c,1.2); shot(a,[(0,0,0,206,3,6.2),(t1,0,0,176,2,5.9)],a=[0,0,4.6]); a.k['shade']=700; a.k['net']=0; a.o('tag',txt="ATP Finals",bc=LIME,t0=X.w(5,'atp')-.10); a.o('list',it=[["Alcaraz",.12]],y=400,s=54,num=0)
        b=Scene(L-t1,W=slowat(.80,.36,.10,.5)); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.8),tgt=(-2.4,-9.8)); b.ball(B); contact(b,0,B.c,1.2); shot(b,[(0,0,0,160,5,5.8),(L-t1,0,0,194,4,5.5)],a=[0,0,11.8]); b.k['shade']=700; b.o('tag',txt="WTA Finals",bc=LIME,t0=X.w(5,'wta')-t1-.10); b.o('list',it=[["Andreeva",.10]],y=400,s=54,num=0); return [a,b]
    if i==6: # quatro taças seguidas
        t0=X.w(6,'quarta')-.45; s=Scene(L); xs=(1.17,.39,-.39,-1.17); [s.f('taca',id=q+1,x=x,z=10.9,ped=.55+.14*q,s=1.0,t0=t0+q*.17,v=1.0,a0=q*.5) for q,x in enumerate(xs)]; [s.o('chip',txt=str(2023+q),a=[x,.30+.07*q,10.55],t0=t0+.08+q*.17,s=36,c=WHT if q<3 else LIME) for q,x in enumerate(xs)]; [s.snd('ding',t0+q*.17,.5+.2*q) for q in range(4)]; s.act("M",wait("M","jpcardona_Derecha",(.95,12.6),yaw=-10,amp=.12),face=smile); s.act("F",wait("F","mrios_Derecha",(-1.0,12.6),yaw=10,amp=.12,ph=1.),face=smile); s.f('conf',x=0,z=11.4,t0=t0-1.2,sp=3.4,r=2.5,n=200,cols=ITA); shot(s,[(0,0,0,186,8,7.7),(L,0,0,176,7,7.2)],a=[0,0,11.0]); s.k['shade']=600; s.o('tag',txt="Copa Davis",bc=WHT); return s.o('list',it=[["Itália, 4 seguidas",X.w(6,'itália')-.05]],y=400,s=54,num=0)
    s=ask(L,'ten',["Seu destaque","*do ano?*"],size=108); return s.o('chip',txt="Comente aqui!",x=540,y=560,t0=X.w(7,'destaque'),s=52)
