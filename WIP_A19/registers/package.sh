#!/bin/bash
# package.sh : builds the exact diff in a scratch clone, checks it and rehearses the commit; main is not touched.
set -euo pipefail
C=/home/user/a19reg; T=$C/tools; O=$C/package; S=$C/scratch; BASE=d43b78f25596a541c0ff03a79845fb59db71ea06; R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
D=$O/A19_REGISTERS_EXACT_DIFF_FROM_d43b78f2_2026-12-28.txt
rm -rf "$S"; git clone -q file:///home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -B $T/build.py $O/base $O/built
for f in $(ls $O/built); do cp $O/built/$f $R/; git add -- $R/$f; done
git diff --cached --numstat HEAD; git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
TREE=$(git write-tree); SHA=$(sha256sum $D | cut -c1-64); printf 'DSHA=%s\nTREE=%s\nBASE=%s\n' $SHA $TREE $BASE | tee $C/vars.sh
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S > $O/validator.txt 2>&1 || true ) &
( python3 -I -B $T/scan.py $S/$R/*.md > $O/scan.txt 2>&1 || true ) &
( python3 -I -B $T/check.py $O/base $O/built > $O/check.txt 2>&1 || true ) &
( H=$C/rehearsal; rm -rf "$H"; mkdir -p $H/commit_time $H/post; git clone -q --bare file:///home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
  bash $T/commit_and_push_registers.sh $H/repo $D $SHA $BASE $TREE $O/MESSAGE.txt $H/commit_time
  bash $T/post_push_verify_registers.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $O/MESSAGE.txt $O/built $H/post; rm -rf "$H" ) > $O/rehearsal.txt 2>&1 &
wait
tail -1 $O/validator.txt; tail -3 $O/scan.txt; grep FAIL $O/check.txt || true; tail -1 $O/check.txt; grep -c 'PASS:' $O/rehearsal.txt; grep "RESULT\|FAIL" $O/rehearsal.txt; wc -c $D
