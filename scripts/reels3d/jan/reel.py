# monta um reel: python3 reel.py N [p t1 t2 ...] | N f  (prévia em folha) | N r (vídeo final)
import sys,os,subprocess,importlib,time; from stage import *; import mix
OUT="/home/claude/jan/out"; SC_=os.environ.get("SC",".2"); SUF=os.environ.get("SUF","")   # SUF: versão de teste em r/<n><SUF> e out/<n><SUF>.mp4
from PIL import ImageFont; FN=ImageFont.truetype("/home/claude/jan/fonts/M900.ttf",56)
def capsof(x,t0): # legendas em blocos curtos: quebra na pontuação ou em ~24 letras, sem deixar palavrinha solta no fim
    C=[]; W=[[round(t0+a,3),round(t0+b,3),w] for a,b,w in x["words"]]
    for i,w in enumerate(W): w.append(W[i+1][0]-.03 if i+1<len(W) else w[1]+.3)
    g=[]; G_=[]; ln=lambda q: len(" ".join(z[2] for z in q)); wd=lambda q: sum(FN.getlength(z[2])+28 for z in q)-10
    for i,w in enumerate(W):
        if g and (wd(g+[w])>890 or ln(g)+1+len(w[2])>26):
            c=[]
            while len(g)>1 and len(g[-1][2])<=2: c.insert(0,g.pop())
            G_.append(g); g=c
        g.append(w); pun=w[2][-1]
        if pun in ".?!:" or (pun in ",;" and ln(g)>=9 and i+1<len(W) and W[i+1][0]-w[1]>.06): G_.append(g); g=[]
    if g: G_.append(g)
    for k,g in enumerate(G_): nx=G_[k+1][0][0] if k+1<len(G_) else None; e=g[-1][1]; C.append(dict(a=round(g[0][0]-.05,3),b=round(nx-.05 if nx and nx-e<.6 else e+.35,3),w=g))
    return C
def build(n,only=None):
    m=importlib.import_module("reels.r%02d"%n); X=Tex(n); X.tails=getattr(m,'TAIL',{}); sc=[]; caps=[]; vo=[]; wip=[]; t=0.; ev=[]
    for i in range(len(X.L)):
        L=X.D(i); S=m.scene(X,i,L); S=S if isinstance(S,list) else [S]; tot=sum(s.dur for s in S); assert abs(tot-L)<.02,(i,tot,L); vo.append((t+X.lead,X.v[i]["f"])); caps+=capsof(X.v[i],t+X.lead)
        if i and getattr(m,'WIPE',lambda i:True)(i): wip.append(round(t,3))
        sc+=S; t+=L
    cta=say(CTA); D=.35+cta["dur"]+1.55; e=endscene(X.sport,D,var=getattr(m,'BASE',n)); wip.append(round(t,3)); w=[a for a,b,c in cta["words"]]; e.k["end"]=dict(lines=m.END,cta=[.35+w[0],.35+w[1],.35+w[3]]); vo.append((t+.35,cta["f"])); caps+=capsof(cta,t+.35); [e.snd('pop',.35+w[q],.8) for q in(0,1,3)]; sc.append(e)
    if getattr(m,'NATAL',0):
        for q in sc: q.k['natal']=1
    if getattr(m,'FIM_K',0): e.k.update(m.FIM_K)
    d=f"/home/claude/jan/r/{n:02d}{SUF}"; T=pack(sc,d,dict(sport='tenis' if X.sport=='ten' else 'bt',caps=caps,wipes=wip,n=getattr(m,'BASE',n))); t=0.
    for s in sc:
        for k,q,g in s.sfx: ev.append((k,t+q,g))
        for o in s.ov:
            if o['k'] in('call','tag','big','chip','score') and o.get('snd',1): ev.append(('pop',t+o.get('t0',.1)+(.12 if o['k']=='call' else 0),.75))
            if o['k']=='mark': ev.append(('right' if o.get('ok') else 'wrong',t+o['t0'],1.))
            if o['k']=='list': ev+=[('pop',t+x[1],.75) for x in o['it']]
        t+=s.dur
    json.dump(dict(total=T,seed=getattr(m,'BASE',n),sport=X.sport,vo=vo,ev=ev,wip=wip,starts=[round(q,2) for q in np.cumsum([0]+[s.dur for s in sc])]),open(d+"/mix.json","w")); return d,T,sc
def sheet(d,T,ts,o,cols=6): subprocess.run(["node","load.js","film.js","p",d,"/tmp/f_%s.raw"%os.path.basename(d),*map(str,ts)],check=True); subprocess.run(["python3","sh.py","/tmp/f_%s.raw"%os.path.basename(d),"1080","1920",str(cols),SC_,o],check=True)
def render(n,fps=60):
    d=f"/home/claude/jan/r/{n:02d}{SUF}"; J=json.load(open(d+"/mix.json")); os.makedirs(OUT,exist_ok=True); wav=d+"/a.wav"; mix.track(wav,J["total"],J["sport"],J.get("seed",n),J["vo"],J["ev"],J["wip"]); subprocess.run(["node","load.js","film.js","r",d,f"{OUT}/{n:02d}{SUF}.mp4",str(fps),wav],check=True)
if __name__=="__main__":
    n=int(sys.argv[1]); md=sys.argv[2] if len(sys.argv)>2 else 'f'; t0=time.time()
    if md!='R': d,T,sc=build(n); print("total",round(T,2),"cenas",[round(s.dur,2) for s in sc],"montagem",round(time.time()-t0,1),"s")
    if md=='p': sheet(d,T,[float(x) for x in sys.argv[3:]],f"/home/claude/jan/s{n:02d}.png")
    if md=='f':
        ts=[]; t=0
        for s in sc: k=max(2,int(round(s.dur/ (float(sys.argv[3]) if len(sys.argv)>3 else .8)))); ts+=[round(t+s.dur*(j+.5)/k,2) for j in range(k)]; t+=s.dur
        sheet(d,T,ts,f"/home/claude/jan/s{n:02d}.png",int(os.environ.get("CO","11")))
    if md in('r','R'): render(n); print("pronto",round(time.time()-t0),"s")
