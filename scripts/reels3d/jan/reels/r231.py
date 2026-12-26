from guia import *
END=["Olho protegido,","*jogo mais claro!*"]
CAPA=dict(t=.75,dy=0,over="BEACH TENNIS · GUIA RÁPIDO",titulo=["CADA LUZ,","*UMA LENTE*"],chip="qual é a sua?")
TAIL={5:1.75}
SOL,NUB,NOI="#D98A1F","#7C8B96","#23486E"
GRY,BRO,YEL,ORA,CLR=("#2B333B",.64),("#6B3F1E",.60),("#FFD21F",.50),("#FF8A1F",.52),("#DDF1FA",.16)
def lentes(s,c,acts=(0,1)):
    for j in acts: s.f('oc',i=j,c=c[0],op=min(.92,c[1]+.12))
def cena(L,sky,tag=None,bg=None,**o):
    s=Scene(L,'bea'); s.k['sky']=sky; plateia(s,[0,1.45,6.6],z=o.get('zp',3.3),x=.62,x0=o.get('x0',-.05),troca=o.get('troca',False))
    if sky=='noite': s.f('refletor')
    s.orbit([(0,0,1.36,0,o.get('az',7),3,3.75,40),(L,0,1.36,0,o.get('az2',0),3,3.45,40)],a=[0,0,5.2])
    if tag: s.o('tag',txt=tag,bg=bg,**{k:o[k] for k in('t0','t1','s') if k in o})
    return s
def sol(s): s.f('sunbig',p=[1.4,7.4,-20],s=7.5)
def scene(X,i,L):
    if i==0: # três luzes, três lentes
        d=L/3; O=[]
        for j,(sky,c) in enumerate((('dia',GRY),('nublado',YEL),('noite',CLR))):
            s=cena(d if j<2 else L-2*d,sky,troca=j==1,az=8-5*j,az2=4-5*j); s.f('oculos',p=[0,1.47,5.35],s=.60,t0=-1. if j else .0,c=c[0],op=c[1]); lentes(s,c)
            if j==0: sol(s)
            s.k['shade']=600; s.o('title',lines=["Cada luz,","*uma lente*"],y=330,size=118,t0=-3. if j else .05); s.snd('pop',.02,.8); O.append(s)
        return O
    if i==1:
        tl=X.w(1,'lente')-.10; a=Scene(tl,'bea',W=slowat(.62,.5,.1,1.)); a.k['sky']='dia'; _,m,B=drive(a,"Mb","jpcardona_VDerecha",4,(0,4.4),kind='vol',tgt=(1.2,-5.2),T=1.0,g=9.8); a.ball(B); contact(a,0,B.c); a.f('sunbig',p=[-1.6,6.6,-20],s=11.,op=1.); shot(a,[(0,0,0,14,3,5.2),(tl,0,0,4,3,4.9)],a=[0,0,4.4]); a.o('tag',txt="Sol forte",bg=SOL)
        b=cena(L-tl,'dia',"Cinza ou marrom",None,t0=.02,s=60); sol(b); tm=X.w(1,'marrom')-tl-.05; b.f('oculos',p=[0,1.47,5.35],s=.60,t0=.0,c=GRY[0],op=GRY[1],c2=BRO[0],op2=BRO[1],tc=tm); lentes(b,GRY,(0,)); lentes(b,BRO,(1,)); return [a,b]
    if i==2:
        tl=X.w(2,'amarela')-.10; a=Scene(tl,'bea',W=slowat(.80,.5,.1,1.4)); a.k['sky']='nublado'; _,m,B=drive(a,"Fb","lvargas_VDerecha",1,(0,4.4),kind='vol',tgt=(-1.2,-5.2),T=1.0,g=9.8); a.ball(B); contact(a,0,B.c); shot(a,[(0,0,0,-12,4,5.2),(tl,0,0,-2,4,4.8)],a=[0,0,4.4]); a.o('tag',txt="Nublado ou fim de tarde",bg=NUB,s=48)
        b=cena(L-tl,'nublado',"Amarela ou laranja",None,t0=.02,s=58,troca=True); tm=X.w(2,'laranja')-tl-.05; b.f('oculos',p=[0,1.47,5.35],s=.60,t0=.0,c=YEL[0],op=YEL[1],c2=ORA[0],op2=ORA[1],tc=tm); lentes(b,YEL,(0,)); lentes(b,ORA,(1,)); b.o('call',a=[-.36,1.30,5.40],txt="Mais contraste",t0=X.w(2,'contraste')-tl-.35,x=540,y=1290); return [a,b]
    if i==3:
        tl=X.w(3,'transparente')-.10; a=Scene(tl,'bea',W=slowat(.75,.5,.1,1.2)); a.k['sky']='noite'; a.f('refletor'); _,m,B=drive(a,"Mb","jpcardona_VDerecha",4,(0,4.4),kind='vol',tgt=(1.2,-5.2),T=1.0,g=9.8); a.ball(B); contact(a,0,B.c); shot(a,[(0,0,0,16,5,5.4),(tl,0,0,5,5,5.0)],a=[0,0,4.4]); a.o('tag',txt="À noite",bg=NOI)
        b=cena(L-tl,'noite',"Transparente",None,t0=.02,s=62); b.f('oculos',p=[0,1.47,5.35],s=.60,t0=.0,c=CLR[0],op=CLR[1]); lentes(b,CLR); th=X.w(3,'protege')-tl+.10; g=Ball('bea'); g.add(th-.75,V(1.5,2.3,-4.)); g.add(th,V(.33,1.50,5.30),2.); g.add(th+.6,V(1.9,1.2,3.4),7.); g.add(th+9,V(1.9,1.2,3.4)); b.ball(g,vis=[th-.75,th+.55]); b.f('burst',p=[.33,1.50,5.42],t0=th,s=1.4); b.snd('pad',th,1.2); return [a,b]
    if i==4: # filtro UV, não a cor
        t1=X.w(4,'filtro')-.30; t2=X.w(4,'cor')-.35-t1; z=5.3
        a=Scene(t1,'bea'); a.k['sky']='dia'; plateia(a,[0,1.5,9.],z=4.6,x=.40,x0=0); lentes(a,GRY,(0,)); lentes(a,CLR,(1,)); a.f('sunbig',p=[3.2,7.6,-20],s=7.5); a.orbit([(0,0,1.10,0,-8,4,3.9,40),(t1,0,1.16,0,2,4,3.4,40)],a=[0,0,4.6]); a.o('tag',txt="Atenção")
        s=Scene(L-t1,'bea'); s.k['sky']='dia'; plateia(s,[0,1.3,6.6],z=.6,x=1.35,x0=0); lentes(s,GRY,(0,)); lentes(s,CLR,(1,))
        s.f('oculos',id='u',p=[0,1.55,z],s=.44,t0=.02,c=CLR[0],op=CLR[1]); s.f('oculos',id='d',p=[0,.88,z],s=.44,t0=t2,c=GRY[0],op=.80); s.f('raios',p=[.22,1.55,z+.04],de=[-.80,.44,.55],h=.16,passa=0,t0=.15); s.f('raios',p=[.22,.88,z+.04],de=[-.80,.44,.55],h=.16,passa=1,t0=t2+.15); s.orbit([(0,0,1.12,0,-5,4,3.7,40),(L-t1,0,1.12,0,4,4,3.55,40)],a=[0,0,5.2])
        s.o('chip',a=[0,1.90,z],txt="Com filtro UV",t0=.10,s=52); s.o('chip',a=[0,.57,z],txt="Escura, sem filtro",t0=t2+.15,s=48,c=RED); s.o('mark',a=[.47,1.70,z],ok=1,t0=.45,r=50); s.o('mark',a=[.47,1.03,z],ok=0,t0=t2+.45,r=50); return [a,s]
    s=resumo(L,'bt',[("Sol forte","Cinza ou marrom",SOL),("Nublado","Amarela ou laranja",NUB),("Noite","Transparente",NOI)],ts=1.3,wk=330,s=44); s.k['sky']='dia'; lentes(s,GRY); return s
