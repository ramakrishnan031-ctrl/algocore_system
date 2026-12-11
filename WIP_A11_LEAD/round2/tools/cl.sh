#!/bin/bash
# cl.sh <relpath> <from> <to> : print legacy lines with numbers (read-only)
R=/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot
case "$1" in
  *accounts.csv*|*.env*|*.local.yaml*|*token*.json*) echo "EXCLUDED PATH"; exit 1;;
esac
awk -v a="$2" -v b="$3" 'NR>=a && NR<=b {printf "%5d| %s\n", NR, $0}' "$R/$1"
