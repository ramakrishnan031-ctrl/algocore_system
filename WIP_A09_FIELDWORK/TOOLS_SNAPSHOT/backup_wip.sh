#!/usr/bin/env bash
# A09 fail-closed WIP backup. Usage: backup_wip.sh "<message>"
# Copies /home/claude/a09_fieldwork (except tools/) into the separate backup clone under WIP_A09_FIELDWORK/,
# scans it for identifiers, commits and pushes to origin wip/a09-fieldwork (never main), then verifies that the
# remote branch head equals the local commit. Any failure stops with a non-zero exit and nothing is reported saved.
set -euo pipefail
exec 9>/home/claude/a09_fieldwork/tools/.backup.lock
flock -w 300 9 || { echo "FAIL: backup lock not obtained in 300 s"; exit 1; }
MSG="${1:?message required}"
F=/home/claude/a09_fieldwork
B=/home/claude/a09_backup_clone
BR=wip/a09-fieldwork
DEST="$B/WIP_A09_FIELDWORK"
cd "$B"
cur=$(git rev-parse --abbrev-ref HEAD)
[ "$cur" = "$BR" ] || { echo "FAIL: backup clone not on $BR (on $cur)"; exit 1; }
mkdir -p "$DEST"
rm -rf "$DEST" && mkdir -p "$DEST" && (cd "$F" && tar --exclude=./tools -cf - .) | (cd "$DEST" && tar -xf -)
python3 -I "$F/tools/scan_identifiers.py" "$DEST" || { echo "FAIL: identifier scan; nothing pushed"; git checkout -q -- . 2>/dev/null || true; exit 1; }
git add -A WIP_A09_FIELDWORK
if git diff --cached --quiet; then echo "NOTHING NEW TO SAVE"; else
  git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com \
      commit -q -m "WIP A09 fieldwork: $MSG (temporary branch; never merged into main)"
fi
git -c push.negotiate=true push -q origin "HEAD:refs/heads/$BR" 2>&1 | grep -v -i "negotiation\|^remote:" || true
git fetch -q origin "+refs/heads/$BR:refs/remotes/origin/$BR" "+refs/heads/main:refs/remotes/origin/main"
L=$(git rev-parse HEAD); R=$(git rev-parse "origin/$BR")
[ "$L" = "$R" ] || { echo "FAIL: remote $R != local $L"; exit 1; }
[ "$(git rev-parse origin/main)" != "$L" ] || { echo "FAIL: WIP head equals main"; exit 1; }
echo "SAVED AND VERIFIED: $BR @ $L ($(TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST'))"
