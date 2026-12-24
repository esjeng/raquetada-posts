#!/bin/bash
# fila de renderização: rq.sh <nome do trabalhador>; lê números de fila.txt
cd /home/claude/jan
while true; do
  n=$(flock fila.lock bash -c 'x=$(head -n1 fila.txt); sed -i 1d fila.txt; echo $x')
  [ -z "$n" ] && { [ -e fila.fim ] && break; sleep 5; continue; }
  nn=$(printf %02d $n); echo "$(date +%T) inicio $nn" >> fila.log
  python3 -W ignore reel.py $n r > r/$nn.log 2>&1; echo "$(date +%T) fim $nn rc=$?" >> fila.log
done
