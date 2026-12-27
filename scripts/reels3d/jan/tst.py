# teste rápido de objetos: tst.py nome  -> /tmp/t_<nome>.png ; cenas definidas em T
import sys,os; from guia import *; from reel import sheet
def ver(S,ts,o,sport='tenis',cols=None): d="/home/claude/jan/r/tst_"+os.path.basename(o)[:-4]; T=pack(S,d,dict(sport=sport,caps=[],wipes=[],n=0)); sheet(d,T,ts,o,cols or len(ts)); print(o,round(T,2))
