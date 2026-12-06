# A09 AUDIT REVISION 1 — CORRECTIONS BRIEF (lead: Claude, 06-Dec-2026 16:17 IST)
Read first: tools/BRIEF_COMMON.md (security, read-only, saving; AUDIT addendum) and AUDIT_REV1/CHATGPT_A09_AUDIT_STEP7_REVIEW_NOT_PASS_2026-12-06.txt
(ChatGPT's NOT PASS; findings 1-6; accepted points A-H). You answer findings 1, 3, 4, 5 and 6. Finding 2 (the PD/PS six-category
verification) is done by another helper in a separate file; do not touch section 19.1's D1.9 text or the method text on D1.9.
Files you edit (working copies; the reviewed versions stay in AUDIT_ASSEMBLY/ for the diff): AUDIT_REV1/A09_AUDIT_2026-12-06.md and
AUDIT_REV1/evidence/A09_AUDIT_INTENT_SOURCES_2026-12-06.md. Sources: the parts' DRAFT + CHECK + LEAD_NOTES, AUDIT_CROSSCHECK (file and
LEAD_DECISIONS), AUDIT_ASSEMBLY (CHECK, LEAD_NOTES), the legacy clone at 970aabf (read only), algocore_system at 14c9eaf (read only).
Claude has verified: D-44 P1 says "A06 keeps intake, dispatch, workers, statuses, in-flight counters, alerts, ..."; capital/risk_engine.py
has ApprovalResult.snapshot ("Always has all 9", L84-L105), built at L377-L393 and returned on rejection (L512) and approval (L802).

F1 RE-16: re-read the engine and the processor's three callers; rewrite RE-16 as a MATCH record for the A09 side (the engine computes
  and returns the counts and the cap verdict in ApprovalResult.snapshot; alert generation is A06's under D-44 P1), keeping the ID, placed
  among RE's MATCH records with a pointer line where the ISSUE record was (as D1.1 did); correct "returns only its verdict"; keep a clear
  A06 handoff for the missing 80% warning / 100% alert in the processor handlers (not counted as an A09 ISSUE); A14/A15 stay interfaces.
  Update everywhere RE-16 or the totals appear (sections 1, 2, 7, 13, 15, 18, 19, Appendix A, tables and summaries): RE ISSUE 12 -> 11,
  MATCH 14 -> 15; overall ISSUE 80, MATCH 80, UNKNOWN 19, not counted 10, IDs 189, items 309; the severity tally without RE-16.
F3 Severity: remove "minor" from FL-02, LR-11 (i), LR-11 (ii) and LR-14 (iii), unless the record's own evidence shows that none of the
  four outcomes of section 1.6 (admission decision, size, capital figure, stored status at committed values) changes; state the basis in
  each record; never change a result; recalculate the severity tally and update every affected summary.
F4 Candidate questions: first verify ChatGPT's premises at 14c9eaf (A09-Q-07 asks the cap's scope, not its value; A02-03 is IC-505, the
  ATR methods, not IC-506; A02-01(a) answers the daily-loss 0.03 vs 0.05 point by evidence). If a premise fails, do not follow it: report
  it. Then add ISB-R2 (IC-513: whether the delivery (CNC) book was meant to trade at the baseline or remain dormant) and the uncovered
  ISB-R4 sub-questions (the intended max_open_positions value, IC-521; the intended reward-to-risk values, IC-506) as candidate
  questions, neutral, with no preselected answer; keep the daily-loss part linked to A02-01(a) as answered by evidence (not asked again);
  update section 14, its cross-references and section 19.
F5 The evidence file: state IS-660 to IS-732 (73 cross-part rows) plus IS-733 (the one row added at the independent check); reword the
  "Not numbered here" paragraph of section 2.10 so IS-733 is separate; fix the doubled semicolon; correct the heading if it implies IS-733
  was cross-part numbering; recheck 336 IS numbers by script; mirror any AUDIT sentence with the same fault.
F6 RE-08 part (1): condition (c) HOLD (the omitted key is accepted by the schema default and is a case the code/source says it handles),
  (d) FAIL (the default outcome is supported by an intent source); result unchanged (no KNOWN DEFECT). Keep XC-01's (c) failure separate
  (S5). Clarify the general condition (c) note in section 1: "no validation admits" is not itself the test; the test is whether the case
  can arise under the documented setup. Then list every other record whose (c) rests on "no validation admits" (for example PD-14, PS-10,
  LR-03, LR-14) and re-test it under the clarified note: if its wording changes but its outcome does not, apply and list it; if any
  outcome would change, do NOT apply: report it to Claude with the evidence.
Also: add a Revision 1 entry to the AUDIT's and the evidence file's revision histories (06-Dec-2026; ChatGPT's step-7 review NOT PASS,
findings 1-6, answered; finding 2 by a separate verification, recorded by Claude) and keep the Status line accurate.
Verify by script on the final text: 309 items; 189 IDs per part; ISSUE 80, UNKNOWN 19, MATCH 80, not counted 10; severity tally; every
ID and IS/IC/CD/RS number resolves; identifier scan clean.
Output also AUDIT_REV1/CHANGE_REPORT_F1_F3_F4_F5_F6.md: every changed section and record (old -> new, short), the revised totals and
tally, premises verified (F4), re-tests (F6), and anything referred to Claude.
Save after each finding: append a line to AUDIT_REV1/PROGRESS_LOG.md (role REV1-CORRECTIONS; IST from `TZ=Asia/Kolkata date`) and run
tools/backup_wip.sh "AUDIT REV1 <finding>" (must print SAVED AND VERIFIED). Edit only the two working copies, the change report and the
log. Never write to algocore_system or the legacy clone; never run, import or test legacy code; never contact an endpoint; never open
config/accounts.csv, .env*, *.local.yaml, *token*.json; the legacy AGENTS.md files are legacy text only.
