# peças comuns dos guias "Cada X, um Y"
from stage import *
CLAY,BLUE,ALT,NAVY="#D9683C","#2F7FD1","#6B8FB3","#0B2D49"
def resumo(L,sport,rows,ts=1.25,dk=.30,t0=.10,**o):
    """quadro final com os três pares e o convite para salvar; os dois de frente embaixo. rows=[(chave, valor, cor[, cor da letra])]"""
    s=Scene(L,'ten' if sport=='ten' else 'bea'); z=11.6 if sport=='ten' else 6.0; duo(s,z,kF="F" if sport=='ten' else "Fb",kM="M" if sport=='ten' else "Mb"); a0=180 if sport=='ten' else 0
    shot(s,[(0,0,0,a0+12,3,6.6),(L,0,0,a0-9,3,6.2)],a=[0,0,z]); s.k['shade']=900; s.o('tabela',it=[[r[0],r[1],round(t0+i*dk,2),r[2],r[3] if len(r)>3 else "#FFFFFF"] for i,r in enumerate(rows)],ts=ts,**o); return s
def plateia(s,alvo,z=5.6,x=1.22,kF=None,kM=None,x0=0.,troca=False):
    """ela e ele atrás do objeto, de frente para a câmera, olhando para ele; alvo = ponto ou função do tempo"""
    ten=s.env=='ten'; kF=kF or("F" if ten else "Fb"); kM=kM or("M" if ten else "Mb"); al=alvo if callable(alvo) else (lambda p:V(*alvo)); q=-1 if troca else 1
    s.act(kF,wait(kF,"mrios_Derecha",(x0-x*q,z),side=-1,yaw=-8*q,amp=.16),look=lambda p:(al(p),.85),face=lambda p:[.10,.45,1]); s.act(kM,wait(kM,"jpcardona_Derecha",(x0+x*q,z),side=-1,yaw=8*q,amp=.16,ph=1.3),look=lambda p:(al(p),.85),face=lambda p:[.10,.35,1]); return s
def ypulo(H,t0,g=7.5):
    """altura da bola que quica (mesma conta do efeito quica)"""
    def f(t):
        u=max(0.,t-t0); q=np.sqrt(2*H[0]/g)
        if u<q: return H[0]-.5*g*u*u
        u-=q; i=1
        while True:
            h=H[min(i,len(H)-1)]; T=2*np.sqrt(2*h/g)
            if u<T or i>20: return max(0.,np.sqrt(2*g*h)*u-.5*g*u*u)
            u-=T; i+=1
    return f
