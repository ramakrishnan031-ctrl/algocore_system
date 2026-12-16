#!/usr/bin/env bash
# Static check at 970aabf of the code references listed in a refs file (op_id, file, from, to, quote).
# Reads the legacy clone (or algocore_system) with sed/grep only; writes only the result file given as $2.
# Usage: bash verify_refs.sh <refs.tsv> <result.tsv>
set -u
L=/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot
A=/home/user/algocore_system
IN="$1"; OUTF="$2"
case "$OUTF" in /home/user/a11_audit_fieldwork/ASSEMBLY_CHECK/*) ;; *) echo "bad output path"; exit 1;; esac
: > "$OUTF"
norm() { sed -E 's/^[[:space:]]*(#+|\/\/|\*|--)?[[:space:]]*//' | tr '\n' ' ' | tr -s ' \t' '  '; }
while IFS=$'\t' read -r op f a b q; do
  if [[ "$f" == \?* ]]; then printf '%s\t%s\t%s\t%s\tUNMAPPED\t%s\t\n' "$op" "$f" "$a" "$b" "$q" >> "$OUTF"; continue; fi
  p="$L/$f"
  if [ ! -f "$p" ]; then
    # algocore_system path or bare file name: not resolved automatically
    printf '%s\t%s\t%s\t%s\tNOFILE\t%s\t\n' "$op" "$f" "$a" "$b" "$q" >> "$OUTF"; continue
  fi
  n=$(wc -l < "$p")
  if [ "$b" -gt $((n+1)) ] || [ "$a" -lt 1 ] || [ "$a" -gt "$b" ]; then
    printf '%s\t%s\t%s\t%s\tRANGE(n=%s)\t%s\t\n' "$op" "$f" "$a" "$b" "$n" "$q" >> "$OUTF"; continue
  fi
  if [ -z "$q" ]; then
    first=""
    printf '%s\t%s\t%s\t%s\tNOQUOTE\t\t%s\n' "$op" "$f" "$a" "$b" "$first" >> "$OUTF"; continue
  fi
  qn=$(printf '%s' "$q" | tr -s ' \t' '  ')
  rng=$(sed -n "${a},${b}p" "$p" | norm)
  if printf '%s' "$rng" | grep -F -q -- "$qn"; then
    printf '%s\t%s\t%s\t%s\tOK\t%s\t\n' "$op" "$f" "$a" "$b" "$q" >> "$OUTF"; continue
  fi
  a2=$((a>3 ? a-3 : 1)); b2=$((b+3))
  rng2=$(sed -n "${a2},${b2}p" "$p" | norm)
  if printf '%s' "$rng2" | grep -F -q -- "$qn"; then
    printf '%s\t%s\t%s\t%s\tNEAR\t%s\t\n' "$op" "$f" "$a" "$b" "$q" >> "$OUTF"; continue
  fi
  where=$(grep -n -F -- "$qn" "$p" | head -4 | cut -d: -f1 | tr '\n' ',')
  if [ -n "$where" ]; then
    printf '%s\t%s\t%s\t%s\tELSEWHERE\t%s\t%s\n' "$op" "$f" "$a" "$b" "$q" "$where" >> "$OUTF"
  else
    printf '%s\t%s\t%s\t%s\tABSENT\t%s\t\n' "$op" "$f" "$a" "$b" "$q" >> "$OUTF"
  fi
done < "$IN"
cut -f5 "$OUTF" | sed 's/(.*//' | sort | uniq -c
