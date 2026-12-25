#!/bin/bash
# asm.sh : template parts -> audit_tpl.md, build, and all scripts on the assembled files
cd /home/user/a14/audit/au
cat tpl/src/a1.md > tpl/audit_tpl.md; for f in a2 a3 a4; do printf '\n' >> tpl/audit_tpl.md; cat tpl/src/$f.md >> tpl/audit_tpl.md; done
python3 -I tools/build_audit.py /home/user/a14/audit/au /home/user/algocore_system /home/user/a14/audit/au/out > /tmp/build_a14.txt 2>&1 || { cat /tmp/build_a14.txt; exit 1; }
grep -E "MISSING \[[^]]|MISSING$|BAD|DIFFERS|LACKS|MORE THAN|UNFILLED|NOT IN TABLE \[[^]]|NO KIND|KD |NOT KNOWN|HOLDER|TOTAL|WORD ONLY|FIELD|REASONS MISSING \[[^]]|USED \[[^]]" /tmp/build_a14.txt
python3 -I tools/chk_lines.py out/A14_AUDIT_2026-12-25.md /home/user/a14/plain | tail -6
python3 -I tools/chk_q.py out /home/user/a14/plain /home/user/algocore_system /home/user/a14/audit/cm | tail -6
