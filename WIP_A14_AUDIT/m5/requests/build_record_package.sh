#!/bin/bash
# build_record_package.sh REPO BASE ISO DAYT : the real build of the A14 record from the verified register commit, its checks and the package request.
set -euo pipefail
export A14_REPO=$1 A14_BASE=$2; ISO=$3; DAYT=$4; W=/home/user/a14/m5; O=$W/out; T=$W/tools; H=$W/requests
[ "$(git -C $1 rev-parse HEAD)" = "$2" ]
[ "$(git -C $1 ls-remote origin refs/heads/main | cut -f1)" = "$2" ]
cd $T; python3 -I -B step9.py $O/s9.json > $O/s9.txt </dev/null; tail -1 $O/s9.txt
R=A14_RECONCILED_TOPIC_RECORD_$ISO.md
python3 -I -B build_record.py $O/$R $O/s9.json "$DAYT" </dev/null
B=$(mktemp -d /tmp/a14rec_build.XXXX); git clone -q --no-hardlinks $1 $B/c; git -C $B/c checkout -q $2
cp $O/$R "$B/c/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS/$R"
( python3 -I -B check_record.py $O/$R > $O/check.txt 2>&1 </dev/null || true ) &
( python3 -I -B labels.py $O/$R > $O/labels.txt 2>&1 </dev/null || true ) &
( python3 -I -B $B/c/doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $B/c > $O/validator.txt 2>&1 </dev/null || true ) &
mkdir -p $B/scan; cp $O/$R $B/scan/
( python3 -I -B /home/user/a14/pkg_audit/tools/scan.py $B/scan > $O/scan.txt 2>&1 </dev/null || true ) &
wait
tail -1 $O/check.txt; tail -1 $O/labels.txt; tail -1 $O/validator.txt; tail -1 $O/scan.txt; rm -rf "${B:?}"
python3 -I -B $H/package_request.py $1 $2 $O/$R $ISO </dev/null
sha256sum $O/$R
