#!/bin/bash
# run_real.sh : the real commit and push, then the post-push check. Only after Rama's approval on the card.
set -euo pipefail
C=/home/user/a13_work/commit_registers; R=$C/real; REPO=/home/user/algocore_system; mkdir -p $R/commit_time $R/post
BASE=8ff645b090bb7a7106614cdfcc6033637ebd7b1f; TREE=7afd33b068f6e2a8226ceea08945474adeb4b372
SHA=b664f57371a33a976ce995dab033082a8283e758571b9e21d6d14eaecdc71f3e
D=$C/package/A13_REGISTERS_COMMIT_EXACT_DIFF_FROM_8ff645b0_2026-12-23.txt
[ "$(sha256sum $C/MESSAGE.txt | cut -c1-64)" = 2309c98b91c9e36d6a47c2ce0cad550935e17a6393fbe13a6246bdbd3de874c7 ] || { echo "MESSAGE DIFFERS"; exit 1; }
[ "$(TZ=Asia/Kolkata date +%F)" = 2026-12-23 ] || { echo "DAY SLIPPED: rebuild"; exit 1; }
bash $C/tools/commit_and_push_registers.sh $REPO $D $SHA $BASE $TREE $C/MESSAGE.txt $R/commit_time 2>&1 | tee $R/K.txt
bash $C/tools/post_push_verify_registers.sh $REPO $(git -C $REPO rev-parse HEAD) $BASE $TREE $D $C/MESSAGE.txt $C/package/built $R/post 2>&1 | tee $R/F.txt
