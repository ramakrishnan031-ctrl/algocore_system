#!/bin/bash
# Build the A12 AUDIT DRAFT commit package from main b3bea6fd, in a throwaway worktree-free temporary index.
# Env: A12_S7 (step-7 review date), A12_CDATE (commit date ISO), A12_APPROVAL, A12_D63_STATUS, A12_TCR_SENTENCE, A12_TCR_SENTENCE_REV
set -euo pipefail
REPO=/home/user/algocore_system; W=/home/user/a12_work/audit; C=$W/commit; OUT=$C/package
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION
SRC=$W/assembled_r2
SCAN=/mnt/project-files/a11/step11/package_v2/tools/scan_identifiers_step9_REV3.py
AE=/home/user/a12_work/tools/v2/apply_edits.py
BASE=b3bea6fd8f6a9c832e0c80fbc01cc60f8182ed8a
BUILD=/tmp/a12audit_build; rm -rf $BUILD
git -C $REPO rev-parse HEAD | grep -qx $BASE
git clone -q --no-hardlinks $REPO $BUILD; cd $BUILD; git checkout -q $BASE
rm -rf $OUT; mkdir -p $OUT/built
python3 -I -B $AE $R/DECISION_REGISTER_2026-11-04.md $C/tools/edits_dr.py
python3 -I -B $AE $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $C/tools/edits_tcr.py
cp $SRC/A12_AUDIT_2026-12-21.md $T/; cp $SRC/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md $T/evidence/
python3 -I -B $AE $T/A12_AUDIT_2026-12-21.md $C/tools/edits_audit.py
python3 -I -B $AE $T/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md $C/tools/edits_is.py
F="$R/DECISION_REGISTER_2026-11-04.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $T/A12_AUDIT_2026-12-21.md $T/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"
git add -- $F
git status --porcelain
git diff --cached --no-color --no-ext-diff HEAD > $OUT/A12_AUDIT_COMMIT_EXACT_DIFF_2026-12-22.diff
git diff --cached --no-color --no-ext-diff HEAD -- $R > $OUT/A12_AUDIT_COMMIT_REGISTERS_DIFF_2026-12-22.diff
echo "TREE $(git write-tree)"
( cd / && diff -u $SRC/A12_AUDIT_2026-12-21.md $BUILD/$T/A12_AUDIT_2026-12-21.md; diff -u $SRC/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md $BUILD/$T/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md ) | sed -e "s#^--- $SRC/\([^	]*\).*#--- step7/\1#" -e "s#^+++ $BUILD/$T/\([^	]*\).*#+++ commit/\1#" > $OUT/A12_AUDIT_STEP7_TO_COMMIT_DELTA_2026-12-22.diff || true
cp $F $OUT/built/; cp $C/COMMIT_MESSAGE_A12_AUDIT.txt $OUT/
# the validator and the two scans only read; run them at the same time
( python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $BUILD > $OUT/validator.txt 2>&1 || true ) &
( python3 -I -B $SCAN $BUILD/$T > $OUT/scan_topic.txt 2>&1 || true ) &
( python3 -I -B $SCAN $BUILD/$R > $OUT/scan_registers.txt 2>&1 || true ) &
wait
grep -E '^FAIL|CHECKS RUN' $OUT/validator.txt || true; tail -1 $OUT/validator.txt; tail -1 $OUT/scan_topic.txt; tail -1 $OUT/scan_registers.txt
echo "PLACEHOLDERS $(grep -c '@[A-Z0-9]*@\|\[APPROVAL\]\|\[STATUS\]\|TIME-PENDING' $OUT/A12_AUDIT_COMMIT_EXACT_DIFF_2026-12-22.diff || true)"
wc -l $OUT/*.diff; sha256sum $OUT/*.diff $OUT/built/*.md
