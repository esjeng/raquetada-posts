from stage import *
END=["Bola nas costas?","*Vai de gancho!*"]
CAPA=dict(t=2.6,over="BEACH TENNIS · TÉCNICA",titulo=["O GOLPE DO","*GANCHO*"],chip="quando o lob passa por você")
WIPE=lambda i: i in(1,2,3,4)
AB=.70
def gancho(s,kit,name,k,pos,tgt=(-1.6,-6.9),T=1.55,yaw=0,ang=30,vis=None,back=.55,src=(1.2,1.0,-5.6)):
    """corpo inclinado para trás, contato acima e atrás da cabeça; recua antes do golpe"""
    ax=V(1,0,0)*D2R  # inclinar para trás = topo do corpo vai para +z
    m=post(hit(kit,name,k,pos,1,yaw),lambda p,o: armback(lean(o,ax*ang*float(ss((p+.75)/.55)*(1-ss((p-.12)/.55))),.55),AB*float(ss((p+.34)/.30)*(1-ss((p-.04)/.42))))); m=shift(m,lambda p:(0,-back*float(1-ss((p+1.15)/.95))))
    c=racketpt(m,kit,0); B=Ball(s.env); s0=V(*src); B.add(-1.62,s0); B.add(0,c,9.8); T=tfit(c,V(tgt[0],.04,tgt[1]),T,9.8,s.env,.5); B.fly(T,V(tgt[0],.04,tgt[1]),9.8); B.add(T+9,B.E[-1][1],0); B.c=c; B.T=T; B.check("gancho"); i=s.act(kit,m,look=lambda p:(B(min(p,.35)),.6),face=lambda p:hitface(p)); s.ball(B); return i,m,B
def scene(X,i,L):
    if i==0:
        s=Scene(L,'bea',W=slowat(2.55,.35,.12,.5)); _,m,B=gancho(s,"Mb","jarua_Remate",4,(0,5.6)); contact(s,0,B.c,1.1); shot(s,[(0,0,0,60,6,6.6),(2.4,0,0,86,4,6.2),(L,0,0,108,5,6.0)],fix=2.5); s.k['shade']=600; return s.o('title',lines=["O lob passou?","*Use o gancho!*"],y=330,size=96)
    if i==1:
        s=Scene(L,'bea',W=Clock([(0,.62)],p0=-2.15)); _,m,B=gancho(s,"Mb","jarua_Remate",4,(0,5.9),back=1.1); shot(s,[(0,0,.1,70,7,6.4),(L,0,.1,98,6,5.9)],a=[0,0,5.6]); s.o('tag',txt="Gire e recue",n=1); s.f('spin',a='hip',t0=X.w(1,'gire'),t1=X.w(1,'gire')+1.5,c=ORG,r=.55,a0=150,sw=-200,w=.022,dy=.02); s.f('arc',p=[[-.75,.03,4.6+q*.06] for q in range(30)],t0=X.w(1,'recue'),d=.6,c=ORG,r=.03); return s.o('call',a='head',txt="Olho na bola",t0=X.w(1,'olho'),dx=-210,dy=-190)
    if i==2:
        s=Scene(L,'bea',W=freeze(1.30,.0,2.4)); _,m,B=gancho(s,"Fb","mrios_Remate",3,(0,5.8)); contact(s,0,B.c,1.2); shot(s,[(0,0,0,74,5,6.0),(1.2,0,.1,88,3,5.5),(L,0,.1,106,4,5.3)],a=[0,0,5.8]); s.o('tag',txt="Contato atrás da cabeça",n=2); s.f('line',a='shoulder',b='hand',t0=X.w(2,'braço'),c=ORG,r=.022); s.o('call',a='hand',txt="Braço esticado",t0=X.w(2,'braço'),dx=-260,dy=60); return s.o('call',a='head',txt="Atrás da cabeça",t0=X.w(2,'atrás'),dx=-310,dy=60)
    if i==3:
        s=Scene(L,'bea',W=slowat(.95,.55,.10,1.9)); _,m,B=gancho(s,"Mb","jarua_Remate",4,(1.0,6.0),tgt=(-1.7,-7.0),T=1.75); contact(s,0,B.c); s.act("Fb",wait("Fb","mrios_Derecha",(-1.8,4.6)),look=lambda p:(B(p),.7)); s.act("Fy",wait("Fy","mrios_VDerecha",(1.7,-3.2),side=-1),look=lambda p:(B(p),.7)); s.act("My",wait("My","jpcardona_VDerecha",(-1.7,-3.4),side=-1,ph=1.),look=lambda p:(B(p),.7)); tact(s,[(0,1.6,4.6,14.0,.2,.6,54),(L,.6,5.6,14.6,-.2,-.4,54)]); s.f('zone',x=-1.7,z=-6.9,w=2.2,d=1.6,c=ORG,t0=X.w(3,'fundo')); trail(s,B,0,B.T,X.w(3,'alto'),.8,ORG,r=.030,dash=1); return s.o('tag',txt="Alto e fundo",n=3)
    t1=X.w(4,'gancho')-.10; a=Scene(t1,'bea',W=slowat(1.05,.35,.10,.4)); _,m,B=drive(a,"Fb","lvargas_Remate",2,(0,4.4),kind='sm',tgt=(1.6,-6.4),T=.50); a.ball(B); contact(a,0,B.c,1.1); shot(a,[(0,0,0,74,3,6.0),(t1,0,0,100,3,5.7)],a=0,sg=.30); a.o('tag',txt="Smash: atacar",bc=WHT); b=Scene(L-t1,'bea',W=slowat(1.0,.40,.10,.5)); _,m,B=gancho(b,"Mb","jarua_Remate",4,(0,5.8)); contact(b,0,B.c,1.1); shot(b,[(0,0,0,108,4,6.1),(L-t1,0,0,82,4,5.7)],a=[0,0,5.8]); b.o('tag',txt="Gancho: seguir no ponto",bc=ORG); return [a,b]
