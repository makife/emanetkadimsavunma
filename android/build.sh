#!/bin/bash
# Gradle gerekmez: aapt, dx, zipalign, apksigner (Ubuntu: apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java)
set -e; cd "$(dirname "$0")/.."; J=/usr/lib/android-sdk/platforms/android-23/android.jar; B=android/build; rm -rf $B; mkdir -p $B/{classes,apk/assets}; W=$B/apk/assets/www
node tools/www.mjs $W
javac -nowarn -source 8 -target 8 -bootclasspath $J -d $B/classes $(find android/java -name '*.java'); dalvik-exchange --dex --min-sdk-version=24 --output=$B/apk/classes.dex $B/classes
aapt package -f -M android/AndroidManifest.xml -S android/res -I $J -F $B/base.apk -0 arsc
(cd $B/apk; aapt add ../base.apk classes.dex $(find assets -type f) >/dev/null); zipalign -f -p 4 $B/base.apk $B/aligned.apk
K=android/usturlap.keystore; [ -f $K ] || keytool -genkeypair -keystore $K -storetype PKCS12 -alias usturlap -keyalg RSA -keysize 2048 -validity 10000 -storepass "$(tee android/keystore-parola.txt < <(openssl rand -hex 12))" -dname "CN=Usturlap"
apksigner sign --ks $K --ks-key-alias usturlap --ks-pass file:android/keystore-parola.txt --min-sdk-version 24 --out Emanet.apk $B/aligned.apk; rm -f Emanet.apk.idsig
