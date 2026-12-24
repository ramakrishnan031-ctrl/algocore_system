#!/bin/bash
# run_commit.sh : after ChatGPT's PASS and Rama's go-ahead only: the real approval commit, push and fresh-clone check.
set -euo pipefail
P=/home/user/a17/m5/approval/package; T=/home/user/a17/m5/approval/tools; O=/mnt/project-files/a17/m5/approval_commit; mkdir -p $O/commit_time $O/post
export A17_RECORD=A17_RECONCILED_TOPIC_RECORD_2026-12-24.md
D=$P/A17_APPROVAL_COMMIT_EXACT_DIFF_2026-12-24.diff; B=761e58ae4dd1dc6af882f2ee8e0118bf4dfdddfc; TR=9ec5adda50edf123bd8d65ff6ae7e85cc27ac59b
[ "$(sha256sum $P/MESSAGE.txt | cut -c1-64)" = af6c2cf90044018393afcfde805465c58ee44fd0d4e46b6f29f37773a6f45469 ]
cmp $D /mnt/project-files/a17/m5/approval_package/A17_APPROVAL_COMMIT_EXACT_DIFF_2026-12-24.diff
bash $T/commit_and_push_approval.sh /home/user/algocore_system $D 3e13aafab9c28fdd3f25ef2942afe3883c42e05f08d317ecfbab3ee986eb743e $B $TR $P/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_approval.sh /home/user/algocore_system $NEW $B $TR $D $P/MESSAGE.txt $P/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
