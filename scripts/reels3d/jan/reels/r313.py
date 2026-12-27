from guia import *
END=["Mão firme,","*golpe solto!*"]
CAPA=dict(t=.9,dy=0,over="TÊNIS · GUIA RÁPIDO",titulo=["CADA MÃO,","*UM GRIP*"],chip="qual é o seu?")
TAIL={5:1.75}
SEC,ADE,ACO="#3F9BC8","#8FA800","#5A6F86"; Z=11.0; P0=[.10,.34,Z]; RZ=-.13; ES=1.30
def cena(L,troca=False,d0=3.75,d1=3.35,x0=-.28,**o):
    s=Scene(L); plateia(s,[0,.95,Z],z=6.4,x=1.12,x0=x0,troca=troca); s.orbit([(0,0,.95,0,o.get('az',7),8,d0,40),(L,0,.95,0,o.get('az2',-3),8,d1,40)],a=[0,0,Z]); return s
def cabo(s,id,tp,**o): s.f('cabo',id=id,tipo=tp,p=P0,s=ES,rz=RZ,**{'t0':-1,**o})
def mao(s,id,t0=-1,**o): s.f('mao',id=id,p=[P0[0]+.105*0-np.sin(RZ)*.50*ES,P0[1]+np.cos(RZ)*.50*ES,Z],s=ES,rz=RZ,t0=t0,**o)
def scene(X,i,L):
    if i==0: # a fita enrola no cabo gigante
        s=cena(L,d0=3.9,d1=3.5); cabo(s,'a','ader',e=[-.15,1.65],v=22); s.snd('swish',.05,.8); s.snd('swish',.55,.7); s.snd('swish',1.05,.7); s.snd('pop',1.52,.9); s.k['shade']=600; return s.o('title',lines=["Cada mão,","*um grip*"],y=330,size=122)
    if i==1:
        ta=X.w(1,'overgrip')-.12; a=cena(ta,troca=True,x0=.3); cabo(a,'b0','base',e=None); mao(a,'m',ap=[[0,0]]); a.f('respinga',p=[P0[0]+.02,P0[1]+.62,Z+.20],n=8,v=.75,s=.050,t0=-1,r=.22,dz=.05); a.o('tag',txt="Mão que sua",bg=SEC); a.snd('sand',.1,.8)
        tm=X.w(1,'raquete')-ta-.10; b=cena(L-ta,troca=True,x0=.3); cabo(b,'b1','seco',e=[-.05,.85],v=0); b.f('suor',p=P0,s=ES,rz=RZ,n=11,d=1.15,t0=X.w(1,'seco')-ta+.12,g=.034); mao(b,'m',t0=tm,ap=[[tm,0],[tm+.35,1]]); b.snd('swish',.02,.8); b.snd('swish',.42,.7); [b.snd('tick',X.w(1,'seco')-ta+.30+q*.11,.5) for q in range(9)]; b.o('tag',txt="Overgrip seco",t0=.04,s=60); b.o('call',a=[P0[0]+.10,P0[1]+.72,Z+.14],txt="Absorve|o suor",t0=X.w(1,'absorve')-ta-.10,t1=tm-.02,x=250,y=520); b.o('mark',a=[P0[0]+.31,P0[1]+1.02,Z+.14],ok=1,t0=tm+.42,r=62); return [a,b]
    if i==2:
        ta=X.w(2,'overgrip')-.10; a=cena(ta); cabo(a,'b0','base',e=None); a.f('mao',id='m',p=[P0[0]+.09,P0[1]+.66,Z],s=ES,rz=RZ,t0=-1); a.f('desliza',p=P0,s=ES,rz=RZ,y0=.80,y1=.30,t0=.05,d=.75); a.o('tag',txt="Mão seca",bg=ADE); a.snd('squeak',.15,.7)
        tm=X.w(2,'gruda')-ta-.12; b=cena(L-ta); cabo(b,'b2','ader',e=[-.05,.85],v=0); mao(b,'m',t0=tm,ap=[[tm,1],[X.w(2,'menos')-ta,0]]); b.snd('swish',.02,.8); b.snd('swish',.42,.7); b.f('burst',p=[P0[0]+.10,P0[1]+.66,Z+.22],t0=tm+.12,s=1.5,c=LIME); b.snd('pop',tm+.12,1.); b.o('tag',txt="Overgrip aderente",t0=.04,s=56,t1=X.w(2,'segura')-ta-.02); b.o('tag',txt="Menos força na mão",t0=X.w(2,'segura')-ta+.12,s=54); b.o('gauge',x=905,y=430,h=620,n=5,t0=X.w(2,'segura')-ta-.05,lv=[(X.w(2,'segura')-ta,5),(X.w(2,'menos')-ta,2)]); return [a,b]
    if i==3:
        ta=X.w(3,'grip')-.12; a=cena(ta,troca=True,x0=.3); cabo(a,'b0','base',e=None); mao(a,'m',ap=[[0,1]]); a.f('onda',x=P0[0]+.09,r=.19,y0=.72,y1=1.72,a=.055,z=Z+.05,t0=-1,P=.42,g=1.6,fim=1.,c=RED); a.f('halo',p=[P0[0]+.09,P0[1]+.65,Z+.05],r=.42,c=RED,t0=.05); a.o('tag',txt="Quer mais conforto?",s=54,bg=ACO); [a.snd('pad',.05+q*.42,.8) for q in range(3)]
        tm=X.w(3,'amortece')-ta-.20; tw=X.w(3,'mais',1)-ta-.55; b=cena(L-ta,troca=True,x0=.3); cabo(b,'b3','acol',e=[max(.15,tw),2.05],v=0); mao(b,'m',t0=tm,ap=[[tm,0],[tm+.5,1]]); b.f('onda',x=P0[0]+.09,r=.20,y0=.95,y1=1.75,a=.045,z=Z+.05,t0=tm+.30,P=.62,g=1.4,fim=.02,c=AMA); [b.snd('swish',max(.15,tw)+q*.65,.7) for q in range(3)]; b.snd('pad',tm+.32,.5); b.o('tag',txt="Grip acolchoado",t0=.04,s=58); b.o('call',a=[P0[0]-.02,P0[1]+.30,Z+.17],txt="Mais grosso",t0=X.w(3,'grosso')-ta-.25,t1=X.w(3,'vai')-ta+.25,x=270,y=1060); b.o('call',a=[P0[0]+.14,P0[1]+.86,Z+.10],txt="Direto|no cabo",t0=X.w(3,'direto')-ta-.10,t1=tm-.05,x=250,y=560); b.o('mark',a=[P0[0]+.33,P0[1]+1.02,Z+.14],ok=1,t0=X.w(3,'batida')-ta+.1,r=62); return [a,b]
    if i==4: # hora de trocar: a fita velha sai
        tt=X.w(4,'troque')-.18; a=cena(tt); cabo(a,'b4','velho',e=None,v=26,a0=0); a.o('tag',txt="Hora de trocar"); a.o('list',it=[["Liso",X.w(4,'liso')-.06],["Sujo",X.w(4,'sujo')-.06],["Duro",X.w(4,'duro')-.06]],y=440,dy=128,s=56,num=0)
        b=cena(L-tt); cabo(b,'b5','ader',e=[-.05,.72],v=0); b.snd('swish',.0,1.); b.snd('swish',.35,.9); b.snd('pop',.70,1.); b.o('tag',txt="Troque!",t0=.02,s=72,c=LIME); return [a,b]
    return resumo(L,'ten',[("Sua muito","Overgrip seco",SEC),("Mão seca","Overgrip aderente",ADE),("Conforto","Grip acolchoado",ACO)],ts=1.3,wk=360,s=46)
AMA="#FFD166"
def cena_capa():
    s=Scene(1.2); plateia(s,[0,.95,Z],z=7.0,x=1.05,x0=-.05); cabo(s,'a','ader',e=None,a0=0); mao(s,'m',ap=[[0,1]]); s.orbit([(0,0,1.32,0,2,8,3.9,40)],a=[0,0,Z]); return s
