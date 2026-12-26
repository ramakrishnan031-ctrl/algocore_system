#!/bin/bash
# run_commit.sh : after ChatGPT's PASS and Rama's go-ahead only: the real A14 closure commit, push and fresh-clone check.
set -euo pipefail
P=/home/user/a14/m5/closure/package; T=/home/user/a14/m5/closure/tools; O=/mnt/project-files/a14/m5/closure_commit; mkdir -p $O/commit_time $O/post
D=$P/A14_CLOSURE_EXACT_DIFF_2026-12-26.diff; B=2ca17e1317bb6adc585e3fc0061dd3aa3d9009c4; TR=d9eee8c32b6bdc19ecf59c5e8f046cd3f6a5ad88
[ "$(sha256sum $P/MESSAGE.txt | cut -c1-64)" = 6a709f324825cfb7aefd4c0bb36dc7fe8d7cf9e3ae10f99447e2e11713ec9d84 ]
cmp $D /mnt/project-files/a14/m5/closure_package/A14_CLOSURE_EXACT_DIFF_2026-12-26.diff
bash $T/commit_and_push_closure.sh /home/user/algocore_system $D 4d60e5e0aa47cf1d7cf897458dc2b3b1eb01b8a5620b7b3bb79cea6c4234506e $B $TR $P/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_closure.sh /home/user/algocore_system $NEW $B $TR $D $P/MESSAGE.txt $P/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
