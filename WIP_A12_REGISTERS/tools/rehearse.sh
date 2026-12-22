#!/bin/bash
set -e
X=/tmp/a12reg_rehearse; rm -rf $X; mkdir -p $X/out/commit_time $X/out/post_push
git clone -q --bare /home/user/algocore_system $X/origin.git; git clone -q $X/origin.git $X/work
P=/home/user/a12_work/registers/commit/package; T=/home/user/a12_work/registers/commit/tools
B=b5fb9a179d9a4831173d4596986696189d006d2d; D=$P/A12_REGISTERS_COMMIT_EXACT_DIFF_2026-12-22.diff
bash $T/commit_and_push_registers.sh $X/work $D "$1" $B "$2" $P/COMMIT_MESSAGE_A12_REGISTERS.txt $X/out/commit_time
bash $T/post_push_verify_registers.sh $X/work $(git -C $X/work rev-parse HEAD) $B "$2" $D $P/COMMIT_MESSAGE_A12_REGISTERS.txt $P/built $X/out/post_push
