#!/bin/bash
# build_register_package.sh ANSWERS_FILE : builds the exact diff of the A17 step-8 register commit in a scratch clone, checks it and rehearses the commit; main is not touched.
set -euo pipefail
W=/home/user/a17; C=$W/commit_registers; OUT=$C/package; S=$C/scratch; T=$W/registers/tools; ANS=$(realpath "$1")
BASE=7b4de24b7f67027ec64700000d4f145a6f0337c2; R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
DAY=$(TZ=Asia/Kolkata date +%F); D=$OUT/A17_REGISTERS_COMMIT_EXACT_DIFF_REV1_FROM_7b4de24b_$DAY.txt
rm -rf $S $OUT; mkdir -p $OUT/built $OUT/base; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
F="AUDIT_FINDINGS_REGISTER_2026-11-06.md OPEN_ISSUES_REGISTER_2026-11-05.md TOPIC_COMPLETION_REGISTER_2026-11-04.md"
for f in $F; do cp $R/$f $OUT/base/; done
python3 -I -B $T/build_registers.py $OUT/base $OUT/built $ANS; python3 -I -B $T/build_tcr.py $OUT/base $OUT/built $ANS; python3 -I -B $T/mk_message.py $ANS $C/MESSAGE.txt
for f in $F; do cp $OUT/built/$f $R/; git add -- $R/$f; done
git status --porcelain; git diff --cached --numstat HEAD
git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
git write-tree > $C/TREE.txt; TREE=$(cat $C/TREE.txt); echo "TREE $TREE"; SHA=$(sha256sum $D | cut -c1-64); echo "DIFF $SHA"
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $W/apkg/tools/scan.py $S/$R > $OUT/scan_registers.txt 2>&1 || true ) &
( python3 -I -B $T/check_registers.py $OUT/base $OUT/built $ANS > $OUT/check_registers.txt 2>&1 || true ) &
( H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/post
  git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
  bash $T/commit_and_push_registers.sh $H/repo $D $SHA $BASE $TREE $C/MESSAGE.txt $H/commit_time
  bash $T/post_push_verify_registers.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $OUT/built $H/post
  rm -rf $H ) > $OUT/rehearsal.txt 2>&1 &
python3 -I -B $T/compare_v1.py $W/registers/v1/built $OUT/built > $OUT/compare_v1.txt || true
wait
cat $OUT/compare_v1.txt
tail -1 $OUT/validator.txt; tail -1 $OUT/scan_registers.txt; grep FAIL $OUT/check_registers.txt | cut -c1-300 || true; tail -1 $OUT/check_registers.txt; grep -c 'PASS:' $OUT/rehearsal.txt; grep 'RESULT' $OUT/rehearsal.txt
wc $D; cat $C/MESSAGE.txt
