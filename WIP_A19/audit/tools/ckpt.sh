#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1
rm -rf /home/user/a19/WIP_A19/study/tools/__pycache__
# ckpt.sh "message": scan the A19 AUDIT drafts, notes and tools, commit and push them to wip/a19-topic (never merged; D-17), copy to the project folder.
set -e
rm -rf "$(dirname "$0")/__pycache__"
R=/home/user/a19; W=$R/WIP_A19; P=/mnt/project-files/a19/audit
python3 -I -B $W/study/tools/scan.py $W >/tmp/scan19.out 2>&1 || { tail -8 /tmp/scan19.out; exit 1; }; tail -1 /tmp/scan19.out
export TZ=Asia/Kolkata; cd $R; git add -A WIP_A19
if git diff --cached --quiet; then echo "NOTHING NEW"; else
git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com commit -q -m "$1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q -u origin wip/a19-topic; fi
echo "REMOTE $(git ls-remote origin refs/heads/wip/a19-topic | cut -c1-40) LOCAL $(git rev-parse HEAD)"
mkdir -p $P; cp -r $W/audit/. $P/
