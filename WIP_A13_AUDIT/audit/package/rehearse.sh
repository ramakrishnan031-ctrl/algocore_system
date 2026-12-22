#!/bin/bash
# rehearse.sh : runs the commit and the post-push check against a throwaway local origin
set -euo pipefail
C=/home/user/a13_work/commit_audit; H=$C/rehearsal; rm -rf $H; mkdir -p $H/commit_time $H/f
BASE=42ea5a156b01ee3ff134f3d846686187193662d3
git clone -q --bare /home/user/algocore_system $H/origin.git; git -C $H/origin.git branch -f main $BASE
git clone -q -b main $H/origin.git $H/repo
D=$C/package/A13_AUDIT_COMMIT_EXACT_DIFF_FROM_42ea5a15_2026-12-23.txt; SHA=$(sha256sum $D | cut -c1-64); TREE=$(cat $C/TREE.txt)
bash $C/tools/commit_and_push_audit.sh $H/repo $D $SHA $BASE $TREE $C/MESSAGE.txt $H/commit_time
bash $C/tools/post_push_verify_audit.sh $H/repo $(git -C $H/repo rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $C/package/built $H/f
rm -rf $H
