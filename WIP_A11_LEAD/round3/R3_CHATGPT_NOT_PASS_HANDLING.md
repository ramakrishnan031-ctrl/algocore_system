# A11 ROUND 3 - CHATGPT'S NOT PASS (17:19 IST) AND ITS HANDLING (lead notes; never given to a checker)

Written 11-Dec-2026, 17:21-17:35 IST, by Claude. Review file (copy):
/mnt/project-files/a11/chatgpt/A11_ROUND3_PACKAGE_REVIEW_NOT_PASS_TO_CLAUDE_2026-12-11.txt
(9d7d5317f6e029431af23115f1a4859829d127b4cd34ba544bbeeb13303538ea). It reviewed report b96b340a, both drafts and both
checker briefs (hashes confirmed by ChatGPT); structure, counts and both briefs found right; two corrections required.

## 1. The two corrections, checked by Claude against the baseline (both hold)
C-A, P4-S145. The statement says "Of the orders CANCELLED writes, only the structure exit's (2) is made by this code".
P4-S144 (6) records OM's event write (OM L148-171, L738-752), which stores whatever status OrderStatusChanged carries;
the monitor publishes OrderStatusChanged(CANCELLED) for a Kite CANCELLED (MON L779-780, L1064). So "only" is too broad.
The helper's write is the direct one: literal 'CANCELLED' by order_id, no status predicate, after any cancel call that
did not raise, the CancelResult not read (SEM L388-402). Precision on ChatGPT's suggested text: a raised exception
does skip the write (SEM L390-395), so "without checking the broker cancel result" is exact only as "without reading
the call's returned result". AP-04 (draft line 1421) concerns the helper only and stays right; the L1-029 answer (draft
line 1182) already names OM's event write.

C-B, P3-S033. The statement says the adverse-move candidate, "being above the initial SL, it is sent on". The guard
compares with `current_sl`, not the initial SL (STM L521-524 LONG, L525-528 SHORT); `current_sl` starts as the initial
SL (L272) but moves with each successful trail (L624), and `register_trade` does not check the stop against entry
(L237-300; P3-S022). After tick rounding the advance is tested again (L570-574). So the send is conditional.

## 2. Corrected wording (for the assembler, or for the drafts if Rama chooses that)
SUPERSEDED, 17:27 IST: Rama chose Option A (17:25 IST). The binding text is ChatGPT's exact wording, recorded in
a11_lead/assembly/A11_ASSEMBLY_BINDING_CORRECTIONS_RECORD.md (BC-01, BC-02). Claude's wording below is kept only as
the basis of that record's notes N-1 and N-2, which are not applied unless ChatGPT agrees and Rama decides.
P4-S145 [INTERPRETATION] (L1-029): "Of this code's orders-status writes that can store CANCELLED, the structure exit's
(2) is the direct one: it writes the literal 'CANCELLED' by order_id after any cancel call that did not raise, without
reading the call's returned result and without a status predicate, so nothing guards it against overwriting a row that
has meanwhile become COMPLETE or PARTIAL (P4-S039). The event-driven write (6) stores the status that OrderStatusChanged
reports, CANCELLED included (OM L148-171, L738-752; MON L779-780, L1064), also with no status predicate. The OCO path
writes nothing and leaves the row to the monitor's report (P4-S123). Of the trades status writes, (1) relies on the
trigger alone for its from-state, and (4) carries its predicate in the WHERE clause."
P3-S033, replace "and, being above the initial SL, it is sent on" with: "and it is passed on only if it is above
`current_sl` (L521-524), which starts as the initial SL (L272; `register_trade` does not check the stop against entry,
L237-300) and rises with each successful trail (L624), and is still above it after tick rounding (L570-574); otherwise
no modify is requested". SHORT: "below" in place of "above" (L525-528, L573-574). The rest of S033 is unchanged.

## 3. The conflict with the method, and Rama's choice
ChatGPT's control step 1: "Correct P4-S145 and P3-S033 in the WIP drafts only." Against it: plan REV1 E3 (a checker
receives "the writer's draft"; "Its verdicts govern the assembly"; the assembler "applies the verdicts"); D-52 D4 (each
part "drafted by one read-only helper and checked line by line by a second"; "A change to this method or to a scope
boundary is brought to Rama and ChatGPT before it is applied"); and ChatGPT's own Round 2 review (L45): "No P1 or P2
draft should be edited outside the documented assembly step." Editing now would also show the checkers a reviewer's
conclusion. Claude's recommendation: keep both drafts and both briefs unchanged; record C-A and C-B as binding
reviewer corrections, applied at assembly (R9) whatever the checkers find; the checkers check S033 (already open point
1 of BRIEF_P3_CHECK) and S145 (statement by statement) independently. Decision card to Rama, 17:3x IST.

## 4. Rama's instruction on effort (17:19 IST)
"Note: Please use Opus 5.5 xhigh this time including helpers". Claude set its own effort to xhigh (17:21 IST). Reading
taken: the Round 4 checkers run on Opus 5.5 at xhigh (Agent effort "xhigh"); Claude asks again before Round 5. This
departs from D-52 D5 (max on 11 and 12-Dec); it is Rama's own instruction, reported to ChatGPT in the change report and
to be recorded with the A11 STUDY commit (as D-50 recorded A10's effort deviation).

## 5. Rama's decision (17:25 IST)
"Option: A" (record now; apply at assembly), with ChatGPT's instruction file
A11_ROUND3_OPTION_A_BINDING_CORRECTIONS_INSTRUCTION_TO_CLAUDE_2026-12-11.txt (copy in /mnt/project-files/a11/chatgpt/).
Drafts and Round 4 briefs stay unchanged; the binding record is in a11_lead/assembly/; the change report to ChatGPT
quotes ChatGPT's wording as binding, gives N-1 and N-2 as notes, and records the effort change.
