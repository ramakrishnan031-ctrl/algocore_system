# A11 AUDIT AU4 CHECKER (read briefs/BRIEF_AUDIT_COMMON.md, then briefs/BRIEF_AUDIT_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_audit_fieldwork/AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md
(writer of Round 3, run 6; records XF-01 to XF-59; sections 1 to 12). Expected SHA-256 at your start:
3997fead5afecfbedf4a317480a99d8fa23a0b8b9ceacc16aed4c7218d783ea4. If it differs, stop and report. Read only this file
in AU4/. Writer brief: briefs/BRIEF_AU4.md (scope, allocation, code ranges, focused questions, OPEN FOR RAMA P7-S132
SQ1 and SQ3). Slice: inputs/allocation/AU4_ALLOCATION.txt (125 lines: A 44, B 36, D 1, E 19, F 8, G 15, H 2; C none).
STUDY section 6 and evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md (196 statements) are
leads. Your folder and output: /home/user/a11_audit_fieldwork/AU4_CHECK/A11_AU4_AUDIT_CHECK.md
(BRIEF_AUDIT_CHECK_COMMON section 2). Your check is Round 4 (where BRIEF_AUDIT_CHECK_COMMON section 2 says "Round 2"
in the header, write "Round 4"). Proposed new records: "proposed XF-60" onward.

Open points to give a verdict on (the writer's own and those the draft's results raise; evidence only):
1. XF-22 (the exit leg's orders row is written COMPLETE with qty_filled 0 and avg_fill_price NULL unless a PARTIAL
   was seen; nothing writes the fill afterwards): KNOWN DEFECT contested on condition (d), because MON L1221-1225 calls
   the snapshot "broker-authoritative" and also says the figures are "pulled from `entry`". Check the code facts (MON
   _handle_complete and _safe_transition; OM L148-171), each of the four conditions, and which reading of (d) the
   sources support.
2. KNOWN DEFECT considered and not given in 12 records (XF-01, XF-02, XF-04, XF-05, XF-07, XF-09, XF-11, XF-12, XF-21,
   XF-24, XF-25, XF-26), each with the failing condition named (section 6). Check each, and whether any of the 23
   records marked "not considered, (a) fails" (XF-03, XF-06, XF-08, XF-10, XF-13 to XF-20, XF-23, XF-27 to XF-36) has
   a mechanism that should have been considered (XF-18 and XF-27 in particular).
3. OPEN FOR RAMA: XF-09, XF-48, XF-18 and XF-32 are currently marked as depending on P7-S132 SQ1 or SQ3 (draft
   section 10). Independently determine whether each existing dependency is supported and whether any additional AU4
   record depends on P7-S129, P7-S130 or P7-S132, applying BRIEF_AUDIT_COMMON section 3 and the exact wording of the
   relevant STUDY questions (STUDY section 19.1). Record the evidence and the result. Do not answer an OPEN FOR RAMA
   question, assign an owner, or relabel the dependency.
4. Severity: "latent" in 21 records; "minor" in XF-14 (the map's growth), XF-29 (the EXPIRED gap), XF-33 to XF-36;
   "not minor" with no latent word in XF-18, XF-19, XF-22, XF-24, XF-26, XF-27, XF-28, XF-30, XF-32 and parts of
   XF-29; none in XF-20. Check each basis against BRIEF_AUDIT_COMMON section 5 (the full definition of "minor").
5. Reachability (section 12 point 4): SEM manages only OPEN or PARTIAL trades with ENTRY product MIS or CO and
   order_protocol LIMIT_TRIPLE (SEM L229-254); the only committed LIMIT_TRIPLE strategies are the three
   config/strategies/positional_*.yaml files, with intent DELIVERY. Check these facts and whether the "latent" bases
   should name the strategy set as well as the switch setting.
6. XF-54 is MATCH for OP `_resolve_adapter` (L4568-4574) reaching the adapter through the engines' private attributes,
   while A10 AS-09 (L1-092, added side, disposition in AU1; Open Issues Register A10-30) records the same pattern at
   A10's site as an ISSUE. Check the facts and which result the evidence supports at A11's site.
7. Section 12 point 1: no non-test caller passes `closure_source` OWN_KILL (OM L623-625; core/closure_source.py
   L46); point 3: orders/eod_squareoff.py L11-13 and L37 against OP L403-404. Check the facts; the owners are A12 and
   A13 for the classification and the kill path; change no other topic's record.
8. The feed dormancy (section 12 point 5; section 7 point 4): docs/SYSTEM_MAP.md L82 and
   docs/audit/tick_candle_dormancy_25jul2026.md L46, L72-73, L109. Check the quotes and whether the records label the
   delivery of 1-minute closes to SEM as BRIEF_AUDIT_COMMON section 5 requires.
9. The MATCH rows with a stated scope (XF-48, XF-49, XF-50, XF-52, XF-54) and XF-46 (runtime part UNKNOWN): check
   whether each MATCH holds for the scope stated and whether any MATCH row contains an ISSUE part.
10. The F-17 notes P4-S191 and P4-S193 are carried unchanged and cited in XF-09 and XF-21; P4-S192 is cited in XF-22
    as answered by D-52 D1 and ledger Revision 3 (P7-S127). Check the citations and that nothing was changed.
11. A11-U-16 (D-U-16) is kept UNKNOWN / NOT ESTABLISHED in XF-37, and the other P4-S185 items in XF-38 (with the
    H34 list of section 2.2): check the static sides and whether each result is the one the
    slice and the evidence support.
12. The 11 added-side items (section 2.3, each "disposition in AU<k>"), the 8 FH rows and their 35 branch lines
    (section 2.5; FH-37 cited only, D-49, D-52 D1) and the 19 functions E-044 to E-062: check each outcome and the
    records cited for it.
