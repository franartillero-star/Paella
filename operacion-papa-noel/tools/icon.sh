#!/bin/bash
# icon.sh dir_retratos dir_ui fuentes: icono adaptable y pantalla de carga
D=$1;U=$2;F=$3; T=$(mktemp -d)
convert -size 432x432 radial-gradient:'#c8202c'-'#3a0512' $T/bg.png
convert -size 432x432 xc:none \( $D/krampus.png -resize 330x330 \) -geometry +51+16 -composite \( $D/tanque.png -resize 175x175 \) -geometry +58+200 -composite \( $D/rubio.png -resize 175x175 \) -geometry +199+200 -composite \( $D/rockero.png -resize 195x195 \) -geometry +118+196 -composite $T/fg.png
cp $T/bg.png $U/icon_bg.png; cp $T/fg.png $U/icon_fg.png
convert $T/bg.png $T/fg.png -composite -gravity center -crop 312x312+0+0 +repage -resize 512x512 \( -size 512x512 xc:black -fill white -draw "roundrectangle 0,0 511,511 96,96" \) -alpha off -compose CopyOpacity -composite $U/icon.png
convert -size 1280x576 radial-gradient:'#1a2352'-'#04060f' -font $F/MountainsofChristmas-Bold.ttf -gravity center -fill '#fff2d8' -pointsize 62 -annotate +0-95 'Operación Salvar a' -stroke '#ffe9b8' -strokewidth 12 -fill '#e8232c' -pointsize 150 -annotate +0+20 'PAPÁ NOEL' -stroke none -fill '#e8232c' -annotate +0+20 'PAPÁ NOEL' $U/splash.png
