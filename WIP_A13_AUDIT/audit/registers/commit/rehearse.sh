#!/bin/bash
# rehearse.sh : runs the commit and the post-push check against a throwaway local origin
set -euo pipefail
C=/home/user/a13_work/commit_registers; H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/f
BASE=8ff645b090bb7a7106614cdfcc6033637ebd7b1f
git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE
git clone -q -b main $H/origin.git $H/repo
D=$C/package/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt; SHA=$(sha256sum $D | cut -c1-64); TREE=$(cat $C/TREE.txt)
bash $C/tools/commit_and_push_registers.sh $H/repo $D $SHA $BASE $TREE $C/MESSAGE.txt $H/commit_time
bash $C/tools/post_push_verify_registers.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $C/package/built $H/f
rm -rf $H
