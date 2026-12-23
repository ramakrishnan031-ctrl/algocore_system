#!/bin/bash
# build_package.sh CFG : build, check and rehearse the A16 closure commit package from the verified approval commit.
set -euo pipefail
W=/home/user/a16_work/m5/closure; T=$W/tools; CFG=$(realpath "$1"); OUT=$W/package
val() { python3 -I -B -c "import runpy,sys;print(runpy.run_path(sys.argv[1])[sys.argv[2]])" "$CFG" "$1"; }
REPO=$(val REPO); BASE=$(val BASE); ISO=$(val ISO)
BUILD=/tmp/a16close_build; X=/tmp/a16close_rehearse; rm -rf $BUILD $X $OUT; mkdir -p $OUT/built
[ "$(git -C $REPO rev-parse HEAD)" = "$BASE" ]; [ -z "$(git -C $REPO status --porcelain)" ]
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
F=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md; B=$OUT/built/TOPIC_COMPLETION_REGISTER_2026-11-04.md
python3 -I -B $T/build_closure.py $CFG $B; cp $B $F; python3 -I -B $T/mk_message.py $CFG $OUT/MESSAGE.txt
git add -A; git status --porcelain
D=$OUT/A16_CLOSURE_EXACT_DIFF_$ISO.diff; git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
TREE=$(git write-tree); echo "TREE $TREE" | tee $OUT/tree.txt
mkdir -p $X/out/commit_time $X/out/post_push; git clone -q --bare $REPO $X/origin.git; git clone -q $X/origin.git $X/work
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B /home/user/a16_work/audit/tools/scan.py $OUT/built > $OUT/scan.txt 2>&1 || true ) &
( python3 -I -B $T/check_closure.py $B $CFG $OUT/MESSAGE.txt > $OUT/check.txt 2>&1 || true ) &
( ( bash $T/commit_and_push_closure.sh $X/work $D "$(sha256sum $D | cut -c1-64)" $BASE $TREE $OUT/MESSAGE.txt $X/out/commit_time
  bash $T/post_push_verify_closure.sh $X/work "$(git -C $X/work rev-parse HEAD)" $BASE $TREE $D $OUT/MESSAGE.txt $OUT/built $X/out/post_push ) > $OUT/rehearsal.txt 2>&1 || true ) &
wait
echo "validator: $(tail -1 $OUT/validator.txt)"; echo "scan: $(tail -1 $OUT/scan.txt)"; cat $OUT/check.txt; grep -E 'FAIL|^RESULT' $OUT/rehearsal.txt || true; sha256sum $D $OUT/MESSAGE.txt
rm -rf $X $BUILD
