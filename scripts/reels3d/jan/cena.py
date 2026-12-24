# prévia só de algumas cenas: cena.py N i:t1,t2 j:t1,t2 ...  -> v.png
import sys; from PIL import Image; from reel import *
if __name__=="__main__":
    n=int(sys.argv[1]); m=importlib.import_module("reels.r%02d"%n); X=Tex(n); X.tails=getattr(m,'TAIL',{}); I=[]
    for a in sys.argv[2:]:
        i,ts=a.split(":"); i=int(i); ts=[float(q) for q in ts.split(",")]; L=X.D(i); S=m.scene(X,i,L); S=S if isinstance(S,list) else [S]
        if getattr(m,'NATAL',0):
            for q in S: q.k['natal']=1
        d=f"/home/claude/jan/r/c{n}_{i}"; T=pack(S,d,dict(sport='tenis' if X.sport=='ten' else 'bt',caps=capsof(X.v[i],X.lead),wipes=[],n=n)); o=f"/tmp/c{n}_{i}.png"; sheet(d,T,ts,o,len(ts)); I.append(Image.open(o)); print(n,i,"dur",round(T,2),"trechos",[round(q.dur,2) for q in S])
    from PIL import Image as Im; W=max(q.width for q in I); H=sum(q.height for q in I); C=Im.new("RGB",(W,H)); y=0
    for q in I: C.paste(q,(0,y)); y+=q.height
    C.save(os.environ.get("O","v.png")); print(C.size)
