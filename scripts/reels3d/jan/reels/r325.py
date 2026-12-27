from guia import *
END=["Bola certa,","*criança feliz!*"]
CAPA=dict(t=1.75,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA IDADE,","*UMA BOLA*"],chip="para começar bem")
TAIL={5:1.75}
RED_,ORA,GRE="#D6362C","#E9771A","#2E9E4F"; COR=dict(verm="#E8352B",lar="#FF8A1F",verde="#8EE000"); Z=10.6
def kid(s,g,x,z,yaw=0,e=None,nm=None,t=None,face=smile,**o):
    """menina (g=0) ou menino (g=1) parado, de frente"""
    k=("F","M")[g]; e=e or (.68,.64)[g]; s.act(k,wait(k,nm or ("mrios_Derecha","jpcardona_Derecha")[g],(x,z),side=-1,yaw=yaw,amp=.16,ph=g*1.4),face=face,kt=("mina","mino")[g],esc=[e,x,z],**o); return s
def bate_kid(s,g,nm,k,x,z,tgt,T,cor,bs,e=None,slow=1.,Tin=.62):
    """criança batendo com a bola colorida: a escala do avatar entra no ponto de contato"""
    kt=("F","M")[g]; e=e or (.68,.64)[g]; m=hit(kt,nm,k,(x,z),1); c=racketpt(m,kt,0); c=V(x+e*(c[0]-x),e*c[1],z+e*(c[2]-z)); B=Ball('ten'); s0=V(c[0]-.6,.9,-4.2); B.add(-Tin-1.05,s0); B.add(-Tin,V(c[0]-.10,.05,c[2]-1.7),9.); B.add(0,c,9.); B.fly(tfit(c,V(tgt[0],.05,tgt[1]),T,8.,'ten',.20),V(tgt[0],.05,tgt[1]),8.); B.bounce(None,k=.70,e=.62); i=s.act(kt,m,face=lambda p:hitface(p),kt=("mina","mino")[g],esc=[e,x,z]); B.c=c; s.b=(B,None,dict(cor=cor,s=bs)); return i,B
def bolao(L,tp,tag,bg,troca=False,h=(.95,.62,.44,.32,.24)):
    s=Scene(L); plateia(s,[0,.7,Z],z=5.8,x=1.30,x0=0,troca=troca); kid(s,0,-.62,Z-1.3,yaw=10,look=lambda p:(V(0,.6,Z),.8)); kid(s,1,.64,Z-1.2,yaw=-10,look=lambda p:(V(0,.6,Z),.8)); s.f('bk',tipo=tp,p=[0,.30,Z],s=.30,t0=-.15,h=list(h),a0=-128 if tp=='verde' else -25,v=40,som=1); t=np.sqrt(2*h[0]/7.5); s.snd('bounce',t,1.3); s.snd('bounce',t+2*np.sqrt(2*h[1]/7.5),1.); s.orbit([(0,0,.80,0,6,9,3.9,40),(L,0,.80,0,-4,9,3.6,40)],a=[0,0,Z]); s.o('tag',txt=tag,bg=bg,s=62); return s
def corrida(L,tp,v,txt,c,ta=.10,tm=0):
    """bola amarela e bola da idade largam juntas"""
    s=Scene(L); T=min(.62,(L-ta-.25)*.45); s.f('corre',it=[['am',-1.15,1.],[tp,1.15,v]],t0=ta+.12,T=T,z0=8.6,z1=-10.5,r=.27,h=1.25); s.free([(0,0,3.3,15.0,0,0,.5,47,0),(L,0,3.2,14.6,0,0,.5,46,0)]); s.snd('pock',ta+.12,1.2); s.snd('swish',ta+.10,.8); s.o('tag',txt=txt,t0=.03,s=56); s.o('chip',x=300,y=1290,txt="Amarela",t0=-1,s=44,c="#F2FF6A"); s.o('chip',x=780,y=1290,txt={'verm':"Vermelha",'lar':"Laranja",'verde':"Verde"}[tp],t0=-1,s=44,c={'verm':"#FF7A6E",'lar':"#FFA24A",'verde':"#7FE08A"}[tp]); return s
def quadra(L,w,d,cor,txt,med,g=0,bola='verm',bs=1.9):
    """quadra da idade marcada no piso, vista de trás e de cima"""
    s=Scene(L,W=slowat(.62,.6,.06,.4)); z=d/2-.4; i,B=bate_kid(s,g,("mrios_Derecha","jpcardona_Derecha")[g],4,.2,z,(-w*.22,-d/2+1.2),.95,COR[bola],bs); kid(s,1-g,-.4,-d/2+.3,face=None) if 0 else None; s.f('zone',x=0,z=0,w=w,d=d,t0=.02,c=cor,b=.12); h,dz={11.:(4.4,6.6),18.:(5.4,7.0),23.77:(6.3,7.4)}[d]; tac(s,[(0,.6,h,z+dz,.1,51),(L,.2,h,z+dz-.4,.0,50)],z); contact(s,0,B.c,.8); s.o('tag',txt=txt,t0=.03,s=58); s.o('chip',x=540,y=392,txt=med,t0=.18,s=50,c="#FFFFFF"); return s
def scene(X,i,L):
    if i==0: # a amarela espera; entra a vermelha
        ta=X.w(0,'amarela')-.25; tp=X.w(0,'pode')+.02; s=Scene(L); kid(s,0,-.56,9.4,yaw=8,look=lambda p:(V(0,1.0,Z),.8)); kid(s,1,.58,9.5,yaw=-8,look=lambda p:(V(0,1.0,Z),.8)); s.f('bk',tipo='verm',p=[0,.24,Z],s=.24,t0=-.3,h=[.9,.62,.45,.34,.26,.20],a0=-25,v=45,som=1,t1=ta+.02); s.f('bk',tipo='am',p=[0,.33,Z-.1],s=.33,t0=ta,h=[.75,.42,.24,.12],a0=-20,v=35,som=1); s.o('mark',a=[.0,.60,Z+.25],ok=0,t0=X.w(0,'esperar')-.10,r=92); s.snd('bounce',.18,1.2); s.snd('bounce',.95,.9); s.snd('bounce',ta+.55,1.3); s.orbit([(0,0,.74,0,-7,8,3.7,40),(L,0,.74,0,6,8,3.3,40)],a=[0,0,Z-.4]); s.k['shade']=600; return s.o('title',lines=["Cada idade,","*uma bola*"],y=330,size=118)
    if i==1:
        ta,tb=X.w(1,'75%')-.12,X.w(1,'em')-.06; a=bolao(ta,'verm',"5 a 8 anos",RED_); a.o('chip',x=540,y=396,txt="Bola vermelha",t0=X.w(1,'vermelha')-.05,s=54,c="#FF7A6E"); b=corrida(tb-ta,'verm',.25,"75% mais lenta",RED_); c=quadra(L-tb,6.1,11.,"#FF6A5E","Quadra pequena","11 m",0,'verm',2.1); return [a,b,c]
    if i==2:
        ta,tb=X.w(2,'metade')-.12,X.w(2,'em')-.06; a=bolao(ta,'lar',"8 a 10 anos",ORA,troca=True,h=(.95,.70,.52,.40)); a.o('chip',x=540,y=396,txt="Bola laranja",t0=X.w(2,'laranja')-.05,s=54,c="#FFA24A"); b=corrida(tb-ta,'lar',.5,"Metade da velocidade",ORA); c=quadra(L-tb,6.5,18.,"#FFA24A","Quadra média","18 m",1,'lar',1.8); return [a,b,c]
    if i==3:
        ta,tb=X.w(3,'só')-.12,X.w(3,'já')-.06; a=bolao(ta,'verde',"Perto dos 10",GRE,h=(.95,.78,.62,.50)); a.o('chip',x=540,y=396,txt="Bola verde",t0=X.w(3,'verde')-.05,s=54,c="#7FE08A"); b=corrida(tb-ta,'verde',.75,"Só 25% mais lenta",GRE); c=quadra(L-tb,8.23,23.77,"#7FE08A","Quadra inteira","23,77 m",0,'verde',1.6); return [a,b,c]
    if i==4: # dá tempo de chegar, acertar e se divertir
        tc=X.w(4,'acertar')+.10; tb=X.w(4,'divertir')-.45; a=Scene(tb,W=slowat(tc,.45,.08,.5,base=.85)); j,B=bate_kid(a,1,"jpcardona_Derecha",4,0,8.6,(-1.4,-3.6),1.05,COR['verm'],2.1); contact(a,0,B.c,1.); a.orbit([(0,0,.56,0,150,6,3.9,42),(tb,0,.54,0,172,6,3.2,42)],a=[0,0,8.6]); a.o('tag',txt="Dá tempo de chegar",s=54,t1=tc-.35); a.o('tag',txt="E de acertar!",s=60,t0=tc-.12)
        b=Scene(L-tb); b.raw=[("F",waver("F",(-.40,Z-1.2),yaw=188,t0=.50),dict(kt='mina',esc=[.68,-.40,Z-1.2],rib=0)),("M",waver("M",(.42,Z-1.2),yaw=172,t0=.75),dict(kt='mino',esc=[.64,.42,Z-1.2],rib=0))]; b.f('conf',x=0,z=Z-1.0,t0=-2.4,sp=3.4,r=1.6,n=150,cols=['#E8352B','#FF8A1F','#8EE000','#FFFFFF']); b.orbit([(0,0,.74,0,6,6,3.5,42),(L-tb,0,.74,0,-4,6,3.25,42)],a=[0,0,Z-1.2]); b.o('tag',txt="E se divertir!",t0=.03,s=62); b.snd('ding',.05,1.); return [a,b]
    s=resumo(L,'ten',[("5 a 8 anos","Vermelha",RED_),("8 a 10 anos","Laranja",ORA),("Perto dos 10","Verde",GRE)],ts=1.3,wk=430,s=50); [s.act(k,wait(k,nm,(x,10.9),side=1,yaw=y,amp=.14,ph=q),face=smile,kt=kt,esc=[e,x,10.9]) for q,(k,nm,x,y,kt,e) in enumerate((("F","mrios_Derecha",.27,-6,'mina',.66),("M","jpcardona_Derecha",-.25,8,'mino',.62)))]; return s
