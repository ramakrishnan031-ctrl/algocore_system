#!/usr/bin/env bash
# Save the check file from the body parts, log the step and run the fieldwork backup; log its result.
# Usage: bash save.sh "<step text>" "<B status line>"
set -u
C=/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK
B=$C/tools/body
STEP="$1"; BSTAT="${2:-}"
cd "$B" || exit 1
if [ -n "$BSTAT" ]; then
  { echo "$BSTAT"; echo; cat B_intro.md B_rows.md; if [ -f B_summary.md ]; then echo; cat B_summary.md; fi; echo; echo "$BSTAT"; } > B.md
  python3 -I -B $C/tools/setsec.py B $B/B.md >/dev/null
fi
{ echo "${LSTAT:-STATUS: IN PROGRESS (findings are added as the sections are checked)}"; echo; cat L_findings.md; } > L.md
python3 -I -B $C/tools/setsec.py L $B/L.md >/dev/null
for s in C D E F G H I J K; do
  [ -f "$B/$s.md" ] && python3 -I -B $C/tools/setsec.py $s $B/$s.md >/dev/null
done
echo "$(TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST') assembly checker $STEP done" >> $C/PROGRESS_LOG.md
R=$(bash /home/user/a11_audit_fieldwork/tools/backup_wip_audit.sh "assembly checker $STEP" 2>&1 | tail -1)
echo "$R"
echo "$(TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST') assembly checker backup ($STEP): $R" >> $C/PROGRESS_LOG.md
