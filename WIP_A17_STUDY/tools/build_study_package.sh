#!/bin/bash
# build_study_package.sh : exact diff of the A16 STUDY DRAFT commit in a scratch clone of main, checks and a rehearsal; the main clone is not touched.
set -euo pipefail
W=/home/user/a16_work; C=$W/commit_study; OUT=$C/package; S=$C/scratch
BASE=da2d1328ed07f44df92164b3a16bd2f93a44611b
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL
D=$OUT/A16_STUDY_COMMIT_EXACT_DIFF_FROM_da2d1328_2026-12-23.txt
rm -rf $S $OUT; mkdir -p $OUT/built; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -I -B $C/tools/edit.py $R/DECISION_REGISTER_2026-11-04.md $C/tools/edits_dr.py
python3 -I -B $C/tools/edit.py $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $C/tools/edits_tcr.py
mkdir -p $T/evidence; cp $W/study/A16_STUDY_2026-12-23.md $T/; cp $W/study/ev/A16_*.md $T/evidence/
echo "FILES $(find $T -type f | wc -l)"
git add -A; git diff --cached --stat HEAD | tail -8
git diff --cached --no-color --no-ext-diff --full-index HEAD > $D
git write-tree > $C/TREE.txt; TREE=$(cat $C/TREE.txt); echo "TREE $TREE"
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S | tail -2
python3 -I -B $W/study/tools/scan.py $S/$T | tail -1
cp $R/DECISION_REGISTER_2026-11-04.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $T/*.md $T/evidence/*.md $OUT/built/
SHA=$(sha256sum $D | cut -c1-64); echo "DIFF $SHA $(wc -l < $D) lines"
echo "trailing blanks: $(grep -c '[[:space:]]$' $OUT/built/A16*.md | tr '\n' ' ')"
H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/post
git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
bash $C/tools/commit_and_push_study.sh $H/repo $D $SHA $BASE $TREE $C/MESSAGE.txt $H/commit_time > $C/K_rehearsal.txt || { cat $C/K_rehearsal.txt; exit 1; }
bash $C/tools/post_push_verify_study.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $OUT/built $H/post > $C/F_rehearsal.txt || { cat $C/F_rehearsal.txt; exit 1; }
grep -c '^K. PASS' $C/K_rehearsal.txt; tail -1 $C/K_rehearsal.txt; grep -c '^F. PASS' $C/F_rehearsal.txt; tail -1 $C/F_rehearsal.txt
rm -rf $H
