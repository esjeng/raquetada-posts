#!/bin/bash
# fila das emendas: bash fe.sh n1 n2 ...
cd /home/claude/jan
for n in "$@"; do echo "$(date +%T) inicio $n" >> fe.log; python3 -W ignore emenda.py $n r > fe_$n.log 2>&1; echo "$(date +%T) fim $n rc=$?" >> fe.log; done; echo "$(date +%T) acabou" >> fe.log
