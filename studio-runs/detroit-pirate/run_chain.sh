#!/bin/bash
# Detroit Pirate — the consolidated strike chain (resumable at
# every step; each script skips work already standing).
cd ~/workspace/resonance/studio-runs/detroit-pirate || exit 1
PY=~/workspace/resonance/diffsinger-lab/venv/bin/python
$PY render_vocals.py > chain-v1.log 2>&1
$PY render_trinity.py > chain-trinity.log 2>&1
$PY render_lastverse.py > chain-lv.log 2>&1
$PY render_vocals2.py > chain-v2.log 2>&1
$PY build_bed.py > chain-bed.log 2>&1
$PY mix_versions.py > chain-mix.log 2>&1
$PY ab_encode.py > chain-ab.log 2>&1
echo DONE > chain-done.txt
