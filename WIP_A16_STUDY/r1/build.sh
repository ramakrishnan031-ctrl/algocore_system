#!/bin/bash
# build.sh: first versions -> Revision 1 text (layer 1, ed_*) -> after the comparison (layer 2, ed2_*) -> after the final check (layer 3, ed3_*); then all generated files
set -e; cd /home/user/a16_work/study
OF=ev/A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md; ST=A16_STUDY_2026-12-23.md
layer(){ # name, first version, final place
  local n=$1 b; b=$(basename $2); python3 -I -B r1/ap.py $2 r1/l1/$b r1/ed_$n.py; python3 -I -B r1/ap.py r1/l1/$b r1/l2/$b r1/ed2_$n.py
  if [ -f r1/ed3_$n.py ]; then python3 -I -B r1/ap.py r1/l2/$b $3 r1/ed3_$n.py; else cp r1/l2/$b $3; fi; }
layer dg r1/v1/dg_tpl.md tools/dg_tpl.md; layer hb r1/v1/hb_tpl.md tools/hb_tpl.md; layer hbrows r1/v1/hb_rows.py tools/hb_rows.py
layer of r1/v1/OF.md $OF; layer si r1/v1/si_tpl.md tools/si_tpl.md; layer ht r1/v1/ht_tpl.md tools/ht_tpl.md; layer study r1/v1/STUDY.md $ST
python3 -I -B r1/maps.py; bash tools/all.sh >/tmp/all.txt 2>&1 || { tail -5 /tmp/all.txt; exit 1; }; tail -1 /tmp/all.txt
