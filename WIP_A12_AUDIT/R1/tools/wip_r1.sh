#!/bin/bash
# usage: wip_r1.sh "<message>"
export TZ=Asia/Kolkata
W=/home/user/wip_a12_fieldwork; T=$W/WIP_A12_AUDIT/R1; mkdir -p $T/draft $T/edits $T/tools
cp /home/user/a12_work/audit/draft/*.md $T/draft/; cp /home/user/a12_work/audit/edits_r1/*.py $T/edits/ ; cp /home/user/a12_work/audit/tools/* $T/tools/ 2>/dev/null
[ -d /home/user/a12_work/audit/assembled_r1 ] && cp -r /home/user/a12_work/audit/assembled_r1 $T/
mkdir -p /mnt/project-files/a12/audit/r1_work && cp -r $T/draft $T/edits $T/tools /mnt/project-files/a12/audit/r1_work/
cd $W && git add WIP_A12_AUDIT && git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com commit -q -m "WIP A12 AUDIT Revision 1: $1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
for w in 0 2 4 8; do sleep $w; git push -q origin HEAD:wip/a12-fieldwork 2>/dev/null && break; done
git fetch -q origin wip/a12-fieldwork; echo "local $(git rev-parse --short=8 HEAD) remote $(git rev-parse --short=8 FETCH_HEAD)"
