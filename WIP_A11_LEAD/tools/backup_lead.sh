#!/usr/bin/env bash
# A11 lead-notes backup (fail-closed). Usage: backup_lead.sh "<message>"
# Copies /home/user/a11_lead into the backup clone under WIP_A11_LEAD/ (beside the helpers' WIP_A11_FIELDWORK/, which
# this script never touches), scans it for identifiers, commits and pushes to origin wip/a11-fieldwork (never main),
# then verifies that the remote branch head equals the local commit. Shares the helpers' backup lock.
set -euo pipefail
exec 9>/home/user/a11_fieldwork/tools/.backup.lock
flock -w 300 9 || { echo "FAIL: backup lock not obtained in 300 s"; exit 1; }
MSG="${1:?message required}"
S=/home/user/a11_lead
B=/home/user/a11_backup_clone
BR=wip/a11-fieldwork
DEST="$B/WIP_A11_LEAD"
cd "$B"
cur=$(git rev-parse --abbrev-ref HEAD)
[ "$cur" = "$BR" ] || { echo "FAIL: backup clone not on $BR (on $cur)"; exit 1; }
rm -rf "$DEST" && mkdir -p "$DEST" && (cd "$S" && tar -cf - .) | (cd "$DEST" && tar -xf -)
python3 -I /home/user/a11_fieldwork/tools/scan_identifiers.py "$DEST" || { echo "FAIL: identifier scan; nothing pushed"; rm -rf "$DEST"; git checkout -q -- WIP_A11_LEAD 2>/dev/null || true; exit 1; }
git add -A WIP_A11_LEAD
if git diff --cached --quiet; then echo "NOTHING NEW TO SAVE"; else
  git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com \
      commit -q -m "WIP A11 lead notes: $MSG (temporary branch; never merged into main)"
fi
git -c push.negotiate=true push -q origin "HEAD:refs/heads/$BR" 2>&1 | grep -v -i "negotiation\|^remote:" || true
git fetch -q origin "+refs/heads/$BR:refs/remotes/origin/$BR" "+refs/heads/main:refs/remotes/origin/main"
L=$(git rev-parse HEAD); R=$(git rev-parse "origin/$BR")
[ "$L" = "$R" ] || { echo "FAIL: remote $R != local $L"; exit 1; }
[ "$(git rev-parse origin/main)" != "$L" ] || { echo "FAIL: WIP head equals main"; exit 1; }
echo "SAVED AND VERIFIED (lead notes): $BR @ $L ($(TZ=Asia/Kolkata date '+%d-%b-%Y %H:%M IST'))"
