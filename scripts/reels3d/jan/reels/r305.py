from guia import *
END=["Peso certo,","*braço agradece!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA RAQUETE,","*UM JOGADOR*"],chip="qual é a sua?")
TAIL={5:1.75}
LEV,MED,PES="#2FA3B8","#7A5AA6","#3A4653"; Z=11.0; AMA="#FFD166"
def pesa(L,id,cor,peso,cede,tq=.40,troca=False,**o):
    s=Scene(L); H=.46; plateia(s,[0,.9,Z],z=6.2,x=1.12,x0=-.02,troca=troca); s.f('podio',p=[0,0,Z],r=.44,h=H); s.f('balanca',id=id,cor=cor,p=[0,H,Z],s=1.62,dx=.03,t0=-.6,tq=tq,peso=peso,cede=cede,a0=12,v=-4,h=1.0,**o); s.orbit([(0,0,.88,0,8,19,3.75,40),(L,0,.86,0,-3,19,3.25,40)],a=[0,0,Z]); s.snd('boom' if cede>.015 else 'bounce',tq,.55 if cede>.015 else .9); [s.snd('tick',tq+.08+q*.07,.35) for q in range(9)]; return s
def scene(X,i,L):
    if i==0: # a raquete cai na balança e o visor não para
        s=pesa(L,'q',LIME,300,.010,tq=.34,roda=1); [s.snd('tick',.4+q*.12,.3) for q in range(20)]; s.k['shade']=600; return s.o('title',lines=["Cada raquete,","*um jogador*"],y=330,size=112)
    if i==1:
        ta=X.w(1,'fácil')-.14; a=pesa(ta,'l',LIME,270,.006,tq=.42); a.o('tag',txt="Até 280 g",bg=LEV,s=64); a.o('chip',a=[0,1.20,Z],txt="Leve",t0=X.w(1,'leve')-.05,s=60)
        tc=X.w(1,'acelerar')-ta+.30; b=Scene(L-ta,W=slowat(tc,.42,.06,.7,base=1.25)); _,m,B=drive(b,"F","mrios_Derecha",4,(0,11.4),tgt=(-1.8,-9.6),T=1.0); b.ball(B); contact(b,0,B.c,1.1); shot(b,[(0,0,0,156,5,4.9),(L-ta,0,0,172,5,4.3)],a=[0,0,11.4]); b.o('tag',txt="Fácil de acelerar",s=56,t1=X.w(1,'ideal')-ta-.15); b.o('tag',txt="Começando",bg=LEV,t0=X.w(1,'começando')-ta-.35,s=60); return [a,b]
    if i==2:
        ta=X.w(2,'aguenta')-.14; a=pesa(ta,'m',"#FFFFFF",295,.012,tq=.42,troca=True); a.o('tag',txt="280 a 300 g",bg=MED,s=64); a.o('chip',a=[0,1.20,Z],txt="Média",t0=X.w(2,'média')-.05,s=60)
        tc=X.w(2,'forte')-ta+.02; b=Scene(L-ta,W=slowat(tc,.30,.08,.55)); i_,m,B=drive(b,"M","mrios_Derecha",3,(0,11.5),src=(-1.6,1.3,-11.),tgt=(1.9,-9.8),T=.95,Tin=.34,bd=4.2); b.ball(B); contact(b,0,B.c,1.8); shot(b,[(0,0,0,150,5,4.9),(L-ta,0,0,170,5,4.4)],a=i_); b.o('tag',txt="Aguenta bola forte",s=54,t1=X.w(2,'para')-ta-.02); b.o('semana',t0=X.w(2,'joga')-ta-.25,ta=X.w(2,'toda')-ta-.05,y=300); [b.snd('pop',X.w(2,'toda')-ta-.05+j*.18,.8) for j in range(3)]; return [a,b]
    if i==3:
        ta=X.w(3,'quase')-.14; tb=X.w(3,'mas')-.10; a=pesa(ta,'p',"#FF6B6B",315,.022,tq=.40); a.o('tag',txt="Mais de 300 g",bg=PES,s=64); a.o('chip',a=[0,1.20,Z],txt="Pesada",t0=X.w(3,'pesada')-.05,s=60)
        b=Scene(tb-ta); plateia(b,[0,.9,Z],z=5.8,x=1.30,x0=0); T=[X.w(3,'balança')-ta-.02,X.w(3,'impacto')-ta+.22]; b.f('rqt',id='l',cor=LIME,p=[-.40,.80,Z],s=1.95,t0=-.5,a0=-30,T=T,A=46,off=.075,am=3.4,w=19); b.f('rqt',id='p',cor="#FF6B6B",p=[.42,.80,Z],s=1.95,t0=-.5,a0=-30,T=T,A=9,off=.075,am=5.,w=15); [b.snd('pock',q,1.3) for q in T]; b.orbit([(0,0,.86,0,7,8,4.1,40),(tb-ta,0,.86,0,1,8,3.95,40)],a=[0,0,Z]); b.o('chip',a=[-.40,1.52,Z],txt="270 g",t0=.02,s=52,c="#FFFFFF"); b.o('chip',a=[.42,1.52,Z],txt="315 g",t0=.10,s=52)
        c=Scene(L-tb,W=slowat(X.w(3,'braço')-tb+.12,.24,.10,.8)); _,m,B=drive(c,"M","jpcardona_Derecha",4,(0,11.4),tgt=(-1.8,-9.8),T=.9); c.ball(B); contact(c,0,B.c,1.3); [c.f('glow',a=j,t0=X.w(3,'braço')-tb-.1+q*.08,t1=L,c=AMA,r=r) for q,(j,r) in enumerate((('shoulder',.13),('elbow',.11),('hand',.09)))]; shot(c,[(0,0,0,150,6,4.6),(L-tb,0,0,164,5,4.2)],a=[0,0,11.4]); c.o('tag',txt="Avançado",bg=PES,s=60); return [a,b,c]
    if i==4: # peso escrito na raquete, sem a corda
        s=Scene(L); plateia(s,[0,1.,Z],z=6.4,x=1.10,x0=0); tn=X.w(4,'sem')-.05; s.f('rqt',id='e',cor=LIME,p=[0,.98,Z],s=2.35,t0=-.05,a0=-24,v=9,nua=tn+.30); s.orbit([(0,0,.98,0,5,7,4.3,40),(1.3,0,.98,0,0,7,3.75,40),(L,0,.98,0,-4,7,3.6,40)],a=[0,0,Z]); s.snd('swish',tn+.30,.8); s.o('tag',txt="Confira na raquete"); return s.o('ficha',it=[["Cabeça","645 cm²"],["Peso","300 g",1],["Equilíbrio","320 mm"]],x=540,y=1130,t0=X.w(4,'escrito')-.25,td=X.w(4,'raquete')-.1,nota="medido sem a corda",tn=tn+.25)
    return resumo(L,'ten',[("Até 280 g","Começando",LEV),("280 a 300 g","Toda semana",MED),("Mais de 300 g","Avançado",PES)],ts=1.3,wk=430,s=46)
def cena_capa():
    s=Scene(1.2); H=.40; plateia(s,[0,.7,Z],z=8.3,x=.80,x0=.0); s.f('podio',p=[0,0,Z],r=.42,h=H); s.f('balanca',id='q',cor=LIME,p=[0,H,Z],s=1.62,dx=.03,t0=-9,tq=-8,peso=300,cede=.01,a0=8,v=0); s.orbit([(0,0,1.40,0,0,13,4.2,40)],a=[0,0,Z]); return s
