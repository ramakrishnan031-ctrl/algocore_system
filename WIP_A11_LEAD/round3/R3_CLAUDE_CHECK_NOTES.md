# A11 ROUND 3 - CLAUDE'S E4 REVIEW NOTES (lead notes; never given to a checker)

Written 11-Dec-2026, 16:20-16:30 IST, by Claude (lead). Plan REV1 E3/E4: these notes stay out of the Round 4 checker
briefs. Claude resolves the held points after the checks return (E4), and the assembler (R9) applies the verdicts.
Drafts reviewed (unchanged by Claude):
- P3/A11_P3_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_DRAFT.md
  0e70458c50677471b364ad0da80382cf5f90c96b59fd6d8e148a51917fac2fa4 (1,446 lines; P3-S001 to S118; AP01-AP29; SQ1-SQ5)
- P4/A11_P4_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_DRAFT.md
  2a49a0f72a751f26ffdea344e7c681d53518adcbf939e3af6afc1d3a1c41ab27 (1,599 lines; P4-S001 to S193; AP-01-AP-44;
  SQ-1-SQ-3)

## 1. Return checks (16:16-16:20 IST): all passed
- Hashes equal the hand-backs; the WIP copies equal the local files (6 files); the last saves were P3 b754f4cd
  (16:07 IST) and P4 debe3d7e (16:15 IST).
- Save gaps: P3 never more than 9 minutes; P4 never more than 8 minutes. Start logs written at 15:28 IST, both MATCH.
- No "STATUS: IN PROGRESS" left (P3 12 sections DONE; P4 14 DONE). Numbering continuous, no duplicates, every statement
  labelled, cross-references resolve (r3_mech_check.py). Every allocated item and M1 record appears in its draft.
- Writes: nothing in a11_fieldwork outside P3/ and P4/ except tools/.backup.lock; /tmp holds harness files only.
- Legacy clone 970aabf: no change, no file with a write bit. algocore_system 1c164c9 = origin/main, clean.
- Labels: P3 FACT 80, INTERPRETATION 33, UNKNOWN 5 (four statements carry "FACT and INTERPRETATION", the P1 form);
  P4 FACT 119, INTERPRETATION 69, UNKNOWN 2, OPEN QUESTION 3. No KNOWN DEFECT label in either draft.

## 2. What Claude read against the code
- The writers' own open points (section 3 below), every one.
- P3 sample: S001, S007, S008, S010-S031, S045, S048, S050, S079-S081, S084, S089-S097, S107.
- P4 sample: S022, S026, S035, S037-S039, S042, S046, S050-S052, S060, S065, S070, S071, S074, S077, S080-S082, S085,
  S087, S090-S146, S159, S173-S176, S179, S185-S193.
Every sampled statement agreed with the code at the cited lines, except the cosmetic points in section 4.

## 3. The writers' open points, as Claude found them
(The writers' own, from their hand-backs, section 9 "open points for Claude", and from the drafts. The hand-back
texts were received in the session and are not stored as files; BRIEF_P3_CHECK.md and BRIEF_P4_CHECK.md restate
each point in the draft's own words, with no conclusion of Claude's.)
P3:
- S033: the trail tests abs(best - entry) / entry (STM L508), so an adverse move can arm it. Agrees with the code.
  Latent: STM is never given a trade at the committed wiring (P3-S012), so condition (c) fails.
- S037/S112: the stop is modified through modify_order with variety "regular" against the cover order's id (STM
  L596-600; ZA L1131-1137). Agrees; whether the broker accepts it needs broker evidence (UNKNOWN), as the draft says.
- S055: the breakeven gate reads strategy_obj, which _FillEntry's __slots__ lacks (OP L498-503, L2174-2179). Agrees;
  overlaps A10 AL-06 (cited as a lead in the draft).
- S081: SBM's 'EOD'/'MARKET'/'PENDING' row matches check9's guard (ORC L2884-2891). Agrees; P3-SQ2 asks who owns it.
- S097: smart_tgt.enabled does not gate registration (OP L2204-2208; main.py L2979). Agrees; P1-M03 correction applied.
- S049: two modifies of one trade can run at once (executor max_workers=2, modify outside the lock). Agrees.
- S058/S059: BEM's on_candle_close has no instrument filter (BEM L168-180). Agrees; dormant (P3-S010).
- S075: SBM tests sl_initial (SBM L110, L117-120). Agrees; dormant.
- S107: STM rounds LONG down and SHORT up (STM L754-757); the docstring at L542-544 says the reverse, and the draft
  records the contrast itself (draft line 384). Agrees.
P4:
- S050/S051: the flatten is never put in the placer's fill map, so in-process its fill closes nothing. Agrees. Latent:
  SEM is not built at committed values (P4-S010, INTERPRETATION; production values UNKNOWN).
- S080: a get_trade exception escapes the dispatch; the retry does not happen (MON L992-994, L1252-1262). Agrees.
- S071: the trail compares with the stored stop and never writes it back (SEM L531-537, L514-598). Agrees.
- S052: track runs before the INSERT (SEM L462-477, L479-501). Agrees.
- S065: the trail's limit can be 0.0 (PM L208-210; ZA L1111-1112). Agrees.
- S159 (L1-008): SEM has no unused import; the one A01 M-31 names is orders/shadow_tracker.py L56 (a P6 file). Agrees.
- S175: a still-OPEN flatten row is rehydrated after a restart (OP L773-839; SS L1057-1077, no trade-status filter) and
  its fill would close the trade as EOD_SQUAREOFF. Agrees as far as P4 goes; the monitor's re-tracking is FH-37's (P7).
- S107 / AP-42: OM L562 cites "order_placer.py:2249"; the except clause is OP L2379. Agrees. The three ValueError
  causes named are the only ones reachable from this handler: exit_reason always comes from _LEG_TO_EXIT_REASON
  (OP L415-419, all in OM L95-97), closure_source from OM L105-109, exit_mechanism is not passed.
- S090: no timeout, cancel or alert ends a PARTIAL exit leg (MON L828-829, L911, L943-944, L1085-1086, L1149-1150).
  Agrees.

## 4. Held points (for after the Round 4 checks; not given to the checkers)
- H-1 (P3) WITHDRAWN. Claude first noted that no statement contrasts SBM's stored order_type 'MARKET' and product 'MIS'
  (SBM L273-277) with the marketable LIMIT it places (L213-217) under the trade's own product (L176). On re-reading,
  P3-S080's last sentence states exactly that ("writes order_type 'MARKET' and product 'MIS' as literals, whatever
  order type and product were used"). Nothing to raise.
- H-2 (P3, cosmetic): P3-S018 says "after an unregistration whose DELETE failed, P3-S026"; that case is P3-S025
  (P3-S026 is stop()). Wrong cross-reference only.
- H-3 (P4, hand-back only): the hand-back's list of fill-map writers left out OP L1590, L1630 and L1655 (entry-side
  writes). The draft makes no "only" claim (P4-S050, P4-S077 list the exit-leg writers), so the draft needs no change.
- H-4 (P4, cosmetic): file names without their directory after a first full mention (P4-S026 "models.py"; P4-S174
  "zone_cache.py"), and one path broken across a line break (draft line 441, "broker/" + "rate_limiter.py").
No held point changes a label or a fact. No KNOWN DEFECT candidate was found: every mechanism that fails for certain in
these drafts is on a path the committed wiring does not reach (condition (c) fails, A01 C7c precedent), and the drafts
label them INTERPRETATION or record them as AUDIT points.

## 5. Leads for later briefs (from the drafts; no conclusions)
- P5: P2-M02 (from Round 2); P4-S190's pointers to orders/cnc_gtt_monitor.py L296-300, L584 and L1-052, L1-089, R-41.
- P6: orders/shadow_tracker.py L56 unused import (P4-S159, L1-008); the PositionClosed and OrderFilled receivers
  (P4-S114, P4-S076).
- P7: C-1 to C-3 (Round 2); FH-37 and the monitor's rehydration (P4-S173 to S176); races between exit paths
  (P4-S147 to S154); P3-SQ2 (check9 interplay) if ChatGPT and Rama place it in P7; R-16 and L1-028 added sides.

## 6. Scope questions raised by the writers (to ChatGPT and Rama; Claude answers none of them alone)
- P3-SQ1 to SQ5 (draft section 12.3); P4-SQ-1 to SQ-3 (P4-S191 to S193; draft section 14.3).

## 7. Round 4 preparation (16:30-16:40 IST)
- briefs/BRIEF_P3_CHECK.md c963ee86270244b41780f848818353459ad74586ca79d23062c41e7de64edb4b (9 open points; SQ1-SQ5
  facts only)
- briefs/BRIEF_P4_CHECK.md 918db58e8225e1669d103fe225b7021dc1ef918265ac22a17233ed2317444720 (9 open points; SQ-1-SQ-3
  facts only; FH-04 position per D-52 D1)
- round4/R4_LAUNCH_PROMPT_TEMPLATE.md and R4_PROMPT_P3.txt (run 7), R4_PROMPT_P4.txt (run 8).
- WIP save of the briefs 4ff2cf77 (16:32 IST). Report:
  round3/A11_ROUND3_COMPLETION_AND_ROUND4_READINESS_FOR_CHATGPT_2026-12-11.txt.
- Check before Round 4 starts: the held points above appear in no brief or prompt (grep for P3-S018, P3-S025, P4-S026,
  P4-S174, L1590, L1630, L1655, "MARKET' and 'MIS'").
