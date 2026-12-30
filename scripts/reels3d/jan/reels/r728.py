from pede import *; from guia import resumo; import reels.r328 as B
def fim(_,X,L): s=resumo(L,'bt',[("Canhão","Ataca tudo",B.CNH),("Paredão","Devolve tudo",B.PAR),("Maestro","Comanda tudo",B.MAE)],ts=1.3,wk=370,s=52); s.k['sky']='dia'; return s
globals().update(versao(328,"Canhão, paredão ou maestro: qual é você?","Paredão, com orgulho",fim=fim))
