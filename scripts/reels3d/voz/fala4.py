# texto mostrado -> texto falado, palavra por palavra (voz 4)
import sys,re; sys.path[:0]=["/home/claude/voz","/home/claude/jan"]
from roteiro import R,CTA
EN={"smash":"isméchi","forehand":"fór réndi","forehands":"fór réndis","backhand":"béqui réndi","slice":"islaici","topspin":"tópispin","kick":"quíqui","lob":"lóbi","beach":"bítchi","tennis":"tênis","slam":"islém","grand":"grénd","australian":"ostrêilian","open":"ôupen","qualifying":"cualifáin","melbourne":"mélborn","game":"guêimi","t":"tê","duty":"dúri"}
FIX={"mede":"méde","pede":"péde","raquete":"raquéte","aperto":"apêrto","desça":"dêsça","gelo":"gêlo","olho":"ôlho","devolva":"devôlva","escolha":"escôlha","desce":"désce","more":"móre","conseguem":"conséguem"}   # vogal aberta/fechada forçada com acento (medido em t_fix.py)
B=re.compile(r"^(\W*)([\wÀ-ÿ-]+)(\W*)$")
def som(w):
    """uma palavra mostrada -> como é dita"""
    m=B.match(w)
    if not m: return w
    a,b,c=m.groups(); k=b.lower(); s=EN.get(k) or FIX.get(k) or b
    if b[0].isupper(): s=s[0].upper()+s[1:]
    return a+s+c
def grupos(t):
    """[(palavras mostradas, texto falado)]"""
    T=[(m.group(1)+m.group(3),m.group(2)+m.group(3)) if m.group(1) is not None else (m.group(4),None) for m in re.finditer(r"\{([^|}]*)\|([^}]*)\}([.,:;!?…]*)|(\S+)",t)]; G=[]; i=0
    while i<len(T):
        w,f=T[i]
        if f is not None and f[0]=="/": f=None
        if f is None and w.lower()=="para":
            P="P" if w[0]=="P" else "p"
            if i+1<len(T) and T[i+1][1] is None:
                m=B.match(T[i+1][0])
                if m and m.group(2) in("o","a","os","as"): G.append(([w,T[i+1][0]],P+{"o":"ro","a":"ra","os":"ros","as":"ras"}[m.group(2)]+m.group(3))); i+=2; continue
            G.append(([w],P+"ra")); i+=1; continue
        G.append(([w]," ".join(som(x) for x in (f if f is not None else w).replace("-"," ").split()))); i+=1
    return G
def falado(G):
    s=" ".join(g[1] for g in G); s=re.sub(r":(\s+)(\w)",lambda m: "."+m.group(1)+m.group(2).upper(),s); return re.sub(r":$",".",s)
def palavras(G):
    """[(palavra falada, índice do grupo, pontuação depois)]"""
    O=[]
    for i,g in enumerate(G):
        for x in g[1].split(): m=B.match(x); O.append((m.group(2) if m else re.sub(r"\W","",x),i,m.group(3) if m else ""))
    return O
if __name__=="__main__":
    for n in sorted(R):
        for i,l in enumerate(R[n][1]+([CTA] if n==1 else [])): print(n,i,falado(grupos(l)))
