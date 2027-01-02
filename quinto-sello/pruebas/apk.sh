#!/bin/bash
# apk.sh: saca el juego de dentro del APK y lo hace jugar. Caza lo que se queda fuera al empaquetar (en la 7.0 faltaba el fichero de los tejados).
cd "$(dirname "$0")/.." || exit 1; A=$PWD/build/MelillaQuintoSello.apk; D=$(mktemp -d); O=$PWD/build/pruebas; mkdir -p $O
unzip -q "$A" 'assets/*' -d $D; cp game/scripts/{robot,jugador}.gd $D/assets/scripts/; cd $D/assets || exit 1
P="mudo:1;nueva:fran;est_:14;pas:14;sinpos:1;sol_:0;dios:1;esp:3"
j(){ local n=$1; shift; timeout 400 godot --headless --path . --fixed-fps 60 --audio-driver Dummy -- --limpio "$@" > $O/apk_$n.txt 2>&1; echo "$n: errores $(grep -v 'still in use' $O/apk_$n.txt | grep -c ERROR)  $(grep -h 'FIN \|arr p=\|FIN$' $O/apk_$n.txt | tail -1 | cut -c1-110)"; }
j historia --robot=historia --rapido --hasta=9 --heroe=joserra & j secreto --robot=historia --rapido --desde=32 --dios --sec=s3 & j faro --robot=jefes --jefes=farazo --ava=18 --vm=17 &
j azotea "--foto=$P;va:r,772,810;limpia:0;w:560;limpia:0;escal:0;w:10;b:16,3;b:0,1;w:260;arr:0;q" & wait
j otra "--foto=$P;va:a,850,830;w:90;va:d3,10,8;w:60;va:casas,9,9;w:60;va:r,846,880;w:60;limpia:0;juego:bus,0;w:100;auto:1;w:400;arr:0;q"; rm -rf $D
