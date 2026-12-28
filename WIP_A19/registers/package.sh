#!/bin/bash
# package.sh : builds the exact diff in a scratch clone, checks it and rehearses the commit; main is not touched.
set -euo pipefail
C=/home/user/a15/regpkg; T=$C/tools; O=$C/package; S=$C/scratch; BASE=54021b64af62a7a592d2553f4eed2e2bf6c24f16; R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
D=$O/A15_REGISTERS_EXACT_DIFF_FROM_54021b64_2026-12-27.txt
rm -rf "$S"; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -B $T/build.py $O/base $O/built
for f in $(ls $O/built); do cp $O/built/$f $R/; git add -- $R/$f; done
git diff --cached --numstat HEAD; git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
TREE=$(git write-tree); SHA=$(sha256sum $D | cut -c1-64); printf 'DSHA=%s\nTREE=%s\nBASE=%s\n' $SHA $TREE $BASE | tee $C/vars.sh
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S > $O/validator.txt 2>&1 || true ) &
( python3 -I -B /home/user/a15/fixpkg/tools/scan.py $S/$R/*.md > $O/scan.txt 2>&1 || true ) &
( python3 -I -B $T/check.py $O/base $O/built > $O/check.txt 2>&1 || true ) &
( H=$C/rehearsal; rm -rf "$H"; mkdir -p $H/a $H/b; git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
  bash $T/commit_and_push_registers.sh $H/repo $D $SHA $BASE $TREE $O/MESSAGE.txt $H/a
  bash $T/post_push_verify_registers.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $O/MESSAGE.txt $O/built $H/b; rm -rf "$H" ) > $O/rehearsal.txt 2>&1 &
wait
tail -1 $O/validator.txt; tail -1 $O/scan.txt; grep FAIL $O/check.txt || true; grep -v "^PASS" $O/check.txt | tail -3; grep -c 'PASS:' $O/rehearsal.txt; grep RESULT $O/rehearsal.txt; wc -c $D
