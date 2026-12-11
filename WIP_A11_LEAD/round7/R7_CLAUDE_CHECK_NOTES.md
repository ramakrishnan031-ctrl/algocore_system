# A11 ROUND 7 — CLAUDE'S RETURN CHECK AND NOTES (lead notes; never given to a checker)

Prepared by Claude: 11-Dec-2026, 23:17 IST. Round 7 ran 22:19-23:13 IST (P7 writer, run 13, Opus 5.5 xhigh; Rama's
go 22:19 IST on the card after ChatGPT's readiness PASS).

## 1. Return checks (mechanical)
- P7 draft A11_P7_CROSS_PART_SYNTHESIS_DRAFT.md e5f4b469a252346390f7b2f6fb5416765abf56fc0e6b031facd76a1697b5a43d
  (1313 lines; P7-S001 to P7-S133 in order, no duplicate, every P7-S reference resolves; 15 sections DONE, none IN
  PROGRESS). Equals the hand-back and the remote copy (wip/a11-fieldwork @ 69b78d5a).
- 19 table statements (231 rows) and 114 prose statements; every prose statement carries a label; tables are labelled
  per row (rule 13). Six statements are KNOWN DEFECT tests (S032, S043, S053, S063, S095, S103); none is labelled
  KNOWN DEFECT.
- Start log: all 14 hashes MATCH (22:20 IST), one start only. Files written: exactly three in P7/ (draft, start log,
  PROGRESS_LOG). Briefs, inputs and P1-P6 unchanged (no file newer than the prompt outside P7/). /tmp: harness and
  environment files only, nothing from the helper.
- Saves: 21 helper commits 22:20-23:13 IST; the longest gap 9 minutes (22:51-23:00); sections of at most 15 statements.
- Identifier scan of P7/: 0. Independence: the draft names no lead note, /mnt path, binding record, BC or H point; it
  carries the one-line P3-S033/P4-S145 warning (draft L30).
- Lines over 120 characters: 285 (table rows; no width rule for drafts; assembly formats).

## 2. Writer's open points and new scope questions re-read against the code (facts agree)
- SQ2 / S092: main.py L1629 sets `_shutdown_event` first; order_monitor.stop at L1774; broker/rate_limiter.py
  L236-245 raises RateLimitAbortedError on the event during a wait; OP L2909-2945 sends any non-LTP exception to the
  emergency exit and hard kill. Conditional on the bucket state (UNKNOWN), as the writer says.
- SQ3: monitor L992 transitions to COMPLETE before the publish and untracks at L1020; OP L2295-2296 pops the fill map
  first. Consistent with "not delivered again".
- SQ1 / S046: OP L1775-1780 returns for an internal id not in the fill map; ORC L888-889 CHECK1.
- S109 (F&O ban list): repository search agrees (loader L2025, schema L988-999, config_view L34/L257, drill L67;
  no A11 reader). S110 (R-11): get_open_orders callers are the monitor L122, mis_autosquareoff L628/L999 and ORC's
  broker_orders_fn (main.py L3134); no A11 caller.

## 3. Points held for Claude's E4 after the Round 8 check (not in any brief)
- H7-1 (P7-S095 row 7, open point 1): Claude's reading of condition (d): one intent source is met (ORC L691-707,
  "a prepass failure must not stop the reconcile's own safety checks") while CGM's own (unreadable GTT left alone
  with a warning, the prepass continuing) is not, so (d) FAILS rather than "not established" (A01 rule: the outcome
  must contradict every intent source found). Label unchanged either way (no KNOWN DEFECT).
- H7-2: the writer's own line fixes (S054 row 9 OP L2707; S044 row 9 ORC L4108) are to be verified by the checker.

## 4. Deviations to report
- None found. (The hand-back's phrase "start log from the earlier session" refers to the same run: one start line,
  22:20 IST.)
