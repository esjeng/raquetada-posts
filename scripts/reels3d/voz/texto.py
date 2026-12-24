# texto falado: números por extenso e termos em inglês escritos como o brasileiro fala
import re,sys; sys.path.insert(0,"/home/claude/jan"); from roteiro import R,CTA
EN={"smash":"isméchi","forehand":"fórrendi","forehands":"fórrendis","backhand":"béquirrendi","slice":"islaici","topspin":"tópispin","kick":"quíqui","lob":"lóbi","beach":"bítchi","tennis":"tênis","slam":"islém","grand":"grénd","australian":"ostrêilian","open":"ôupen","qualifying":"cualifáin","melbourne":"mélborn","game":"guêimi"}
def falado(t,EN=EN):
    t=re.sub(r"\{([^|}]*)\|([^}]*)\}",lambda m: m.group(1) if m.group(2)[0]=="/" else m.group(2),t)
    return re.sub(r"[\wÀ-ÿ]+",lambda m: (lambda w: (EN[w.lower()].capitalize() if w[0].isupper() else EN[w.lower()]) if w.lower() in EN else w)(m.group(0)),t)
ORD=[("Um","Primeiro"),("Dois","Segundo"),("Três","Terceiro"),("Quatro","Quarto"),("Cinco","Quinto")]
def ordinal(t):
    for a,b in ORD: t=re.sub(r"^%s: "%a,b+", ",t)
    return t
def pra(t):
    for a,b in (("para os","pros"),("para as","pras"),("para o","pro"),("para a","pra"),("para","pra")): t=re.sub(r"\b%s\b"%a,b,t); t=re.sub(r"\b%s\b"%a.capitalize(),b.capitalize(),t)
    return t
def limpo(t): return re.sub(r"\{([^|}]*)\|([^}]*)\}",lambda m: m.group(1) if m.group(2)[0]=="/" else m.group(2),t)
