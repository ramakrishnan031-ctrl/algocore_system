#!/bin/bash
set -euo pipefail
C=/home/user/a15/m5/approval; S=/home/user/a15/m5/scratch; BASE=f01d603e4cd774c61085c956132c12b2139bb3ed; D=$C/A15_APPROVAL_COMMIT_EXACT_DIFF_2026-12-27.txt
rm -rf $S; git clone -q /home/user/algocore_system $S; git -C $S checkout -q $BASE; python3 -B $C/tools/approve.py $S; git -C $S add -A
git -C $S diff --cached --no-color --no-ext-diff --full-index HEAD > $D; TREE=$(git -C $S write-tree); SHA=$(sha256sum $D | cut -c1-64); printf 'DSHA=%s\nTREE=%s\nBASE=%s\n' $SHA $TREE $BASE | tee $C/vars.sh
mkdir -p $C/built; for f in $(git -C $S diff --cached --name-only HEAD); do cp $S/$f $C/built/; done
( python3 -I -B $S/doc/00*/02*/validate_algocore_workspace_2026-11-04.py $S > $C/validator.txt 2>&1 || true ) &
( python3 -I -B /home/user/a15/fixpkg/tools/scan.py $C/built > $C/scan.txt 2>&1 || true ) &
( python3 -B $C/tools/check.py $S > $C/check.txt 2>&1 || true ) &
( H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/post; git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
  bash $C/tools/commit_and_push_approval.sh $H/repo $D $SHA $BASE $TREE $C/MESSAGE.txt $H/commit_time
  bash $C/tools/post_push_verify_approval.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $C/built $H/post ) > $C/rehearsal.txt 2>&1 &
wait
tail -1 $C/validator.txt; tail -1 $C/scan.txt; tail -1 $C/check.txt; grep -c "PASS:" $C/rehearsal.txt; grep "RESULT\|FAIL" $C/rehearsal.txt; wc -c $D
