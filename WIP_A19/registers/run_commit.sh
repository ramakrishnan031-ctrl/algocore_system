#!/bin/bash
# run_commit.sh APPROVAL_FILE [REPO OUTDIR] : run ONLY after ChatGPT's PASS and Rama's approval card.
set -eu -o pipefail
A=$(realpath "$1"); cd /home/user/a15/regpkg; R=${2:-/home/user/algocore_system}; O=${3:-commit}; . ./vars.sh; mkdir -p $O/commit_time $O/post
D=package/A15_REGISTERS_EXACT_DIFF_FROM_54021b64_2026-12-27.txt; M=package/MESSAGE.txt
bash tools/commit_and_push_registers.sh $R $D $DSHA $BASE $TREE $M $O/commit_time | tee $O/K.txt
bash tools/post_push_verify_registers.sh $R $(git -C $R rev-parse HEAD) $BASE $TREE $D $M package/built $O/post | tee $O/F.txt
python3 -I -B tools/make_report.py $O "$A" $O/A15_REGISTERS_POST_PUSH_REPORT_FOR_CHATGPT_2026-12-27.txt
