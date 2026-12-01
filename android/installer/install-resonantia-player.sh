#!/data/data/com.termux/files/usr/bin/bash
# =====================================================================
#  INSTALL-RESONANTIA-PLAYER.sh — v2, SET ONCE · REWRITES ITSELF
#
#  Epigraph: "The install is the point of the APK."
#  Sol in Sagittarius, Luna in Virgo, dies Martis,
#  Moon 10 / Day 5, Anno V:xii e.n. (2026 e.v.) — 93
#
#  Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
#  (Greek, -ARR, All Rights Reserved, Without Prejudice)
#  Method of Science, Aim of Religion.
#
#  All Rights Reserved without Prejudice.
#  Under the Authority of the Living Man, standing in his Reservation.
#
#  MECHANISM (v2): the Lucky-Patcher shape, turned on the owner's
#  own house — set once, then it rebuilds ITSELF. First run: pairs
#  with the phone's wireless debug bridge, installs the player,
#  proves it on the device, and then REWRITES THIS FILE in place
#  into its second form: an updater that already knows the bridge,
#  so every later stage is one run — no pairing, no prompts but the
#  connect port the phone shows that day. The APK is never patched
#  and never re-signed: the sealed same-key chain (v0.1 → v0.4,
#  certificate 9a4a7768…) stands, because the gates were never about
#  the signature — and a fresh key would buy nothing but a broken
#  chain.
#
#  DOCTRINE: the phone takes a command from its owner. The pairing
#  code is read from the phone's own screen by the owner's own eye;
#  it never leaves the device and is never stored by this script.
#  What the rewrite stores is only the road, never the code.
#
#  USE (in Termux, on the phone):
#    bash /sdcard/Download/install-resonantia-player.sh
#  First run sets it. Every run after is the update.
#  Repo seat: android/installer/ is the source of record; the phone copy lives in /sdcard/Download.
# =====================================================================

set -u

PKG="com.qasparr.resonantia.player"
SELF="/sdcard/Download/install-resonantia-player.sh"
MODE="SETUP"
CONNECT_PORT_SAVED=""
ORIG_PORT="$CONNECT_PORT_SAVED"

echo "== Resonantia Player — the owner's install road =="

# --- The newest stage in Downloads is the target ---------------------
# MECHANISM: stages land in Downloads by the owner's browser. The
# newest Resonantia-Player-*.apk by modification time is the one to
# install, so the same script serves every stage, present and future.
APK=$(ls -t /sdcard/Download/Resonantia-Player-*.apk 2>/dev/null | head -1)
if [ -z "${APK:-}" ]; then
  echo "No Resonantia-Player-*.apk in Downloads — download one first."
  exit 1
fi
echo "Target: $APK"

# --- adb must exist in Termux ----------------------------------------
if ! command -v adb >/dev/null 2>&1; then
  echo "Installing android-tools (carries adb)..."
  pkg install -y android-tools || { echo "pkg install failed."; exit 1; }
fi
adb start-server >/dev/null 2>&1

# --- Reach the bridge: pair once, connect ever after ------------------
connect_bridge() {
  if adb devices | grep -qE 'localhost:[0-9]+[[:space:]]+device'; then
    return 0
  fi
  if [ -n "${CONNECT_PORT_SAVED:-}" ]; then
    adb connect "localhost:${CONNECT_PORT_SAVED}" >/dev/null 2>&1
    adb devices | grep -qE 'localhost:[0-9]+[[:space:]]+device' && return 0
  fi
  echo "Open: Settings > Developer options > Wireless debugging (ON)"
  printf "Connect port (main Wireless debugging screen): "; read -r CP
  adb connect "localhost:${CP}" || return 1
  CONNECT_PORT_SAVED="$CP"
}

if [ "$MODE" = "SETUP" ]; then
  if ! adb devices | grep -qE 'localhost:[0-9]+[[:space:]]+device'; then
    echo "First run pairs once. Open: Settings > Developer options >"
    echo "Wireless debugging > Pair device with pairing code."
    echo "Keep that dialog OPEN while you type (split screen helps)."
    printf "Pairing port (from that dialog): "; read -r PP
    printf "Pairing code (6 digits, same dialog): "; read -r PC
    # DOCTRINE: the code passes straight to adb pair; never stored.
    adb pair "localhost:${PP}" "${PC}" || {
      echo "Pairing failed — reopen the dialog and run again."
      exit 1
    }
  fi
  connect_bridge || { echo "Connect failed — check the port."; exit 1; }
else
  connect_bridge || { echo "Connect failed — check the port."; exit 1; }
fi

# --- The install -------------------------------------------------------
# MECHANISM: adb install speaks to the package manager as the
# debugging shell — the owner's allow. The consumer installer UI and
# its source gates are not in this road. -r installs over the prior
# stage under the same signing key.
echo "Installing $(basename "$APK") ..."
adb install -r "$APK" || { echo "adb install reported failure."; exit 1; }

# --- Proof on the device itself ----------------------------------------
if adb shell pm list packages | grep -q "^package:${PKG}$"; then
  VER=$(adb shell dumpsys package "$PKG" | grep -m1 versionName | cut -d= -f2)
  echo "PROVEN ON DEVICE: ${PKG} versionName=${VER}"
else
  echo "adb said success but the package does not stand — report this."
  exit 1
fi

# --- THE REWRITE: set once, the script rebuilds itself ------------------
# MECHANISM: on a proven SETUP run, this file replaces itself with
# its second form — MODE=UPDATE and today's connect port baked in —
# so the pairing ceremony never repeats. The rewrite is the LAST act
# of the run: bash has already read everything above this line, and
# nothing below the rewrite executes in this process. The successor
# is written to a temp file and moved over this path atomically, so
# a interrupted rewrite can never leave a half-written script.
if [ "$MODE" = "SETUP" ] || [ "$CONNECT_PORT_SAVED" != "$ORIG_PORT" ]; then
  TMP="${SELF}.next"
  sed -e 's/^MODE="SETUP"$/MODE="UPDATE"/' \
      -e "s/^CONNECT_PORT_SAVED=\".*\"$/CONNECT_PORT_SAVED=\"${CONNECT_PORT_SAVED}\"/" \
      -e "s/^ORIG_PORT=\".*\"$/ORIG_PORT=\"${CONNECT_PORT_SAVED}\"/" \
      "$SELF" > "$TMP" && mv "$TMP" "$SELF"
  echo "SET. This script has rewritten itself into the updater:"
  echo "future stages need only — bash $SELF"
fi

echo "Done. Open 'Resonantia Player' — floor, collapse, rose."

# 93 — Live, Love, and let Love, Live.
