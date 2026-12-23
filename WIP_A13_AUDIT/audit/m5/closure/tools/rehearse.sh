#!/bin/bash
# Rehearse commit and post-push checks on a throwaway local origin.
set -e
X=/tmp/a13close_rehearse; rm -rf $X; mkdir -p $X/out/commit_time $X/out/post_push
git clone -q --bare /home/user/algocore_system $X/origin.git; git clone -q $X/origin.git $X/work
P=/home/user/a13_work/m5/closure/package; T=/home/user/a13_work/m5/closure/tools
B=4aca1633c1cf73884a96c70065b9fb2d04736209; D=$P/A13_CLOSURE_EXACT_DIFF_2026-12-23.diff
bash $T/commit_and_push_closure.sh $X/work $D "$1" $B "$2" $P/COMMIT_MESSAGE_A13_CLOSURE.txt $X/out/commit_time
bash $T/post_push_verify_closure.sh $X/work $(git -C $X/work rev-parse HEAD) $B "$2" $D $P/COMMIT_MESSAGE_A13_CLOSURE.txt $P/built $X/out/post_push
