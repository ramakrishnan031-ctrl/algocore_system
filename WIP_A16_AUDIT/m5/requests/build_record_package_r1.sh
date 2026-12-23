#!/bin/bash
# build_record_package.sh REPO BASE ISO DAY PVDAY : the real build of the A16 record from the verified register commit, its checks and the package request.
set -euo pipefail
export A16_REPO=$1 A16_BASE=$2 A16_AUDIT_FILE=/home/user/a16_work/r1/out/A16_AUDIT_2026-12-23.md; ISO=$3; DAY=$4; PV=$5; W=/home/user/a16_work/m5; O=$W/out; T=$W/tools; H=$W/requests
[ "$(git -C $1 rev-parse HEAD)" = "$2" ]
cd $T; python3 -I -B step9.py $O/s9.json > $O/s9.txt; tail -1 $O/s9.txt
python3 -I -B build_record.py $O/rec.md $O/s9.json "$DAY" "$DAY" "$PV"
B=/tmp/a16rec_build; rm -rf $B; git clone -q --no-hardlinks $1 $B; git -C $B checkout -q $2
cp $O/rec.md "$B/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/A16_RECONCILED_TOPIC_RECORD_$ISO.md"
cp $A16_AUDIT_FILE "$B/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/"
( python3 -I -B check_record.py $O/rec.md > $O/check.txt 2>&1 || true ) &
( python3 -I -B labels.py $O/rec.md > $O/labels.txt 2>&1 || true ) &
( python3 -I -B $B/doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py $B > $O/validator.txt 2>&1 || true ) &
mkdir -p /tmp/a16rec_scan; cp $O/rec.md $A16_AUDIT_FILE /tmp/a16rec_scan/
( python3 -I -B /home/user/a16_work/audit/tools/scan.py /tmp/a16rec_scan > $O/scan.txt 2>&1 || true ) &
wait
tail -1 $O/check.txt; tail -2 $O/labels.txt; tail -1 $O/validator.txt; tail -1 $O/scan.txt; rm -rf $B /tmp/a16rec_scan
python3 -I -B $H/package_request_r1.py $1 $2 $O/rec.md $ISO
sha256sum $O/rec.md
