#!/bin/bash
# build_audit_package.sh : builds the exact diff of the A13 AUDIT DRAFT commit in a scratch clone of main; the main clone is not touched.
set -euo pipefail
W=/home/user/a13_work; C=$W/commit_audit; OUT=$C/package; S=$C/scratch
BASE=42ea5a156b01ee3ff134f3d846686187193662d3
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY
rm -rf $S $OUT; mkdir -p $OUT/built; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -I -B $W/s2/tools/edit.py $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $C/tools/edits_tcr.py
cp $W/au/out/A13_AUDIT_2026-12-22.md $T/; cp $W/au/out/evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md $T/evidence/
git add -A; git diff --cached --stat HEAD | tail -8
git diff --cached --no-color --no-ext-diff HEAD > $OUT/A13_AUDIT_COMMIT_EXACT_DIFF_FROM_42ea5a15_2026-12-23.txt
git write-tree > $C/TREE.txt; echo "TREE $(cat $C/TREE.txt)"
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S | tail -2
python3 -I -B $W/s2/tools/scan.py $S/$T | tail -1
cp $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $T/A13_AUDIT*.md $T/evidence/A13_AUDIT*.md $OUT/built/
sha256sum $OUT/*.txt $OUT/built/*; wc -l $OUT/*.txt; grep -c '[[:space:]]$' $OUT/built/A13*.md || true
