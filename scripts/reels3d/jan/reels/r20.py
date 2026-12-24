from stage import *
END=["Passe pelo meio,","*não more nele!*"]
CAPA=dict(t=2.2,over="BEACH TENNIS · POSIÇÃO",titulo=["A ZONA","*DE PERIGO*"],chip="não pare no meio")
def bands(s,t0,mid=True,net=None,back=None):
    if mid: s.f('zone',x=0,z=4.7,w=7.8,d=2.2,c=RED,t0=t0)
    if net is not None: s.f('zone',x=0,z=2.0,w=7.8,d=2.6,c=GRN,t0=net)
    if back is not None: s.f('zone',x=0,z=7.0,w=7.8,d=1.8,c=CYA,t0=back)
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea'); s.act("Mb",wait("Mb","jpcardona_Derecha",(0,4.7),amp=.12)); tac(s,[(0,1.4,4.2,11.4,.1,52),(L,.4,5.6,12.0,0,54)],5.0); bands(s,.55); s.k['shade']=580; return s.o('title',lines=["O pior lugar","*da quadra*"],y=330,size=104)
    if i==1:
        s=Scene(L,'bea',W=slowat(1.55,.42,.12,1.6)); m,B=drive(s,"Mb","jarua_VReves",3,(0,4.8),kind='vol',tgt=(.8,-5.6),T=1.1,src=(.6,1.9,-4.2),clr=.7,g=9.8,post=lambda p,o:crouch(o,.13*env01(p,-.5,.5,.35)))[1:]; s.ball(B); contact(s,0,B.c); shot(s,[(0,0,-.2,60,9,6.0),(1.5,0,-.2,78,7,5.6),(L,0,-.2,92,7,5.4)],a=[0,0,4.7]); bands(s,.2); trail(s,B,0,B.T*.55,s.t(0)+.1,.6,RED,r=.026); s.o('tag',txt="Bola nos pés",bc=RED); s.o('mark',ok=0,x=880,y=470,t0=X.w(1,'levantar')-.2,r=66); return s
    if i==2: # avança
        s=Scene(L,'bea'); pe=1.55; r=run("Fb",pe,(-1.5,2.9),head=180.,k=.92,t1=3.1); s.act("Fb",seq([(-9,r),(pe-.12,wait("Fb","mrios_VDerecha",(-1.5,2.7)))],w=.42)); r2=run("Mb",pe+.08,(1.5,2.9),head=180.,k=.95,t1=2.6); s.act("Mb",seq([(-9,r2),(pe-.02,wait("Mb","jpcardona_VDerecha",(1.5,2.7),ph=1.))],w=.42)); tac(s,[(0,1.6,4.8,13.6,.1,52),(L,.5,4.6,12.0,0,50)],6.2); bands(s,-3,net=X.w(2,'avance')); s.o('tag',txt="Atacar? Avance"); [s.f('arc',p=[[x,.03,5.6-q*.075] for q in range(30)],t0=X.w(2,'avance')-.1,d=.6,c=GRN,r=.045) for x in(-.75,2.25)]; return s
    if i==3: # recua
        s=Scene(L,'bea'); lb=lambda p:(V(0,3.5,-3),.5); wF=wait("Fb","mrios_VDerecha",(-1.6,0)); wM=wait("Mb","jpcardona_VDerecha",(1.6,0),ph=1.)
        zz=lambda p:3.7+3.2*float(ss((p-.40)/1.45)); s.act("Fb",post(shift(wF,lambda p:(0,zz(p))),lambda p,o:backstep(o,p,.40,1.85,3.2,0.)),look=lb); s.act("Mb",post(shift(wM,lambda p:(0,zz(p))),lambda p,o:backstep(o,p,.40,1.85,3.2,.5)),look=lb); tac(s,[(0,1.4,5.0,13.8,.1,52),(L,.4,5.2,13.4,0,52)],7.4); bands(s,-3,back=X.w(3,'recue')); s.o('tag',txt="Defender? Recue"); [s.f('arc',p=[[x,.03,4.0+q*.085] for q in range(30)],t0=X.w(3,'recue')-.1,d=.6,c=CYA,r=.045) for x in(-.7,2.4)]; return s
    s=Scene(L,'bea'); pe=1.9; r=run("Fb",pe,(-1.3,2.9),head=180.,k=.80,t1=3.1); s.act("Fb",seq([(-9,r),(pe-.12,wait("Fb","mrios_VDerecha",(-1.3,2.7)))],w=.42)); r2=run("Mb",pe,(1.3,2.9),head=180.,k=.83,t1=2.6); s.act("Mb",seq([(-9,r2),(pe-.05,wait("Mb","jpcardona_VDerecha",(1.3,2.7),ph=1.))],w=.42)); tac(s,[(0,.8,3.4,12.6,0,50),(L,-.6,4.0,10.6,0,50)],5.4); s.f('line',a='hip:0',b='hip:1',t0=X.w(4,'junto')-.1,c=ORG,r=.03,dash=1); bands(s,.2); s.k['shade']=560; return s.o('title',lines=["Sempre juntos,","*sem parar no meio!*"],y=330,size=92)
