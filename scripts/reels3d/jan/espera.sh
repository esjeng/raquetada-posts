#!/bin/bash
# espera.sh n...: aguarda o fim (de hoje, após 10:15) de cada reel
for n in "$@"; do nn=$(printf %02d $n); while ! sed -n '/10:17:04 inicio 126/,$p' /home/claude/jan/fila.log | grep -q " fim $nn "; do sleep 3; done; done
