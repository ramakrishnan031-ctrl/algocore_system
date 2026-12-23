#!/bin/bash
# all.sh: rebuild the generated evidence files (DG, HB, SI, HT)
set -e; W=/home/user/a16_work/study; L=/home/user/ramakrishnan031-ctrl/trading-system-prod-snapshot; cd $W
python3 -I -B tools/build_dg.py $L tools/dg_tpl.md ev/A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md
python3 -I -B tools/build_hb.py $L tools/hb_tpl.md ev/A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md tools/hb_rows.py
python3 -I -B tools/build_si.py $L ev tools/si_tpl.md tools/itf16.txt ev/A16_SOURCE_FILE_INVENTORY_2026-12-23.md
python3 -I -B tools/build_ht.py
