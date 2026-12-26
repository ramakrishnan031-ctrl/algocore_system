#!/bin/bash
# build_package.sh CFG : build, check and rehearse the A14 approval commit package from the verified register commit.
set -euo pipefail
W=/home/user/a14/m5/approval; T=$W/tools; CFG=$(realpath "$1"); OUT=$W/package; SCAN=/home/user/a14/pkg_audit/tools/scan.py
val() { python3 -I -B -c "import runpy,sys;print(runpy.run_path(sys.argv[1])[sys.argv[2]])" "$CFG" "$1"; }
REPO=$(val REPO); BASE=$(val BASE); REC=$(val REC); ISO=$(val ISO); export A14_RECORD=$REC
BUILD=$(mktemp -d /tmp/a14appr_build.XXXX); X=$(mktemp -d /tmp/a14appr_rehearse.XXXX); rm -rf "${OUT:?}" "${W:?}/built"; mkdir -p $OUT/built
[ "$(git -C $REPO rev-parse HEAD)" = "$BASE" ]; [ -z "$(git -C $REPO status --porcelain)" ]
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
python3 -I -B $T/build_approval.py $CFG $W/built; python3 -I -B $T/mk_message.py $CFG $OUT/MESSAGE.txt
cp -r $W/built/doc $BUILD/; find $W/built -name '*.md' -exec cp {} $OUT/built/ \;
git add -A; git status --porcelain
D=$OUT/A14_APPROVAL_COMMIT_EXACT_DIFF_$ISO.diff
git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
TREE=$(git write-tree); echo "TREE $TREE" | tee $OUT/tree.txt
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $SCAN $OUT/built > $OUT/scan.txt 2>&1 || true ) &
( python3 -I -B $T/check_approval.py $BUILD $CFG $OUT/MESSAGE.txt > $OUT/check.txt 2>&1 || true ) &
( A14_REPO=$REPO A14_BASE=$BASE A14_NEW_DECISIONS=D-75 python3 -I -B /home/user/a14/m5/tools/check_record.py $OUT/built/$REC > $OUT/check_record.txt 2>&1 || true ) &
( python3 -I -B $T/reading_copy.py $CFG $W/built $OUT/READING_COPY.md ) &
# rehearsal of commit and post-push checks on a throwaway local origin, beside the checks
mkdir -p $X/out/commit_time $X/out/post_push; git clone -q --bare $REPO $X/origin.git; git clone -q $X/origin.git $X/work
( bash $T/commit_and_push_approval.sh $X/work $D "$(sha256sum $D | cut -c1-64)" $BASE $TREE $OUT/MESSAGE.txt $X/out/commit_time
  bash $T/post_push_verify_approval.sh $X/work "$(git -C $X/work rev-parse HEAD)" $BASE $TREE $D $OUT/MESSAGE.txt $OUT/built $X/out/post_push ) > $OUT/rehearsal.txt 2>&1 &
wait
[ -s $OUT/READING_COPY.md ]
echo "validator: $(tail -1 $OUT/validator.txt)"; echo "scan: $(tail -1 $OUT/scan.txt)"; grep -v ^PASS $OUT/check.txt || true; grep -v ^PASS $OUT/check_record.txt || true
grep -E 'FAIL|^RESULT' $OUT/rehearsal.txt || true; wc $D; sha256sum $D $OUT/MESSAGE.txt
rm -rf $X $BUILD
