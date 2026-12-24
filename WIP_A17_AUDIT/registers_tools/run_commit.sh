#!/bin/bash
# run_commit.sh : after ChatGPT's PASS and Rama's approval only: the real register commit, push and fresh-clone check.
set -euo pipefail
C=/home/user/a17/commit_registers; T=/home/user/a17/registers/tools; O=/mnt/project-files/a17/registers/commit; mkdir -p $O/commit_time $O/post
D=$C/package/A17_REGISTERS_COMMIT_EXACT_DIFF_REV1_FROM_7b4de24b_2026-12-24.txt; B=7b4de24b7f67027ec64700000d4f145a6f0337c2; TR=2e2c94b06d3c988970d15c86eb6a5451b95b1a9e
bash $T/commit_and_push_registers.sh /home/user/algocore_system $D 6ddd9e684cc0b94ab34634ed5ddc6a5896681166660a444eff5abde80385fcb8 $B $TR $C/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_registers.sh /home/user/algocore_system $NEW $B $TR $D $C/MESSAGE.txt $C/package/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
