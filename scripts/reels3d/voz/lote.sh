#!/bin/bash
# lote.sh chaves...: espera as tomadas, mede, acerta o ritmo e monta
cd /home/claude/voz; while pgrep -f "gera.py . 2 6" >/dev/null; do sleep 2; done
nice -n 6 python3 -W ignore medir2.py 0 1 "$@"
nice -n 6 python3 -W ignore - "$@" <<'P'
import sys,json; sys.path[:0]=["/home/claude/voz"]
from ritmo import *
K=set(sys.argv[1:]); V=json.load(open("vels.json")); k=0
for n,i,l in itens():
    if f"{n}.{i}" in K and l not in V:
        r=taxa(l)[0]
        if r and r>15.9: V[l]=round(1.08*15.2/r,2); k+=1
json.dump(V,open("vels.json","w"),ensure_ascii=False,indent=0); print("mais lentas",k)
P
(nice -n 6 python3 -W ignore gera.py 0 2 6 "$@" >/dev/null 2>&1 &); nice -n 6 python3 -W ignore gera.py 1 2 6 "$@" >/dev/null 2>&1; while pgrep -f "gera.py 0 2 6" >/dev/null; do sleep 2; done
nice -n 6 python3 -W ignore medir2.py 0 1 "$@"; nice -n 6 python3 -W ignore monta4.py "$@"; echo FIM
