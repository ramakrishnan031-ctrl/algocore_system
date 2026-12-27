#!/bin/bash
# run_commit.sh APPROVAL_FILE : run ONLY after ChatGPT's PASS and Rama's approval card for the closure.
set -eu -o pipefail
A=$(realpath "$1"); cd /home/user/a15/m5/closure; R=/home/user/algocore_system; O=commit; . ./vars.sh; mkdir -p $O/commit_time $O/post
D=A15_CLOSURE_EXACT_DIFF_REV1_2026-12-27.txt; cmp $D /mnt/project-files/a15/m5/closure_package/$D
[ "$(sha256sum MESSAGE.txt | cut -c1-64)" = 1ea621cf96d4933190a89fa34d168e8ede3203b7050620fc94e23ff4219f46f9 ]
bash tools/commit_and_push_closure.sh $R $D $DSHA $BASE $TREE MESSAGE.txt $O/commit_time | tee $O/K.txt
bash tools/post_push_verify_closure.sh $R $(git -C $R rev-parse HEAD) $BASE $TREE $D MESSAGE.txt built $O/post | tee $O/F.txt
python3 -I -B tools/make_report.py $O "$A" $O/A15_CLOSURE_POST_PUSH_REPORT_FOR_CHATGPT_2026-12-27.txt
