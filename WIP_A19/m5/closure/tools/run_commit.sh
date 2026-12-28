#!/bin/bash
# run_commit.sh APPROVAL_FILE : run ONLY after ChatGPT's PASS and Rama's separate approval of the closure commit.
set -eu -o pipefail
A=$(realpath "$1"); cd /home/user/a19clos; R=/home/user/algocore_system; O=commit; . ./vars.sh; mkdir -p $O/commit_time $O/post
D=A19_CLOSURE_EXACT_DIFF_2026-12-28.txt; M=MESSAGE.txt
cmp $D /mnt/project-files/a19/m5/closure/review_v1/$D; [ "$(sha256sum $M | cut -c1-64)" = 084fff4a7f297a18e597cb90cbe2aafd68fd834ba522d90151967c441de36ebd ]
bash tools/commit_and_push_closure.sh $R $D $DSHA $BASE $TREE $M $O/commit_time | tee $O/K.txt
bash tools/post_push_verify_closure.sh $R $(git -C $R rev-parse HEAD) $BASE $TREE $D $M built $O/post | tee $O/F.txt
python3 -I -B tools/make_report.py $O "$A" $O/A19_CLOSURE_POST_PUSH_REPORT_FOR_CHATGPT_2026-12-28.txt
