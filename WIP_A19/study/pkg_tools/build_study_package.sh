#!/bin/bash
# build_study_package.sh : exact diff of the A19 STUDY DRAFT commit in a scratch clone of main, checks and a rehearsal; the main clone is not touched.
set -euo pipefail
W=/home/user/a19/WIP_A19; RD=$W/study/pub; C=/home/user/a19pkg; OUT=$C/package; S=$C/scratch
BASE=55ceb355571d9b3d40ceae3d9f228ae2e90c1375
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION
D=$OUT/A19_STUDY_COMMIT_EXACT_DIFF_REV1_FROM_55ceb355_2026-12-28.txt
rm -rf $S $OUT; mkdir -p $OUT/built; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -I -B $C/tools/edit.py $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $C/tools/edits_tcr.py
mkdir -p $T/evidence; cp $RD/A19_STUDY_2026-12-27.md $T/; cp $W/study/pub/evidence/A19_* $T/evidence/
find $S/$T -type f -exec chmod 644 {} +
echo "FILES $(find $T -type f | wc -l)"
git add -A; git diff --cached --stat HEAD | tail -11
git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
git write-tree > $C/TREE.txt; TREE=$(cat $C/TREE.txt); echo "TREE $TREE"
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S | tail -2
python3 -I -B $C/tools/scan.py $D $(find $S/$T -type f) | tail -1
cp $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $T/*.md $T/evidence/* $OUT/built/
SHA=$(sha256sum $D | cut -c1-64); echo "DIFF $SHA $(wc -l < $D) lines"; echo "DSHA=$SHA" > $C/vars.sh; echo "TREE=$TREE" >> $C/vars.sh; echo "BASE=$BASE" >> $C/vars.sh
echo "trailing blanks: $(cat $OUT/built/A19* | grep -c '[[:space:]]$' || true)"
H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/post
git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
bash $C/tools/commit_and_push_study.sh $H/repo $D $SHA $BASE $TREE $C/tools/MESSAGE.txt $H/commit_time > $C/K_rehearsal.txt || { cat $C/K_rehearsal.txt; exit 1; }
bash $C/tools/post_push_verify_study.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/tools/MESSAGE.txt $OUT/built $H/post > $C/F_rehearsal.txt || { cat $C/F_rehearsal.txt; exit 1; }
grep -c '^K. PASS\|^K[0-9] PASS' $C/K_rehearsal.txt; tail -1 $C/K_rehearsal.txt; grep -c '^F[0-9] PASS' $C/F_rehearsal.txt; tail -1 $C/F_rehearsal.txt
rm -rf $H
