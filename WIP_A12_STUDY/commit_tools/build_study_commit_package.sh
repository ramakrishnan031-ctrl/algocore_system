#!/bin/bash
# Build the A12 STUDY DRAFT commit package from main HEAD (0d819dce), the commit-ready topic files and the edit files.
# Usage: cd /home/user/algocore_system && bash /home/user/a12_work/tools/commit/build_study_commit_package.sh "<HH:MM IST of Rama's tap>"
set -euo pipefail
TIME="$1"
REPO=/home/user/algocore_system
W=/home/user/a12_work
OUT=$W/commit/package
R=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
T=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION
SRC=$W/commit/topic/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION
cd "$REPO"
echo "B0 HEAD $(git rev-parse HEAD) BRANCH $(git branch --show-current)"
test "$(git rev-parse HEAD)" = "0d819dcec6f03fea1e6adb5a56dc632675e055bb"
mkdir -p "$OUT"
# B1 registers from HEAD, then the edits
git show HEAD:$R/DECISION_REGISTER_2026-11-04.md > $R/DECISION_REGISTER_2026-11-04.md
git show HEAD:$R/TOPIC_COMPLETION_REGISTER_2026-11-04.md > $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md
A12_D62_ENTRY=$W/commit/d62_entry.md A12_D62_TIME="$TIME" python3 -I -B $W/tools/v2/apply_edits.py $R/DECISION_REGISTER_2026-11-04.md $W/tools/commit/edits_dr.py
python3 -I -B $W/tools/v2/apply_edits.py $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md $W/tools/commit/edits_tcr.py
# B2 topic files
rm -rf "$T"; mkdir -p "$T/evidence"
cp "$SRC"/A12_STUDY_2026-12-21.md "$T/"; cp "$SRC"/evidence/*.md "$T/evidence/"
echo "B2 TOPIC FILES $(find "$T" -type f | wc -l)"
# B3 exact staged diff, built in a temporary index (the real index is not touched)
export GIT_INDEX_FILE=$OUT/tmp_index
rm -f "$GIT_INDEX_FILE"; git read-tree HEAD
git add -- $R/DECISION_REGISTER_2026-11-04.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md "$T"
git diff --cached --stat HEAD | tail -1
git diff --cached --no-color --no-ext-diff HEAD > $OUT/A12_STUDY_COMMIT_EXACT_DIFF_2026-12-21.diff
git diff --cached --no-color --no-ext-diff HEAD -- $R > $OUT/A12_STUDY_COMMIT_REGISTERS_DIFF_2026-12-21.diff
echo "B3 TREE $(git write-tree)"
rm -f "$GIT_INDEX_FILE"; unset GIT_INDEX_FILE
# B4 delta of the six files against the v2 that ChatGPT's step-5 review passed
V2=$W/v2/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION
( cd $W && diff -u -r v2/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION commit/topic/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION > $OUT/A12_STUDY_V2_TO_COMMIT_DELTA_2026-12-21.diff || true )
# B5 checks
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py "$REPO" | tail -3
( cd "$REPO/$T" && python3 -I -B /mnt/project-files/a11/step11/package_v2/tools/scan_identifiers_step9_REV3.py "$REPO/$T" | tail -1 )
( cd "$REPO/$R" && python3 -I -B /mnt/project-files/a11/step11/package_v2/tools/scan_identifiers_step9_REV3.py "$REPO/$R" | tail -1 )
python3 -I -B $W/tools/check_refs.py "$T" | tail -1
echo "B5 PLACEHOLDERS $(grep -c 'TIME-PENDING\|\[TIME\]' $R/DECISION_REGISTER_2026-11-04.md || true)"
echo "B6 DIFF LINES $(wc -l < $OUT/A12_STUDY_COMMIT_EXACT_DIFF_2026-12-21.diff) SHA $(sha256sum $OUT/A12_STUDY_COMMIT_EXACT_DIFF_2026-12-21.diff | cut -c1-64)"
# B7 built copies of the eight files (flat; names are unique), for the post-push check F3
rm -rf $OUT/built; mkdir -p $OUT/built
cp $R/DECISION_REGISTER_2026-11-04.md $R/TOPIC_COMPLETION_REGISTER_2026-11-04.md "$T"/A12_STUDY_2026-12-21.md "$T"/evidence/*.md $OUT/built/
echo "B7 BUILT $(ls $OUT/built | wc -l)"
# B8 review request (from the template) and SHA list
D=$OUT/A12_STUDY_COMMIT_EXACT_DIFF_2026-12-21.diff
GMT=$(curl -sI https://registry.npmjs.org/ | grep -i '^date:' | cut -d' ' -f2- | tr -d '\r')
NOW=$(TZ=Asia/Kolkata date -d "$GMT" +%H:%M)
TREE8=$(cd "$REPO" && GIT_INDEX_FILE=$OUT/tmp_index2 bash -c 'git read-tree HEAD && git add -- '"$R"'/DECISION_REGISTER_2026-11-04.md '"$R"'/TOPIC_COMPLETION_REGISTER_2026-11-04.md '"$T"' && git write-tree' | cut -c1-8); rm -f $OUT/tmp_index2
sed -e "s/@NOW@/$NOW/" -e "s/@TIME@/$TIME/" -e "s/@LINES@/$(wc -l < $D | tr -d ' ')/" -e "s/@DIFF8@/$(sha256sum $D | cut -c1-8)/" -e "s/@TREE8@/$TREE8/" \
    $W/commit/REQUEST_TEMPLATE.txt > $OUT/A12_STUDY_COMMIT_REVIEW_REQUEST_2026-12-21.txt
cp $W/commit/COMMIT_MESSAGE_A12_STUDY.txt $OUT/
( cd $OUT && { echo "A12 STUDY DRAFT commit: SHA-256 of the files sent for ChatGPT's exact-diff review (21-Dec-2026, $NOW IST)"; \
  sha256sum A12_STUDY_COMMIT_REVIEW_REQUEST_2026-12-21.txt A12_STUDY_COMMIT_EXACT_DIFF_2026-12-21.diff A12_STUDY_COMMIT_REGISTERS_DIFF_2026-12-21.diff \
  A12_STUDY_V2_TO_COMMIT_DELTA_2026-12-21.diff COMMIT_MESSAGE_A12_STUDY.txt; echo "The eight files that file 1 produces:"; \
  cd built && sha256sum *.md; } > A12_STUDY_COMMIT_SHA256_LIST_2026-12-21.txt )
echo "B8 NOW $NOW TREE $TREE8 REQUEST $(sha256sum $OUT/A12_STUDY_COMMIT_REVIEW_REQUEST_2026-12-21.txt | cut -c1-8) SHALIST $(sha256sum $OUT/A12_STUDY_COMMIT_SHA256_LIST_2026-12-21.txt | cut -c1-8)"
grep -c '@[A-Z0-9]*@' $OUT/A12_STUDY_COMMIT_REVIEW_REQUEST_2026-12-21.txt || true
