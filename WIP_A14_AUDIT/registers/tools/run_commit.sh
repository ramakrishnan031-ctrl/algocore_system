#!/bin/bash
# run_commit.sh DIFF_SHA256 : after ChatGPT's PASS and Rama's approval only: the real register commit, push and fresh-clone check.
set -euo pipefail
C=/home/user/a14/reg/commit; T=/home/user/a14/reg/tools; O=/mnt/project-files/a14/registers/commit; mkdir -p $O/commit_time $O/post
D=$C/package/A14_REGISTERS_COMMIT_EXACT_DIFF_FROM_48c7d8ea_2026-12-26.txt; B=48c7d8eafb7fcf6063966804a46bc4a963323d15; TR=$(cat $C/TREE.txt)
bash $T/commit_and_push_registers.sh /home/user/algocore_system $D $1 $B $TR $C/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_registers.sh /home/user/algocore_system $NEW $B $TR $D $C/MESSAGE.txt $C/package/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
