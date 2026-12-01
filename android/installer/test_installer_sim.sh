#!/usr/bin/env bash
# =====================================================================
#  TEST_INSTALLER_SIM.sh — SIMULATION BATTERY FOR THE OWNER'S INSTALL ROAD
#
#  Epigraph: "The install is the point of the APK."
#  Sol in Sagittarius, Luna in Virgo, dies Martis, Moon 10 / Day 5, Anno V:xii e.n. (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice)
#  Method of Science, Aim of Religion.
#
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#
#  MECHANISM: this harness runs the production installer
#  (install-resonantia-player.sh, beside this file) against stub
#  `adb` and `pkg` shims placed first on PATH, in a per-scenario
#  sandbox directory. The installer's hardcoded /sdcard/Download
#  paths are handled by sed-redirecting /sdcard/Download ->
#  $SANDBOX/Download on a COPY of the installer made inside the
#  sandbox (the SELF path is redirected by the same substitution);
#  the production script is NEVER edited for the test. The stub
#  adb is scriptable per scenario through environment variables:
#  STUB_PAIR_FAIL (pair exits nonzero), STUB_GOOD_PORTS (space-
#  separated connect ports that succeed), STUB_PM_PRESENT (0/1),
#  STUB_VERSION (dumpsys versionName). Connection state is held
#  in $ADB_STUB_STATE/connected_port, so `adb devices` reports a
#  device only after a successful connect (or a pre-seeded state).
#  Prompts are fed via stdin printf pipes.
#
#  DOCTRINE: a simulation swears logic, not a device. The live
#  A16 install remains the founder's gate, unchanged by any PASS
#  printed here.
#
#  USE: bash android/installer/test_installer_sim.sh
#  Exit 0 only if every scenario passes.
# =====================================================================

set -u

HERE="$(cd "$(dirname "$0")" && pwd)"
PROD="$HERE/install-resonantia-player.sh"
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT

PASS_COUNT=0
FAIL_COUNT=0
TOTAL_COUNT=0

report() { # $1=scenario id, $2=0 pass / 1 fail, $3=detail
  TOTAL_COUNT=$((TOTAL_COUNT + 1))
  if [ "$2" -eq 0 ]; then
    PASS_COUNT=$((PASS_COUNT + 1))
    echo "PASS $1 — $3"
  else
    FAIL_COUNT=$((FAIL_COUNT + 1))
    echo "FAIL $1 — $3"
  fi
}

# --- Stub shims -------------------------------------------------------
# MECHANISM: one stub bin for the whole battery; per-scenario
# behaviour rides entirely on the environment variables above and
# the per-scenario ADB_STUB_STATE directory.
STUB_BIN="$WORK/stub-bin"
mkdir -p "$STUB_BIN"

cat > "$STUB_BIN/adb" <<'STUB_EOF'
#!/usr/bin/env bash
# Stub adb — scriptable per scenario via env (see harness header).
set -u
STATE_DIR="${ADB_STUB_STATE:?ADB_STUB_STATE not set}"
mkdir -p "$STATE_DIR"
cmd="${1:-}"
[ $# -gt 0 ] && shift || true
case "$cmd" in
  start-server)
    exit 0 ;;
  devices)
    echo "List of devices attached"
    if [ -f "$STATE_DIR/connected_port" ]; then
      printf 'localhost:%s\tdevice\n' "$(cat "$STATE_DIR/connected_port")"
    fi
    exit 0 ;;
  pair)
    # $1 = localhost:PORT, $2 = code
    if [ "${STUB_PAIR_FAIL:-0}" = "1" ]; then
      echo "error: failed to pair" >&2
      exit 1
    fi
    echo "Successfully paired to $1"
    exit 0 ;;
  connect)
    # $1 = localhost:PORT
    port="${1##*:}"
    for good in ${STUB_GOOD_PORTS:-}; do
      if [ "$good" = "$port" ]; then
        printf '%s' "$port" > "$STATE_DIR/connected_port"
        echo "connected to $1"
        exit 0
      fi
    done
    echo "failed to connect to $1" >&2
    exit 1 ;;
  install)
    echo "Success"
    exit 0 ;;
  shell)
    sub="${1:-}"
    if [ "$sub" = "pm" ]; then
      # pm list packages
      if [ "${STUB_PM_PRESENT:-1}" = "1" ]; then
        echo "package:com.qasparr.resonantia.player"
      else
        echo "package:com.example.other"
      fi
      exit 0
    fi
    if [ "$sub" = "dumpsys" ]; then
      echo "    versionName=${STUB_VERSION:-0.4-stageC}"
      exit 0
    fi
    exit 0 ;;
  *)
    exit 0 ;;
esac
STUB_EOF
chmod +x "$STUB_BIN/adb"

cat > "$STUB_BIN/pkg" <<'STUB_EOF'
#!/usr/bin/env bash
# Stub pkg — the installer only calls it if adb is missing; with
# the stub adb first on PATH it should never run. Succeed anyway.
exit 0
STUB_EOF
chmod +x "$STUB_BIN/pkg"

# --- Sandbox builder ----------------------------------------------------
# MECHANISM: fresh sandbox per scenario: Download/ holds a dummy
# APK (unless the scenario removes it) and the path-redirected
# test copy of the installer; state/ holds the stub's connection.
# DOCTRINE: the sed runs on the copy only — production untouched.
make_sandbox() { # $1 = sandbox dir
  mkdir -p "$1/Download" "$1/state"
  sed -e "s|/sdcard/Download|$1/Download|g" "$PROD" > "$1/Download/install-resonantia-player.sh"
  printf 'dummy-apk-bytes' > "$1/Download/Resonantia-Player-v0.4-stageC.apk"
}

run_installer() { # $1=sandbox $2=input $3..=env assignments handled by caller via env prefix on this function is not possible; caller exports
  # Runs the sandboxed copy with stub PATH; output in $1/out.txt; exit code echoed.
  local sb="$1" input="$2"
  printf '%s' "$input" | PATH="$STUB_BIN:$PATH" ADB_STUB_STATE="$sb/state" \
    bash "$sb/Download/install-resonantia-player.sh" > "$sb/out.txt" 2>&1
  echo $?
}

# =====================================================================
# S1 — setup flow end-to-end
# =====================================================================
SB="$WORK/s1"; make_sandbox "$SB"
export STUB_PAIR_FAIL=0 STUB_GOOD_PORTS="37000" STUB_PM_PRESENT=1 STUB_VERSION="0.4-stageC"
rc=$(run_installer "$SB" "$(printf '11111\n123456\n37000\n')")
ok=0; detail=""
[ "$rc" -eq 0 ] || { ok=1; detail="exit=$rc (want 0); "; }
grep -q "PROVEN ON DEVICE" "$SB/out.txt" || { ok=1; detail="${detail}no PROVEN ON DEVICE; "; }
grep -q '^MODE="UPDATE"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}not rewritten to UPDATE; "; }
grep -q '^CONNECT_PORT_SAVED="37000"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}port 37000 not baked; "; }
[ "$ok" -eq 0 ] && detail="pair→connect→install→PROVEN, rewrote to UPDATE port 37000"
report S1 "$ok" "$detail"
# Keep the rewritten script + a proven output for S2/S3 to start from.
cp "$SB/Download/install-resonantia-player.sh" "$WORK/rewritten.sh"

# =====================================================================
# S2 — update flow on the rewritten script, already connected
# =====================================================================
SB="$WORK/s2"; make_sandbox "$SB"
# MECHANISM: replace the fresh SETUP copy with S1's rewritten form,
# re-redirecting its (already sandbox-s1) paths to this sandbox.
sed -e "s|$WORK/s1/Download|$SB/Download|g" "$WORK/rewritten.sh" > "$SB/Download/install-resonantia-player.sh"
printf '37000' > "$SB/state/connected_port"   # stub reports already-connected
export STUB_PAIR_FAIL=0 STUB_GOOD_PORTS="37000" STUB_PM_PRESENT=1
rc=$(run_installer "$SB" "")
ok=0; detail=""
[ "$rc" -eq 0 ] || { ok=1; detail="exit=$rc (want 0, no input fed); "; }
grep -q "PROVEN ON DEVICE" "$SB/out.txt" || { ok=1; detail="${detail}no PROVEN ON DEVICE; "; }
grep -q "Pairing port" "$SB/out.txt" && { ok=1; detail="${detail}pairing prompt appeared; "; }
grep -q '^MODE="UPDATE"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}mode lost; "; }
[ "$ok" -eq 0 ] && detail="already-connected update, no pairing prompts consumed, install+proof pass"
report S2 "$ok" "$detail"

# =====================================================================
# S3 — port-change re-bake
# =====================================================================
SB="$WORK/s3"; make_sandbox "$SB"
sed -e "s|$WORK/s1/Download|$SB/Download|g" "$WORK/rewritten.sh" > "$SB/Download/install-resonantia-player.sh"
# Saved port 37000 is dead; only the new port 38000 is good.
export STUB_PAIR_FAIL=0 STUB_GOOD_PORTS="38000" STUB_PM_PRESENT=1
rc=$(run_installer "$SB" "$(printf '38000\n')")
ok=0; detail=""
[ "$rc" -eq 0 ] || { ok=1; detail="exit=$rc (want 0); "; }
grep -q "PROVEN ON DEVICE" "$SB/out.txt" || { ok=1; detail="${detail}no PROVEN ON DEVICE; "; }
grep -q '^CONNECT_PORT_SAVED="38000"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}new port 38000 not re-baked; "; }
grep -q '^ORIG_PORT="38000"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}ORIG_PORT not re-baked; "; }
[ "$ok" -eq 0 ] && detail="saved port dead, prompt port 38000 works, script re-baked 38000"
report S3 "$ok" "$detail"

# =====================================================================
# S4 — missing APK
# =====================================================================
SB="$WORK/s4"; make_sandbox "$SB"
rm -f "$SB/Download/Resonantia-Player-v0.4-stageC.apk"
export STUB_PAIR_FAIL=0 STUB_GOOD_PORTS="37000" STUB_PM_PRESENT=1
rc=$(run_installer "$SB" "")
ok=0; detail=""
[ "$rc" -eq 1 ] || { ok=1; detail="exit=$rc (want 1); "; }
grep -q "No Resonantia-Player-\*.apk in Downloads" "$SB/out.txt" || { ok=1; detail="${detail}NOT FOUND message missing; "; }
[ "$ok" -eq 0 ] && detail="no APK → exit 1 with the NOT FOUND message"
report S4 "$ok" "$detail"

# =====================================================================
# S5 — failed pairing
# =====================================================================
SB="$WORK/s5"; make_sandbox "$SB"
export STUB_PAIR_FAIL=1 STUB_GOOD_PORTS="37000" STUB_PM_PRESENT=1
rc=$(run_installer "$SB" "$(printf '11111\n123456\n')")
ok=0; detail=""
[ "$rc" -eq 1 ] || { ok=1; detail="exit=$rc (want 1); "; }
grep -q "Pairing failed" "$SB/out.txt" || { ok=1; detail="${detail}pairing-failure message missing; "; }
grep -q '^MODE="SETUP"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}script was rewritten (must stay SETUP); "; }
[ "$ok" -eq 0 ] && detail="pair fails → exit 1, pairing-failure message, script NOT rewritten"
report S5 "$ok" "$detail"

# =====================================================================
# S6 — proof failure (install succeeds, package does not stand)
# =====================================================================
SB="$WORK/s6"; make_sandbox "$SB"
export STUB_PAIR_FAIL=0 STUB_GOOD_PORTS="37000" STUB_PM_PRESENT=0
rc=$(run_installer "$SB" "$(printf '11111\n123456\n37000\n')")
ok=0; detail=""
[ "$rc" -eq 1 ] || { ok=1; detail="exit=$rc (want 1); "; }
grep -q "does not stand" "$SB/out.txt" || { ok=1; detail="${detail}'does not stand' report missing; "; }
grep -q '^MODE="SETUP"$' "$SB/Download/install-resonantia-player.sh" || { ok=1; detail="${detail}script was rewritten (must stay SETUP); "; }
[ "$ok" -eq 0 ] && detail="pm lacks package → exit 1 with 'does not stand', no rewrite"
report S6 "$ok" "$detail"

# --- Final count --------------------------------------------------------
echo "SIMULATION BATTERY: $PASS_COUNT/$TOTAL_COUNT PASS, $FAIL_COUNT FAIL"
if [ "$FAIL_COUNT" -eq 0 ]; then
  exit 0
fi
exit 1

# 93 — Live, Love, and let Love, Live.
