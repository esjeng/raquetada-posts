"""Carrosséis (12h) + metadados dos reels (18h) · 15 a 31/12/2026 · @raquetada.br"""
TN_WHO, BT_WHO = "quem joga com você", "sua dupla"
TN_TAGS = "#tênis #tenis #dicasdetenis #tenisbrasil #raquetada"
BT_TAGS = "#beachtennis #beachtennisbrasil #dicasbeachtennis #raquetada"

def cap(title, emo, body, cta, q, who, tags):
    return f"{title} {emo}\n\n{body}\n\n{cta}\n\n{q} 👇\n\n❤️ Curta, compartilhe com {who} e siga @raquetada.br para mais dicas\n\n{tags}"

DAYS = [  # (MMDD, dia, esporte)
 ("1215", "TER", "bt"), ("1216", "QUA", "tenis"), ("1217", "QUI", "bt"), ("1218", "SEX", "tenis"), ("1219", "SÁB", "bt"),
 ("1220", "DOM", "tenis"), ("1221", "SEG", "bt"), ("1222", "TER", "tenis"), ("1223", "QUA", "bt"), ("1224", "QUI", "tenis"),
 ("1225", "SEX", "bt"), ("1226", "SÁB", "tenis"), ("1227", "DOM", "bt"), ("1228", "SEG", "tenis"), ("1229", "TER", "bt"),
 ("1230", "QUA", "tenis"), ("1231", "QUI", "bt")]

C = {}   # carrosséis
R = {}   # metadados dos reels

# ------------------------------------------------------------------ 15/12 BT
C["1215"] = dict(slug="calor-verao", curto="Beach tennis no calor: 5 cuidados",
  tag="BEACH TENNIS · VERÃO", titulo=["JOGAR NO", "*CALOR*", "SEM SUFOCO"], sub="5 cuidados para o verão na areia.", capa_icone="bola",
  slides=[
    dict(kind="check", over="ANTES DE ENTRAR", titulo=["PREPARE O", "*CORPO*"], itens=[
      "Beba água *antes* de sentir sede", "Protetor solar 20 minutos antes de jogar", "Boné ou viseira e óculos esportivo", "Roupa clara e leve"]),
    dict(kind="cards", over="DURANTE O JOGO", titulo=["NA *AREIA*", "QUENTE"], cards=[
      ("HIDRATAÇÃO", "Goles de água a cada troca de lado, mesmo sem sede."),
      ("PAUSAS NA SOMBRA", "Aproveite os intervalos para sair do sol."),
      ("AREIA QUENTE", "Meia de areia protege os pés no meio do dia."),
    ], dica="Jogue no *início da manhã* ou no *fim da tarde*."),
    dict(kind="check", over="SINAL DE ALERTA", titulo=["HORA DE", "*PARAR*"], itens=[
      "Tontura ou dor de cabeça forte", "Cãibras que não passam", "Náusea ou cansaço fora do normal", "Pare, vá para a sombra e se hidrate"]),
  ],
  pergunta=["QUE HORAS VOCÊ", "*JOGA* NO VERÃO?"], pergunta_sub="Manhã, tarde ou noite? Conta aqui",
  story=dict(over="NOVO POST", titulo=["VOCÊ JOGA", "NO *CALOR*?"], cta=["Arraste pro post e veja", "*5 cuidados para o verão*"]),
  adesivo='enquete "Manhã / Fim de tarde / Noite"',
  caption=cap("Beach tennis no calor: 5 cuidados para o verão", "🏖️☀️", "Água antes de ter sede, protetor solar, pausas na sombra, meia para a areia quente e atenção aos sinais do corpo.", "Arraste e salve para não esquecer 👉", "Que horas você costuma jogar no verão?", BT_WHO, "#beachtennis #beachtennisbrasil #verao #calor #raquetada"))
R["1215"] = dict(slug="devolucao-3-alvos", curto="Devolução: 3 alvos",
  story=dict(over="NOVO REEL", titulo=["ONDE VOCÊ", "*DEVOLVE* O", "SAQUE?"], cta=["Toque no Reel e veja", "*os 3 alvos*"]),
  adesivo='enquete "Nos pés / Diagonal / Lob"',
  caption=cap("Devolução no beach tennis: 3 alvos", "🏖️", "Nos pés de quem sobe, na diagonal curta ou de lob na paralela. Devolução bem colocada tira o ataque do sacador.", "Assista até o fim e veja o resumo 🎬", "Qual alvo você mais usa?", BT_WHO, "#beachtennis #beachtennisbrasil #devolucao #taticabeachtennis #raquetada"))

# ------------------------------------------------------------------ 16/12 TÊNIS
C["1216"] = dict(slug="retrospectiva-slams", curto="Retrospectiva 2026: os Grand Slams",
  tag="TÊNIS · RETROSPECTIVA 2026", titulo=["OS CAMPEÕES", "DOS *GRAND*", "*SLAMS*"], sub="Quem levantou os 4 maiores troféus do ano.", capa_icone="placar",
  slides=[
    dict(kind="cards", over="MASCULINO", titulo=["3 CAMPEÕES,", "*4 TÍTULOS*"], cards=[
      ("AUSTRALIAN OPEN", "Carlos Alcaraz completou o Career Grand Slam: já tem os quatro grandes."),
      ("ROLAND GARROS E US OPEN", "Alexander Zverev ganhou os dois primeiros Grand Slams da carreira e chegou ao topo do ranking."),
      ("WIMBLEDON", "Jannik Sinner conquistou seu quinto título de Grand Slam."),
    ], dica="Zverev quebrou a sequência de *Alcaraz e Sinner*, que dividiram os 8 Slams de 2024 e 2025."),
    dict(kind="cards", over="FEMININO", titulo=["3 CAMPEÃS,", "*4 TÍTULOS*"], cards=[
      ("AUSTRALIAN OPEN E US OPEN", "Elena Rybakina venceu dois Grand Slams na mesma temporada."),
      ("ROLAND GARROS", "Mirra Andreeva, 19 anos, ganhou seu primeiro Grand Slam."),
      ("WIMBLEDON", "Linda Nosková foi campeã na grama de Londres."),
    ], dica="Andreeva ainda venceu o *WTA Finals*, invicta."),
    dict(kind="check", over="EM RESUMO", titulo=["2026 EM", "*4 FRASES*"], itens=[
      "Zverev ganhou os primeiros Slams aos 29 anos", "Alcaraz completou o Career Grand Slam", "Rybakina dominou as quadras duras", "Andreeva chegou ao topo aos 19"]),
  ],
  pergunta=["QUAL TÍTULO", "*MAIS TE MARCOU*?"], pergunta_sub="Conta nos comentários",
  story=dict(over="NOVO POST", titulo=["QUEM GANHOU", "OS *SLAMS*", "DE 2026?"], cta=["Arraste pro post e veja", "*a retrospectiva*"]),
  adesivo='quiz "Quem venceu Roland Garros 2026? Zverev / Alcaraz / Sinner"',
  caption=cap("Retrospectiva 2026: os campeões dos Grand Slams", "🎾🏆", "Zverev levou Roland Garros e o US Open, Alcaraz completou o Career Grand Slam na Austrália e Sinner venceu Wimbledon. No feminino, Rybakina ganhou dois, Andreeva brilhou em Paris e Nosková conquistou Wimbledon.", "Arraste para ver tudo 👉", "Qual título mais te marcou?", TN_WHO, "#tênis #tenis #grandslam #retrospectiva2026 #tenisprofissional #raquetada"))
R["1216"] = dict(slug="saque-mais-1", curto="Saque + 1",
  story=dict(over="NOVO REEL", titulo=["VOCÊ PLANEJA", "A *SEGUNDA*", "BOLA?"], cta=["Toque no Reel e veja", "*o saque + 1*"]),
  adesivo='enquete "Sempre / Às vezes / Nunca"',
  caption=cap("Saque + 1: a jogada que os profissionais mais repetem", "🎾", "Saque aberto para tirar o adversário da quadra e forehand no espaço vazio. O saque é a jogada 1; planeje a 2.", "Assista e veja a jogada animada 🎬", "Você já planeja a segunda bola?", TN_WHO, "#tênis #tenis #saque #taticatenis #dicasdetenis #raquetada"))

# ------------------------------------------------------------------ 17/12 BT
C["1217"] = dict(slug="posicao-dupla", curto="Ataque e defesa: a posição da dupla",
  tag="BEACH TENNIS · DUPLA", titulo=["ATAQUE OU", "*DEFESA*:", "ONDE FICAR"], sub="A posição da dupla em cada momento do ponto.",
  capa_diagrama=[("eu", .3, .62), ("par", .7, .62), ("adv", .3, .2), ("adv", .7, .2), ("zona", .08, .54, .92, .7, "ATAQUE")],
  slides=[
    dict(kind="tip", over="MOMENTO 1", n=1, titulo=["NO *ATAQUE*"], texto=["Os dois perto da rede, lado a lado.", "Raquetes altas, prontos para voleio e smash."], destaque="Lado a lado, sem buraco no meio.",
         diagrama=[("eu", .3, .6), ("par", .7, .6), ("adv", .3, .15), ("adv", .7, .15), ("zona", .08, .52, .92, .68, "REDE")], barra="JUNTOS NA REDE"),
    dict(kind="tip", over="MOMENTO 2", n=2, titulo=["NA *DEFESA*"], texto=["Os dois recuam juntos quando vem smash.", "Mais distância dá mais tempo para bloquear."], destaque="Recuar juntos, nunca um só.",
         diagrama=[("eu", .3, .85), ("par", .7, .85), ("adv", .4, .38), ("adv", .7, .3), ("zona", .08, .78, .92, .95, "FUNDO")], barra="JUNTOS NO FUNDO"),
    dict(kind="tip", over="ERRO COMUM", n=3, titulo=["UM NA REDE,", "*OUTRO ATRÁS*"], texto=["Abre um buraco em diagonal entre vocês.", "É o alvo preferido de quem ataca."], destaque="O ataque vai direto no buraco.",
         diagrama=[("eu", .3, .58), ("par", .7, .88), ("adv", .5, .3), ("bola", .5, .32, .55, .74), ("zona", .38, .66, .72, .8, "BURACO")], barra="EVITE O BURACO"),
  ],
  pergunta=["VOCÊS ANDAM", "*JUNTOS* NA QUADRA?"], pergunta_sub="Marque sua dupla",
  story=dict(over="NOVO POST", titulo=["SUA DUPLA", "ANDA *JUNTA*?"], cta=["Arraste pro post e veja", "*onde ficar*"]),
  adesivo='menção "Marque sua dupla"',
  caption=cap("Ataque ou defesa: onde a dupla deve ficar", "🏖️", "No ataque, os dois na rede, lado a lado. Na defesa, os dois recuam juntos. Um na rede e outro atrás abre o buraco que o adversário procura.", "Arraste e veja os diagramas 👉", "Vocês andam juntos na quadra?", BT_WHO, "#beachtennis #beachtennisbrasil #dupla #taticabeachtennis #raquetada"))
R["1217"] = dict(slug="contra-pe", curto="Contra-pé: a bola nas costas",
  story=dict(over="NOVO REEL", titulo=["JÁ TOMOU UM", "*CONTRA-PÉ*?"], cta=["Toque no Reel e veja", "*como aplicar*"]),
  adesivo='enquete "Já tomei / Já apliquei"',
  caption=cap("Contra-pé: a bola nas costas do adversário", "🏖️", "Puxe o adversário para um lado e, quando ele voltar correndo para o meio, jogue a bola de volta no mesmo lugar.", "Veja a jogada animada 🎬", "Você já tomou um contra-pé?", BT_WHO, "#beachtennis #beachtennisbrasil #tatica #contrape #raquetada"))

# ------------------------------------------------------------------ 18/12 TÊNIS
C["1218"] = dict(slug="inside-out", curto="Inside-out: o forehand invertido",
  tag="TÊNIS · ATAQUE", titulo=["INSIDE-OUT:", "O FOREHAND", "*INVERTIDO*"], sub="Contorne o backhand e ataque com o forehand.",
  capa_diagrama=[("eu", .28, .86), ("adv", .3, .08), ("bola", .28, .84, .22, .14), ("zona", .14, .02, .5, .25, "BACKHAND")],
  slides=[
    dict(kind="cards", over="O QUE É", titulo=["DAR A VOLTA", "*NA BOLA*"], cards=[
      ("O MOVIMENTO", "Você se desloca para o lado do backhand e bate de forehand."),
      ("A DIREÇÃO", "Para destros, a bola vai cruzada no backhand do adversário destro."),
    ], dica="Usa o seu golpe *mais forte* contra o golpe *mais fraco* dele."),
    dict(kind="check", over="QUANDO USAR", titulo=["A HORA", "*CERTA*"], itens=[
      "Bola no meio ou um pouco para o seu backhand", "Você tem tempo para se posicionar", "O backhand do adversário é o ponto fraco", "Para começar o ataque, não para salvar o ponto"]),
    dict(kind="cards", over="CUIDADO", titulo=["O LADO", "*ABERTO*"], cards=[
      ("ESPAÇO NO FOREHAND", "Ao contornar, você deixa a quadra aberta do lado do forehand."),
      ("SOLUÇÃO", "Bola funda e pesada, e volte rápido para o centro."),
    ], dica="Inside-out *curto* é convite para a paralela do adversário."),
  ],
  pergunta=["VOCÊ *CONTORNA*", "O BACKHAND?"], pergunta_sub="Conta como você ataca",
  story=dict(over="NOVO POST", titulo=["JÁ USOU O", "*INSIDE-OUT*?"], cta=["Arraste pro post e veja", "*quando usar*"]),
  adesivo='enquete "Sempre / Às vezes / O que é isso?"',
  caption=cap("Inside-out: o forehand invertido", "🎾", "Contornar o backhand para atacar de forehand coloca seu golpe mais forte no ponto fraco do adversário. Mas cuidado com a quadra aberta.", "Arraste para ver quando usar 👉", "Você contorna o backhand?", TN_WHO, "#tênis #tenis #forehand #insideout #taticatenis #raquetada"))
R["1218"] = dict(slug="paredao", curto="Contra o paredão",
  story=dict(over="NOVO REEL", titulo=["JOGA CONTRA", "UM *PAREDÃO*?"], cta=["Toque no Reel e veja", "*como vencer*"]),
  adesivo='enquete "Sou o paredão / Jogo contra um"',
  caption=cap("Como jogar contra o paredão", "🎾", "Bola curta para tirá-lo do fundo, depois passada ou lob. E mude o ritmo: o paredão gosta de bola sempre igual.", "Veja a estratégia animada 🎬", "Você é o paredão ou joga contra um?", TN_WHO, "#tênis #tenis #estrategia #taticatenis #raquetada"))

# ------------------------------------------------------------------ 19/12 BT
C["1219"] = dict(slug="presentes-natal", curto="Natal: presentes para quem joga beach tennis",
  tag="NATAL · BEACH TENNIS", titulo=["PRESENTES", "PARA QUEM", "*JOGA BT*"], sub="Ideias que todo jogador de areia usa.", capa_icone="raquete",
  slides=[
    dict(kind="cards", over="ATÉ R$ 100", titulo=["LEMBRANÇAS", "*CERTEIRAS*"], cards=[
      ("BOLAS DE BEACH TENNIS", "Nunca sobram. Tubo novo é sempre bem-vindo."),
      ("VISEIRA OU BONÉ", "Proteção para os jogos no sol do verão."),
      ("MUNHEQUEIRA", "Segura o suor e protege o punho."),
    ], dica="Na dúvida, *bolas*: todo mundo usa."),
    dict(kind="cards", over="PRESENTE MAIOR", titulo=["PARA", "*CAPRICHAR*"], cards=[
      ("BOLSA OU MOCHILA", "Com espaço para raquete, roupa e garrafa."),
      ("ÓCULOS ESPORTIVO", "Ajuda a ver a bola contra o sol no lob e no smash."),
      ("PROTETOR DE ARO", "Protege a raquete de batidas na areia."),
    ], dica="Raquete de presente? Só se a pessoa *já testou* o modelo."),
    dict(kind="check", over="O PRESENTE QUE NÃO ERRA", titulo=["EXPERIÊNCIA", "EM *QUADRA*"], itens=[
      "Pacote de aulas", "Reserva de quadra para jogar junto", "Inscrição em um torneio amador", "Clínica de fim de semana"]),
  ],
  pergunta=["O QUE VOCÊ", "*QUER GANHAR*?"], pergunta_sub="Marque quem vai te dar o presente",
  story=dict(over="NOVO POST", titulo=["O QUE PEDIR", "NO *NATAL*?"], cta=["Arraste pro post e veja", "*as ideias de presente*"]),
  adesivo='menção "Marque quem vai te dar o presente"',
  caption=cap("Natal: presentes para quem joga beach tennis", "🎁🏖️", "De bolas e viseira a bolsa, óculos e aulas. Ideias certeiras para quem vive na areia.", "Arraste e mande para quem vai te presentear 👉", "O que você quer ganhar?", "quem vai te dar o presente", "#natal #presentedenatal #beachtennis #beachtennisbrasil #raquetada"))
R["1219"] = dict(slug="smash-3-alvos", curto="Smash: 3 alvos",
  story=dict(over="NOVO REEL", titulo=["ONDE VOCÊ", "MIRA O", "*SMASH*?"], cta=["Toque no Reel e veja", "*os 3 alvos*"]),
  adesivo='enquete "Meio / Pés / Diagonal"',
  caption=cap("Smash no beach tennis: 3 alvos", "🏖️", "No meio da dupla, nos pés de quem está na rede ou na diagonal aberta. Smash bom é smash bem colocado.", "Veja os alvos animados 🎬", "Qual é o seu alvo do smash?", BT_WHO, "#beachtennis #beachtennisbrasil #smash #dicasbeachtennis #raquetada"))

# ------------------------------------------------------------------ 20/12 TÊNIS
C["1220"] = dict(slug="presentes-natal", curto="Natal: presentes para tenista",
  tag="NATAL · TÊNIS", titulo=["PRESENTES", "PARA", "*TENISTA*"], sub="Do overgrip à experiência em quadra.", capa_icone="raquete",
  slides=[
    dict(kind="cards", over="ATÉ R$ 100", titulo=["LEMBRANÇAS", "*CERTEIRAS*"], cards=[
      ("OVERGRIP", "Consumo garantido: todo tenista troca com frequência."),
      ("TUBOS DE BOLA", "Bola nova muda o jogo. Nunca é demais."),
      ("ANTIVIBRADOR E MUNHEQUEIRA", "Detalhes que todo mundo usa."),
    ], dica="Pergunte a *marca* de overgrip favorita."),
    dict(kind="cards", over="PRESENTE MAIOR", titulo=["PARA", "*CAPRICHAR*"], cards=[
      ("RAQUETEIRA", "Leva raquetes, roupa, calçado e garrafa."),
      ("ENCORDOAMENTO NOVO", "Um vale para trocar a corda na loja de confiança."),
      ("CALÇADO DE QUADRA", "Só com o tamanho e o tipo de piso certos."),
    ], dica="Raquete de presente? Só se a pessoa *já testou* o modelo."),
    dict(kind="check", over="O PRESENTE QUE NÃO ERRA", titulo=["EXPERIÊNCIA", "EM *QUADRA*"], itens=[
      "Pacote de aulas", "Horas de quadra reservadas", "Inscrição em um torneio", "Ingresso para um torneio profissional"]),
  ],
  pergunta=["O QUE VOCÊ", "*QUER GANHAR*?"], pergunta_sub="Marque quem vai te dar o presente",
  story=dict(over="NOVO POST", titulo=["O QUE O", "*TENISTA* QUER", "GANHAR?"], cta=["Arraste pro post e veja", "*as ideias de presente*"]),
  adesivo='enquete "Bolas / Raqueteira / Aulas"',
  caption=cap("Natal: presentes para tenista", "🎁🎾", "Overgrip, bolas, raqueteira, encordoamento novo e, o melhor de todos, mais tempo em quadra.", "Arraste e mande para quem vai te presentear 👉", "O que você quer ganhar?", "quem vai te dar o presente", "#natal #presentedenatal #tênis #tenis #raquetada"))
R["1220"] = dict(slug="devolucao-saque-forte", curto="Devolução contra saque forte",
  story=dict(over="NOVO REEL", titulo=["SAQUE *FORTE*", "TE ATRAPALHA?"], cta=["Toque no Reel e veja", "*3 ajustes*"]),
  adesivo='enquete "Muito / Um pouco / Nada"',
  caption=cap("Saque forte? Bloqueie", "🎾", "Um passo para trás, movimento curto e devolução funda no meio. Contra saque forte, devolver em jogo já é vitória.", "Veja os ajustes animados 🎬", "Qual saque te dá mais trabalho?", TN_WHO, "#tênis #tenis #devolucao #saque #dicasdetenis #raquetada"))

# ------------------------------------------------------------------ 21/12 BT
C["1221"] = dict(slug="praia-x-arena", curto="Verão: praia ou arena, o que muda",
  tag="21/12 · COMEÇOU O VERÃO", titulo=["PRAIA OU", "*ARENA*:", "O QUE MUDA"], sub="Ajustes para jogar bem nos dois.", capa_icone="bola",
  slides=[
    dict(kind="cards", over="NA PRAIA", titulo=["O *VENTO*", "MANDA"], cards=[
      ("VENTO", "Lob a favor do vento vai longe; contra, fica curto. Observe antes do ponto."),
      ("AREIA", "Mais fofa e irregular: passos curtos e base baixa."),
      ("SOL", "Na troca de lado, o sol muda de posição. Óculos ajudam."),
    ], dica="Na praia, *margem* vale mais que força."),
    dict(kind="cards", over="NA ARENA", titulo=["MAIS", "*CONSTANTE*"], cards=[
      ("SEM VENTO", "Bola mais previsível: dá para arriscar mais nos alvos."),
      ("AREIA FIRME", "Deslocamento mais rápido e saltos mais fáceis."),
      ("ILUMINAÇÃO", "À noite, atenção ao lob contra os refletores."),
    ], dica="Na arena, o jogo fica *mais rápido*."),
    dict(kind="check", over="NOS DOIS", titulo=["NÃO", "*MUDA*"], itens=[
      "Hidratação e protetor solar", "Aquecimento antes de jogar", "Comunicação com a dupla", "Bola em jogo ganha mais pontos"]),
  ],
  pergunta=["VOCÊ PREFERE", "*PRAIA* OU *ARENA*?"], pergunta_sub="Vota nos comentários",
  story=dict(over="COMEÇOU O VERÃO", titulo=["PRAIA OU", "*ARENA*?"], cta=["Arraste pro post e veja", "*o que muda*"]),
  adesivo='enquete "Praia / Arena"',
  caption=cap("Começou o verão: praia ou arena, o que muda no seu jogo", "🏖️☀️", "Na praia, vento, areia fofa e sol pedem margem. Na arena, o jogo é mais constante e mais rápido. Hidratação, protetor e comunicação valem nos dois.", "Arraste e veja os ajustes 👉", "Você prefere praia ou arena?", BT_WHO, "#verao #beachtennis #beachtennisbrasil #praia #raquetada"))
R["1221"] = dict(slug="lob-quem-cobre", curto="Lob por cima: quem cobre?",
  story=dict(over="NOVO REEL", titulo=["LOB POR CIMA:", "*QUEM* PEGA?"], cta=["Toque no Reel e veja", "*a troca de lado*"]),
  adesivo='menção "Marque sua dupla"',
  caption=cap("Lob por cima: quem cobre?", "🏖️", "O parceiro corre na diagonal e pega a bola de frente, e você troca de lado para fechar o buraco. Combine antes: \"minha!\" e \"troca!\".", "Veja a jogada animada 🎬", "Vocês trocam de lado no lob?", BT_WHO, "#beachtennis #beachtennisbrasil #lob #dupla #raquetada"))

# ------------------------------------------------------------------ 22/12 TÊNIS
C["1222"] = dict(slug="ferias-treino", curto="Férias: plano de treino de 2 semanas",
  tag="TÊNIS · FÉRIAS", titulo=["FÉRIAS:", "*2 SEMANAS*", "DE TREINO"], sub="Um plano simples para voltar melhor em janeiro.", capa_icone="placar",
  slides=[
    dict(kind="cards", over="SEMANA 1", titulo=["BASE E", "*CONSISTÊNCIA*"], cards=[
      ("TREINO 1", "Trocas cruzadas: 20 bolas seguidas sem errar, de cada lado."),
      ("TREINO 2", "Saque: 30 primeiros e 30 segundos saques com alvo."),
      ("TREINO 3", "Jogo de pontos, só valendo depois de 4 trocas."),
    ], dica="Objetivo da semana: *errar menos*."),
    dict(kind="cards", over="SEMANA 2", titulo=["ATAQUE E", "*REDE*"], cards=[
      ("TREINO 1", "Bola curta: aproximação na paralela e voleio."),
      ("TREINO 2", "Saque + 1: saque aberto e forehand no espaço."),
      ("TREINO 3", "Jogo de sets curtos, até 4 games."),
    ], dica="Objetivo da semana: *terminar pontos*."),
    dict(kind="check", over="PARA DAR CERTO", titulo=["REGRAS DO", "*PLANO*"], itens=[
      "3 treinos por semana já fazem diferença", "Aquecer 10 minutos antes", "Anotar o que melhorou", "Descansar entre os treinos"]),
  ],
  pergunta=["VAI TREINAR", "*NAS FÉRIAS*?"], pergunta_sub="Conta o seu plano",
  story=dict(over="NOVO POST", titulo=["VAI TREINAR", "NAS *FÉRIAS*?"], cta=["Arraste pro post e veja", "*o plano de 2 semanas*"]),
  adesivo='enquete "Vou treinar / Vou descansar"',
  caption=cap("Férias: plano de treino de 2 semanas", "🎾", "Semana 1 para consistência e saque; semana 2 para ataque e rede. Três treinos por semana já fazem diferença.", "Arraste e salve o plano 👉", "Vai treinar nas férias?", TN_WHO, "#tênis #tenis #treinodetenis #ferias #raquetada"))
R["1222"] = dict(slug="duplas-rede", curto="Duplas: o jogador da rede",
  story=dict(over="NOVO REEL", titulo=["ONDE FICA O", "JOGADOR DA", "*REDE*?"], cta=["Toque no Reel e veja", "*a posição certa*"]),
  adesivo='enquete "Adoro a rede / Prefiro o fundo"',
  caption=cap("Duplas no tênis: o jogador da rede", "🎾", "No meio do quadrado de saque, de frente para a rede, e pronto para cruzar e voleiar no meio. Na rede, quem se mexe pressiona.", "Veja a posição animada 🎬", "Você gosta de jogar na rede?", TN_WHO, "#tênis #tenis #duplas #voleio #raquetada"))

# ------------------------------------------------------------------ 23/12 BT
C["1223"] = dict(slug="fim-de-semana", curto="5 erros de quem joga só no fim de semana",
  tag="BEACH TENNIS · CUIDADOS", titulo=["5 ERROS DE", "QUEM JOGA", "*SÓ NO FDS*"], sub="E como evitar lesão e frustração.", capa_icone="bola",
  slides=[
    dict(kind="check", over="ERROS 1 E 2", titulo=["CHEGAR E", "*JÁ JOGAR*"], itens=[
      "Pular o aquecimento", "Jogar 4 horas seguidas depois de uma semana parado", "Comece com 10 minutos de bate-bola leve", "Aumente o tempo de jogo aos poucos"]),
    dict(kind="cards", over="ERROS 3 E 4", titulo=["CORPO", "*IGNORADO*"], cards=[
      ("SEM ÁGUA", "No calor, a desidratação chega rápido e derruba o rendimento."),
      ("DOR IGNORADA", "Dor que aumenta durante o jogo é sinal para parar."),
    ], dica="Corpo cansado *erra mais* e se machuca mais."),
    dict(kind="cards", over="ERRO 5", titulo=["SÓ JOGAR,", "*NUNCA TREINAR*"], cards=[
      ("O PROBLEMA", "Só jogando pontos, os mesmos erros se repetem."),
      ("A SOLUÇÃO", "Use 15 minutos para treinar um golpe antes do jogo."),
    ], dica="Um exercício por fim de semana já faz você *evoluir*."),
  ],
  pergunta=["QUAL DESSES", "*VOCÊ COMETE*?"], pergunta_sub="Seja sincero nos comentários",
  story=dict(over="NOVO POST", titulo=["JOGA SÓ NO", "*FIM DE*", "*SEMANA*?"], cta=["Arraste pro post e veja", "*os 5 erros*"]),
  adesivo='enquete "Só no fim de semana / Durante a semana também"',
  caption=cap("5 erros de quem joga beach tennis só no fim de semana", "🏖️", "Pular o aquecimento, jogar horas depois de uma semana parado, esquecer a água, ignorar a dor e nunca treinar um golpe.", "Arraste e veja como evitar 👉", "Qual desses você comete?", BT_WHO, "#beachtennis #beachtennisbrasil #saude #fimdesemana #raquetada"))
R["1223"] = dict(slug="jogada-ensaiada", curto="Jogada ensaiada",
  story=dict(over="NOVO REEL", titulo=["VOCÊS TÊM", "*JOGADA*", "*ENSAIADA*?"], cta=["Toque no Reel e veja", "*como combinar*"]),
  adesivo='menção "Marque sua dupla"',
  caption=cap("Jogada ensaiada: saque no corpo + voleio no meio", "🏖️", "Saque direto no corpo de quem recebe e a dupla, que já sabe, cruza para voleiar no meio. Combine com um sinal antes do saque.", "Veja a jogada animada 🎬", "Marque sua dupla de jogada ensaiada", BT_WHO, "#beachtennis #beachtennisbrasil #jogadaensaiada #dupla #raquetada"))

# ------------------------------------------------------------------ 24/12 TÊNIS
C["1224"] = dict(slug="licoes-natal", curto="Natal: 5 lições que o tênis ensina",
  tag="24 DE DEZEMBRO · NATAL", titulo=["5 LIÇÕES QUE", "O *TÊNIS*", "ENSINA"], sub="Para levar para a ceia e para a vida.", capa_icone="raquete",
  slides=[
    dict(kind="cards", over="LIÇÕES 1 E 2", titulo=["DENTRO DA", "*QUADRA*"], cards=[
      ("O PRÓXIMO PONTO", "Errou? O placar não volta. Foque na próxima bola."),
      ("RESPEITO", "Cumprimentar o adversário, ganhando ou perdendo."),
    ], dica="O tênis ensina a *recomeçar* a cada ponto."),
    dict(kind="cards", over="LIÇÕES 3, 4 E 5", titulo=["FORA DA", "*QUADRA*"], cards=[
      ("PACIÊNCIA", "Evoluir leva tempo e repetição."),
      ("HONESTIDADE", "Marcar a bola duvidosa a favor do outro lado."),
      ("AMIZADE", "Os melhores parceiros de jogo viram amigos."),
    ], dica="Obrigado por jogar *com a gente* em 2026."),
  ],
  pergunta=["FELIZ", "*NATAL*!"], pergunta_sub="Qual lição o tênis te ensinou?",
  story=dict(over="FELIZ NATAL", titulo=["O QUE O TÊNIS", "TE *ENSINOU*?"], cta=["Arraste pro post e veja", "*5 lições*"]),
  adesivo='caixa de perguntas "O que o tênis te ensinou?"',
  caption=cap("Natal: 5 lições que o tênis ensina", "🎄🎾", "Focar no próximo ponto, respeitar o adversário, ter paciência, ser honesto e fazer amigos. Feliz Natal para quem joga com a gente!", "Arraste e compartilhe 👉", "Qual lição o tênis te ensinou?", TN_WHO, "#natal #feliznatal #tênis #tenis #raquetada"))
R["1224"] = dict(slug="feliz-natal", curto="Feliz Natal",
  story=dict(over="FELIZ NATAL", titulo=["BOAS", "*FESTAS*!"], cta=["Toque no Reel e veja", "*nossa árvore de bolinhas*"]),
  adesivo='caixa de perguntas "Seu desejo para 2027"',
  caption=cap("Feliz Natal de quem vive o tênis com você", "🎄🎾", "Obrigado por jogar com a gente em 2026. Que venham bolas novas, zero dupla falta e mais horas em quadra.", "Assista até o fim 🎬", "Qual é o seu desejo para 2027?", TN_WHO, "#natal #feliznatal #tênis #tenis #raquetada"))

# ------------------------------------------------------------------ 25/12 BT
C["1225"] = dict(slug="familia", curto="Beach tennis em família",
  tag="25 DE DEZEMBRO · NATAL", titulo=["BEACH TENNIS", "EM *FAMÍLIA*"], sub="Como colocar todo mundo para jogar no feriado.", capa_icone="dupla",
  slides=[
    dict(kind="check", over="PARA COMEÇAR", titulo=["DEIXE", "*MAIS FÁCIL*"], itens=[
      "Quadra menor e rede mais baixa", "Bolas mais lentas para crianças", "Raquetes leves", "Regra livre: vale deixar quicar no começo"]),
    dict(kind="cards", over="3 JOGOS", titulo=["DIVERSÃO", "*GARANTIDA*"], cards=[
      ("RECORDE DA FAMÍLIA", "Quantas trocas seguidas sem a bola cair?"),
      ("ALVO NA AREIA", "Balde ou toalha como alvo: acertou, ganhou ponto."),
      ("REI DA QUADRA", "Quem ganha o ponto fica; quem perde dá lugar."),
    ], dica="O objetivo é *rir e jogar*, não ganhar."),
    dict(kind="check", over="CUIDADOS", titulo=["SOL E", "*SEGURANÇA*"], itens=[
      "Protetor solar em todo mundo", "Água para as crianças a cada pausa", "Evitar o sol do meio-dia", "Pausas na sombra"]),
  ],
  pergunta=["QUEM DA FAMÍLIA", "*JOGA COM VOCÊ*?"], pergunta_sub="Marque nos comentários",
  story=dict(over="FELIZ NATAL", titulo=["BEACH TENNIS", "EM *FAMÍLIA*?"], cta=["Arraste pro post e veja", "*3 jogos para todos*"]),
  adesivo='menção "Marque quem joga com você"',
  caption=cap("Beach tennis em família", "🎄🏖️", "Quadra menor, bola mais lenta e três jogos para colocar todo mundo na areia no feriado. Feliz Natal!", "Arraste e veja os jogos 👉", "Quem da família joga com você?", "a família", "#natal #familia #beachtennis #beachtennisbrasil #raquetada"))
R["1225"] = dict(slug="bate-bola-familia", curto="Bate-bola em família",
  story=dict(over="FELIZ NATAL", titulo=["BATE-BOLA", "EM *FAMÍLIA*"], cta=["Toque no Reel e veja", "*3 jogos*"]),
  adesivo='enquete "Vou jogar com a família / Vou descansar"',
  caption=cap("Bate-bola em família: 3 jogos para o Natal", "🎄🏖️", "Recorde de trocas, alvo na areia e rede baixa. Feliz Natal na areia!", "Assista e chame a família 🎬", "Quem da família você leva para a areia?", "a família", "#natal #familia #beachtennis #beachtennisbrasil #raquetada"))

# ------------------------------------------------------------------ 26/12 TÊNIS
C["1226"] = dict(slug="retrospectiva-finais", curto="Retrospectiva 2026: as finais do ano",
  tag="TÊNIS · RETROSPECTIVA 2026", titulo=["AS GRANDES", "*FINAIS*", "DO ANO"], sub="ATP Finals, WTA Finals e Copa Davis.", capa_icone="placar",
  slides=[
    dict(kind="cards", over="ATP FINALS · TURIM", titulo=["ALCARAZ", "*ENFIM*"], cards=[
      ("A FINAL", "Venceu Alexander Zverev por 6-2 e 7-6 e ganhou o primeiro ATP Finals da carreira."),
      ("O FEITO", "Entrou no grupo de Agassi, Federer e Djokovic: Career Grand Slam e ATP Finals."),
    ], dica="Alcaraz voltou de lesão no punho e fechou o ano *em alta*."),
    dict(kind="cards", over="WTA FINALS · RIAD", titulo=["ANDREEVA", "*INVICTA*"], cards=[
      ("A FINAL", "Mirra Andreeva venceu Elina Svitolina por 7-5 e 6-3."),
      ("O FEITO", "Ganhou os cinco jogos na estreia no torneio, aos 19 anos."),
    ], dica="Ano de *Roland Garros* e *WTA Finals* para Andreeva."),
    dict(kind="cards", over="COPA DAVIS · BOLONHA", titulo=["ITÁLIA", "*TETRA* SEGUIDA"], cards=[
      ("A FINAL", "Itália 2 x 1 Espanha, decidido nas duplas."),
      ("O HERÓI", "Lorenzo Musetti venceu todos os cinco jogos que disputou."),
      ("A HISTÓRIA", "Primeiro país com quatro títulos seguidos desde os EUA (1968–72)."),
    ], dica="Primeira final decidida nas *duplas* no formato atual, criado em 2019."),
  ],
  pergunta=["QUAL FINAL", "*VOCÊ VIU*?"], pergunta_sub="Conta nos comentários",
  story=dict(over="RETROSPECTIVA 2026", titulo=["AS GRANDES", "*FINAIS*", "DO ANO"], cta=["Arraste pro post e", "*relembre*"]),
  adesivo='quiz "Quem venceu o ATP Finals 2026? Alcaraz / Zverev / Sinner"',
  caption=cap("Retrospectiva 2026: as grandes finais do ano", "🎾🏆", "Alcaraz ganhou o primeiro ATP Finals, Andreeva foi invicta no WTA Finals e a Itália conquistou a quarta Copa Davis seguida.", "Arraste e relembre 👉", "Qual final você viu?", TN_WHO, "#tênis #tenis #atpfinals #wtafinals #copadavis #retrospectiva2026 #raquetada"))
R["1226"] = dict(slug="angulo-curto", curto="Ângulo curto cruzado",
  story=dict(over="NOVO REEL", titulo=["VOCÊ USA O", "*ÂNGULO*", "*CURTO*?"], cta=["Toque no Reel e veja", "*quando usar*"]),
  adesivo='enquete "Sempre / Às vezes / Nunca"',
  caption=cap("Ângulo curto cruzado: quando usar", "🎾", "Com bastante topspin, a bola cai curta e sai pela lateral, e a quadra inteira se abre para a próxima. Use em bola curta, dentro da quadra.", "Veja a jogada animada 🎬", "Você usa o ângulo curto?", TN_WHO, "#tênis #tenis #tatica #forehand #raquetada"))

# ------------------------------------------------------------------ 27/12 BT
C["1227"] = dict(slug="dicas-do-ano", curto="As 6 dicas de beach tennis do ano",
  tag="BEACH TENNIS · RETROSPECTIVA", titulo=["AS *6 DICAS*", "DO ANO"], sub="O melhor da @raquetada.br em 2026.", capa_icone="bola",
  slides=[
    dict(kind="cards", over="DICAS 1 A 3", titulo=["NO *JOGO*"], cards=[
      ("SAQUE + 1", "Sacou? Avance e leia a devolução."),
      ("DEVOLUÇÃO", "Nos pés de quem sobe ou na diagonal curta."),
      ("SMASH", "Bem colocado vale mais que forte."),
    ], dica="Lembra desses posts? *Salve* para revisar."),
    dict(kind="cards", over="DICAS 4 A 6", titulo=["NA *DUPLA*"], cards=[
      ("LADO A LADO", "Ataque e defesa sempre juntos, sem buraco no meio."),
      ("FALE NA HORA", "\"Minha!\" e \"troca!\" antes da bola chegar."),
      ("ERRO É DA DUPLA", "Ganham e perdem juntos."),
    ], dica="Dupla que conversa *joga melhor*."),
    dict(kind="check", over="PARA 2027", titulo=["O QUE", "*VEM AÍ*"], itens=[
      "Mais jogadas animadas", "Mais dicas de equipamento", "Mais desafios para treinar", "Conta o que você quer ver"]),
  ],
  pergunta=["QUAL DICA", "*MAIS TE AJUDOU*?"], pergunta_sub="E o que você quer ver em 2027?",
  story=dict(over="RETROSPECTIVA", titulo=["AS *6 DICAS*", "DO ANO"], cta=["Arraste pro post e", "*salve para revisar*"]),
  adesivo='caixa de perguntas "O que você quer ver em 2027?"',
  caption=cap("Beach tennis: as 6 dicas do ano", "🏖️", "Saque + 1, devolução, smash bem colocado, dupla lado a lado, comunicação e espírito de equipe. O melhor de 2026 em um só post.", "Arraste e salve 👉", "Qual dica mais te ajudou?", BT_WHO, "#beachtennis #beachtennisbrasil #retrospectiva2026 #dicasbeachtennis #raquetada"))
R["1227"] = dict(slug="defesa", curto="Defesa: baixa e firme",
  story=dict(over="NOVO REEL", titulo=["COMO", "*DEFENDER* O", "SMASH?"], cta=["Toque no Reel e veja", "*a defesa certa*"]),
  adesivo='enquete "Ataque / Defesa"',
  caption=cap("Defesa no beach tennis: baixa e firme", "🏖️", "Os dois recuam, raquete na frente, joelhos flexionados e devolução alta e funda. Na defesa, devolver é o objetivo.", "Veja a defesa animada 🎬", "Você é melhor no ataque ou na defesa?", BT_WHO, "#beachtennis #beachtennisbrasil #defesa #smash #raquetada"))

# ------------------------------------------------------------------ 28/12 TÊNIS
C["1228"] = dict(slug="metas-2027", curto="Metas 2027 para o seu tênis",
  tag="TÊNIS · 2027", titulo=["METAS", "*2027*", "NO TÊNIS"], sub="Como escolher metas que saem do papel.", capa_icone="placar",
  slides=[
    dict(kind="cards", over="REGRA 1", titulo=["META", "*MEDÍVEL*"], cards=[
      ("EM VEZ DE", "\"Melhorar o saque\"."),
      ("ESCREVA", "\"Colocar 7 de 10 segundos saques dentro até março\"."),
    ], dica="Se dá para *contar*, dá para *melhorar*."),
    dict(kind="check", over="REGRA 2", titulo=["UMA POR", "*TRIMESTRE*"], itens=[
      "Jan–mar: segundo saque", "Abr–jun: devolução", "Jul–set: rede e voleio", "Out–dez: jogo de pontos e torneios"]),
    dict(kind="cards", over="REGRA 3", titulo=["ACOMPANHE", "*O PROGRESSO*"], cards=[
      ("ANOTE", "Um caderno ou nota no celular depois de cada treino."),
      ("REVEJA", "No fim de cada mês, compare com o mês anterior."),
    ], dica="Meta anotada tem *muito mais chance* de sair do papel."),
  ],
  pergunta=["QUAL É A SUA", "*META* PARA 2027?"], pergunta_sub="Escreva nos comentários",
  story=dict(over="NOVO POST", titulo=["SUA META", "PARA *2027*?"], cta=["Arraste pro post e veja", "*como planejar*"]),
  adesivo='caixa de perguntas "Sua meta para 2027"',
  caption=cap("Metas 2027 para o seu tênis", "🎾", "Meta medível, uma por trimestre e progresso anotado. Assim o plano sai do papel.", "Arraste e monte o seu 👉", "Qual é a sua meta para 2027?", TN_WHO, "#tênis #tenis #metas2027 #treinodetenis #raquetada"))
R["1228"] = dict(slug="devolve-e-sobe", curto="Devolva e suba",
  story=dict(over="NOVO REEL", titulo=["DEVOLVER", "E *SUBIR*?"], cta=["Toque no Reel e veja", "*a jogada*"]),
  adesivo='enquete "Já tentei / Nunca tentei"',
  caption=cap("Devolva e suba: pressão no segundo saque", "🎾", "Passo à frente no segundo saque, devolução funda na paralela e subida para fechar na rede.", "Veja a jogada animada 🎬", "Você já tentou devolver e subir?", TN_WHO, "#tênis #tenis #devolucao #rede #raquetada"))

# ------------------------------------------------------------------ 29/12 BT
C["1229"] = dict(slug="metas-2027", curto="Metas 2027 para o seu beach tennis",
  tag="BEACH TENNIS · 2027", titulo=["METAS", "*2027*", "NA AREIA"], sub="5 objetivos para evoluir no próximo ano.", capa_icone="bola",
  slides=[
    dict(kind="cards", over="TÉCNICA", titulo=["NO SEU", "*JOGO*"], cards=[
      ("SAQUE", "Ter um saque de segurança que entra sempre."),
      ("VOLEIO", "Raquete alta e bloqueio curto em toda bola."),
    ], dica="Escolha *um golpe* por trimestre."),
    dict(kind="cards", over="DUPLA E JOGO", titulo=["NA *QUADRA*"], cards=[
      ("COMUNICAÇÃO", "Combinar a bola do meio e o lob antes de cada jogo."),
      ("TORNEIO", "Jogar pelo menos uma etapa amadora no ano."),
      ("FREQUÊNCIA", "Dois jogos por semana em vez de um."),
    ], dica="Meta com *data* sai do papel."),
    dict(kind="check", over="COMO ACOMPANHAR", titulo=["ANOTE", "*TUDO*"], itens=[
      "Placar dos jogos e duplas", "Erros que mais se repetem", "Golpe que melhorou no mês", "Próximo torneio na agenda"]),
  ],
  pergunta=["QUAL É A SUA", "*META* NA AREIA?"], pergunta_sub="Marque sua dupla e combinem",
  story=dict(over="NOVO POST", titulo=["SUA META", "NA *AREIA*?"], cta=["Arraste pro post e veja", "*5 objetivos*"]),
  adesivo='caixa de perguntas "Sua meta para 2027"',
  caption=cap("Metas 2027 para o seu beach tennis", "🏖️", "Saque de segurança, voleio firme, comunicação com a dupla, um torneio e mais jogos por semana.", "Arraste e escolha as suas 👉", "Qual é a sua meta na areia?", BT_WHO, "#beachtennis #beachtennisbrasil #metas2027 #raquetada"))
R["1229"] = dict(slug="smash-ou-lob", curto="Smash ou lob?",
  story=dict(over="NOVO REEL", titulo=["SMASH", "OU *LOB*?"], cta=["Toque no Reel e veja", "*como decidir*"]),
  adesivo='enquete "Forço o smash / Devolvo de lob"',
  caption=cap("Smash ou lob? Decida em 1 segundo", "🏖️", "Bola na frente e pés parados: smash. Correndo para trás: lob alto e fundo para recomeçar o ponto.", "Veja a decisão animada 🎬", "Você força o smash ou devolve de lob?", BT_WHO, "#beachtennis #beachtennisbrasil #smash #lob #raquetada"))

# ------------------------------------------------------------------ 30/12 TÊNIS
C["1230"] = dict(slug="2026-em-numeros", curto="2026 em números",
  tag="TÊNIS · RETROSPECTIVA 2026", titulo=["2026 EM", "*NÚMEROS*"], sub="O ano do tênis profissional em 4 números.", capa_icone="placar",
  slides=[
    dict(kind="cards", over="NÚMERO 1", titulo=["*2* SLAMS", "PARA ZVEREV"], cards=[
      ("ROLAND GARROS E US OPEN", "Os dois primeiros Grand Slams da carreira, aos 29 anos."),
      ("TOPO DO RANKING", "Chegou ao número 1 do mundo na temporada."),
    ], dica="Depois de *três finais* perdidas em Slams."),
    dict(kind="cards", over="NÚMERO 2", titulo=["*4* COPAS", "SEGUIDAS"], cards=[
      ("ITÁLIA", "2023, 2024, 2025 e 2026: tetracampeã da Copa Davis em sequência."),
      ("RECORDE", "Ninguém fazia isso desde os Estados Unidos de 1968 a 1972."),
    ], dica="Musetti foi o herói: *5 vitórias* em 5 jogos."),
    dict(kind="cards", over="NÚMEROS 3 E 4", titulo=["*2* E *19*"], cards=[
      ("2 SLAMS PARA RYBAKINA", "Australian Open e US Open na mesma temporada."),
      ("19 ANOS", "Idade de Mirra Andreeva ao ganhar Roland Garros e o WTA Finals."),
    ], dica="2027 começa em janeiro, no *Australian Open*."),
  ],
  pergunta=["QUEM VAI", "*DOMINAR* 2027?"], pergunta_sub="Deixe seu palpite",
  story=dict(over="RETROSPECTIVA 2026", titulo=["2026 EM", "*NÚMEROS*"], cta=["Arraste pro post e", "*relembre o ano*"]),
  adesivo='enquete "Alcaraz / Sinner / Zverev"',
  caption=cap("2026 em números no tênis", "🎾📊", "Zverev com seus primeiros dois Slams, a Itália com quatro Copas Davis seguidas, Rybakina com dois Slams e Andreeva campeã aos 19 anos.", "Arraste e relembre 👉", "Quem vai dominar 2027?", TN_WHO, "#tênis #tenis #retrospectiva2026 #tenisprofissional #raquetada"))
R["1230"] = dict(slug="retrospectiva-2026", curto="Retrospectiva 2026",
  story=dict(over="NOVO REEL", titulo=["*2026*", "EM 30", "SEGUNDOS"], cta=["Toque no Reel e veja", "*os campeões do ano*"]),
  adesivo='quiz "Quem venceu Wimbledon 2026? Sinner / Alcaraz / Zverev"',
  caption=cap("Retrospectiva 2026 em 30 segundos", "🎾🏆", "Os campeões dos Grand Slams, a quarta Copa Davis seguida da Itália, Alcaraz no ATP Finals e Andreeva invicta no WTA Finals.", "Assista e relembre 🎬", "Qual foi o seu destaque de 2026?", TN_WHO, "#tênis #tenis #retrospectiva2026 #grandslam #raquetada"))

# ------------------------------------------------------------------ 31/12 BT
C["1231"] = dict(slug="resolucoes-2027", curto="5 resoluções para 2027",
  tag="31 DE DEZEMBRO · RÉVEILLON", titulo=["5 RESOLUÇÕES", "PARA *2027*"], sub="De quem joga beach tennis e quer jogar mais.", capa_icone="dupla",
  slides=[
    dict(kind="check", over="RESOLUÇÕES 1 A 3", titulo=["EM *QUADRA*"], itens=[
      "Aquecer antes de todo jogo", "Treinar um golpe por mês", "Jogar pelo menos um torneio"]),
    dict(kind="check", over="RESOLUÇÕES 4 E 5", titulo=["FORA DA", "*QUADRA*"], itens=[
      "Cuidar do corpo: água, sono e alongamento", "Chamar um amigo novo para jogar"]),
    dict(kind="cards", over="OBRIGADO", titulo=["FELIZ", "*2027*!"], cards=[
      ("2026", "Obrigado por cada curtida, comentário e compartilhamento."),
      ("2027", "Mais dicas, mais jogadas animadas e mais areia."),
    ], dica="Bora jogar *mais* no ano novo."),
  ],
  pergunta=["QUAL É A SUA", "*RESOLUÇÃO*?"], pergunta_sub="Escreva nos comentários",
  story=dict(over="FELIZ ANO NOVO", titulo=["SUA", "*RESOLUÇÃO*", "PARA 2027?"], cta=["Arraste pro post e veja", "*5 ideias*"]),
  adesivo='caixa de perguntas "Sua resolução para 2027"',
  caption=cap("5 resoluções para 2027", "🎆🏖️", "Aquecer sempre, treinar um golpe por mês, jogar um torneio, cuidar do corpo e chamar um amigo novo para a areia. Feliz 2027!", "Arraste e escolha a sua 👉", "Qual é a sua resolução?", BT_WHO, "#anonovo #reveillon #beachtennis #beachtennisbrasil #raquetada"))
R["1231"] = dict(slug="contagem-2027", curto="Contagem para 2027",
  story=dict(over="FELIZ ANO NOVO", titulo=["BORA PARA", "*2027*!"], cta=["Toque no Reel e veja", "*a contagem*"]),
  adesivo='contagem regressiva "Ano Novo"',
  caption=cap("Último ponto de 2026", "🎆🏖️", "Obrigado por jogar com a gente este ano. Em 2027, mais horas na areia, mais torneios e mais amigos em quadra.", "Assista à contagem 🎬", "Qual é a sua meta para 2027?", BT_WHO, "#anonovo #reveillon #beachtennis #beachtennisbrasil #raquetada"))
