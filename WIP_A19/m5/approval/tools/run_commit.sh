#!/bin/bash
# run_commit.sh APPROVAL_FILE : run ONLY after ChatGPT's PASS and Rama's approval card.
set -eu -o pipefail
A=$(realpath "$1"); cd /home/user/a19appr; R=/home/user/algocore_system; O=commit; . ./vars.sh; mkdir -p $O/commit_time $O/post
D=A19_APPROVAL_COMMIT_EXACT_DIFF_2026-12-28.txt; M=MESSAGE.txt
bash tools/commit_and_push_approval.sh $R $D $DSHA $BASE $TREE $M $O/commit_time | tee $O/K.txt
bash tools/post_push_verify_approval.sh $R $(git -C $R rev-parse HEAD) $BASE $TREE $D $M built $O/post | tee $O/F.txt
python3 -I -B tools/make_report.py $O "$A" $O/A19_APPROVAL_POST_PUSH_REPORT_FOR_CHATGPT_2026-12-28.txt
