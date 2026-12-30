#!/bin/bash
# export.sh [arm64|x86_64]: APK de lanzamiento firmado
cd "$(dirname "$0")/.."; A=${1:-arm64}; P=game/export_presets.cfg; cp $P /tmp/ep.bak
[ $A = x86_64 ] && sed -i 's/^architectures\/arm64-v8a=true/architectures\/arm64-v8a=false/;s/^architectures\/x86_64=false/architectures\/x86_64=true/' $P
export GODOT_ANDROID_KEYSTORE_RELEASE_PATH=$PWD/build/papanoel.keystore GODOT_ANDROID_KEYSTORE_RELEASE_USER=papanoel GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD="$(cat build/papanoel.keystore.password.txt)"
O=$PWD/build/OperacionSalvarAPapaNoel$([ $A = x86_64 ] && echo -x86_64).apk
godot --headless --path game --export-release Android "$O" 2>&1 | grep -E "ERROR|WARN|error|DONE" ; mv /tmp/ep.bak $P
python3 tools/repack.py "$O" /tmp/rp.apk && zipalign -f -p 4 /tmp/rp.apk /tmp/ra.apk && apksigner sign --ks "$GODOT_ANDROID_KEYSTORE_RELEASE_PATH" --ks-key-alias papanoel --ks-pass file:build/papanoel.keystore.password.txt --out "$O" /tmp/ra.apk && rm -f /tmp/rp.apk /tmp/ra.apk "$O.idsig"
zipalign -c -p 4 "$O" && echo alineado; ls -la "$O"
