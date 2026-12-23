#!/bin/bash
# Build the A13 approval commit package from main 0feddade in a throwaway clone.
set -euo pipefail
REPO=/home/user/algocore_system; W=/home/user/a13_work/m5/approval; OUT=$W/package
SCAN=/home/user/a13_work/au/tools/scan.py
BASE=0feddade8b6707a0acc054424549c3f8cc2d2589; BUILD=/tmp/a13appr_build; rm -rf $BUILD $OUT; mkdir -p $OUT/built
git -C $REPO rev-parse HEAD | grep -qx $BASE
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
rm -rf $W/built; python3 -I -B $W/tools/build_approval.py $W/built
cp -r $W/built/doc $BUILD/; find $W/built -name '*.md' -exec cp {} $OUT/built/ \;
git add -A; git status --porcelain
git diff --cached --no-color --no-ext-diff --abbrev=7 HEAD > $OUT/A13_APPROVAL_COMMIT_EXACT_DIFF_2026-12-23.diff
git diff --cached --numstat HEAD; echo "TREE $(git write-tree)" | tee $OUT/tree.txt
cp $W/COMMIT_MESSAGE_A13_APPROVAL.txt $OUT/
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $SCAN $OUT/built > $OUT/scan.txt 2>&1 || true ) &
( python3 -I -B $W/tools/check_approval.py $BUILD $REPO > $OUT/check.txt 2>&1 || true ) &
( python3 -I -B /home/user/a13_work/m5/tools/check_record.py $OUT/built/A13_RECONCILED_TOPIC_RECORD_2026-12-23.md > $OUT/check_record.txt 2>&1 || true ) &
wait
grep -E '^FAIL|CHECKS RUN' $OUT/validator.txt || true; tail -1 $OUT/validator.txt; tail -1 $OUT/scan.txt; grep -v ^PASS $OUT/check.txt || true; grep -v ^PASS $OUT/check_record.txt || true
wc $OUT/*.diff; sha256sum $OUT/*.diff $OUT/COMMIT*
