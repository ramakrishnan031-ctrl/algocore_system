#!/bin/bash
# usage: pack.sh  (takes the time from the web; builds sheet, trace table and request into pkg/)
cd /home/user/a12_work/issue_sheet; rm -rf pkg; mkdir pkg
H=$(TZ=Asia/Kolkata date -d "$(curl -sI https://registry.npmjs.org/ | grep -i '^date' | cut -d' ' -f2-)" +%H:%M)
S=A12_COMBINED_ISSUE_SHEET_FOR_RAMA_2026-12-22.txt; T=A12_COMBINED_ISSUE_SHEET_TRACE_TABLE_FOR_CHATGPT_2026-12-22.txt; R=A12_COMBINED_ISSUE_SHEET_REVIEW_REQUEST_2026-12-22.txt
python3 -B build.py "22-Dec-2026, $H IST" pkg/$S pkg/$T || exit 1
AU=A12_AUDIT_2026-12-21.md; git -C /home/user/algocore_system show "b5fb9a17:doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A12_END_OF_DAY_SQUARE_OFF_CLOSURE_AND_RECONCILIATION/$AU" > pkg/$AU; SHA=$(cd pkg; sha256sum $S $T $AU); awk -v t="$H" -v s="$SHA" '{gsub(/@TIME@/,t); if($0=="@SHA@")print s; else print}' request.txt > pkg/$R
python3 -I -B /home/user/a12_work/audit/commit/report/scan_identifiers_step9_REV3.py /home/user/a12_work/issue_sheet/pkg; sha256sum pkg/*
