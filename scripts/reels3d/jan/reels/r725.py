from pede import *; from guia import resumo; import reels.r325 as B
def fim(_,X,L): return resumo(L,'ten',[("5 a 8 anos","Vermelha",B.RED_),("8 a 10 anos","Laranja",B.ORA),("Perto dos 10","Verde",B.GRE)],ts=1.3,wk=430,s=50)
globals().update(versao(325,"Com quantos anos você começou a jogar?","Aos 35, e não parei mais",fim=fim))
