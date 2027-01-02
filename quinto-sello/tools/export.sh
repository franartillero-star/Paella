#!/bin/bash
# export.sh [arm64|x86_64]: APK de lanzamiento firmado. La clave se crea la primera vez en build/ (no se sube a git: guardala)
cd "$(dirname "$0")/.."; A=${1:-arm64}; W=$(mktemp -d); cp -r --reflink=auto game "$W/game"; P=$W/game/export_presets.cfg; K=$PWD/build/quintosello.keystore; PW=$PWD/build/quintosello.keystore.password.txt; mkdir -p build
[ -f "$K" ] || { umask 077; head -c 18 /dev/urandom | base64 | tr -d '/+=\n' > "$PW"; keytool -genkeypair -keystore "$K" -alias quintosello -keyalg RSA -keysize 3072 -validity 12000 -storepass:file "$PW" -dname "CN=Melilla Las Cronicas del Quinto Sello" 2>/dev/null; }
[ $A = x86_64 ] && sed -i 's/^architectures\/arm64-v8a=true/architectures\/arm64-v8a=false/;s/^architectures\/x86_64=false/architectures\/x86_64=true/' $P
export GODOT_ANDROID_KEYSTORE_RELEASE_PATH=$K GODOT_ANDROID_KEYSTORE_RELEASE_USER=quintosello GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD="$(cat "$PW")"
O=$PWD/build/MelillaQuintoSello$([ $A = x86_64 ] && echo -x86_64).apk
godot --headless --path "$W/game" --export-release Android "$W/e.apk" 2>&1 | grep -E "ERROR|WARN|error|DONE"
python3 tools/repack.py "$W/e.apk" "$W/r.apk" && zipalign -f -p 4 "$W/r.apk" "$W/a.apk" && apksigner sign --ks "$K" --ks-key-alias quintosello --ks-pass "file:$PW" --out "$O" "$W/a.apk" && rm -f "$O.idsig"; rm -rf "$W"
zipalign -c -p 4 "$O" && echo alineado; ls -la "$O"
