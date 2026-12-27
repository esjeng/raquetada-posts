#!/bin/bash
# espera os reels pedidos terminarem (só linhas depois da marca "guias janeiro")
cd /home/claude/jan; for k in $(seq 1 57); do F=1; for n in "$@"; do sed -n '/guias janeiro/,$p' fila.log | grep -q "fim $n rc" || F=0; done; [ $F = 1 ] && break; sleep 10; done; sed -n '/guias janeiro/,$p' fila.log | tail -n 6; date +%T
