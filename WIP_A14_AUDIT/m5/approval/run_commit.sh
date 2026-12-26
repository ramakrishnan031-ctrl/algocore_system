#!/bin/bash
# run_commit.sh : after ChatGPT's PASS and Rama's go-ahead only: the real A14 approval commit, push and fresh-clone check.
set -euo pipefail
P=/home/user/a14/m5/approval/package; T=/home/user/a14/m5/approval/tools; O=/mnt/project-files/a14/m5/approval_commit; mkdir -p $O/commit_time $O/post
export A14_RECORD=A14_RECONCILED_TOPIC_RECORD_2026-12-26.md
D=$P/A14_APPROVAL_COMMIT_EXACT_DIFF_2026-12-26.diff; B=0ed7ac69f5ae7e6f807f3b0350f8e7b739dcfb63; TR=2365948ec93322f87c48bfe6e51f4e156c6a835e
[ "$(sha256sum $P/MESSAGE.txt | cut -c1-64)" = 07b0ef3c52d0d4fc54ac2dfe23889d716d544ab29fdb2d75d75b72b90ec72f31 ]
cmp $D /mnt/project-files/a14/m5/approval_package/A14_APPROVAL_COMMIT_EXACT_DIFF_2026-12-26.diff
bash $T/commit_and_push_approval.sh /home/user/algocore_system $D 4d478b908ad4fc7a15164e83a48f8e57eed959be62e8227f67284ff99a0b51c5 $B $TR $P/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_approval.sh /home/user/algocore_system $NEW $B $TR $D $P/MESSAGE.txt $P/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
