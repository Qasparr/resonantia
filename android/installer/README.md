# android/installer/ — The Owner's Install Road

> Epigraph: "The install is the point of the APK."
> Sol in Sagittarius, Luna in Virgo, dies Martis, Moon 10 / Day 5, Anno V:xii e.n. (2026 e.v.) — 93

Authorship attributed exclusively to Johnathan 'Qasparr' Monroe
(Greek, -ARR, All Rights Reserved, Without Prejudice)
Method of Science, Aim of Religion.

All Rights Reserved without Prejudice.
Under the Authority of the Living Man, standing in his Reservation.

EE-ARR-FR 1.2 — Free to Learn, Visible Credit, Billions Clause.
Source-Available, NOT Open-Source. See the seated licence texts in
`~/workspace/templates/` (house standard, SP-ARR-001 v1.2).

Classification: Enterprise • Educational • Research & Development
Method of Science, Aim of Religion

---

## Why this folder, here

The installer lives in `android/installer/`, beside
`android/PLAYER-BUILD.md` and the player build itself
(`android/playerapp/`, `android/build-apk.sh`), because the install
road is part of the player build, not a separate deliverable.

- **MECHANISM:** `PLAYER-BUILD.md` records how the APK is struck;
  this folder records how that APK reaches the owner's phone.
  Keeping strike and delivery in one tree (`android/`) means a
  reader who finds the build finds the road, and a stage bump
  updates both in one place.
- **DOCTRINE:** the installer is not a phone-side convenience
  script dropped in Downloads. Downloads (`/sdcard/Download`) is
  only its *running* seat on the device. Its *source of record*
  is the repository, under the same authorship, licence, and
  proof regime as the player it installs. Seating it anywhere
  else — `docs/`, `tools/`, or loose in `your_files/` — would
  part the road from the build it serves.

## What the folder holds

| File | What it is |
|---|---|
| `install-resonantia-player.sh` | The production installer, v2, set-once and self-rewriting. First (SETUP) run: pairs via `adb` over wireless debugging, connects, installs the newest `Resonantia-Player-*.apk` in `/sdcard/Download`, proves the package on the device via `pm`/`dumpsys`, then rewrites itself in place (via `sed` to a temp file + atomic `mv`) into UPDATE mode with the connect port baked in. Every later run is the update: no pairing, only the connect port the phone shows that day — and if that port has moved, it re-bakes the new one. The pairing code is never stored; only the road is. |
| `test_installer_sim.sh` | The simulation battery (below). It never edits the production script; it tests a path-redirected copy against stub `adb`/`pkg` shims. |
| `README.md` | This file. |

## How the simulation battery runs

```sh
bash android/installer/test_installer_sim.sh
```

- **MECHANISM:** the harness creates a sandbox per scenario,
  copies the production installer into it, and redirects its
  hardcoded `/sdcard/Download` paths to the sandbox with `sed`
  *on that copy only* — the production script is never edited
  for the test. Stub `adb` and `pkg` shims are placed first on
  `PATH`; the stub `adb` is scriptable per scenario through
  environment variables (pair success/fail, which connect ports
  are good, `pm list packages` present/absent, `dumpsys`
  versionName), and prompts are fed on stdin.
- **Scenarios:** S1 setup end-to-end (pair → connect → install
  → `PROVEN ON DEVICE` → self-rewrite to `MODE="UPDATE"` with
  the port baked in) · S2 update flow on the rewritten script
  (already connected, no pairing prompts consumed) · S3
  port-change re-bake · S4 missing APK · S5 failed pairing
  (no rewrite) · S6 proof failure (package does not stand,
  no rewrite).
- The harness prints `PASS`/`FAIL` per scenario and a final
  count, and exits 0 only if all scenarios pass.
- **Boundary:** the battery swears the script's logic at the
  bench. It is not a device install. The live install on the
  founder's A16 remains the founder's gate, unchanged.

93 — Live, Love, and let Love, Live.
