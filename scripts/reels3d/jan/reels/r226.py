from guia import *
END=["Olhe a lata","*antes de abrir!*"]
CAPA=dict(t=2.5,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA QUADRA,","*UMA BOLA*"],chip="qual é a sua?")
def scene(X,i,L):
    if i==0: # a bola vem para a câmera
        tc=.95; s=Scene(L,W=slowat(tc,.36,.12,3.)); m=hit("F","mrios_Derecha",4,(.25,11.2)); c=racketpt(m,"F",0); cm=V(-.75,1.45,5.2); B=Ball('ten'); B.add(-1.35,V(1,1,-10)); B.add(-.42,V(c[0]-.2,.04,c[2]-3.3),11.); B.add(0,c); B.fly(.60,V(cm[0]-.085,cm[1]-.085,cm[2]+.86),3.); B.fly(.4,V(cm[0]-.5,cm[1]+.1,cm[2]-2.0),3.); s.act("F",m,face=lambda p:hitface(p)); s.ball(B); contact(s,0,c,1.3); s.free([(0,cm[0]-.5,cm[1]+.1,cm[2]-.5,.2,1.30,11.2,42,0),(tc,cm[0],cm[1],cm[2],.10,1.24,11.2,41,0),(L,cm[0]+.05,cm[1],cm[2]+.05,.05,1.24,11.2,40,0)]); s.k['sweep']=dict(b='saibro',x=.2,z=11.,t0=X.w(0,'certa'),d=1.0); s.k['shade']=600; return s.o('title',lines=["Cada quadra,","*uma bola*"],y=330,size=112)
    if i in(1,2): # bola grande: o que o piso faz com ela e o feltro por dentro
        clay=i==1; tv=X.w(i,'vá')-.10; s=Scene(L,floor='saibro' if clay else 'dura'); R_=.36; p=[0,R_+.03,11.0]; plateia(s,[0,.5,10.6],x=1.16,x0=-1.15,troca=not clay); ft,ha=(.085,.075) if clay else (.185,.170); q=dict(terra=[.30,tv-.55,200],pesa=X.w(1,'pesa')) if clay else dict(lixa=[.25,tv-.10])
        s.f('bola',id='s' if clay else 'r',p=p,s=R_,ft=ft,hair=ha,n=1500 if clay else 2600,t0=.0,ab=tv,ry=14,w=420,**q); s.k['net']=1
        s.orbit([(0,0,.46,0,30,9,3.5,38),(tv-.1,0,.46,0,16,8,3.2,38),(tv+.7,.0,.56,0,14,8,4.15,38),(L,.0,.56,0,11,8,3.95,38)],a=[0,0,11.0]); ex=V(np.cos(14*D2R),0,-np.sin(14*D2R)); an=V(*p)+ex*R_*(.98+.955*np.cos(.95))+V(0,R_*.955*np.sin(.95),0)
        s.o('tag',txt="Saibro" if clay else "Quadra rápida",t1=tv-.20,bg=CLAY if clay else BLUE); s.o('tag',txt="Regular duty" if clay else "Extra duty",t0=tv,s=66); w='fino' if clay else 'reforçado'; s.o('call',a=np.round(an,3).tolist(),txt="Feltro mais fino" if clay else "Feltro reforçado",t0=X.w(i,'feltro')-.12,x=560,y=600); s.snd('pop',tv+.05,.6)
        if clay: s.snd('sand',X.w(1,'pesa'),1.); s.f('sand',p=[0,0,11.0],t0=X.w(1,'pesa'),n=40,s=.05,kd='saibro',up=1.1)
        return s
    if i==3: # altitude
        ta=X.w(3,'a',1)-.16; a=Scene(ta,W=slowat(.62,.62,.10,3.)); _,m,B=drive(a,"M","jgacosta_Derecha",4,(0,11.8),tgt=(-1.7,-15.6),T=1.15,g=8.5,clr=.5); a.ball(B); contact(a,0,B.c); a.f('monte'); tac(a,[(0,2.1,2.7,17.8,.1,52),(ta,1.8,3.1,18.2,-.3,52)],11.7); trail(a,B,0,B.T,a.t(0)+.05,.95,RED,r=.050); a.o('tag',txt="Altitude",bg=ALT); a.o('call',a=[-1.7,.05,-15.6],txt="Fora!",t0=X.w(3,'demais')-.05,dx=250,dy=-10,c=RED)
        b=Scene(L-ta); z=10.4; H=[1.75,1.42,1.18,1.0]; H2=[1.75,.98,.62,.42]; y1,y2=ypulo(H,.12),ypulo(H2,.12); plateia(b,lambda p:V(0,.15+(y1(p)+y2(p))/2,z),z=6.2,x=1.32); b.f('quica',id='c',x=-.42,z=z,s=.15,h=H,t0=.12,c='#F4F6F8',c2='#C9D3DC'); b.f('quica',id='a',x=.42,z=z,s=.15,h=H2,t0=.12); b.f('monte'); tq=.12+np.sqrt(2*1.75/7.5); a1=tq+np.sqrt(2*1.42/7.5); a2=tq+np.sqrt(2*.98/7.5)
        b.f('line',a=[-.74,1.72,z],b=[-.10,1.72,z],t0=a1-.1,c=RED,r=.012,dash=1); b.f('line',a=[.10,1.28,z],b=[.74,1.28,z],t0=a2-.05,c=LIME,r=.012,dash=1); b.orbit([(0,0,1.12,0,8,5,4.6,42),(L-ta,0,1.12,0,-4,5,4.3,42)],a=[0,0,z]); [b.snd('bounce',tq,1.)]; b.o('tag',txt="High altitude",t0=.02,s=60); b.o('chip',a=[-.42,1.92,z],txt="Comum",t0=.25,s=44,c="#FFFFFF"); b.o('chip',a=[.42,1.92,z],txt="Altitude",t0=.40,s=44); return [a,b]
    return resumo(L,'ten',[("Saibro","Regular duty",CLAY),("Rápida","Extra duty",BLUE),("Altitude","High altitude",ALT)],ts=X.w(4,'qual')-.1)
