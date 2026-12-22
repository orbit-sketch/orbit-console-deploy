#!/usr/bin/env bash
# Installs the release APK on the running emulator, opens it, and checks it is still running 25 seconds later.
# Runs inside reactivecircus/android-emulator-runner through the silent shell, so its output stays private.
set -euo pipefail
apk="$RUNNER_TEMP/orbit.apk"
adb wait-for-device
adb install -r "$apk"
adb shell pm list packages | grep -q "package:$PACKAGE" || { echo "::error::$PACKAGE is not installed"; exit 1; }
adb logcat -c || true
adb shell monkey -p "$PACKAGE" -c android.intent.category.LAUNCHER 1
sleep 25
pid=$(adb shell pidof "$PACKAGE" | tr -d '\r' || true)
adb logcat -d -b crash > "$RUNNER_TEMP/crash.log" || true
mkdir -p "$RUNNER_TEMP/silent"
adb exec-out screencap -p > "$RUNNER_TEMP/silent/emulator-screen.png" || true
if [ -z "$pid" ] || grep -q "$PACKAGE" "$RUNNER_TEMP/crash.log"; then
  cat "$RUNNER_TEMP/crash.log"
  adb logcat -d -t 400 > "$RUNNER_TEMP/logcat.txt" || true
  grep -iE "ReactNative|AndroidRuntime|$PACKAGE|expo" "$RUNNER_TEMP/logcat.txt" || true
  echo "::error::Orbit did not stay open on the emulator"
  exit 1
fi
echo "Orbit is running (pid $pid) 25 s after launch"
adb shell dumpsys window | grep -E "mCurrentFocus" || true
