#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-or-later

# Builds AndriOS's APK on Linux alone: the app, its native pieces and ikernel from this tree;
# iOS's side and the GPU libraries, which need a Mac or a long build and which this fork has
# not changed, taken from iDroid's published APK of the version it forks.
# usage: scripts/repack-apk.sh OFFICIAL.apk   (ANDROID_HOME, ANDROID_NDK set)
set -e
official="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
cd "$(dirname "$0")/.."
O=build/apk
NDK="${ANDROID_NDK:?}"
CC="$NDK/toolchains/llvm/prebuilt/linux-x86_64/bin/aarch64-linux-android29-clang"
scripts/build.sh
rm -rf "$O" && mkdir -p "$O" && unzip -q "$official" 'assets/*' 'lib/*' -d "$O"
# Gradle's own, and iDroid Assistant, which carries iDroid's name and picture.
rm -rf "$O/assets/dexopt" "$O/assets/share" "$O/lib/arm64-v8a/libandroidx.graphics.path.so"
L="$O/lib/arm64-v8a"
"$(dirname "$CC")/llvm-strip" --strip-debug -o "$L/libikernel.so" build/android/ikernel
"$CC" -O2 -Wall -Wextra -shared -fPIC -o "$L/libidroidpanel.so" app/jni/display.c app/jni/video.c \
  -landroid -lnativewindow -llog -ldl
"$CC" -O2 -Wall -Wextra -fPIE -pie -o "$L/libidroidrelay.so" tools/display-relay.c
"$CC" -O2 -Wall -Wextra -fPIE -pie -o "$L/libidroidkeygrab.so" app/jni/keygrab.c
git describe --always --abbrev=64 --dirty --exclude='*' > "$O/assets/revision.txt"
printf 'name=%s\ncode=%s\n' "${VERSION_NAME:-0.15.1-andrios.1}" "$(git rev-list --count HEAD)" > "$O/version.properties"
[ -f build/debug.keystore ] || keytool -genkeypair -keystore build/debug.keystore -storepass android \
  -keypass android -alias debug -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=AndriOS"
# The Compose mapping only serves to read obfuscated stack traces; its download failed here.
./gradlew --console=plain --no-configuration-cache -q :app:assembleRelease \
  -x :app:produceReleaseComposeMapping -x :app:mergeReleaseComposeMapping
cp build/gradle/app/outputs/apk/release/app-release.apk "$O/andrios.apk"
ls -l "$O/andrios.apk"
