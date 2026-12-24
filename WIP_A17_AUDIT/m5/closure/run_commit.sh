#!/bin/bash
# run_commit.sh : after ChatGPT's PASS and Rama's go-ahead only: the real closure commit, push and fresh-clone check.
set -euo pipefail
P=/home/user/a17/m5/closure/package; T=/home/user/a17/m5/closure/tools; O=/mnt/project-files/a17/m5/closure_commit; mkdir -p $O/commit_time $O/post
D=$P/A17_CLOSURE_EXACT_DIFF_2026-12-24.diff; B=ccf600178d8a9da8c9f4e8d5e6f2a8b5754b8b19; TR=ec1d82c5a32eff7fd79c37310e3a4850f405f2de
[ "$(sha256sum $P/MESSAGE.txt | cut -c1-64)" = ebb362c6eef37981eed6e7c290751444e729b248e62972fb4330562c21ef3189 ]
cmp $D /mnt/project-files/a17/m5/closure_package/A17_CLOSURE_EXACT_DIFF_2026-12-24.diff
bash $T/commit_and_push_closure.sh /home/user/algocore_system $D 2cb94b940713d70aa5373c5e421ad59a0e569c3c419bf65c97630d6a9b4ccf7b $B $TR $P/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_closure.sh /home/user/algocore_system $NEW $B $TR $D $P/MESSAGE.txt $P/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
