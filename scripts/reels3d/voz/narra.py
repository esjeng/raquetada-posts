# narração com voz brasileira: python3 narra.py <voz> [n.i ...]  -> jan/voz_<voz>/<h>.wav + .json (tempo de cada palavra mostrada)
import sys,os,re,json,hashlib,subprocess; sys.path[:0]=["/home/claude/voz","/home/claude/jan"]; import numpy as np, soundfile as sf, scipy.signal as sg
import motores as mt; from fala4 import grupos,falado,palavras,R,CTA; from medir2 import certo
VOZES={"cadu":dict(sp=1.22,eng="piper"),"faber":dict(sp=.92,eng="piper"),"miro":dict(sp=1.04,eng="piper",uso="NÃO usar no perfil: licença CC BY-NC, sem uso comercial"),"cadug":dict(sp=1.12,eng="piper",base="cadu",rit=14.3),"alex":dict(sp=1.0,eng="kokoro")}   # alex = voz do reel "Cada quadra, um solado" (Kokoro pm_alex, Apache 2.0): frase inteira, velocidade 1,0, sem efeitos; ALVO={".":.25,"?":.28,"!":.26}; RIT=15.2; SR=44100
FXP="aresample=44100,highpass=f=75,equalizer=f=280:t=q:w=1.1:g=-2,equalizer=f=3200:t=q:w=1:g=2.5,aexciter=amount=1.4:drive=6:freq=6000:ceil=14500,highshelf=f=8000:g=3,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120:makeup=1.6"
VOZES["cadug"]["fx"]="aresample=44100,asetrate=42777,aresample=44100,atempo=1.0309,rubberband=pitch=0.915:formant=preserved:pitchq=quality:transients=smooth,highpass=f=65,equalizer=f=130:t=q:w=1:g=1.5,equalizer=f=300:t=q:w=1.1:g=-1.5,equalizer=f=3200:t=q:w=1:g=3,aexciter=amount=1.4:drive=6:freq=5800:ceil=14500,highshelf=f=8000:g=3,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2.6:attack=6:release=120:makeup=1.6"   # cadu dois semitons mais grave
def chave(v,l): return hashlib.md5((v+"|"+l).encode()).hexdigest()[:14]
def itens():
    o=[(0,"C",CTA)]
    for n in sorted(R): o+=[(n,i,l) for i,l in enumerate(R[n][1])]
    return o
_as=None
def ouvido(a,sr,ref):
    global _as
    if _as is None: import amostra; _as=amostra
    return _as.erro(a,sr,ref)
def piper(fr,v,sp,ns,nw):
    """uma frase: áudio, sr e [(início, fim)] de cada palavra falada"""
    ph=mt.espeak(fr); a,sr,P,w=mt.piper2(ph,v,sp,ns,nw); c=np.concatenate([[0],np.cumsum(w)]); W=[[]]
    for i,p in enumerate(P):
        if p==" ": W.append([])
        elif p not in ",.!?;:—-…": W[-1].append((float(c[2+2*i]),float(c[4+2*i])))
    return a,sr,[(x[0][0],x[-1][1]) for x in W if x]
GERA={"piper":piper}
def corta(a,sr,T,th=.012):
    m=np.abs(a).max(); e=np.where(np.abs(a)>th*m)[0]; i,j=max(0,e[0]-int(.02*sr)),min(len(a),e[-1]+int(.05*sr)); n=int(.008*sr); b=a[i:j].copy(); b[:n]*=np.linspace(0,1,n); b[-n:]*=np.linspace(1,0,n); return b,[(max(0,x-i/sr),min(len(b)/sr,y-i/sr)) for x,y in T]
def frase(fr,nw_,v,K):
    c=VOZES[v]; sp=c["sp"]; b=c.get("base",v); RT=c.get("rit",RIT); C=[]; G_=[(.50,.60),(.60,.75),(.667,.80),(.55,.70),(.70,.80),(.62,.78)]
    for k in range(K):
        a,sr,T=GERA[c["eng"]](fr,b,sp,*G_[k%len(G_)])
        if len(T)!=nw_: return None
        a,T=corta(a,sr,T); r=len(fr)/(len(a)/sr)
        if k==0 and len(fr)>16 and not .92<r/RT<1.10: sp*=float(np.clip(RT/r,.78,1.22)); a,sr,T=GERA[c["eng"]](fr,b,sp,*G_[0]); a,T=corta(a,sr,T)
        E=ouvido(a,sr,fr); f=mt.f0(a,sr); C.append(dict(e=E[0],d=len(a)/sr,s=f[1],a=a,T=T))
    md=np.median([x["d"] for x in C]); ms=np.median([x["s"] for x in C]); C.sort(key=lambda x:(x["e"],abs(np.log(x["d"]/md))*6+max(0,ms-x["s"])*.25)); return C[0],sr
# --- voz do "Cada quadra, um solado" ---
EA={"smash":"isméchi","forehand":"fór réndi","forehands":"fór réndis","backhand":"béqui réndi","slice":"isláici","topspin":"tópispin","kick":"quíqui","lob":"lóbi","beach":"bítchi","tennis":"tênis","slam":"islémi","slams":"islémis","grip":"grípi","overgrip":"ôver grípi","spray":"isprêi","grand":"grénd","escova":"escóva","australian":"ostrêilian","open":"ôpen","qualifying":"cualifáin","melbourne":"mélborni","davis":"dêivis","duty":"dúri","t":"tê",
"olho":"ôlho","aperto":"apêrto","controle":"contrôle","fecha":"fêcha","feche":"fêche","feltro":"fêutro","meta":"méta","metas":"métas","sol":"sóu","voltam":"vóutam","recue":"recúi","recuem":"recúem"}   # inglês em grafia brasileira; vogal e L que o espeak erra
BW=re.compile(r"^(\W*)([\wÀ-ÿ-]+)(\W*)$"); _k=None
def ga(l):
    """[(palavras mostradas, texto falado)] para o espeak pt-br"""
    if l==CTA: l=l.replace("compartilhe e","{compartilhe|compartilhe,} e")
    G=[]
    def som(w):
        m=BW.match(w)
        if not m: return w
        a,b,c=m.groups(); r=EA.get(b.lower(),b); return a+(r[0].upper()+r[1:] if b[0].isupper() else r)+c
    for m in re.finditer(r"\{([^|}]*)\|([^}]*)\}([.,:;!?…]*)|(\S+)",l):
        if m.group(1) is not None: f=m.group(2); G.append((m.group(1).split() if " " in m.group(1) else [m.group(1)]," ".join(som(x) for x in (m.group(1) if f[0]=="/" else f).split())+m.group(3))); G[-1][0][-1]+=m.group(3)
        else: G.append(([m.group(4)]," ".join(som(x) for x in m.group(4).replace("-"," ").split())))
    return G
FONE={"ˌizlˈɛmis":"slˈɛms","ˌuˈimbledoŋ":"wˈimbledoŋ"}   # acerto direto no fonema, conferido por transcrição (Slams, Wimbledon)
def kokoro(t):
    """áudio inteiro da fala e (início, fim) de cada palavra, pelas durações do próprio modelo"""
    global _k; sys.path.insert(0,"/home/claude/tts"); import voz as kv, onnxruntime as o
    _k=_k or o.InferenceSession(kv.K+"model_dur.onnx"); p=kv.phon(t)
    for x,y in FONE.items(): p=p.replace(x,y)
    I=[(c,kv.TOK[c]) for c in p if c in kv.TOK]; ids=[b for _,b in I]
    a,_,d=_k.run(None,{"tokens":np.array([[0]+ids+[0]],dtype=np.int64),"style":kv.V[kv.SID["alex"],len(ids)],"speed":np.array([1.0],dtype=np.float32)}); a=a.ravel(); c=np.concatenate([[0],np.cumsum(d.ravel())])*600/24000; W=[[]]
    for i,(ch,_) in enumerate(I):
        if ch==" ": W.append([])
        elif ch not in ",.!?;:—-…\"": W[-1].append((c[i+1],c[i+2]))
    e=np.where(np.abs(a)>.01)[0]; i,j=max(0,e[0]-600),e[-1]+1800; return a[i:j],24000,[(float(x[0][0]-i/24000),float(x[-1][1]-i/24000)) for x in W if x],p
def narra_alex(l):
    G=ga(l); t=" ".join(g[1] for g in G); a,sr,S,p=kokoro(t); P=[k for k,g in enumerate(G) for _ in g[1].split()]; assert len(S)==len(P),(len(S),len(P),t,p); d=len(a)/sr; W=[]
    for g,(ws,_) in enumerate(G):
        z=[i for i,k in enumerate(P) if k==g]; x,y=max(0,S[z[0]][0]),min(d,S[z[-1]][1])
        for q,w in enumerate(ws): W.append([round(x+(y-x)*q/len(ws),3),round(x+(y-x)*(q+1)/len(ws),3),w])
    D="/home/claude/jan/voz_alex/"; os.makedirs(D,exist_ok=True); H=D+chave("alex",l); sf.write(H+".wav",a,sr); json.dump(dict(f=H+".wav",dur=round(d,3),words=W,text=l,fonemas=p),open(H+".json","w"),ensure_ascii=False); return d,0,len(t)
def narra(l,v,K=6):
    if v=="alex": return narra_alex(l)
    G=grupos(l); t=certo(falado(G)); P=palavras(G); F=[x.strip() for x in re.findall(r"[^.?!]+[.?!]*",t) if x.strip()]; o=[]; S=[]; t0=0.; j=0; err=0
    for q,fr in enumerate(F):
        nw=len(re.findall(r"[\wÀ-ÿ-]+",fr)); r=frase(fr,nw,v,K); assert r,("palavras não batem",fr,mt.espeak(fr)); c,sr=r; err+=c["e"]; o.append(c["a"]/np.abs(c["a"]).max()*.8); S+=[(t0+a,t0+b) for a,b in c["T"]]; t0+=len(c["a"])/sr
        if q<len(F)-1: g=ALVO.get(fr[-1],.2); o.append(np.zeros(int(g*sr),np.float32)); t0+=len(o[-1])/sr
    assert len(S)==len(P),(len(S),len(P),t); a=np.concatenate(o); d=len(a)/sr; W=[]
    for g,(ws,_) in enumerate(G):
        z=[i for i,p in enumerate(P) if p[1]==g]; x,y=max(0,S[z[0]][0]),min(d,S[z[-1]][1])
        for q,w in enumerate(ws): W.append([round(x+(y-x)*q/len(ws),3),round(x+(y-x)*(q+1)/len(ws),3),w])
    D=f"/home/claude/jan/voz_{v}/"; os.makedirs(D,exist_ok=True); H=D+chave(v,l); sf.write(H+"_b.wav",np.concatenate([a,np.zeros(int(.25*sr),np.float32)])/np.abs(a).max()*.8,sr); subprocess.run(["ffmpeg","-loglevel","error","-y","-i",H+"_b.wav","-af",VOZES[v].get("fx",FXP),"-ar","44100","-ac","1","-t",str(d+.02),H+".wav"],check=True); os.remove(H+"_b.wav"); json.dump(dict(f=H+".wav",dur=round(d,3),words=W,text=l,erro=err),open(H+".json","w"),ensure_ascii=False); return d,err,len(t)
if __name__=="__main__":
    v=sys.argv[1]; SO=set(sys.argv[2:]); p,q=(int(x) for x in os.environ.get("PARTE","0/1").split("/")); T=C=0; I=[x for x in itens() if not SO or f"{x[0]}.{x[1]}" in SO]
    for z,(n,i,l) in enumerate(I):
        if z%q!=p: continue
        if os.path.exists(f"/home/claude/jan/voz_{v}/{chave(v,l)}.json") and not os.environ.get("REFAZ"): continue
        d,e,c=narra(l,v); T+=d; C+=c; print(n,i,f"{d:.2f}s {c/d:.1f}c/s erros {e}",flush=True)
    if T: print("total",round(T,1),"s",round(C/T,1),"car/s")
