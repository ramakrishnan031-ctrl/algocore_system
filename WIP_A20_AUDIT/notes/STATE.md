# A20 AUDIT: state (read this first after a restart)

- 24-Dec-2026, 15:06 IST. M3 AUDIT, permitted by ChatGPT's PUSH VERIFIED for the STUDY commit 10ee3054 (sent by Rama 14:00 IST).
- Model Opus 5.6, effort max (Rama, 14:03 IST). No helper so far. Rama is asked for the number of helpers, or none, for the check of the assembled AUDIT.
- Save after every small part (Rama, 12:59, 13:02 and 14:03 IST): `cd /home/user/a20/audit/au && bash tools/ckpt.sh "message"` (scan first, push, compare with the remote).
- Alarm 24-Dec-2026 16:15 IST stays set, never removed. During long work set the next one for the following 5-hour window.
- Baseline: trading-system-prod-snapshot at 970aabf3, read-only. No legacy check, script or test is run. No credential file is opened or searched.
- Work folder /home/user/a20/audit/au; copy /mnt/project-files/a20/audit/work; branch wip/a20-audit, folder WIP_A20_AUDIT (never merged).

## Where it stands
- All parts are drafted: 62 records (ISSUE 21, UNKNOWN 3, MATCH 38; KNOWN DEFECT given 0, contested 1 = TR-01).
  draft/: tr_1, tr_match, nt_1, nt_match, ch_1, ch_2, ch_match, fx_1, fx_match, lg_1, lg_match. ic/ic.txt: IC-01 to IC-09.
- Sources: 196 rows in 15 groups (is_src -> is_rows by tools/mkis.py; check tools/chk_is.py).
- Second reading of every record against the code: done, 24 corrections applied. After it two gaps in the sources were filled: the days 15-Jul and 17-Jul-2026
  (IS-270 to IS-276) and the operator's documents (IS-280 to IS-282; A16 SD-14 keeps the finding on them).
- Assembly: tools/build_audit.py WORK NEWREPO OUT -> out/A20_AUDIT_2026-12-24.md and out/evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md.
  Templates in tpl/. Section 15.1 (the check) is still "TO BE WRITTEN after the check" (tpl/values.txt, CHECK).
- Checks: tools/chk_q.py (quotations in the records), tools/chk_inh.py LEDGER (inherited items), builder's own lines (points, statements, rows not cited).

## What is left
1. The check of the assembled AUDIT as Rama names it (helpers or none). If none: read the text again from the code to the text, not from the drafts.
2. Write section 15.1. Rebuild, run all checks, scan.
3. Package for ChatGPT's step-7 review: exact diff = AUDIT + sources file + TCR 175th (A20 Status up to date: STUDY commit approved by Rama 24-Dec-2026 13:56 IST,
   PUSH VERIFIED; effort max for the lead from 14:03 IST; Rama's answer on helpers). DR only if a decision is needed. Next free: D-73, OIR 96th, AFR 87th.
4. Commit card to Rama only after ChatGPT's PASS. Then commit, push, fresh-clone check, report; ChatGPT's PUSH VERIFIED.
5. M4: one combined issue sheet, answers asked by a plain message (no card, nothing recommended).
