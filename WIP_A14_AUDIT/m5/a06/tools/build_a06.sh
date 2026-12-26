#!/bin/bash
# build_a06.sh : the A06 cross-topic note as a commit of its own, built, checked and rehearsed ON TOP of the approval commit's exact diff.
set -euo pipefail
W=/home/user/a14/m5/a06; T=$W/tools; OUT=$W/package; AP=/home/user/a14/m5/approval/package; REPO=/home/user/algocore_system; BASE=0ed7ac69f5ae7e6f807f3b0350f8e7b739dcfb63
REV=/mnt/user-data/uploads/8a7c5039-CHATGPT_A14_PUSH_VERIFIED_AND_ISSUE_SHEET_REVIEW_2026-12-25.txt
P=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/A06_RECONCILED_TOPIC_RECORD_2026-11-20.md
[ "$(git -C $REPO rev-parse HEAD)" = "$BASE" ]; [ -z "$(git -C $REPO status --porcelain)" ]
X=$(mktemp -d /tmp/a06note.XXXX); rm -rf "${OUT:?}"; mkdir -p $OUT/built $X/out/commit_time $X/out/post_push
git clone -q --bare $REPO $X/origin.git; git clone -q $X/origin.git $X/work; cd $X/work
export GIT_AUTHOR_NAME="$(git log -1 --format=%an)" GIT_AUTHOR_EMAIL="$(git log -1 --format=%ae)" GIT_COMMITTER_NAME="$(git log -1 --format=%cn)" GIT_COMMITTER_EMAIL="$(git log -1 --format=%ce)"
git apply --index $AP/A14_APPROVAL_COMMIT_EXACT_DIFF_2026-12-26.diff; [ "TREE $(git write-tree)" = "$(cat $AP/tree.txt)" ]
git commit -q --cleanup=verbatim -F $AP/MESSAGE.txt; git push -q origin main; B1=$(git rev-parse HEAD)
git clone -q $X/origin.git $X/build; cd $X/build
python3 -I -B /home/user/a14/m5/tools/a06_note.py $P $OUT/built/$(basename $P); cp $OUT/built/$(basename $P) $P; git add -A; git status --porcelain
python3 -I -B $T/mk_message.py $OUT/MESSAGE.txt
D=$OUT/A06_CROSS_TOPIC_NOTE_EXACT_DIFF_2026-12-26.diff; git diff --cached --no-color --no-ext-diff --full-index HEAD > $D; TREE=$(git write-tree); echo "TREE $TREE" | tee $OUT/tree.txt
# the same diff on today's main, without the approval commit
git clone -q $REPO $X/alone; ( cd $X/alone; git apply --index $D; git diff --cached --no-color --no-ext-diff --full-index HEAD | cmp - $D && echo "same diff on main as it stands today" > $OUT/alone.txt )
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $X/build > $OUT/validator.txt 2>&1 || true ) &
mkdir $X/scan; cp $D $X/scan/a06_diff.md
( python3 -I -B /home/user/a14/pkg_audit/tools/scan.py $X/scan > $OUT/scan.txt 2>&1 || true ) &
( python3 -I -B $T/check_a06.py $X/build $B1 $D $W/REVIEWED.diff $REV $OUT/MESSAGE.txt > $OUT/check.txt 2>&1 || true ) &
( ( bash $T/commit_and_push_a06.sh $X/work $D "$(sha256sum $D | cut -c1-64)" $B1 $TREE $OUT/MESSAGE.txt $X/out/commit_time
  bash $T/post_push_verify_a06.sh $X/work "$(git -C $X/work rev-parse HEAD)" $B1 $TREE $D $OUT/MESSAGE.txt $OUT/built $X/out/post_push ) > $OUT/rehearsal.txt 2>&1 || true ) &
wait
echo "validator: $(tail -1 $OUT/validator.txt)"; echo "scan: $(tail -1 $OUT/scan.txt)"; cat $OUT/check.txt $OUT/alone.txt; grep -E 'FAIL|^RESULT' $OUT/rehearsal.txt || true; sha256sum $D $OUT/MESSAGE.txt $OUT/built/*; wc $D
rm -rf "${X:?}"
