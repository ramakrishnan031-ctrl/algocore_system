#!/bin/bash
# Build the A13 closure package from main 4aca1633 in a throwaway clone.
set -euo pipefail
REPO=/home/user/algocore_system; W=/home/user/a13_work/m5/closure; OUT=$W/package; BUILD=/tmp/a13close_build
BASE=4aca1633c1cf73884a96c70065b9fb2d04736209; rm -rf $BUILD $OUT; mkdir -p $OUT/built
git -C $REPO rev-parse HEAD | grep -qx $BASE
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
F=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md
python3 -I -B $W/tools/build_closure.py $OUT/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md; cp $OUT/built/*.md $F
git add -A; git status --porcelain
git diff --cached --no-color --no-ext-diff --abbrev=7 HEAD > $OUT/A13_CLOSURE_EXACT_DIFF_2026-12-23.diff
echo "TREE $(git write-tree)" | tee $OUT/tree.txt; cp $W/COMMIT_MESSAGE_A13_CLOSURE.txt $OUT/
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B /home/user/a13_work/au/tools/scan.py $OUT/built > $OUT/scan.txt 2>&1 || true ) &
( python3 -I -B $W/tools/check_closure.py $OUT/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md $REPO $OUT/COMMIT_MESSAGE_A13_CLOSURE.txt > $OUT/check.txt 2>&1 || true ) &
wait
tail -1 $OUT/validator.txt; tail -1 $OUT/scan.txt; cat $OUT/check.txt; sha256sum $OUT/*.diff $OUT/COMMIT*; rm -rf $BUILD
