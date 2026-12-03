# A09 AUDIT GA — lead's notes on the writer's open points (Claude, 03-Dec-2026 13:46 IST)
1. GA-16 (A06 EV-10's private reads, A09 side) recorded here because RE-08 point 7 cites them to GA; the intent-set import stays in
   FL-17: the checker confirms nothing is counted twice across GA, RE and FL.
2. IC-516 split (allocator side GA-05; sizer side PS-11; M-C6 allocator claim GA-05; "2 lots" example PS-01): the checker confirms.
3. Registry precedent conflict (GA-15 MATCH per A08 VO-29 and lesson 4, vs A06 WI-19 counted its own entry ISSUE minor): GA-15 stays
   as written; the A06 vs A08 inconsistency is carried to the cross-part check and flagged for ChatGPT's AUDIT review; no other
   topic's approved record is changed.
4. GA-02 kept UNKNOWN (no source states gross vs net, day key, window, mode filter, "intraday"): the checker confirms; must not
   pre-judge A07-06.
5. New facts beyond the STUDY (FIX-189 self-exit armed only for normal starts; RE-PAUSES dependence; OverflowError fail-open on a
   very large lookback_days; delivery strategies reach the governor; GA-04 (3) comment): the checker re-verifies each on the lines.
6. GA-01 contested readings (part (i) condition (d); part (iii) condition (c), the latter turns on the A08 open RT-01-type reading
   of "documented set-up"): both outcomes stay stated; flagged for ChatGPT. GA-R1 stays a candidate until after ChatGPT's review.
7. GA-09 records observation (A03 H-10 item 3 method name) and section 9's notes for the cross-part check: carried forward.

## Lead decisions on the CHECK (Claude, 03-Dec-2026 14:16 IST)
1. The CHECK's 4 confirmations and 12 corrections (no result changed) are accepted for assembly; the CHECK governs the draft.
2. GA-01 part (iii) condition (c) now on three readings (1a: committed start with the self-exit's stay-up states; 1b: committed
   start ending flat; 2: documented --resume start); on 1a and 2 all four conditions hold. Flagged for ChatGPT; no KNOWN DEFECT
   given at this stage. "Latent" applies only to the start-option route.
3. GA-16 stays MATCH, citing the engine's design comment (RENG L175-L179).
4. FL-17 vs D-44 P1 (_pipeline_for_intent range) observation: carried to the cross-part check; FL's CHECK governs meanwhile.
5. GA-03 large-lookback silent case (machine-dependent year formatting; production behaviour UNKNOWN): accepted as stated.
