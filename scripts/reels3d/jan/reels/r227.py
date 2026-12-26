from guia import *
END=["Sua areia,","*seu jeito de jogar!*"]
CAPA=dict(t=1.5,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA AREIA,","*UM PÉ*"],chip="descalço, meia ou sapatilha?")
TAIL={5:1.75}
SAND,HOT,SEA="#C98B4A","#E2502F","#1D6F8F"
def cena_capa(): # os três de corpo inteiro, abaixo do título
    s=Scene(3.,'bea'); z=5.4
    for kt,kit,nm,x,ph in(("Fb","Fb","mrios_Derecha",-.62,0),("Mbm","Mb","jpcardona_Derecha",.02,1.1),("Fbs","Fb","lvargas_VDerecha",.66,2.)): s.act(kit,wait(kit,nm,(x,z),side=-1,yaw=0,amp=.30,per=1.7,ph=ph),face=smile,kt=kt)
    s.orbit([(0,.02,1.12,0,3,7,6.0,42),(3.,.02,1.12,0,3,7,6.0,42)],a=[0,0,z]); return s
def scene(X,i,L):
    if i==0: # três pares de pés, um do lado do outro
        s=Scene(L,'bea'); z=5.4
        for kt,kit,nm,x,ph in(("Fb","Fb","mrios_Derecha",-.62,0),("Mbm","Mb","jpcardona_Derecha",.02,1.1),("Fbs","Fb","lvargas_VDerecha",.66,2.)): s.act(kit,wait(kit,nm,(x,z),side=-1,yaw=0,amp=.30,per=1.7,ph=ph),face=smile,kt=kt)
        s.orbit([(0,-.62,.20,0,10,7,1.75,40),(X.w(0,'meia')-.05,-.35,.22,0,6,7,2.0,40),(X.w(0,'sapatilha'),.30,.24,0,-6,7,2.35,40),(L-.55,.04,.62,0,-2,6,4.4,42),(L,.02,.66,0,2,6,4.7,42)],a=[0,0,z]); s.k['shade']=600
        tm_,ts_,tf=X.w(0,'meia')-.06,X.w(0,'sapatilha')-.06,L-.95
        for tx,x,t0,t1 in(("Descalço",-.62,X.w(0,'descalço')+.02,tm_-.12),("Meia",.02,tm_,ts_-.12),("Sapatilha",.66,ts_,tf-.15),("Descalço",-.62,tf,99),("Meia",.02,tf+.06,99),("Sapatilha",.66,tf+.12,99)): s.o('chip',a=[x,.40,z],txt=tx,t0=t0,t1=t1,s=46)
        return s.o('title',lines=["Cada areia,","*um pé*"],y=330,size=118)
    if i==1: # descalço: os dedos empurram
        td=X.w(1,'descalço')-.10; s=Scene(L,'bea',W=Clock([(0,1.),(td-.05,1.),(td+.15,.52),(L,.60)],p0=-1.)); r=run("Fb",2.6,(0,1.2),head=180.,k=1.0,t1=3.4); s.act("Fb",r,face=lambda p:[.1,.5,1]); s.orbit([(0,.0,.95,0,142,8,4.6,42),(td-.1,0,.80,0,128,7,3.9,42),(td+.45,0,.27,0,112,5,1.95,42),(L,0,.27,0,96,5,1.9,42)],a=0); s.o('tag',txt="Fofa e fresca",t1=td-.12,bg=SAND); s.o('tag',txt="Descalço",t0=td+.05,s=66); return s.o('chip',txt="os dedos agarram o chão",x=540,y=400,t0=X.w(1,'dedos')-.05,s=46)
    if i==2: # quente: ele pula de pé em pé; depois a meia grande
        tm=X.w(2,'meia')-.12; a=Scene(tm,'bea',W=Clock([(0,1.25)])); a.k['sky']='dia'; a.act("Mb",run("Mb",tm+.6,(0,4.9),head=180.,k=1.0,t1=3.2),face=lambda p:[.0,.9,1]); a.f('zone',x=0,z=6.6,w=5.4,d=6.,c=HOT,shape='o',t0=-.3); a.f('calor',x=0,z=6.6,r=1.9,t0=-.2,n=16,h=.8); a.orbit([(0,0,.92,0,208,7,4.6,42),(tm,0,.86,0,196,7,4.1,42)],a=0); a.o('tag',txt="Areia quente",bg=HOT)
        b=Scene(L-tm,'bea'); b.k['sky']='dia'; p=[0,.78,5.2]; b.f('calcado',tipo='meia',p=p,s=4.3,t0=.0,a0=-62,v=16,rx=0,bob=.02); b.f('zone',x=0,z=5.2,w=2.0,d=1.5,c=HOT,shape='o',t0=-.3); b.f('calor',x=0,z=5.2,r=.62,t0=.1,n=10,h=.22); plateia(b,[0,.8,5.2],z=1.9,x=1.0,x0=-.25,kF="Fb",kM="Mb"); b.A[-1]['o']['kt']="Mbm"; b.A[-2]['o']['kt']="Fbm"; b.orbit([(0,0,.70,0,10,10,3.1,40),(L-tm,0,.70,0,2,10,2.9,40)],a=[0,0,5.2]); b.o('tag',txt="Meia para areia",t0=.02,s=62); b.o('call',a=[.0,.46,5.32],txt="Barreira|contra o calor",t0=X.w(2,'protege')-tm-.05,x=540,y=1330); return [a,b]
    if i==3: # grossa ou com conchas: sapatilha com sola
        ts=X.w(3,'sapatilha')-.12; a=Scene(ts,'bea',W=Clock([(0,1.)])); a.act("Fb",run("Fb",ts+.6,(0,2.4),head=180.,k=.62,t1=3.4),kt="Fb",face=lambda p:[.0,.8,1]); a.f('conchas',id='a',x=0,z=4.0,r=2.5,n=120,sd=8); a.orbit([(0,0,.52,0,150,12,3.1,42),(ts,0,.36,0,134,12,2.4,42)],a=0); a.o('tag',txt="Grossa ou com conchas",bg=SAND,s=50)
        b=Scene(L-ts,'bea'); p=[0,.74,5.2]; tv=X.w(3,'sola')-ts-.35; b.f('calcado',tipo='sap',p=p,s=4.4,t0=.0,a0=-68,v=10,rx=0,rz=0,vira=[tv,.6,-1.25],ord='YXZ',bob=.02); b.f('conchas',id='b',x=0,z=5.2,r=.95,n=26,sd=5); plateia(b,[0,.8,5.2],z=1.9,x=1.0,x0=-.25); b.A[-1]['o']['kt']="Mbs"; b.A[-2]['o']['kt']="Fbs"; b.orbit([(0,0,.70,0,10,10,3.1,40),(L-ts,0,.70,0,2,10,2.9,40)],a=[0,0,5.2]); b.o('tag',txt="Sapatilha",t0=.02,s=66); b.o('call',a=[-.25,.82,5.36],txt="Sola mais resistente",t0=tv+.45,x=430,y=1270); return [a,b]
    if i==4: # tênis de quadra: enche de areia
        s=Scene(L,'bea'); p=[0,.56,5.2]; s.f('calcado',tipo='tenis',p=p,s=4.0,t0=.0,a0=-70,v=9,rx=.04); s.f('chove',p=[-.02,.58,5.12],h=1.15,r=.13,T=[X.w(4,'enche')-.45,L],n=150); s.act("Mb",wait("Mb","jpcardona_Derecha",(.80,1.3),side=-1,yaw=8,amp=.16),look=lambda p:(V(0,.6,5.2),.85),face=lambda p:[-.2,.3,1],kt="Mbt"); s.act("Fb",wait("Fb","mrios_Derecha",(-1.1,1.3),side=-1,yaw=-8,amp=.16,ph=1.),look=lambda p:(V(0,.6,5.2),.85),face=smile); s.orbit([(0,0,.70,0,8,12,3.1,40),(L,0,.69,0,0,12,2.9,40)],a=[0,0,5.2]); s.f('sand',p=[0,0,5.3],t0=X.w(4,'pesa'),n=40,s=.05); s.snd('sand',X.w(4,'pesa'),1.); s.o('tag',txt="Tênis de quadra?",bc=RED); return s.o('mark',ok=0,x=880,y=1320,t0=X.w(4,'não')-.05,r=78)
    return resumo(L,'bt',[("Fofa e fresca","Descalço",SAND),("Quente","Meia para areia",HOT),("Com conchas","Sapatilha",SEA)],ts=1.3,wk=400,s=44)
