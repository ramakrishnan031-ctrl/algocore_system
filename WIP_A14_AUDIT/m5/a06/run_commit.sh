#!/bin/bash
# run_commit.sh : only after ChatGPT's PASS and Rama's own go-ahead for this commit: the A06 cross-topic note, push and fresh-clone check.
set -euo pipefail
P=/home/user/a14/m5/a06/package; T=/home/user/a14/m5/a06/tools; O=/mnt/project-files/a14/m5/a06_note_commit; mkdir -p $O/commit_time $O/post
D=$P/A06_CROSS_TOPIC_NOTE_EXACT_DIFF_2026-12-26.diff; B=3b49c3f47627c470be7b6391d9bfc0b7f36f2660; TR=1c3ea6ab3f7e39f4c90083045223a3d260e0d54b
[ "$(sha256sum $P/MESSAGE.txt | cut -c1-64)" = 7ac258a5baf725fe3bc604753231502dc9ea3e85e16f14a8f06999b60b5db104 ]
cmp $D /mnt/project-files/a14/m5/a06_note_package/A06_CROSS_TOPIC_NOTE_EXACT_DIFF_2026-12-26.diff
bash $T/commit_and_push_a06.sh /home/user/algocore_system $D 5704c3db8ee28571f73207fe6438a2f0e09447233f4228460cd4b724c9c3c4b0 $B $TR $P/MESSAGE.txt $O/commit_time | tee $O/K.txt
NEW=$(git -C /home/user/algocore_system rev-parse HEAD)
bash $T/post_push_verify_a06.sh /home/user/algocore_system $NEW $B $TR $D $P/MESSAGE.txt $P/built $O/post | tee $O/F.txt
git -C /home/user/algocore_system log -1 --format='%H%n%ad' --date=iso
