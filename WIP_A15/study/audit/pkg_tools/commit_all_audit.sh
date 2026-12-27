#!/bin/bash
# commit_all_audit.sh APPROVAL_FILE [REPO OUTDIR] : run ONLY after Rama's approval. Scan, commit, push, fresh-clone check, report. Run in the pkg folder.
set -eu -o pipefail
A=$(realpath "$1"); R=${2:-/home/user/algocore_system}; O=${3:-commit}; . ./vars.sh
DIFF=package/A15_AUDIT_COMMIT_EXACT_DIFF_REV3_FROM_3bacf1eb_2026-12-27.txt
mkdir -p $O/commit_time $O/post
python3 -I -B tools/scan.py "$DIFF" package/built/A15*.md | tee $O/SCAN.txt; grep -q 'FINDINGS 0$' $O/SCAN.txt
bash tools/commit_and_push_audit.sh $R $DIFF $DSHA $BASE $TREE tools/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C $R rev-parse HEAD)
bash tools/post_push_verify_audit.sh $R $NEW $BASE $TREE $DIFF tools/MESSAGE.txt package/built $O/post | tee $O/F.txt
python3 -I -B tools/make_report_audit.py $O "$A" $O/A15_AUDIT_COMMIT_POST_PUSH_REPORT_FOR_CHATGPT_2026-12-27.txt
