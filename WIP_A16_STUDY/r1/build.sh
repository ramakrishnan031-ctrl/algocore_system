#!/bin/bash
# build.sh: first versions -> Revision 1 text (layer 1, ed_*) -> after the comparison (layer 2, ed2_*); then all generated files
set -e; cd /home/user/a16_work/study; A="python3 -I -B r1/ap.py"
$A r1/v1/dg_tpl.md r1/l1/dg_tpl.md r1/ed_dg.py;  $A r1/l1/dg_tpl.md tools/dg_tpl.md r1/ed2_dg.py
$A r1/v1/hb_tpl.md r1/l1/hb_tpl.md r1/ed_hb.py;  $A r1/l1/hb_tpl.md tools/hb_tpl.md r1/ed2_hb.py
$A r1/v1/hb_rows.py r1/l1/hb_rows.py r1/ed_hbrows.py; $A r1/l1/hb_rows.py tools/hb_rows.py r1/ed2_hbrows.py
OF=ev/A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md
$A r1/v1/OF.md r1/l1/OF.md r1/ed_of.py; $A r1/l1/OF.md $OF r1/ed2_of.py
$A r1/v1/si_tpl.md r1/l1/si_tpl.md r1/ed_si.py; $A r1/l1/si_tpl.md tools/si_tpl.md r1/ed2_si.py
$A r1/v1/ht_tpl.md r1/l1/ht_tpl.md r1/ed_ht.py; $A r1/l1/ht_tpl.md tools/ht_tpl.md r1/ed2_ht.py
$A r1/v1/STUDY.md r1/l1/STUDY.md r1/ed_study.py; $A r1/l1/STUDY.md A16_STUDY_2026-12-23.md r1/ed2_study.py
python3 -I -B r1/maps.py; bash tools/all.sh >/tmp/all.txt 2>&1 || { tail -5 /tmp/all.txt; exit 1; }; tail -1 /tmp/all.txt
