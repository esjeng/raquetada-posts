# Reels 3D com avatares e narração (@raquetada.br)

Gerador dos reels de 24 a 31/12/2026 (18h: números 124 a 131; 12h, guias: 226 a 231) e de janeiro/2027 (18h: 1 a 31; 12h, guias em 8 dias: 300 + dia): avatares "ela" e "ele", quadra ou areia, legendas em karaokê, música, efeitos e narração.

## Pastas
- `jan/`: montagem e desenho. `roteiro.py` (falas), `reels/rNN.py` (cenas de cada reel), `reel.py` (prévia e vídeo final), `posts.py` (legendas), `capas.py` (capa e story), `publica.py` (leva para a agenda com `aprovado: false`), `publica_guia.py` (guias das 12h: `midia` antes da aprovação, `agenda` depois do "aprovado", no lugar do carrossel do dia), `publica_dez.py` (troca a mídia de posts que já estão na agenda: `midia` antes da aprovação, `agenda` depois do "aprovado").
- `voz/`: narração. Voz 4 = Supertonic 3, voz M1 (`sid=5`), velocidade base 1,08.
- `r3d/`: leitura dos movimentos capturados (`bvh.py`, `mot4.py`).
- `mg.py` (música e efeitos) está em `scripts/motion/`.

Os caminhos são absolutos: `jan/` → `/home/claude/jan`, `voz/` → `/home/claude/voz`, `r3d/` → `/home/claude/r3d`, `mg.py` → `/home/claude/work/mg.py`.

## O que baixar
- Golpes: https://github.com/jdpulgarin/Tennis-MoCap (CC BY-SA 3.0, crédito no fim de cada reel) em `r3d/tmc/repo`, commit 9af88bb.
- Movimentos gerais: CMU Graphics Lab Motion Capture Database (os usados estão em `r3d/bvh`).
- Voz: `sherpa-onnx-supertonic-3-tts-int8-2026-05-11` (releases `tts-models` do k2-fsa/sherpa-onnx) em `voz/d_st3`.
- Tempo das palavras: `sherpa-onnx-nemo-stt_pt_fastconformer_hybrid_large_pc-int8` (releases `asr-models`) em `voz/d_ali` e `vits-piper-pt_BR-cadu-medium` em `voz/d_vits-piper-pt_BR-cadu-medium`.
- Conferência: `sherpa-onnx-whisper-small` em `/home/claude/tts`.
- `pip install sherpa-onnx onnxruntime onnx soundfile scipy phonemizer espeakng-loader opencv-python pillow playwright`; em `jan/`, `npm install`; `bash build.sh`; `gcc -O3 -march=native -ffast-math -shared -fPIC -o dtw.so dtw.c -lm` em `voz/`.

## Fazer um reel
1. Escrever as falas em `jan/roteiro.py` e as cenas em `jan/reels/rNN.py`.
2. Narração: `bash lote.sh NN.0 NN.1 …` faz tudo (gera, mede, desacelera o que ficou rápido e monta). Passo a passo: `python3 gera.py 0 1 6 NN.0 NN.1 …` → `medir2.py 0 1 NN.0 …` → `monta4.py NN.0 …` → `confere.py 0 1`.
3. Prévia em folha: `python3 reel.py NN f 1.1`. Só algumas cenas: `python3 cena.py NN 0:.5,2.1 3:1.4`. Vídeo final: `python3 reel.py NN r`.
4. `capas.py NN`, `asr.py NN` e `publica.py NN`.

## Pronúncia (em `voz/fala4.py`)
- `EN`: termos em inglês escritos como o brasileiro fala (smash → isméchi, backhand → béqui réndi).
- `FIX`: vogal aberta ou fechada forçada com acento (olho → ôlho, gelo → gêlo, mede → méde), depois de medir os formantes com `vogais.py`.
- "para" vira "pra" só na fala; a legenda mantém "para".

## Temas (opções das cenas)
- Natal: `NATAL=1` no arquivo do reel põe os gorros; efeitos `tree` (árvore), `gift` (presente) e `pisca` (varal de luzes).
- Réveillon: `s.k['branco']=1` (roupa branca), `s.k['sky']='noite'` (praia à noite) e efeito `fire` (fogos).
- Família: em `s.act(..., kt='avo' ou 'neta', esc=[escala, x, z])`.
- Taças: efeito `taca`. Rede que abaixa: `netdrop`.

## Guias "Cada X, um Y" (226 a 231)
Formato do reel mais visto do perfil ("Cada quadra, um solado"): pergunta, três casos (avatar em ação e objeto grande com os dois avatares atrás), dica final e tabela "Salve este guia".
- `jan/guia.py`: `resumo` (tabela final), `plateia` (os dois atrás do objeto).
- `jan/guia.js`, objetos: `bola` (aberta ao meio, feltro, terra, desgaste), `quica`, `monte`, `calcado` (meia, sapatilha, tênis), `conchas`, `calor`, `chove` (areia), `corda` (poli, multi, tripa), `cama` (cordas que afundam), `raq` (raquetes de vidro, mista e carbono, com face que cede), `oculos` (lente que tinge o fundo), `oc` (óculos nos avatares), `refletor`, `raios` (UV). Quadros: `tabela`, `regra`, `libras`.
- Céu da praia: `s.k['sky']='dia'`, `'nublado'` ou `'noite'`.
- Capa com enquadramento próprio: função `cena_capa()` no arquivo do reel.

## Voz em uso (desde 26/12/2026)
A narração é a mesma do reel "Cada quadra, um solado" (23/12): Kokoro-82M v1.0, voz `pm_alex`, licença Apache 2.0, português do Brasil pelo espeak `pt-br`, velocidade 1,0, sem efeitos.
- `jan/VOZ.txt` escolhe a voz (`alex`); `voz/narra.py alex [n.i ...]` grava as falas em `jan/voz_alex/` com o tempo de cada palavra (durações do próprio modelo, saída `/Clip_output_0` acrescentada em `model_dur.onnx`).
- Palavras em inglês e vogais que o espeak erra ficam no dicionário `EA` de `voz/narra.py`; quando a grafia não resolve, `FONE` troca o fonema direto (Slams, Wimbledon). Conferir com `asr.py`.
- A voz 4 (Supertonic) fica como opção antiga. A voz Miro não pode ser usada: a licença proíbe uso comercial.
- `jan/publica_voz.py n ...` troca só o vídeo de reels já aprovados e aponta a agenda para a nova versão; `jan/verifica.py n ...` confere se a agenda aponta para o vídeo final.

## Guias de janeiro (305, 310, 313, 316, 319, 322, 325 e 330)
Mesmo formato dos guias de dezembro, às 12h, em 8 dias (5, 10, 13, 16, 19, 22, 25 e 30/01). O reel das 18h desses dias continua. `publica_jan.py midia n ...` sobe os arquivos, `agenda n ...` põe às 12h com `aprovado: false` e `aprova n ...` libera depois do "aprovado".
- `jan/guia2.js`, objetos: `balanca` (raquete na balança, visor), `rqt` (raquete de tênis grande; `T` = batidas, `A` = quanto torce, `nua` = cordas somem), `podio`, `cabo` (cabo gigante, fita `seco`, `ader`, `acol`, `velho` ou `base`; `e` = [início, duração] do enrolar), `mao` (mão que segura o cabo), `suor`, `respinga`, `pinga`, `onda`, `desliza`, `biruta`, `vento`, `cheve` (setas no chão), `bloco` (piso em corte: `dura`, `saibro`, `grama`), `passa` (bola que atravessa o bloco e quica), `bandeira`, `chapa` (viseira, boné e chapéu soltos), `cobre` (na cabeça do avatar; ator com `sch=1`), `sombra`, `exposto`, `setas`, `marcas` (protetor no rosto), `garrafa` (`agua` ou `iso`, nível em `n`), `coco`, `paoq` (pão de queijo), `gotinhas`, `bk` e `corre` (bolas `verm`, `lar`, `verde` e `am`), `bastao`, `bisnaga`, `sprei`, `creme`, `nevoa`, `escudo`, `halo`.
- Quadros novos: `ficha` (etiqueta técnica), `relogio`, `troca` (troca de lado), `semana`.
- `jan/guia.py`: `BV` = bola com vento (`sem(i)` devolve o caminho sem vento).
- Crianças: `kt='mina'` ou `'mino'` com `esc=[escala, x, z]`. Bola do jogo com cor: `s.b=(B,None,dict(cor='#E8352B',s=2))`.
- `tst.py`: teste rápido de objetos em cenas soltas.

## Guias de janeiro, segunda leva (30x e 40x, 29/12)
- `3dd` = guia novo às 12h do dia dd (304, 307, 308, 311, 314, 317, 320, 321, 327, 328). `4dd` = versão em formato de guia de um reel que já estava programado, na mesma data e hora (402, 415, 419 às 12h, 423, 424, 426, 429). Os dois usam `posts.py` (`GJ` e `GA`).
- `publica_jan.py`: `midia n ...`, `agenda n ...` e `aprova n ...` para 3dd; `troca n ...` para 4dd, só depois do "aprovado" (tira a versão antiga daquele horário e põe a nova já aprovada).
- `jan/guia3.js`, objetos: `carro`, `pad` (raquete de areia grande: `mole`, `areia` com pano, `lasca`, `fita`, `capa`, `eixo` = ponto de apoio), `lata`, `tenisq` (`pisa`, `sola`), `degraus`, `raqueteira` (3, 6 ou 12; `term`), `entra`, `comida` (`prato`, `banana`, `paoovo`), `cloche`, `trama` (cordas em duas cores: `cv`, `ch`, `tv`, `th`), `corz` (corda que vibra: `none`, `botao`, `longo`), `rqh` (tamanho da cabeça `h`, ponto doce `doce`), `dedo`, `canhao`, `muro`. O `id` guarda o objeto pronto: para mudar o que ele tem (fita, por exemplo), use outro `id`.
- Quadros novos: `versus`, `fala`, `rank`, `onoma`, `notas`; a `tabela` aceita `cta` no lugar de "Salve este guia". `chip` não sobe acima de y=240.
- `asrv.py n ...` transcreve cada fala gravada; `folha.py saida.jpg colunas n ...` monta a folha de capas com data e hora; `resumo2.py saida.pdf n ...` monta o PDF com capa, story e legenda.

## "Comente aqui" (30/12)
Os 25 guias e 4 reels das 18h ganharam um final que pede comentário; os 51 reels de 31/12 a 31/01 abrem a legenda com a pergunta. Mesma pasta, data, hora, capa e story; na agenda só mudou o `sha`. Versão anterior: agenda do commit 366e189.
- `7dd` = guia do dia dd de janeiro, `831` e `832` = 31/12 às 12h e às 18h, `901`, `917` e `931` = reels das 18h. `ORIG` e `PEDE` ficam no fim de `jan/roteiro.py`; cada `reels/r7dd.py` só chama `versao(original, pergunta, resposta de exemplo)` de `jan/pede.py`.
- `jan/emenda.py n p t...` mostra a prévia da última cena; `n r` aproveita os quadros aprovados até a última pergunta e renderiza só o fim (cerca de 2 min por reel). `fe.sh n...` faz a fila, `confpede.py n...` confere e `compila.py saida.mp4` junta os finais em um vídeo para aprovação.
- `jan/legendas_pede.py` reescreve as legendas (a pergunta tem que se entender sozinha) e `jan/publica_pede.py tudo` troca vídeos e legendas depois do "aprovado".
- Regra do texto: pergunta aberta sobre o caso de quem assiste. Não pedir palavra, número ou emoji específico, nem para marcar alguém (o Instagram pode deixar de recomendar).
- No cartão `comenta` (`guia3.js`), o começo da digitação é `td`; `t1` é reservado para a saída do quadro.
