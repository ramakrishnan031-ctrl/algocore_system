#!/bin/bash
# Rehearse commit and post-push checks on a throwaway local origin.
set -e
X=/tmp/a12appr_rehearse; rm -rf $X; mkdir -p $X/out/commit_time $X/out/post_push
git clone -q --bare /home/user/algocore_system $X/origin.git; git clone -q $X/origin.git $X/work
P=/home/user/a12_work/m5/approval/package; T=/home/user/a12_work/m5/approval/tools
B=6a25b99744e2df001f29653a8c1c884e29cb6efe; D=$P/A12_APPROVAL_COMMIT_EXACT_DIFF_2026-12-22.diff
bash $T/commit_and_push_approval.sh $X/work $D "$1" $B "$2" $P/COMMIT_MESSAGE_A12_APPROVAL.txt $X/out/commit_time
bash $T/post_push_verify_approval.sh $X/work $(git -C $X/work rev-parse HEAD) $B "$2" $D $P/COMMIT_MESSAGE_A12_APPROVAL.txt $P/built $X/out/post_push
