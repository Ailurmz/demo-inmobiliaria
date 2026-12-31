#!/bin/bash
# Renderiza todo. Retoma donde quedo. uso: render.sh carpeta_salida
O=${1:-./render}; cd "$(dirname "$0")"; mkdir -p $O/fijas
f(){ [ -f $O/fijas/$1.png ] || $2; }
for n in alvear laguna barranca terraza biblioteca; do f $n "python3 -B casas.py $n $O/fijas/$n.png 100 26"; done
for n in 08 13 18 20 23; do f h$n "python3 -B puerta.py foto $n $O/fijas/h$n.png 90 24"; done
python3 -B puerta.py d $O/d 64 0 9 14 85
python3 -B puerta.py d $O/d 64 0 1 14 85
python3 -B puerta.py m $O/m 40 0 1 14 88
for n in ventanal hogar comedor; do f $n "python3 -B puerta.py foto $n $O/fijas/$n.png 100 26"; done
for n in alvear-luz laguna-det barranca-det terraza-det biblioteca-det; do f $n "python3 -B casas.py $n $O/fijas/$n.png 100 26"; done
echo TERMINADO
