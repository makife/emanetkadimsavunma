#!/bin/bash
# Google Play için AAB. Gradle gerekmez: aapt2, dx, jarsigner. Önce android/build.sh çalışmış olmalı (sınıflar ve www oradan alınır)
set -e; cd "$(dirname "$0")/.."; J=/usr/lib/android-sdk/platforms/android-23/android.jar; B=android/build; A=$B/aab; rm -rf $A; mkdir -p $A/ham $A/m/base/{manifest,dex,assets}
aapt2 compile --dir android/res -o $A/res.zip
aapt2 link --proto-format -o $A/proto.apk -I $J --manifest android/AndroidManifest.xml --auto-add-overlay $A/res.zip
unzip -q $A/proto.apk -d $A/ham; M=$A/m/base; mv $A/ham/AndroidManifest.xml $M/manifest/; mv $A/ham/resources.pb $A/ham/res $M/; cp $B/apk/classes.dex $M/dex/; cp -r $B/apk/assets/www $M/assets/
python3 -c "import sys; v=b'1.18.1'; i=b'\x12'+bytes([len(v)])+v; open(sys.argv[1],'wb').write(b'\x0a'+bytes([len(i)])+i)" $A/m/BundleConfig.pb
rm -f Emanet.aab; (cd $A/m; zip -qr -X -D ../ham.aab BundleConfig.pb base)
jarsigner -keystore android/usturlap.keystore -storepass:file android/keystore-parola.txt -sigalg SHA256withRSA -digestalg SHA-256 -signedjar Emanet.aab $A/ham.aab usturlap >/dev/null
