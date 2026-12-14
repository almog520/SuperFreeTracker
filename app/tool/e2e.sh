#!/usr/bin/env bash
# Runs the Patrol end-to-end tests on the running emulator.
# The emulator's camera sometimes kills the app mid-test (no crash in the app's own log),
# so a failed run is tried once more; each failure prints why Android stopped the app.
set -u
dump() {
  echo "::group::Android log (run $1)"
  adb logcat -d -b crash -b main -b system -v brief \
    AndroidRuntime:E DEBUG:* flutter:* CameraX:* ActivityManager:I lowmemorykiller:* *:F *:S | tail -300
  echo "::endgroup::"
}
for run in 1 2; do
  adb logcat -c || true
  # A hung emulator must not eat the whole job: each try gets 20 minutes.
  if timeout 20m "$HOME/.pub-cache/bin/patrol" test -t patrol_test/app_test.dart --verbose; then
    [ "$run" = 2 ] && echo "::warning::E2E passed on the second try; the first run failed (see the log above)."
    exit 0
  fi
  dump "$run"
done
exit 1
