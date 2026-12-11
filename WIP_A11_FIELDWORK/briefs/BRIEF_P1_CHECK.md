# A11 P1 CHECKER (read briefs/BRIEF_COMMON.md, then briefs/BRIEF_CHECK_COMMON.md; both govern)

Draft to check: /home/user/a11_fieldwork/P1/A11_P1_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_DRAFT.md (P1-S001 to P1-S164;
12 sections). Expected SHA-256 at your start: b44a1652eaf81de63e09fd03ee72b3ed5a81c3917f1b9b7b825bb645587ca06b. If it
differs, stop and report. Writer brief: briefs/BRIEF_P1.md. Your output: /home/user/a11_fieldwork/P1/A11_P1_CHECK.md
(format: BRIEF_CHECK_COMMON item 7). Do not edit the draft.

Ledger: use inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt in place of Revision 1, which BRIEF_COMMON names.
Revision 2 corrects the displayed fields of four L1 entries (L1-057, L1-062, L1-090, L1-093) and three L3 ranges
(FH-03, FH-08, FH-21); its first lines list the changes. Check every inherited item's ID, owner, classification, status
and treatment against Revision 2 and, where you doubt Revision 2, against the register it cites in
/home/user/algocore_system.

Labels: when you check a statement labelled KNOWN DEFECT (provisional), or a statement that describes a mechanism that
fails for certain whenever its case occurs, apply the project's KNOWN DEFECT rule as written in
doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A01_SYSTEM_ORCHESTRATION_STARTUP_RUNTIME_AND_SHUTDOWN/
A01_AUDIT_2026-11-05.md, section 1.6 (all four conditions (a) to (d)), and say in your note which conditions hold and
which fail. Give the label your verdict supports; do not classify anything as ISSUE or MATCH (the STUDY classifies
nothing; the AUDIT does).

Writer's open points to check (the writer's own, from its draft section 12.3, P1-S164; give a verdict on each):
1. FH-08's DELIVERY branch range: the plan and brief give "FEE L150 to L175"; the writer gives FEE L146-177 (comment
   L146-150, code L151-177). Confirm or correct from the code.
2. FH-03's route (c) exit-leg skip: the ledger gives "OP:1955-1966"; the writer gives OP L1948-1959, with OP L1961-1968
   beginning the zero-fill path. Confirm or correct.
3. FH-38's range "OP._persist_entry_orders OP:4677-4701": the writer says these are the SL and TGT blocks inside the
   method, which spans OP L4637-4706. Confirm or correct.
4. Ledger entry L1-093 (A10 AS-11): the writer found its Classification, Status and Treatment fields shifted in
   Revision 1. Check the item against Revision 2 and against the register it cites.
5. P1-S055 carries KNOWN DEFECT (provisional), "latent": the call at OP L3267 cannot bind as written, and the writer
   says its route is not reached on the committed wiring (P1-S012). Check the call, the signature, the reachability
   claim and the label (under the rule above).
6. The ledger's FH-35 settings include emergency_exit_buffer_pct, which the writer says P1's own methods do not read
   (only _emergency_market_exit, OP L3905, P2's) (P1-S122). Confirm or correct.
