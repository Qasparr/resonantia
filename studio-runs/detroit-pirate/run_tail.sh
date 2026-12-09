#!/bin/bash
cd ~/workspace/resonance/studio-runs/detroit-pirate || exit 1
PY=~/workspace/resonance/diffsinger-lab/venv/bin/python
$PY render_lastverse.py > tail-lv.log 2>&1
$PY mix_versions.py > tail-mix.log 2>&1
$PY ab_encode.py > tail-ab.log 2>&1
echo DONE > tail-done.txt
