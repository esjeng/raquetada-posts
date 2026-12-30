# versão de um reel que pede comentário: tudo igual ao original, menos a última cena, que ganha o cartão "comente aqui"
import importlib
def versao(orig,q,txt,tail=2.25,fim=None,**o):
    B=importlib.import_module("reels.r%02d"%orig); from roteiro import R; u=len(R[orig][1])-1; T=dict(getattr(B,'TAIL',{})); T[u]=tail
    def scene(X,i,L):
        S=fim(B,X,L) if i==u and fim else B.scene(X,i,L)
        if i<u: return S
        s=S[-1] if isinstance(S,list) else S; s.ov=[a for a in s.ov if not(a['k']=='chip' and str(a.get('txt','')).startswith('Comente'))]; t0=X.w(u,'comente')-.06; t1=X.lead+X.v[u]["dur"]-.10; s.o('comenta',q=q,txt=txt,t0=t0,td=t1,**o); s.snd('pop',t0+.05,1.1); v=o.get('v',17); [s.snd('tick',t1+j/v,.45) for j in range(0,len(txt),2)]; s.snd('ding',t1+len(txt)/v+.05,.9); return s
    d=dict(BASE=orig,END=B.END,CAPA=B.CAPA,TAIL=T,scene=scene)
    for k in('cena_capa','WIPE','FIM_K','NATAL'):
        if hasattr(B,k): d[k]=getattr(B,k)
    return d
