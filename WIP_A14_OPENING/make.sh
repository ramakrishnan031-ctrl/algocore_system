#!/bin/bash
# make.sh DATE: build in a fresh throwaway clone, exact diff, scan, rehearsal on a throwaway origin. Run from the opening folder.
set -e -o pipefail
rm -rf build built scanin /tmp/a14reh; git clone -q /home/user/algocore_system build
python3 -I -B tools/build_opening_a14.py build
git -C build add -A; mkdir -p pkg built scanin
D=$PWD/pkg/A14_OPENING_EXACT_DIFF_FROM_3bca8347_$1.txt
git -C build diff --cached --no-color --no-ext-diff --full-index > $D
B=$(git -C build rev-parse HEAD); T=$(git -C build write-tree); S=$(sha256sum $D | cut -c1-64)
for f in $(git -C build diff --cached --name-only); do cp build/$f built/; done
cp built/* $D scanin/; python3 -I -B tools/scan.py scanin | tail -1
git -C build diff --cached --shortstat
echo "BASE $B"; echo "TREE $T"; echo "DIFF $S"; sha256sum tools/MESSAGE.txt built/*
printf 'BASE=%s\nTREE=%s\nDSHA=%s\n' $B $T $S > vars.sh
R=/tmp/a14reh; mkdir -p $R/out/commit_time $R/out/post
git clone -q --bare /home/user/algocore_system $R/origin.git; git clone -q $R/origin.git $R/work
bash tools/commit_and_push_opening.sh $R/work $D $S $B $T tools/MESSAGE.txt $R/out/commit_time > $R/K.txt; grep -c PASS $R/K.txt; tail -1 $R/K.txt
bash tools/post_push_verify_opening.sh $R/work $(git -C $R/work rev-parse HEAD) $B $T $D tools/MESSAGE.txt built $R/out/post > $R/F.txt; grep -c '^F. PASS' $R/F.txt; tail -1 $R/F.txt
grep CHECKS $R/out/commit_time/COMMIT_TIME_VALIDATOR_OUTPUT.txt; grep RESULT $R/out/commit_time/COMMIT_TIME_VALIDATOR_OUTPUT.txt
