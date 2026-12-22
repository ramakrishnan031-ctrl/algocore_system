#!/bin/bash
# Build the A12 step-8 register commit package from main b5fb9a17 in a throwaway clone. Args: CONFIRM_WORDS CONFIRM_TIME
set -euo pipefail
REPO=/home/user/algocore_system; W=/home/user/a12_work/registers; C=$W/commit; OUT=$C/package
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
SCAN=/mnt/project-files/a11/step11/package_v2/tools/scan_identifiers_step9_REV3.py
BASE=b5fb9a179d9a4831173d4596986696189d006d2d
BUILD=/tmp/a12reg_build; rm -rf $BUILD
git -C $REPO rev-parse HEAD | grep -qx $BASE
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
rm -rf $OUT; mkdir -p $OUT/built $OUT/base; cp $R/AUDIT_FINDINGS_REGISTER_2026-11-06.md $R/OPEN_ISSUES_REGISTER_2026-11-05.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $OUT/base/
python3 -I -B $W/tools/build_registers.py $OUT/base $OUT/built "$1" "$2"
python3 -I -B $W/tools/build_tcr.py $OUT/base $OUT/built
cp $OUT/built/*.md $R/
git add -- $R/AUDIT_FINDINGS_REGISTER_2026-11-06.md $R/OPEN_ISSUES_REGISTER_2026-11-05.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md
git status --porcelain
git diff --cached --no-color --no-ext-diff HEAD > $OUT/A12_REGISTERS_COMMIT_EXACT_DIFF_2026-12-22.diff
git diff --cached --numstat HEAD
echo "TREE $(git write-tree)"
cp $C/COMMIT_MESSAGE_A12_REGISTERS.txt $OUT/
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $SCAN $BUILD/$R > $OUT/scan_registers.txt 2>&1 || true ) &
( python3 -I -B $W/tools/check_registers.py $OUT/base $OUT/built > $OUT/check_registers.txt 2>&1 || true ) &
wait
grep -E '^FAIL|CHECKS RUN' $OUT/validator.txt || true; tail -1 $OUT/validator.txt; tail -2 $OUT/scan_registers.txt; grep FAIL $OUT/check_registers.txt || true
wc $OUT/*.diff; sha256sum $OUT/*.diff $OUT/built/*.md $OUT/base/*.md $OUT/COMMIT_MESSAGE*
