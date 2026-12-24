from stage import *
END=["Calor forte?","*Jogue com cabeça!*"]
CAPA=dict(t=1.6,over="AUSTRALIAN OPEN · CALOR",titulo=["40 °C NA","*QUADRA*"],chip="como eles se refrescam")
SUNP=[-5.5,11.5,-24]
AZ=146
def drink(t0,t1,B=None):
    """leva a garrafa (mão esquerda) à boca entre t0 e t1: gargalo na boca, fundo da garrafa mais alto e à frente"""
    B=B or Bod("M"); up=V(0,1,0)
    def f(p,o):
        w=env01(p,t0,t1,.55); Q=o["Q"]; o["Q"]=lean(o,Ro.from_quat(Q[Ji["Spine1"]]).apply([-.15*w,0,0]),1.)["Q"]; R=Ro.from_quat(o["Q"][Ji["Spine1"]]); base=o["root"]+R.apply([.17,.18,.30])
        cp=lambda: dict(o,Q=o["Q"].copy(),root=o["root"].copy())
        q=build(cp(),B); m=q["headb"]+Ro.from_quat(q["qh"]).apply([0,.060,.118]); F=R.apply([0,0,1])*[1,0,1]; F=F/np.linalg.norm(F); Lx=np.cross(up,F); u=nz(-F*.80-Lx*.46-up*.40); P=m-u*.146; T=P-up*.085
        for _ in range(3): c=cp(); g=build(c,B,larm=(T,1.)); T=P-nz(g["wrL"]-g["elL"])*.085
        o["larm"]=(base*(1-w)+T*w,1.); o["lw"]=0.; return o
    return f
def scene(X,i,L):
    s=scene_(X,i,L); s.k['sky']='hot'; return s
def scene_(X,i,L):
    if i==0:
        s=Scene(L,W=slowat(1.65,.34,.12,.6)); _,m,B=drive(s,"F","mrios_Derecha",4,(0,11.7),tgt=(-1.8,-9.8)); s.ball(B); contact(s,0,B.c); shot(s,[(0,.2,0,38,5,6.4),(1.6,.1,0,16,4,6.2),(L,0,0,-6,4,6.4)],a=[0,0,11.7]); s.f('sunbig',p=[4.0,6.6,-24],s=7.5,t0=0); s.k['shade']=520; return s.o('title',lines=["40 °C","*na quadra!*"],y=330,size=118)
    if i==1:
        s=Scene(L); s.act("M",wait("M","jpcardona_Derecha",(.55,11.4),yaw=6,amp=.14),face=lambda p:[.35,.1,1]); s.f('sunbig',p=[-6,10.5,30],s=8.5,t0=0); shot(s,[(0,-.35,0,186,3,6.6),(L,-.35,0,172,3,6.2)],a=[.55,0,11.4]); w5=X.w(1,'no'); s.o('gauge',x=820,y=560,h=640,n=5,t0=.35,lv=[(X.w(1,'escala'),3),(w5,5)]); s.o('tag',txt="Escala de calor"); s.snd('wrong',w5+.15,.8); return s.o('chip',txt="Jogo suspenso",x=330,y=430,t0=X.w(1,'param')-.35,s=48,c=RED)
    if i==2:
        s=Scene(L); s.act("F",wait("F","mrios_Derecha",(0,11.2),yaw=4,amp=.10),face=lambda p:[.1,.3,1]); s.f('towel',i=0,t0=0,drops=1); s.orbit([(0,0,1.18,0,190,4,4.2,42),(L,0,1.30,0,170,4,3.2,42)],a=[0,0,11.2]); s.o('tag',txt="Toalha com gelo"); s.o('call',a='neck' if False else [.10,1.38,11.03],txt="No pescoço",t0=X.w(2,'pescoço')-.2,dx=-230,dy=190,c=CYA); return s
    if i==3:
        s=Scene(L); s.act("M",wait("M","jpcardona_Derecha",(0,11.2),yaw=4,amp=.08),post=drink(.75,1.95),face=smile); s.f('bottle',i=0,t0=0,tilt=[1.0,2.2]); s.orbit([(0,.02,1.20,0,164,4,3.9,42),(L,.04,1.27,0,AZ,4,3.25,42)],a=[0,0,11.2]); s.o('tag',txt="Água aos poucos"); return s.o('chip',txt="Antes da sede",x=540,y=1230,t0=X.w(3,'antes'),s=50,c=CYA)
    s=Scene(L); duo(s,11.4); s.f('sunbig',p=[-6,10,30],s=7.5,t0=0,op=.7); shot(s,[(0,0,0,186,4,5.8),(L,0,0,174,4,5.4)],a=[0,0,11.4]); s.k['shade']=600; return s.o('list',it=[["Evite o sol forte",X.w(4,'evite')],["Sentiu tontura? Pare",X.w(4,'pare')]],y=300,dy=124,s=52,num=0)
