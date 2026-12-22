#!/bin/bash
# ckpt.sh "message": save study drafts and tools to the temporary branch wip/a13-study-new and the project folder
set -e
W=/home/user/a13_work/s2; C=/home/user/a13_work/wipclone
python3 -I -B $W/tools/scan.py $W/study >/tmp/scan.out 2>&1 || { tail -5 /tmp/scan.out; exit 1; }; tail -1 /tmp/scan.out
if [ ! -d $C ]; then git clone -q --no-checkout /home/user/algocore_system $C; cd $C; git remote set-url origin "$(git -C /home/user/algocore_system remote get-url origin)"; git checkout -q --orphan wip/a13-study-new; git rm -rfq --cached . ; fi
cd $C; mkdir -p WIP_A13_STUDY_NEW; rm -rf WIP_A13_STUDY_NEW/*; cp -r $W/study WIP_A13_STUDY_NEW/; mkdir -p WIP_A13_STUDY_NEW/tools; cp -r $W/tools/* WIP_A13_STUDY_NEW/tools/
rm -f WIP_A13_STUDY_NEW/tools/scan.py; python3 -I -B $W/tools/scan.py WIP_A13_STUDY_NEW | tail -1; git add WIP_A13_STUDY_NEW; export TZ=Asia/Kolkata
git -c user.name=ramakrishnan031-ctrl -c user.email=262713732+ramakrishnan031-ctrl@users.noreply.github.com commit -q -m "$1" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q -u origin wip/a13-study-new; git ls-remote origin refs/heads/wip/a13-study-new; git rev-parse HEAD
mkdir -p /mnt/project-files/a13/study_new/; cp -r $W/study/. /mnt/project-files/a13/study_new/; mkdir -p /mnt/project-files/a13/study_new_tools/; cp -r $W/tools/. /mnt/project-files/a13/study_new_tools/
