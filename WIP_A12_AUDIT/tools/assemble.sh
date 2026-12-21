#!/bin/bash
# Assemble the A12 AUDIT and its intent-sources file from the drafts; DATE is the document date (YYYY-MM-DD).
set -e
DATE="$1"; D=/home/user/a12_work/audit/draft; OUT=/home/user/a12_work/audit/assembled
mkdir -p "$OUT/evidence"
{
  cat "$D/front.md"; echo
  cat "$D/part_S4.md"; echo
  cat "$D/part_AM.md"; echo
  cat "$D/part_EQ.md"; echo
  cat "$D/part_AR.md"; echo
  cat "$D/part_EJ.md"
  cat "$D/back_a.md"
  cat "$D/afr_table.md"
  cat "$D/back_b.md"
} | sed "s/\[DATE\]/$DATE/g" > "$OUT/A12_AUDIT_$DATE.md"
sed "s/\[DATE\]/$DATE/g" "$D/IS_file.md" > "$OUT/evidence/A12_AUDIT_INTENT_SOURCES_$DATE.md"
wc -l "$OUT/A12_AUDIT_$DATE.md" "$OUT/evidence/A12_AUDIT_INTENT_SOURCES_$DATE.md"
grep -c "\[DATE\]" "$OUT/A12_AUDIT_$DATE.md" "$OUT/evidence/A12_AUDIT_INTENT_SOURCES_$DATE.md" || true
