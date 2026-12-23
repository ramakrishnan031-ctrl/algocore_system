#!/bin/bash
# build_register_package.sh KE14 CONFIRM_WORDS CONFIRM_TIME : builds the exact diff of the A13 step-8 register commit in a scratch clone; main is not touched.
set -euo pipefail
W=/home/user/a13_work; C=$W/commit_registers; OUT=$C/package; S=$C/scratch; T=$W/registers/tools
BASE=8ff645b090bb7a7106614cdfcc6033637ebd7b1f; R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
rm -rf $S $OUT; mkdir -p $OUT/built $OUT/base; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
F="AUDIT_FINDINGS_REGISTER_2026-11-06.md OPEN_ISSUES_REGISTER_2026-11-05.md TOPIC_COMPLETION_REGISTER_2026-11-04.md"
for f in $F; do cp $R/$f $OUT/base/; done
python3 -I -B $T/build_registers.py $OUT/base $OUT/built "$1" "$2" "$3"; python3 -I -B $T/build_tcr.py $OUT/base $OUT/built "$1"
for f in $F; do cp $OUT/built/$f $R/; git add -- $R/$f; done
git status --porcelain; git diff --cached --numstat HEAD
git diff --cached --no-color --no-ext-diff HEAD > $OUT/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt
git write-tree > $C/TREE.txt; echo "TREE $(cat $C/TREE.txt)"
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $W/s2/tools/scan.py $S/$R > $OUT/scan_registers.txt 2>&1 || true ) &
( python3 -I -B $T/check_registers.py $OUT/base $OUT/built "$1" > $OUT/check_registers.txt 2>&1 || true ) &
wait
tail -1 $OUT/validator.txt; tail -1 $OUT/scan_registers.txt; grep FAIL $OUT/check_registers.txt || true
sha256sum $OUT/*DIFF* $OUT/built/* $OUT/base/*; wc $OUT/*DIFF*
