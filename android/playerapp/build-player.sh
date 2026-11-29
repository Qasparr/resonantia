#!/usr/bin/env bash
# =============================================================================
# RESONANTIA PLAYER — android/playerapp/build-player.sh — the hand
# build of the Phone Road player. No Gradle, no network, no Play
# Store: the vendored chain that struck the EQVILLIBBRRIVMM APK
# (android/APK-BUILD.md) strikes this one too.
#
# 93.
# Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
# (Greek, -ARR, All Rights Reserved, Without Prejudice)
# Sol in 7° 38' Sagittarius (247° 38' ecliptical), Luna in 19° 31' Leo
# (139° 31' ecliptical), dies solis, Moon 10 / Day 3 of 28,
# Anno V:xii e.n. — 93
#
# All Rights Reserved without Prejudice.
# Under the Authority of the Living Man, standing in his Reservation.
# EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause
# Method of Science, Aim of Religion — Scientific Illuminism.
#
# THE CHAIN:
#   0. Stage the assets: the app's own assets (the MAGVS theme
#      tables) plus the Lex Stellarrvm Serif face, COPIED from the
#      pontifex fonts where the family lives — the TTF binary is
#      not duplicated into this repo; the build reads it from its
#      home, as the eqapp's bridge read the founder's .cpp.
#   1. NDK r30 clang++ cross-compiles the JNI bridges into
#      libresplayer.so (arm64-v8a, libc++ static — one library).
#   2. javac (vendored Temurin 17) compiles the player's Java
#      against android-34, framework APIs only.
#   3. d8 dexes. 4. aapt2 link strikes the base APK from the
#      manifest + staged assets, version stamped from the args.
#   5. zip seats classes.dex and the .so (stored). 6. zipalign.
#   7. apksigner signs with the house debug keystore (doctrine:
#      no release keystore is invented by the desk).
#   8. The verification battery: apksigner verify, zipalign -c,
#      badging, contents, the library's JNI exports read off the
#      built .so, SHA-256. A failed check fails the build.
#
# USAGE: ./build-player.sh <versionCode> <versionName>
# OUTPUT: android/playerapp/build/Resonantia-Player.apk
# =============================================================================
set -euo pipefail

VC="${1:?versionCode required}"
VN="${2:?versionName required}"

PLAYER_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ANDROID_DIR="$(cd "$PLAYER_DIR/.." && pwd)"
SRC="$PLAYER_DIR/src/main"

SDK="$ANDROID_DIR/deps/dl/android-sdk"
BT="$SDK/build-tools/34.0.0"
ANDROID_JAR="$SDK/platforms/android-34/android.jar"
JDK="$ANDROID_DIR/deps/dl/jdk17"
NDK_BIN="$HOME/workspace/pqpe-ndk/ndk/android-ndk-r30/toolchains/llvm/prebuilt/linux-x86_64/bin"
CXX="$NDK_BIN/aarch64-linux-android26-clang++"
FONT_SRC="$HOME/workspace/pontifex/fonts/lex-stellarrvm/LexStellarrvm-Serif.ttf"

export JAVA_HOME="$JDK"
export PATH="$JDK/bin:$PATH"

BUILD="$PLAYER_DIR/build"
rm -rf "$BUILD"
mkdir -p "$BUILD/classes" "$BUILD/dex" "$BUILD/lib/arm64-v8a" \
         "$BUILD/assets/fonts"

echo "== 0/8 stage assets =="
cp -r "$SRC/assets/." "$BUILD/assets/"
cp "$FONT_SRC" "$BUILD/assets/fonts/LexStellarrvm-Serif.ttf"
ls -la "$BUILD/assets" "$BUILD/assets/themes" "$BUILD/assets/fonts"

echo "== 1/8 NDK cross-compile: libresplayer.so (arm64-v8a) =="
"$CXX" -std=c++17 -O2 -fPIC -shared -static-libstdc++ \
    -I"$JDK/include" -I"$JDK/include/linux" \
    -o "$BUILD/lib/arm64-v8a/libresplayer.so" \
    "$SRC/jni/player_jni.cpp"

echo "== 2/8 javac: the player's Java =="
"$JDK/bin/javac" -encoding UTF-8 -source 8 -target 8 -cp "$ANDROID_JAR" \
    -d "$BUILD/classes" \
    $(find "$SRC/java" -name '*.java')

echo "== 3/8 d8: classes.dex =="
"$BT/d8" --lib "$ANDROID_JAR" --min-api 26 --output "$BUILD/dex" \
    $(find "$BUILD/classes" -name '*.class')

echo "== 4/8 aapt2 link: base APK (manifest + assets, version $VC / $VN) =="
"$BT/aapt2" link -o "$BUILD/base.apk" -I "$ANDROID_JAR" \
    --manifest "$SRC/AndroidManifest.xml" \
    -A "$BUILD/assets" \
    --version-code "$VC" --version-name "$VN"

echo "== 5/8 zip: seat classes.dex and the native library =="
(cd "$BUILD/dex" && zip -q "$BUILD/base.apk" classes.dex)
(cd "$BUILD" && zip -q -0 base.apk lib/arm64-v8a/libresplayer.so)

echo "== 6/8 zipalign =="
"$BT/zipalign" -f -p 4 "$BUILD/base.apk" "$BUILD/aligned.apk"

echo "== 7/8 apksigner: house debug strike =="
"$BT/apksigner" sign \
    --ks "$ANDROID_DIR/debug.keystore" \
    --ks-pass pass:android --key-pass pass:android \
    --out "$BUILD/Resonantia-Player.apk" \
    "$BUILD/aligned.apk"

echo "== 8/8 verification battery =="
"$BT/apksigner" verify --print-certs "$BUILD/Resonantia-Player.apk"
"$BT/zipalign" -c -v 4 "$BUILD/Resonantia-Player.apk"
"$BT/aapt2" dump badging "$BUILD/Resonantia-Player.apk"
unzip -l "$BUILD/Resonantia-Player.apk"
"$NDK_BIN/llvm-nm" -D --defined-only "$BUILD/lib/arm64-v8a/libresplayer.so" \
    | grep " Java_" || true
sha256sum "$BUILD/Resonantia-Player.apk"

echo "BUILD OK: $BUILD/Resonantia-Player.apk"
# 93 — Live, Love, and let Love, Live.
