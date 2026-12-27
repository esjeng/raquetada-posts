from guia import *
END=["Cabeça coberta,","*jogo mais longo!*"]
CAPA=dict(t=2.2,dy=120,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA BONÉ,","*UMA PROTEÇÃO*"],chip="qual é o seu?")
TAIL={5:1.75}
VIS,BON,CHA="#2F7FD1","#7A5AA6","#2E9E63"; Z=5.2
def dupla(L,tp,cam,yaw=(5,-5),dx=.27,look=1,**o):
    """os dois de perto, com a mesma cobertura na cabeça"""
    s=Scene(L,'bea'); s.k['sky']='dia'; K=("Fb","Mb") if not o.get('troca') else ("Mb","Fb")
    for q,(kit,x) in enumerate(((K[0],-dx),(K[1],dx))): F=kit=="Fb"; s.act(kit,wait(kit,"mrios_Derecha" if F else "jpcardona_Derecha",(x,Z+(.06 if F else -.10)),side=-1,yaw=yaw[q],amp=.10,ph=q*1.3),face=smile,look=(lambda x: lambda p:(V(x*.6,1.62,Z+3.2),.95))(x) if look else None,sch=1,norack=1); s.f('cobre',i=q,tipo=tp)
    s.orbit(cam,a=[0,0,Z]); s.f('sunbig',p=[2.6,8.2,-20],s=8.); return s
def scene(X,i,L):
    if i==0: # as três coberturas entram uma a uma
        z=5.3; s=Scene(L,'bea'); s.k['sky']='dia'; plateia(s,[0,1.1,z],z=2.0,x=1.02,x0=0); T=[X.w(0,'viseira')-.22,X.w(0,'boné')-.12,X.w(0,'chapéu')-.12]
        for j,(tp,p,a,sc) in enumerate((('viseira',[-.40,1.20,z],26,2.35),('bone',[.40,1.10,z],-22,2.35),('chapeu',[0,.56,z+.25],-8,2.15))): s.f('chapa',id=tp,tipo=tp,p=p,s=sc,t0=T[j],a0=a-10,v=9,rx=.24,ph=j*1.4); s.snd('pop',T[j]+.05,.9)
        s.orbit([(0,0,.98,0,-7,9,4.5,40),(L,0,.98,0,6,9,4.1,40)],a=[0,0,z]); s.k['shade']=600; return s.o('title',lines=["Cada boné,","*uma proteção*"],y=330,size=112)
    if i==1:
        tb=X.w(1,'mas')-.10; a=dupla(tb,'viseira',[(0,0,1.44,0,-14,7,2.20,42),(tb,0,1.44,0,14,7,2.00,42)]); [a.f('sombra',i=q,g=118,t0=X.w(1,'sombra')-.05,h=.20,op=.26) for q in(0,1)]; a.f('vento',t0=X.w(1,'fresca')-.45,an=8,c=[0,1.86,Z-.05],d=[1.2,.10,.35],n=10,D=3.2,v=3.2,L=.55,r=.0075,volta=0); a.o('tag',txt="Viseira",bg=VIS,s=66); a.o('chip',x=540,y=1240,txt="Sombra no rosto",t0=X.w(1,'sombra')-.05,s=52); a.snd('brisa',X.w(1,'fresca')-.5,.6)
        b=dupla(L-tb,'viseira',[(0,0,1.50,0,18,34,2.15,42),(L-tb,0,1.52,0,-16,42,1.90,42)]); t0=X.w(1,'couro')-tb-.10; [b.f('exposto',i=q,on=['topo'],t0=t0) for q in(0,1)]; [b.f('setas',p=[x,1.84,Z+dz],de=[.16,.46,-.34],w=.14,n=4,t0=-1,r=.0095) for x,dz in((-.27,.06),(.27,-.08))]; b.o('tag',txt="Viseira",bg=VIS,s=66,t0=-1); b.o('chip',x=540,y=1240,txt="Couro cabeludo no sol",t0=t0+.05,s=50,c=RED); b.snd('wrong',t0+.05,.7); return [a,b]
    if i==2:
        tb=X.w(2,'mas')-.10; a=dupla(tb,'bone',[(0,0,1.44,0,14,7,2.20,42),(tb,0,1.44,0,-12,7,2.00,42)],troca=True); [a.f('sombra',i=q,g=118,t0=X.w(2,'rosto')-.35,h=.20,op=.26) for q in(0,1)]; a.o('tag',txt="Boné",bg=BON,s=66); a.o('chip',x=540,y=1240,txt="Cabeça e rosto",t0=X.w(2,'cabeça')-.05,s=52)
        b=dupla(L-tb,'bone',[(0,0,1.44,0,40,9,2.20,42),(X.w(2,'orelhas')-tb,0,1.44,0,100,9,2.05,42),(X.w(2,'nuca')-tb+.1,0,1.44,0,162,10,2.00,42),(L-tb,0,1.44,0,182,10,1.92,42)],troca=True,look=0); t1,t2=X.w(2,'orelhas')-tb-.10,X.w(2,'nuca')-tb-.10; [b.f('exposto',i=q,on=['orelhas'],t0=t1) for q in(0,1)]; [b.f('exposto2',i=q,on=['nuca'],t0=t2) for q in(0,1)]; b.o('tag',txt="Boné",bg=BON,s=66,t0=-1); b.o('chip',x=540,y=1240,txt="Orelhas",t0=t1,t1=t2-.05,s=52,c=RED); b.o('chip',x=540,y=1240,txt="Orelhas e nuca",t0=t2+.02,s=52,c=RED); b.snd('wrong',t2,.7); return [a,b]
    if i==3:
        tb=X.w(3,'para')-.10; t1,t2=X.w(3,'orelhas')-.10,X.w(3,'nuca')-.10; a=dupla(tb,'chapeu',[(0,0,1.44,0,-16,8,2.55,42),(X.w(3,'protege'),0,1.44,0,22,8,2.35,42),(t2+.1,0,1.44,0,126,8,2.35,42),(tb,0,1.44,0,158,9,2.30,42)],dx=.33); [a.f('sombra',i=q,g=360,t0=X.w(3,'larga')-.1,h=.20,op=.26) for q in(0,1)]; a.o('tag',txt="Chapéu de aba larga",bg=CHA,s=56); a.o('chip',x=540,y=1240,txt="Rosto, orelhas e nuca",t0=t1,s=50); a.snd('right',t2,.8)
        c=Scene(L-tb,'bea',W=slowat(.62,.40,.08,.9)); c.k['sky']='dia'; j,m,B=drive(c,"Fb","lvargas_VDerecha",1,(0,4.4),kind='vol',tgt=(-1.2,-5.2),T=1.0,g=9.8,sch=1); c.ball(B); contact(c,0,B.c); c.f('cobre',i=j,tipo='chapeu',id='j'); c.orbit([(0,.1,1.05,0,206,5,3.7,42),(.7,.1,1.22,0,196,5,3.0,42),(L-tb,.0,1.42,0,180,4,1.9,42)],a=j); c.o('tag',txt="Use com cordão",t0=.04,s=58); return [a,c]
    if i==4: # o protetor continua
        s=Scene(L,'bea'); s.k['sky']='dia'; s.act("Fb",wait("Fb","mrios_Derecha",(-.20,Z),side=-1,yaw=8,amp=.08),face=smile,look=lambda p:(V(.3,1.55,Z+2.5),.95),sch=1,norack=1); s.f('cobre',i=0,tipo='bone',id='u'); t0=X.w(4,'protetor')-.55; s.f('marcas',i=0,t0=t0,dt=.14); s.f('bastao',p=[.25,1.14,Z+.30],s=.44,t0=X.w(4,'dispensa')-.35,a0=-24,v=14,rz=-.10,sobe=X.w(4,'dispensa')-.05,bob=.01); s.orbit([(0,.04,1.46,0,-12,5,1.95,42),(L,.04,1.48,0,8,5,1.70,42)],a=[0,0,Z]); [s.snd('tick',t0+q*.14,.7) for q in range(5)]; s.snd('pop',X.w(4,'dispensa')-.3,.8); return s.o('tag',txt="Protetor sempre",s=60)
    s=resumo(L,'bt',[("Viseira","Rosto",VIS),("Boné","Cabeça e rosto",BON),("Chapéu","Rosto, orelhas e nuca",CHA)],ts=1.3,wk=320,s=46); s.k['sky']='dia'; return s
