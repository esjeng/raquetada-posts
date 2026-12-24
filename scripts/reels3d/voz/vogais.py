# qualidade das vogais tônicas: mede F1 em todas as tomadas e compara com a pronúncia brasileira
import sys,json,glob,collections; sys.path[:0]=["/home/claude/voz"]; import numpy as np; from fala4 import *; from gera import itens,cod
AE="méde péde raquéte désce conséguem abertas aberto acelera acertam acerte certo comece começa consegue conseguem desce ela erra espera espere leva leve mede metro nela nessa nesta paralela parecem pede perto pé pés quer raquete sete teste teto troféu isméchi béquirrendi".split()
FE="dêsça gêlo apêrto aperto cabeça cedo chega chegue conheça cotovelo dele deles desça ele eles este estes firmeza gelo joelhos mesma mesmo nele neste pela pelo peso rede sede segredo seja vez vezes você três bater vencer receber talvez".split()
AO="móre agora bola cobre cordas corta costas encoste escova escóva escove forte fórrendi fórrendis golpe golpes hora joga jogos jogue logo lóbi melhor more morre nova olhe ordem pior pode próxima próximo resposta sobe sol só sólida transforma tópispin voltam".split()
FO="devôlva escôlha calor canhoto corpo devolva dobro escolha esforço força jogador jogadores jogo olho ôlho pescoço pose sobre toda todo".split()
if __name__=="__main__":
    X=collections.defaultdict(list)
    for n,i,l in itens():
        G=grupos(l); P=palavras(G)
        try: D=json.load(open(f"tk/{cod(falado(G))}.json"))
        except Exception: continue
        for m in D:
            for (w,_,_),v in zip(P,m["vog"]):
                if v: X[w.lower()].append(v)
    for nome,L in (("é aberto",AE),("ê fechado",FE),("ó aberto",AO),("ô fechado",FO)):
        o=sorted((round(float(np.nanmedian([v[0] for v in X[w]]))),w,round(float(np.nanmedian([v[1] for v in X[w]]))),len(X[w])) for w in L if X[w]); print(nome,"mediana",np.median([a[0] for a in o]) if o else None); print("  "," ".join(f"{w}:{a}/{b}({c})" for a,w,b,c in o))
