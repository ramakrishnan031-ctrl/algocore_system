#!/bin/bash
# build.sh: first versions -> Revision 1 text: ed_* (first check), ed2_* (comparison), ed3_* (final check), ed4_* to ed7_* (final check, later rounds); then all generated files
set -e; cd /home/user/a16_work/study
OF=ev/A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md; ST=A16_STUDY_2026-12-23.md
layer(){ # name, first version, final place
  local n=$1 b cur=$2 k=0 e; b=$(basename $2)
  for e in ed ed2 ed3 ed4 ed5 ed6 ed7; do [ -f r1/${e}_$n.py ] || continue; k=$((k+1)); mkdir -p r1/s$k; python3 -I -B r1/ap.py $cur r1/s$k/$b r1/${e}_$n.py; cur=r1/s$k/$b; done; cp $cur $3; }
layer dg r1/v1/dg_tpl.md tools/dg_tpl.md; layer hb r1/v1/hb_tpl.md tools/hb_tpl.md; layer hbrows r1/v1/hb_rows.py tools/hb_rows.py
layer of r1/v1/OF.md $OF; layer si r1/v1/si_tpl.md tools/si_tpl.md; layer ht r1/v1/ht_tpl.md tools/ht_tpl.md; layer study r1/v1/STUDY.md $ST
layer itf r1/l3/itf16.txt tools/itf16.txt
python3 -I -B r1/maps.py; bash tools/all.sh >/tmp/all.txt 2>&1 || { tail -5 /tmp/all.txt; exit 1; }; tail -1 /tmp/all.txt
