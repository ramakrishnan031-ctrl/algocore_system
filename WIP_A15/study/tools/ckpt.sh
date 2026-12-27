#!/bin/bash
# ckpt.sh "message": save the A15 study drafts, notes and tools to the temporary branch wip/a15-topic (folder WIP_A15/study)
# and to the project folder a15/study. Scans every file first; stops on a finding. Never deletes anything.
set -e
W=/home/user/a15/study; C=/home/user/a15/wipclone; D=WIP_A15/study; P=/mnt/project-files/a15/study
python3 -I -B $W/tools/scan.py $W/ev $W/root $W/notes $W/asm $W/audit $W/tools/pi $W/tools/fi $W/tools/sc >/tmp/scan15.out 2>&1 || { tail -8 /tmp/scan15.out; exit 1; }; tail -1 /tmp/scan15.out
export TZ=Asia/Kolkata
if [ ! -d $C/.git ]; then
  git clone -q --single-branch --branch wip/a15-topic https://github.com/ramakrishnan031-ctrl/algocore_system.git $C
fi
cd $C; git pull -q --ff-only origin wip/a15-topic
mkdir -p $D/tools; cp -r $W/ev $W/root $W/notes $W/asm $W/audit $D/; cp $W/tools/*.py $W/tools/*.sh $W/tools/*.txt $W/tools/*.tsv $D/tools/ 2>/dev/null || true
mkdir -p $D/tools/fi; cp $W/tools/fi/*.py $W/tools/fi/*.txt $W/tools/fi/*.md $D/tools/fi/ 2>/dev/null || true
mkdir -p $D/tools/sc; cp $W/tools/sc/*.py $D/tools/sc/ 2>/dev/null || true
mkdir -p $D/tools/pi; cp $W/tools/pi/*.py $W/tools/pi/*.txt $W/tools/pi/*.md $D/tools/pi/ 2>/dev/null || true
git add -A $D
if git diff --cached --quiet; then echo "NOTHING NEW"; else
git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com commit -q -m "$1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q origin wip/a15-topic; fi
echo "REMOTE $(git ls-remote origin refs/heads/wip/a15-topic | cut -c1-40) LOCAL $(git rev-parse HEAD)"
mkdir -p $P; cp -r $W/ev $W/root $W/notes $W/asm $W/audit $W/tools $P/
