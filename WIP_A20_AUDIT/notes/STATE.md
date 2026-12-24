# A20 AUDIT: state (read this first after a restart)

- 24-Dec-2026, 14:05 IST. M3 AUDIT started after ChatGPT's PUSH VERIFIED for the STUDY commit 10ee3054 (sent by Rama 14:00 IST).
- Model Opus 5.6, effort max (Rama, 14:03 IST). NO helpers. Save after every small part (Rama, 12:59, 13:02 and 14:03 IST).
- Alarm 24-Dec-2026 16:15 IST stays set. During long work set the next one for the following 5-hour window.
- Baseline: trading-system-prod-snapshot at 970aabf3, read-only. No legacy check, script or test is run. No credential file is opened.
- Work folder: /home/user/a20/audit/au (copy /mnt/project-files/a20/audit/work; branch wip/a20-audit, folder WIP_A20_AUDIT).
- Save with: bash tools/ckpt.sh "message" (scan first, then push and compare with the remote).
- Pattern: A17 AUDIT (tools and templates in /mnt/project-files/a17/audit/work).
- ChatGPT's priorities for A20: 1 trust of the readiness result; 2 hidden or not notified critical failure; 3 do the checks test what
  their names promise; 4 repairs; 5 reporting, logs, declared schedule. Use the 12 groups of STUDY section 16 and the 25 points as a
  coverage list; do not turn every point into an ISSUE. Findings concise, evidence-led, within A20's ownership.
- Register follow-up in the AUDIT commit (TCR 175th): A20 Status field: Rama approved the STUDY commit (card 13:56 IST), PUSH VERIFIED.

## Steps
1. [in progress] method, prefixes, intent sources (is_src), conflicts (ic)
2. records by priority; 3. inherited items; 4. assembly and own checks; 5. ask Rama: helpers or none for the check; 6. package for ChatGPT.
