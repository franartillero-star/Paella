#!/bin/bash
# pruebas.sh [revisa|historia|extras|pareja|cinco|todo]: el robot (game/scripts/jugador.gd) juega solo y avisa de lo que falla.
# Usa hasta 4 copias a la vez, sin pantalla. Salidas en build/pruebas/. "todo" tarda unos 6 minutos.
cd "$(dirname "$0")/../game" || exit 1; O=../build/pruebas; mkdir -p $O; [ -d .godot ] || godot --headless --path . --import >/dev/null 2>&1; M=0
revisa(){ python3 ../pruebas/revisa_else.py | tail -1; local e; e=$(godot --headless --path . --import 2>&1 | grep -A1 "SCRIPT ERROR"); [ -z "$e" ] && echo "código: bien" || { echo "$e"; M=1; }; }
tramo(){ local n=$1; shift; timeout ${T:-900} godot --headless --path . --fixed-fps 60 -- --limpio --robot=historia --rapido "$@" > $O/$n.txt 2>&1; }
mira(){ for n in "$@"; do local f; f=$(($(grep -c "SCRIPT ERROR" $O/$n.txt)+$(grep -o "fallos=[0-9]*" $O/$n.txt | tail -1 | cut -d= -f2)+0)); if grep -q "FIN" $O/$n.txt && [ "$f" = 0 ]; then echo "$n: bien  $(grep FIN $O/$n.txt | tail -1 | cut -c1-90)"; else echo "$n: MAL ($f fallos) → build/pruebas/$n.txt"; M=1; fi; done; }
historia(){ tramo h1 --hasta=9 --heroe=joserra & tramo h2 --desde=9 --hasta=18 --heroe=fran & tramo h3 --desde=17 --hasta=26 --heroe=nacho & tramo h4 --desde=25 --hasta=33 --heroe=joaquin & wait; mira h1 h2 h3 h4; }
extras(){ local D="--desde=32 --dios"; for s in s1 s2 s3 s4; do tramo secreto_$s $D --sec=$s & done; wait; tramo recados1 $D --rec=abdel,raquel,samuel,chavala,abuela,senor & tramo recados2 $D --rec=chaval,enfermera,vijay,yamina,taxista,olvidados & wait
 tramo recados3 $D --rec=paco,encarni,pepe & tramo recados4 $D --rec=mimuna,hamed,marga & tramo recados5 $D --rec=toni,salomon,nora & tramo recados6 $D --rec=pura,loli,piston & wait
 tramo puertas1 $D --sal=d1,d2,d5 & tramo puertas2 $D --sal=d3,d4,d6,d7,d8 & wait; mira secreto_s1 secreto_s2 secreto_s3 secreto_s4 recados1 recados2 recados3 recados4 recados5 recados6 puertas1 puertas2; }
dos(){ local n=$1 c=$2; local S="--limpio --local --robot=historia --rapido --sig=ws://127.0.0.1:9/ --ntfy=http://127.0.0.1:9/ --code=$c"
 timeout ${T:-55} godot --headless --path . -- $S --red=host --yo=A$n $3 > $O/$n.1.txt 2>&1 & sleep .5; timeout ${T:-55} godot --headless --path . -- $S --red=join --yo=B$n --heroe=jose $4 > $O/$n.2.txt 2>&1 & wait
 echo "$n: entra $(grep -c 'jugando con' $O/$n.1.txt)$(grep -c 'jugando con' $O/$n.2.txt) vuelve $(grep -c reentra $O/$n.1.txt) errores $(cat $O/$n.?.txt | grep -c 'SCRIPT ERROR')  $(grep -h 'LEVANTADO\|FIN GEMELAS' $O/$n.1.txt | tail -1)"; }
pareja(){ dos corte QAZWSX "--desde=9 --hasta=10 --dios=1 --viste=1" "--corte=8,14 --hasta=10 --viste=1" & dos caida PKMWJN "--desde=9 --hasta=10 --cae=5" "--hasta=10 --lag=60 --loss=0.05" & wait; T=110 dos losas HGFDSA "--desde=16 --gem=g1,g2,g4" "--gem=1" & dos voz ZXCVBN "--desde=5 --hasta=7 --voz=1" "--hasta=7 --voz=1 --lag=60 --loss=0.05" & wait; }
grupo(){ local n=$1 c=$2 N=$3 i e; local S="--limpio --local --robot=historia --rapido --sig=ws://127.0.0.1:9/ --ntfy=http://127.0.0.1:9/ --code=$c --sois=$N"; local H=(x x jose joserra nacho joaquin); rm -f $O/$n.?.txt
 timeout ${T:-60} godot --headless --path . -- $S --red=host --yo=A$n $4 > $O/$n.1.txt 2>&1 &
 for i in $(seq 2 $N); do sleep .4; e="$5"; [ $i = $N ] && e="$5 $6"; timeout ${T:-60} godot --headless --path . -- $S --red=join --yo=B$i$n --heroe=${H[$i]} $e > $O/$n.$i.txt 2>&1 & done; wait
 local q=$(cat $O/$n.?.txt | grep -c 'jugando con') f=$(cat $O/$n.?.txt | grep -c 'SCRIPT ERROR'); echo "$n: entran $q de $N, vuelve $(grep -c reentra $O/$n.1.txt), errores $f"; [ $q -ge $N ] && [ $f = 0 ] || M=1; }
cinco(){ grupo cinco5 TRWQPK 5 "--desde=9 --hasta=10 --dios=1" "--hasta=10"; grupo corte3 MNHJKP 3 "--desde=9 --hasta=10 --dios=1" "--hasta=10" "--corte=8,14"; }
juegos(){ # carreras, futbito y escondite con 2, 3 y 5 moviles: todos tienen que contar el mismo final
 T=190 grupo jue2 WQHJKM 2 '--desde=32 --jue=moto:1,esc:0' '--jue=moto:1,esc:0'; iguales jue2; T=170 grupo jue3 RTPKMN 3 '--desde=32 --jue=fut:0,esc:0' '--jue=fut:0,esc:0'; iguales jue3; T=110 grupo jue5 FGHDSA 5 '--desde=32 --jue=moto:2' '--jue=moto:2'; iguales jue5
 T=230 grupo bus3 KWNHTR 3 '--desde=32 --jue=bus:0' '--jue=bus:0'; iguales bus3; T=200 grupo faro3 PQWMNH 3 '--desde=32 --jefe=farazo' '--jefe=farazo'; grep -h 'JEFE\|jefe acabado\|FIN RED\|FALLO' $O/faro3.?.txt | cut -c1-120; }
iguales(){ local f; f=$(grep -h 'JUEGO' $O/$1.?.txt | sed 's/ tic=[0-9]* ando=[0-9]*//; s/^.*JUEGO/JUEGO/' | sort | uniq -c); echo "$f" | cut -c1-260; grep -h 'FIN RED\|FALLO' $O/$1.?.txt | sort | uniq -c; }
case ${1:-todo} in revisa)revisa;; historia)historia;; extras)extras;; pareja)pareja;; cinco)cinco;; juegos)juegos;; todo)revisa;historia;extras;pareja;cinco;juegos;; esac; exit $M
