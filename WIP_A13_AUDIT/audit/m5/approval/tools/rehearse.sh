#!/bin/bash
# Rehearse commit and post-push checks on a throwaway local origin.
set -e
X=/tmp/a13appr_rehearse; rm -rf $X; mkdir -p $X/out/commit_time $X/out/post_push
git clone -q --bare /home/user/algocore_system $X/origin.git; git clone -q $X/origin.git $X/work
P=/home/user/a13_work/m5/approval/package; T=/home/user/a13_work/m5/approval/tools
B=0feddade8b6707a0acc054424549c3f8cc2d2589; D=$P/A13_APPROVAL_COMMIT_EXACT_DIFF_2026-12-23.diff
bash $T/commit_and_push_approval.sh $X/work $D "$1" $B "$2" $P/COMMIT_MESSAGE_A13_APPROVAL.txt $X/out/commit_time
bash $T/post_push_verify_approval.sh $X/work $(git -C $X/work rev-parse HEAD) $B "$2" $D $P/COMMIT_MESSAGE_A13_APPROVAL.txt $P/built $X/out/post_push
