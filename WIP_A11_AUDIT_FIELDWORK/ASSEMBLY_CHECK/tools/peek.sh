#!/usr/bin/env bash
# Print (screen only) the cited legacy lines listed in a peek list: op, file, from, to (max 4 lines, 130 chars each).
L=/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot
while IFS=$'\t' read -r op f a b; do
  e=$b; [ $((b-a)) -gt 3 ] && e=$((a+3))
  printf '%s %s L%s-%s: ' "$op" "$f" "$a" "$b"
  sed -n "${a},${e}p" "$L/$f" | sed -E 's/^[[:space:]]+//' | cut -c1-130 | tr '\n' '~'
  echo
done < "${1:-/home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/tools/out/peek_list.tsv}"
