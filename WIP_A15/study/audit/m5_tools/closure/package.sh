#!/bin/bash
# package.sh : scratch clone at the approval commit, build, exact diff, checks and rehearsal in parallel.
set -euo pipefail
C=/home/user/a15/m5/closure; S=$C/work; BASE=c3feb88754c4906f2d2af755baed9cc238058b64; D=$C/A15_CLOSURE_EXACT_DIFF_REV2_2026-12-27.txt; cd $C
rm -rf $C/work $C/rehearsal $C/built; git clone -q /home/user/algocore_system $S; git -C $S checkout -q $BASE; python3 -B tools/build.py $S; python3 -B tools/check.py $S > check.txt || true; git -C $S add -A
git -C $S diff --cached --no-color --no-ext-diff --full-index HEAD > $D; TREE=$(git -C $S write-tree); SHA=$(sha256sum $D | cut -c1-64); printf 'DSHA=%s\nTREE=%s\nBASE=%s\n' $SHA $TREE $BASE > vars.sh
mkdir -p built; for f in $(git -C $S diff --cached --name-only HEAD); do cp $S/$f built/; done
( python3 -I -B $S/doc/00*/02*/validate_algocore_workspace_2026-11-04.py $S > validator.txt 2>&1 || true ) &
( python3 -I -B /home/user/a15/fixpkg/tools/scan.py built > scan.txt 2>&1 || true ) &
( H=$C/rehearsal; mkdir -p $H/commit_time $H/post; git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
  bash tools/commit_and_push_closure.sh $H/repo $D $SHA $BASE $TREE MESSAGE.txt $H/commit_time
  bash tools/post_push_verify_closure.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D MESSAGE.txt built $H/post ) > rehearsal.txt 2>&1 &
wait; cat vars.sh check.txt; tail -1 validator.txt; tail -1 scan.txt; grep -c "PASS:" rehearsal.txt; grep "RESULT\|FAIL" rehearsal.txt
