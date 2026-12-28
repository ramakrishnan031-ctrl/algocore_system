#!/bin/bash
# build_audit_package.sh : exact diff of the A19 AUDIT DRAFT commit in a scratch clone of main, checks and a rehearsal; the main clone is not touched.
set -euo pipefail
RD=/home/user/a19/WIP_A19/audit/pub; C=/home/user/a19pkgA; OUT=$C/package; S=$C/scratch; H=$C/rehearsal
BASE=f472021b254e1d941c4a20a68494c3e22c691988
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION
D=$OUT/A19_AUDIT_REV1_COMMIT_EXACT_DIFF_FROM_f472021b_2026-12-28.txt
AU="$T/A19_AUDIT_2026-12-28.md $T/evidence/A19_AUDIT_INTENT_SOURCES_2026-12-28.md $T/evidence/A19_AUDIT_COVERAGE_LEDGER_2026-12-28.md"
rm -rf $S $OUT $H; mkdir -p $OUT/built $H/{commit_time,post}; git clone -q /home/user/algocore_system $S; cd $S; git checkout -q $BASE
python3 -I -B $C/tools/edit.py $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $C/tools/edits_tcr.py
cp $RD/A19_AUDIT_2026-12-28.md $T/; cp $RD/evidence/*.md $T/evidence/; chmod 644 $AU
git add -A; git diff --cached --stat HEAD | cat
git diff --cached --no-color --no-ext-diff --full-index HEAD > $D; TREE=$(git write-tree)
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $S | tail -2
python3 -I -B $C/tools/scan.py $D $AU | tail -1
cp $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $AU $OUT/built/
SHA=$(sha256sum $D | cut -c1-64); printf 'DSHA=%s\nTREE=%s\nBASE=%s\n' $SHA $TREE $BASE > $C/vars.sh; cat $C/vars.sh; wc -l $D
echo "trailing blanks: $(cat $OUT/built/A19*.md | grep -c '[[:space:]]$' || true)"
git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE; git clone -q -b main $H/origin.git $H/repo
bash $C/tools/commit_and_push_audit.sh $H/repo $D $SHA $BASE $TREE $C/tools/MESSAGE.txt $H/commit_time > $C/K_rehearsal.txt || { cat $C/K_rehearsal.txt; exit 1; }
bash $C/tools/post_push_verify_audit.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/tools/MESSAGE.txt $OUT/built $H/post > $C/F_rehearsal.txt || { cat $C/F_rehearsal.txt; exit 1; }
grep -c '^K[0-9] PASS' $C/K_rehearsal.txt; grep -c '^F[0-9] PASS' $C/F_rehearsal.txt; tail -qn1 $C/K_rehearsal.txt $C/F_rehearsal.txt; rm -rf $H
