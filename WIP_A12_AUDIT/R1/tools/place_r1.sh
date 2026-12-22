#!/bin/bash
# assemble, place in the topic folder, validate, scan, hash
set -e
cd /home/user/a12_work/audit; bash tools/assemble.sh 2026-12-21 >/dev/null
T="/home/user/algocore_system/doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION"
cp assembled/A12_AUDIT_2026-12-21.md "$T/"; cp assembled/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md "$T/evidence/"
cd /home/user/algocore_system
python3 -I -B doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py /home/user/algocore_system | grep -E "^FAIL|CHECKS RUN|RESULT" || true
python3 -I -B /home/user/a12_work/tools/check_refs.py "$T" | tail -1
python3 -I -B /mnt/project-files/a11/step11/package_v2/tools/scan_identifiers_step9_REV3.py "$T" | tail -1
cd "$T"; sha256sum A12_AUDIT_2026-12-21.md evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md; wc -l A12_AUDIT_2026-12-21.md evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md | head -2
