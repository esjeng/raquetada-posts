"""Reels em motion graphics · 15 a 31/12/2026 · @raquetada.br (18h)"""
TL, TW, TN = 23.77, 10.97, 11.885   # tênis
BL, BW, BN = 16, 8, 8               # beach tennis

def hook(k, t, s, fs=None):
    d = {"type": "hook", "dur": 3.4, "kicker": k, "title": t, "sub": s}
    if fs: d["fs"] = fs
    return d
def cta(q): return {"type": "cta", "dur": 4.4, "q": q}
def court(num, head, players, actions, dur=5.6, **kw):
    d = {"type": "court", "dur": dur, "num": num, "head": head, "players": players, "actions": actions}; d.update(kw); return d
def flip(tag, head, bad, good, note=None, dur=4.8, fix=2.0):
    d = {"type": "flip", "dur": dur, "tag": tag, "head": head, "bad": bad, "good": good, "fix": fix}
    if note: d["note"] = note
    return d
def points(tag, head, items, dur=None, **kw):
    its = []
    for i, it in enumerate(items):
        t, d = (it if isinstance(it, tuple) else (it, None))
        x = {"t": t, "icon": kw.get("icon", "num"), "at": .8 + i * .85}
        if d: x["d"] = d
        its.append(x)
    d = {"type": "points", "dur": dur or (2.2 + .85 * len(items) + 1.4), "tag": tag, "head": head, "items": its}
    for k in ("top", "gap", "hfs"):
        if k in kw: d[k] = kw[k]
    return d
P = lambda x, y, kind="op", label=None, d=0: {k: v for k, v in dict(x=x, y=y, kind=kind, label=label, d=d).items() if v is not None}

REELS = {}

# 15/12 TER · BT — Devolução: 3 alvos
REELS["1215"] = dict(sport="bt", bpm=112, seed=3, scenes=[
  hook("BEACH TENNIS · TÁTICA", ["Devolução:", "*3 alvos*"], "que tiram o ataque do sacador"),
  court("1", "Nos pés de quem *sobe*", {"a": P(2.2, 2.0, "me", "VOCÊ"), "b": P(5.8, 5.5, "mate"), "c": P(5.8, 15.6, d=.1), "d": P(2.4, 10.0, d=.2)},
        [{"at": 1.0, "ball": [[5.8, 15.4], [2.2, 2.4]], "h": 1.6, "dur": .9, "path": False}, {"at": 1.2, "move": "c", "to": [5.0, 11.5], "dur": 1.2},
         {"at": 2.1, "ball": [[2.2, 2.4], [5.0, 10.6]], "h": .6, "dur": .8}, {"at": 2.9, "zone": [3.8, 9.9, 6.2, 11.3]},
         {"at": 1.0, "caption": "O sacador vem subindo para a rede"}, {"at": 3.1, "caption": "Bola baixa nos pés: ele *tem que levantar*"}]),
  court("2", "Na *diagonal* curta", {"a": P(2.2, 2.0, "me", "VOCÊ"), "b": P(5.8, 5.5, "mate"), "c": P(5.6, 14.8, d=.1), "d": P(2.6, 10.2, d=.2)},
        [{"at": .9, "ball": [[5.6, 14.6], [2.2, 2.4]], "h": 1.6, "dur": .9, "path": False},
         {"at": 2.0, "ball": [[2.2, 2.4], [7.3, 9.6]], "h": .7, "dur": .8}, {"at": 2.8, "zone": [6.2, 8.4, 8.0, 10.6], "label": "ÂNGULO"},
         {"at": 2.2, "move": "c", "to": [6.6, 12.0], "dur": .9},
         {"at": .9, "caption": "Bola cruzada e curta, perto da lateral"}, {"at": 3.0, "caption": "Abre a quadra e *tira o sacador do lugar*"}]),
  court("3", "Lob na *paralela*", {"a": P(2.2, 2.0, "me", "VOCÊ"), "b": P(5.8, 5.5, "mate"), "c": P(5.8, 15.0, d=.1), "d": P(2.2, 9.6, d=.2)},
        [{"at": .9, "ball": [[5.8, 14.8], [2.2, 2.4]], "h": 1.6, "dur": .9, "path": False},
         {"at": 2.0, "ball": [[2.2, 2.4], [1.6, 14.6]], "h": 4.2, "dur": 1.2}, {"at": 3.2, "zone": [.4, 12.6, 3.2, 15.6], "label": "FUNDO"},
         {"at": 2.4, "move": "d", "to": [2.0, 11.4], "dur": 1.0},
         {"at": .9, "caption": "Adversário colado na rede?"}, {"at": 3.2, "caption": "Lob por cima dele: a dupla *tem que recuar*"}]),
  points("RESUMO", "Os *3 alvos*", ["Nos pés de quem *sobe*", "Na *diagonal* curta", ("Lob na *paralela*", "por cima de quem está na rede")]),
  cta("Qual alvo você *mais usa*?")])

# 16/12 QUA · TÊNIS — Saque + 1
REELS["1216"] = dict(sport="tenis", bpm=122, seed=4, scenes=[
  hook("TÊNIS · PADRÃO DE JOGO", ["Saque *+ 1*"], "a jogada que os profissionais mais repetem", fs=150),
  court("1", "Saque *aberto*", {"s": P(6.4, -.4, "me", "VOCÊ"), "r": P(1.2, 24.2, d=.1)},
        [{"at": .9, "ball": [[6.4, -.2], [1.8, 17.4]], "h": .5, "z0": 2.7, "dur": .65}, {"at": 1.4, "move": "r", "to": [.2, 22.6], "dur": .7},
         {"at": 2.2, "zone": [1.37, 11.9, 5.48, 18.28], "label": "PANCADA"},
         {"at": .9, "caption": "No lado direito, saque *aberto* no lado de fora"}, {"at": 2.4, "caption": "O adversário sai da quadra para devolver"}]),
  court("2", "Forehand no *espaço*", {"s": P(6.4, -.4, "me", "VOCÊ"), "r": P(.2, 22.6, d=.1)},
        [{"at": .6, "ball": [[.4, 22.4], [5.4, 4.6]], "h": 1.3, "dur": .9}, {"at": .7, "move": "s", "to": [5.0, 3.4], "dur": .8},
         {"at": 1.9, "ball": [[5.0, 3.6], [8.6, 20.6]], "h": .9, "dur": .7}, {"at": 2.6, "zone": [6.0, 17.0, 9.6, 23.2], "label": "ESPAÇO"},
         {"at": 2.6, "mark": [8.6, 20.6], "m": "ok"}, {"at": 2.0, "move": "r", "to": [2.8, 22.8], "dur": 1.0},
         {"at": .6, "caption": "Devolução curta? Dê um passo e bata *de forehand*"}, {"at": 2.7, "caption": "Mire no lado *oposto*, onde ninguém está"}]),
  flip("ERRO COMUM", "Depois do *saque*", "Ficar parado vendo se o saque entrou", "Split step e pronto para a próxima bola", note="O saque é a jogada 1. *Planeje a 2.*"),
  cta("Você já *planeja* a segunda bola?")])

# 17/12 QUI · BT — Contra-pé
REELS["1217"] = dict(sport="bt", bpm=110, seed=5, scenes=[
  hook("BEACH TENNIS · TÁTICA", ["*Contra-pé*:", "a bola nas costas"], "o adversário corre para um lado, a bola vai para o outro", fs=104),
  court("1", "Puxe para um *lado*", {"a": P(5.6, 5.4, "me", "VOCÊ"), "b": P(2.4, 5.2, "mate"), "c": P(5.6, 11.0, d=.1), "d": P(2.4, 11.0, d=.2)},
        [{"at": .8, "ball": [[5.6, 5.6], [7.4, 10.2]], "h": .5, "dur": .7}, {"at": 1.0, "move": "c", "to": [7.2, 10.6], "dur": .9},
         {"at": 2.0, "ball": [[7.2, 10.8], [5.2, 6.2]], "h": .8, "dur": .8},
         {"at": .8, "caption": "Uma bola aberta faz o adversário *correr para fora*"}, {"at": 2.2, "caption": "Ele devolve e *volta correndo* para o meio"}]),
  court("2", "Jogue *atrás* dele", {"a": P(5.2, 5.8, "me", "VOCÊ"), "b": P(2.4, 5.2, "mate"), "c": P(7.2, 10.6, d=.1), "d": P(2.4, 11.0, d=.2)},
        [{"at": .6, "move": "c", "to": [5.4, 11.0], "dur": 1.2}, {"at": 1.3, "ball": [[5.2, 6.0], [7.4, 10.4]], "h": .5, "dur": .7},
         {"at": 2.0, "zone": [6.6, 9.4, 8.0, 11.6], "label": "COSTAS"}, {"at": 2.0, "mark": [7.4, 10.4], "m": "ok"},
         {"at": .6, "caption": "Enquanto ele volta para o meio..."}, {"at": 1.9, "caption": "...a bola vai *para onde ele estava*"}]),
  flip("ERRO COMUM", "Jogar *sempre* no espaço", "Toda bola para o lado aberto", "Às vezes, a bola de volta no mesmo lugar", note="Quem corre para recuperar *não consegue frear*."),
  cta("Você já tomou um *contra-pé*?")])

# 18/12 SEX · TÊNIS — Contra o paredão
REELS["1218"] = dict(sport="tenis", bpm=120, seed=6, scenes=[
  hook("TÊNIS · ESTRATÉGIA", ["Contra o", "*paredão*"], "aquele adversário que devolve tudo"),
  court("1", "Traga ele para a *rede*", {"y": P(5.4, -.6, "me", "VOCÊ"), "o": P(5.4, 24.6, d=.1)},
        [{"at": .8, "ball": [[5.4, -.4], [5.0, 14.6]], "h": .9, "dur": .9}, {"at": 1.1, "move": "o", "to": [5.0, 15.6], "dur": 1.1},
         {"at": 1.8, "zone": [1.37, 11.9, 9.6, 15.2], "label": "CURTA"},
         {"at": .8, "caption": "Uma bola curta tira o paredão do fundo"}, {"at": 2.4, "caption": "Na rede, ele fica *desconfortável*"}]),
  court("2", "Depois, *passe* ou lob", {"y": P(5.4, -.2, "me", "VOCÊ"), "o": P(5.0, 15.6, d=.1)},
        [{"at": .6, "ball": [[5.0, 15.4], [6.0, 3.0]], "h": .9, "dur": .9}, {"at": .7, "move": "y", "to": [6.0, 1.8], "dur": .8},
         {"at": 1.8, "ball": [[6.0, 2.0], [3.0, 21.6]], "h": 3.6, "dur": 1.1}, {"at": 2.9, "zone": [1.37, 19.0, 6.0, 23.5], "label": "LOB"},
         {"at": 2.0, "move": "o", "to": [4.0, 17.8], "dur": 1.0},
         {"at": .6, "caption": "Ele devolve de perto da rede"}, {"at": 2.6, "caption": "*Lob* por cima ou *passada* na lateral"}]),
  points("MAIS 2 IDEIAS", "Mude o *ritmo*", [("Alterne bola *alta* e bola *baixa*", "o paredão gosta de ritmo igual"), ("Seja *paciente*", "escolha a bola certa para atacar")], top=680),
  cta("Você é o *paredão* ou joga contra um?")])

# 19/12 SÁB · BT — Smash: 3 alvos
REELS["1219"] = dict(sport="bt", bpm=114, seed=7, scenes=[
  hook("BEACH TENNIS · ATAQUE", ["Smash:", "*3 alvos*"], "não basta bater forte"),
  court("1", "No *meio* da dupla", {"a": P(4.0, 6.2, "me", "VOCÊ"), "b": P(1.8, 4.6, "mate"), "c": P(2.2, 12.8, d=.1), "d": P(5.8, 12.8, d=.2)},
        [{"at": .7, "ball": [[2.2, 12.6], [4.0, 6.6]], "h": 3.6, "dur": 1.1, "path": False},
         {"at": 1.9, "ball": [[4.0, 6.4], [4.0, 12.4]], "h": .2, "z0": 2.8, "dur": .45}, {"at": 2.4, "zone": [3.1, 11.4, 4.9, 13.6], "label": "MEIO"},
         {"at": .7, "caption": "Na dúvida, mire *entre os dois*"}, {"at": 2.6, "caption": "Ninguém sabe quem pega"}]),
  court("2", "Nos *pés*", {"a": P(4.0, 6.2, "me", "VOCÊ"), "b": P(1.8, 4.6, "mate"), "c": P(2.4, 10.6, d=.1), "d": P(5.8, 12.6, d=.2)},
        [{"at": .7, "ball": [[2.4, 10.4], [4.0, 6.6]], "h": 3.4, "dur": 1.1, "path": False},
         {"at": 1.9, "ball": [[4.0, 6.4], [2.6, 9.8]], "h": .1, "z0": 2.8, "dur": .35}, {"at": 2.3, "zone": [1.6, 9.0, 3.6, 10.6], "label": "PÉS"},
         {"at": .7, "caption": "Adversário perto da rede?"}, {"at": 2.4, "caption": "Bola nos pés: *difícil de defender*"}]),
  court("3", "Na *diagonal* aberta", {"a": P(4.0, 6.2, "me", "VOCÊ"), "b": P(1.8, 4.6, "mate"), "c": P(2.2, 13.0, d=.1), "d": P(5.0, 13.0, d=.2)},
        [{"at": .7, "ball": [[2.2, 12.8], [4.0, 6.6]], "h": 3.6, "dur": 1.1, "path": False},
         {"at": 1.9, "ball": [[4.0, 6.4], [7.6, 10.2]], "h": .2, "z0": 2.8, "dur": .45}, {"at": 2.4, "zone": [6.6, 8.6, 8.0, 11.2], "label": "ÂNGULO"},
         {"at": .7, "caption": "Bola curta e cruzada"}, {"at": 2.5, "caption": "*Sai da quadra* antes de eles chegarem"}]),
  cta("Qual é o *seu* alvo do smash?")])

# 20/12 DOM · TÊNIS — Devolução contra saque forte
REELS["1220"] = dict(sport="tenis", bpm=120, seed=8, scenes=[
  hook("TÊNIS · DEVOLUÇÃO", ["Saque *forte*?", "Bloqueie"], "3 ajustes para devolver mais bolas", fs=110),
  court("1", "Um passo *para trás*", {"y": P(1.6, 23.4, "me", "VOCÊ"), "s": P(6.0, -.4, d=.1)},
        [{"at": .6, "move": "y", "to": [1.6, 25.0], "dur": .7}, {"at": 1.5, "ball": [[6.0, -.2], [2.2, 17.6]], "h": .4, "z0": 2.7, "dur": .5},
         {"at": .6, "caption": "Mais distância = *mais tempo* para reagir"}, {"at": 2.3, "caption": "Recue meio passo ou um passo"}], **{"hfs": 60}),
  flip("O GOLPE", "Movimento *curto*", "Preparação longa, como num golpe de fundo", "Raquete na frente e movimento curto, tipo bloqueio", note="Use a *velocidade do saque*: você só redireciona."),
  points("ONDE MIRAR", "Devolva no *meio*", [("Bola *funda* no centro", "tira o ângulo do sacador"), ("*Altura* sobre a rede", "devolver em jogo já é vitória")], top=680),
  cta("Qual saque te *dá mais trabalho*?")])

# 21/12 SEG · BT — Lob: quem cobre
REELS["1221"] = dict(sport="bt", bpm=112, seed=9, scenes=[
  hook("BEACH TENNIS · DUPLA", ["Lob por cima:", "*quem cobre?*"], "a troca que evita o ponto perdido", fs=104),
  court("1", "O lob passa *por cima*", {"a": P(2.4, 6.6, "me", "VOCÊ"), "b": P(5.6, 6.6, "mate"), "c": P(5.4, 13.8, d=.1), "d": P(2.6, 13.8, d=.2)},
        [{"at": .8, "ball": [[5.4, 13.6], [2.2, 1.6]], "h": 4.6, "dur": 1.3},
         {"at": .8, "caption": "Lob por cima de você, na sua paralela"}, {"at": 2.4, "caption": "Quem chega *de frente* para a bola?"}]),
  court("2", "*Cruze* e troque", {"a": P(2.4, 6.6, "me", "VOCÊ"), "b": P(5.6, 6.6, "mate"), "c": P(5.4, 13.8, d=.1), "d": P(2.6, 13.8, d=.2)},
        [{"at": .6, "arrow": [[5.6, 6.4], [2.6, 2.2]], "col": "#FF8A3D", "dur": .7}, {"at": .7, "move": "b", "to": [2.6, 2.2], "dur": 1.0},
         {"at": 1.2, "arrow": [[2.4, 6.4], [5.6, 6.2]], "dur": .7}, {"at": 1.3, "move": "a", "to": [5.6, 6.2], "dur": .9},
         {"at": 2.4, "zone": [.6, 1.0, 3.8, 3.4], "label": "PARCEIRO"},
         {"at": .6, "caption": "O parceiro corre *na diagonal* e pega a bola de frente"}, {"at": 2.6, "caption": "Você *troca de lado* e fecha o buraco"}]),
  points("COMBINE ANTES", "Fale na *hora*", [("Quem cobre grita *\"MINHA!\"*", None), ("O outro responde *\"TROCA!\"*", "e muda de lado")], top=680),
  cta("Vocês *trocam de lado* no lob?")])

# 22/12 TER · TÊNIS — Duplas: jogador da rede
REELS["1222"] = dict(sport="tenis", bpm=118, seed=10, scenes=[
  hook("TÊNIS · DUPLAS", ["O jogador da", "*rede*"], "onde ficar e quando atacar", fs=110),
  court("1", "Posição *base*", {"s": P(7.6, -.4, "me", "SACADOR"), "n": P(3.0, 8.6, "mate", "REDE"), "r": P(2.6, 24.0, d=.1), "x": P(8.0, 17.0, d=.2)},
        [{"at": .7, "zone": [1.37, 7.2, 5.48, 10.0], "label": "AQUI"},
         {"at": .7, "caption": "No meio do quadrado de saque, *de frente* para a rede"}, {"at": 2.6, "caption": "Perto o bastante para *voleiar*, longe o bastante para o *lob*"}]),
  court("2", "Ataque o *meio*", {"s": P(7.6, -.4, "me"), "n": P(3.0, 8.6, "mate", "REDE"), "r": P(2.6, 24.0, d=.1), "x": P(8.0, 17.0, d=.2)},
        [{"at": .6, "ball": [[7.6, -.2], [3.4, 17.6]], "h": .5, "z0": 2.7, "dur": .6}, {"at": 1.3, "ball": [[2.8, 23.6], [6.2, 9.6]], "h": .8, "dur": .7},
         {"at": 1.4, "move": "n", "to": [5.6, 9.8], "dur": .6}, {"at": 2.1, "ball": [[5.6, 10.2], [5.6, 18.6]], "h": .2, "z0": 1.3, "dur": .4},
         {"at": 2.5, "zone": [4.4, 17.0, 6.6, 20.0], "label": "MEIO"},
         {"at": .6, "caption": "Devolução cruzada passando pelo meio?"}, {"at": 2.2, "caption": "*Cruze* e voleie no meio da dupla"}]),
  flip("ERRO COMUM", "Na *rede*", "Ficar parado esperando a bola vir", "Mexa-se a cada bola: avance, recue, cruze", note="Na rede, quem se mexe *pressiona*."),
  cta("Você gosta de jogar *na rede*?")])

# 23/12 QUA · BT — Jogada ensaiada
REELS["1223"] = dict(sport="bt", bpm=114, seed=11, scenes=[
  hook("BEACH TENNIS · DUPLA", ["Jogada", "*ensaiada*"], "saque no corpo + voleio no meio"),
  court("1", "Saque *no corpo*", {"a": P(6.0, -.4, "me", "VOCÊ"), "b": P(2.4, 6.6, "mate"), "c": P(2.4, 15.4, d=.1), "d": P(5.6, 10.4, d=.2)},
        [{"at": .8, "ball": [[6.0, -.2], [2.4, 14.8]], "h": 1.0, "z0": 2.6, "dur": .8}, {"at": 1.6, "mark": [2.4, 14.8], "m": "ok"},
         {"at": .8, "caption": "Saque direto *no corpo* de quem recebe"}, {"at": 2.2, "caption": "Sem espaço, a devolução *sai fraca*"}]),
  court("2", "Voleio no *meio*", {"a": P(6.0, 2.0, "me", "VOCÊ"), "b": P(2.4, 6.6, "mate"), "c": P(2.4, 15.0, d=.1), "d": P(5.6, 10.4, d=.2)},
        [{"at": .6, "ball": [[2.4, 14.8], [3.8, 7.0]], "h": 1.0, "dur": .8}, {"at": .7, "move": "b", "to": [3.8, 7.2], "dur": .7},
         {"at": 1.6, "ball": [[3.8, 7.4], [4.2, 11.6]], "h": .1, "z0": 1.2, "dur": .4}, {"at": 2.0, "zone": [3.2, 10.6, 5.2, 12.6], "label": "MEIO"},
         {"at": .6, "caption": "Sua dupla *já sabe* que a bola vem no meio"}, {"at": 2.1, "caption": "Ela cruza e *fecha* o ponto"}]),
  points("COMO COMBINAR", "Sinal *antes* do saque", [("Mão nas costas: *1 dedo*", "saque no corpo"), ("Parceiro *cruza* na devolução", "e voleia no meio")], top=680),
  cta("Marque sua *dupla* de jogada ensaiada")])

# 24/12 QUI · TÊNIS — Feliz Natal
REELS["1224"] = dict(sport="tenis", bpm=104, seed=12, scenes=[
  hook("24 DE DEZEMBRO", ["Feliz", "*Natal*"], "de quem vive o tênis com você", fs=150),
  {"type": "tree", "dur": 6.2, "text": "Boas *festas!*", "sub": "Obrigado por jogar com a gente em 2026"},
  points("PARA A CEIA", "Os 3 *desejos* do tenista", [("Bolas *novas* no tubo", None), ("*Zero* dupla falta", None), ("Mais horas *em quadra*", None)], icon="check", top=680),
  cta("Qual é o seu *desejo* para 2027?")])

# 25/12 SEX · BT — Bate-bola em família
REELS["1225"] = dict(sport="bt", bpm=108, seed=13, scenes=[
  hook("NATAL NA AREIA", ["Bate-bola em", "*família*"], "3 jogos para todo mundo jogar", fs=104),
  court("1", "Quantas *sem cair*?", {"a": P(3.0, 5.6, "me", "VOCÊ"), "c": P(5.0, 10.4, d=.1)},
        [{"at": .7, "ball": [[3.0, 5.8], [5.0, 10.2]], "h": 1.4, "dur": .8}, {"at": 1.5, "ball": [[5.0, 10.2], [3.0, 5.8]], "h": 1.4, "dur": .8},
         {"at": 2.3, "ball": [[3.0, 5.8], [5.0, 10.2]], "h": 1.4, "dur": .8},
         {"at": .7, "caption": "Contem as trocas *sem a bola cair*"}, {"at": 2.4, "caption": "A família *bate o recorde* junta"}]),
  points("MAIS 2 JOGOS", "Para crianças e *iniciantes*", [("*Alvo na areia*", "acertou o balde, ganha ponto"), ("*Rede baixa*", "quadra menor e bola mais lenta")], top=680),
  {"type": "big", "dur": 3.6, "tag": "25 DE DEZEMBRO", "text": "Feliz *Natal* na areia!", "fs": 100, "sub": "Que o esporte junte *todo mundo*.", "subAt": 1.2, "subTop": 1000},
  cta("Quem da família *você leva* para a areia?")])

# 26/12 SÁB · TÊNIS — Ângulo curto cruzado
REELS["1226"] = dict(sport="tenis", bpm=122, seed=14, scenes=[
  hook("TÊNIS · ATAQUE", ["Ângulo *curto*", "cruzado"], "quando usar e como fazer", fs=110),
  court("1", "Bola *curta* e cruzada", {"y": P(7.6, 1.0, "me", "VOCÊ"), "o": P(5.4, 24.0, d=.1)},
        [{"at": .6, "ball": [[5.4, 23.8], [8.0, 3.2]], "h": 1.0, "dur": .9}, {"at": 1.7, "ball": [[8.0, 3.4], [1.6, 16.0]], "h": .6, "dur": .7},
         {"at": 2.4, "zone": [.2, 13.4, 3.6, 18.2], "label": "ÂNGULO"}, {"at": 1.9, "move": "o", "to": [1.0, 18.6], "dur": 1.2},
         {"at": .6, "caption": "Com *muito topspin*, a bola cai curta e sai pela lateral"}, {"at": 2.6, "caption": "O adversário *sai da quadra*"}]),
  court("2", "Depois: *paralela*", {"y": P(7.4, 3.6, "me", "VOCÊ"), "o": P(1.0, 18.6, d=.1)},
        [{"at": .6, "ball": [[1.0, 18.4], [6.4, 6.0]], "h": .8, "dur": .9}, {"at": .7, "move": "y", "to": [6.4, 6.0], "dur": .8},
         {"at": 1.8, "ball": [[6.4, 6.2], [8.8, 21.4]], "h": .5, "z0": 1.0, "dur": .6}, {"at": 2.4, "mark": [8.8, 21.4], "m": "ok"},
         {"at": .6, "caption": "A quadra *inteira* fica aberta"}, {"at": 2.4, "caption": "Feche o ponto no *lado oposto*"}]),
  flip("QUANDO NÃO USAR", "Cuidado com o *ângulo*", "Tentar o ângulo de bola baixa e funda", "Use em bola curta e alta, dentro da quadra", note="Ângulo também *abre ângulo* para o adversário."),
  cta("Você usa o *ângulo curto*?")])

# 27/12 DOM · BT — Defesa
REELS["1227"] = dict(sport="bt", bpm=110, seed=15, scenes=[
  hook("BEACH TENNIS · DEFESA", ["Defesa:", "*baixa* e firme"], "como devolver o smash"),
  court("1", "Recue e *abaixe*", {"a": P(2.6, 6.0, "me", "VOCÊ"), "b": P(5.6, 6.0, "mate"), "c": P(4.0, 9.6, d=.1), "d": P(6.0, 11.4, d=.2)},
        [{"at": .5, "move": "a", "to": [2.6, 3.6], "dur": .8}, {"at": .6, "move": "b", "to": [5.6, 3.6], "dur": .8},
         {"at": 1.6, "ball": [[4.0, 9.8], [2.8, 4.0]], "h": .1, "z0": 2.9, "dur": .4},
         {"at": .5, "caption": "Viu que vem smash? *Os dois recuam*"}, {"at": 2.2, "caption": "Mais distância = *mais tempo* para defender"}]),
  flip("O GOLPE", "Raquete *na frente*", "Puxar a raquete para trás para bater", "Raquete na frente, joelhos flexionados, só bloqueie", note="Na defesa, o objetivo é *devolver alto e fundo*."),
  court("2", "Devolva *alto e fundo*", {"a": P(2.6, 3.6, "me", "VOCÊ"), "b": P(5.6, 3.6, "mate"), "c": P(4.0, 9.6, d=.1), "d": P(6.0, 11.4, d=.2)},
        [{"at": .6, "ball": [[2.8, 4.0], [3.0, 14.8]], "h": 4.4, "dur": 1.3}, {"at": 1.9, "zone": [.4, 13.2, 7.6, 15.8], "label": "FUNDO"},
         {"at": 1.0, "move": "c", "to": [3.6, 12.8], "dur": 1.0},
         {"at": .6, "caption": "Bola alta para o fundo"}, {"at": 2.2, "caption": "Vocês *voltam para o jogo*"}], dur=4.8),
  cta("Você é melhor no *ataque* ou na *defesa*?")])

# 28/12 SEG · TÊNIS — Devolução e subida
REELS["1228"] = dict(sport="tenis", bpm=124, seed=16, scenes=[
  hook("TÊNIS · ATAQUE", ["Devolva e", "*suba*"], "pressão no segundo saque", fs=130),
  court("1", "Segundo saque *fraco*", {"y": P(2.4, 22.6, "me", "VOCÊ"), "s": P(6.2, -.4, d=.1)},
        [{"at": .7, "ball": [[6.2, -.2], [3.6, 16.4]], "h": 1.4, "z0": 2.6, "dur": .9},
         {"at": .7, "move": "y", "to": [3.2, 20.8], "dur": .9},
         {"at": .7, "caption": "No segundo saque, *dê um passo à frente*"}, {"at": 2.4, "caption": "Pegue a bola *subindo*"}]),
  court("2", "Paralela e *rede*", {"y": P(3.2, 20.8, "me", "VOCÊ"), "s": P(6.2, -.2, d=.1)},
        [{"at": .5, "ball": [[3.2, 20.6], [2.6, 3.0]], "h": .8, "dur": .8}, {"at": .7, "arrow": [[3.2, 20.6], [3.6, 15.0]], "dur": .8},
         {"at": .8, "move": "y", "to": [3.6, 15.0], "dur": 1.1}, {"at": 1.4, "move": "s", "to": [2.6, 1.0], "dur": .7},
         {"at": 2.2, "zone": [1.37, 13.0, 5.48, 16.6], "label": "VOLEIO"},
         {"at": .5, "caption": "Devolva *na paralela*, funda"}, {"at": 2.3, "caption": "Siga a bola e *feche a rede*"}]),
  points("CHECKLIST", "Antes de *subir*", [("Devolução *funda*", None), ("Siga a *direção* da bola", None), ("*Split step* antes do voleio", None)], icon="check", top=680),
  cta("Você já tentou *devolver e subir*?")])

# 29/12 TER · BT — Smash ou lob
REELS["1229"] = dict(sport="bt", bpm=114, seed=17, scenes=[
  hook("BEACH TENNIS · DECISÃO", ["Smash", "ou *lob*?"], "decida em 1 segundo", fs=140),
  court("1", "Bola *na frente*: smash", {"a": P(4.0, 6.0, "me", "VOCÊ"), "b": P(1.8, 4.6, "mate"), "c": P(2.4, 12.6, d=.1), "d": P(5.6, 12.6, d=.2)},
        [{"at": .6, "ball": [[2.4, 12.4], [4.0, 6.8]], "h": 3.2, "dur": 1.0, "path": False},
         {"at": 1.7, "ball": [[4.0, 6.6], [4.0, 12.0]], "h": .1, "z0": 2.8, "dur": .4}, {"at": 2.1, "mark": [4.0, 12.0], "m": "ok"},
         {"at": .6, "caption": "Bola chegando *na sua frente* e você parado?"}, {"at": 2.1, "caption": "*Smash*"}]),
  court("2", "Bola *atrás*: lob", {"a": P(4.0, 6.0, "me", "VOCÊ"), "b": P(1.8, 4.6, "mate"), "c": P(2.4, 11.6, d=.1), "d": P(5.6, 11.6, d=.2)},
        [{"at": .6, "ball": [[2.4, 11.4], [4.2, 2.6]], "h": 4.2, "dur": 1.2}, {"at": .7, "move": "a", "to": [4.2, 3.4], "dur": 1.0},
         {"at": 1.9, "ball": [[4.2, 2.8], [4.0, 14.8]], "h": 4.4, "dur": 1.2}, {"at": 3.1, "zone": [1.0, 13.2, 7.0, 15.8], "label": "FUNDO"},
         {"at": .6, "caption": "Correndo *para trás*?"}, {"at": 2.2, "caption": "Devolva de *lob*: forçar o smash é erro"}]),
  flip("A REGRA", "Na *dúvida*", "Smash correndo para trás, sem equilíbrio", "Lob alto e fundo para recomeçar o ponto", note="Smash bom é smash *com os pés parados*."),
  cta("Você *força o smash* ou devolve de lob?")])

# 30/12 QUA · TÊNIS — Retrospectiva 2026
REELS["1230"] = dict(sport="tenis", bpm=124, seed=18, scenes=[
  hook("TÊNIS · RETROSPECTIVA", ["*2026*", "em 30 s"], "os campeões do ano", fs=170),
  {"type": "rows", "dur": 5.2, "tag": "GRAND SLAMS · MASCULINO", "head": "Os *4 grandes*", "hfs": 72, "top": 520, "gap": 200,
   "rows": [["AUS OPEN", "Carlos *Alcaraz*"], ["ROLAND GARROS", "Alexander *Zverev*"], ["WIMBLEDON", "Jannik *Sinner*"], ["US OPEN", "Alexander *Zverev*"]]},
  {"type": "rows", "dur": 5.2, "tag": "GRAND SLAMS · FEMININO", "head": "Os *4 grandes*", "hfs": 72, "top": 520, "gap": 200,
   "rows": [["AUS OPEN", "Elena *Rybakina*"], ["ROLAND GARROS", "Mirra *Andreeva*"], ["WIMBLEDON", "Linda *Nosková*"], ["US OPEN", "Elena *Rybakina*"]]},
  {"type": "stat", "dur": 4.4, "tag": "COPA DAVIS", "value": 4, "suffix": "ª", "head": "Itália campeã *seguida*", "sub": "Primeira vez desde os EUA de *1968–72*"},
  {"type": "rows", "dur": 4.6, "tag": "FINAIS DO ANO", "head": "Os *mestres*", "hfs": 72, "top": 560, "gap": 250, "lw": 230,
   "rows": [["ATP FINALS", "Carlos *Alcaraz*", "6-2, 7-6 sobre Zverev, em Turim"], ["WTA FINALS", "Mirra *Andreeva*", "invicta na estreia, aos 19 anos"]]},
  cta("Qual foi o *seu* destaque de 2026?")])

# 31/12 QUI · BT — Contagem 2027
REELS["1231"] = dict(sport="bt", bpm=118, seed=19, scenes=[
  hook("31 DE DEZEMBRO", ["Último", "*ponto* de 2026"], "obrigado por jogar com a gente", fs=100),
  {"type": "countdown", "dur": 6.6, "year": "2027", "text": "Feliz *Ano Novo!*", "step": .9},
  points("PARA 2027", "Bora *jogar mais*", [("Mais *horas* na areia", None), ("Mais *torneios*", None), ("Mais *amigos* em quadra", None)], icon="check", top=680),
  cta("Qual é a sua *meta* para 2027?")])

for k, r in REELS.items(): r["cover_t"] = 2.5
