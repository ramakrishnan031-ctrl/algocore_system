## 15. Coverage gaps, the independent check and points

### 15.1 Coverage gaps and the drafts' scope notes

Coverage gaps (by script, ASSEMBLY/tools/matrix.py and counts.py): every one of the 694 coverage keys has a row in section 2 with a part's disposition, except G-98, the manifest's total line, which names no part (section 2.8; its total is the manifest's and STUDY section 20's, not recounted). No key is without a disposition; no record of the parts is dropped (section 14).

The drafts' scope notes and open points for Claude (each draft's section 12) and the check's rows on them, quoted unchanged (plain words and IS mapping only, as in 13.2). Status of every note: open, for Claude's independent check (15.2), unless a RESOLUTION item decides it; the assembler does not decide which item decides a note. Beside each part, by script, the RESOLUTION items (sections 2 to 9) that name a record the part's section 12 names.

#### Part AU1

The draft's section 12 (draft line 1228 onward):

> ## 12. Scope notes and open points for Claude
> STATUS: DONE
>
> Nothing here is decided by AU1; each item is for Claude.
>
> | # | Kind | Point | file:line |
> |---|---|---|---|
> | SN-01 | Scope note (read list) | The five existing legacy technical records (algocore_system doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/00_EXISTING_LEGACY_TECHNICAL_RECORDS/: 01_SYSTEM_OVERVIEW.md, 02_REPOSITORY_AND_FILE_MAP.md, 03_STARTUP_RUNTIME_AND_SCHEDULER.md, 03A_CRON_REGISTRY_TABLE.md, LEGACY_SYSTEM_MANUAL_INDEX.md) are not in the read list of the common brief section 1, but section 4 step 2 names them as an intent family. I took step 2 as permission to search them read-only (plain grep of the named files, 1.1 and 1.3). They gave no intent source (they are descriptive); one observation, RO-04. Claude may confirm the reading was in scope. | briefs/the common brief L9-23, L71; 02_REPOSITORY_AND_FILE_MAP.md L1896 |
> | SN-02 | Open point (intent source scope) | OP-BL8e ("hard_kill ONLY fires when DB persist fails AFTER broker accepted orders. Protocol-only failures … do NOT fire hard_kill") sits among the BL-8 texts on place() (entry side); P1's exit-side routes fire the hard kill on protocol failures as well (FP-01, FP-07, FP-19). FP-05 cites it only for the persist rule. Whether OP-BL8e was meant to cover the exit side is not established; if it was, FP-07 and FP-19 would gain a conflicting source. | OP L77-81; OP L2944, L3219 |
> | SN-03 | Scope note (boundary) | The emergency exit's own body, including its adapter call and so its limiter use while the shutdown event is set, is P2's (AU2). FP-02 records only that OP's generic route reaches it with the SL unrecorded. | OP L3860 (`_emergency_market_exit`), L3928 (`self._adapter.place_order`) |
> | SN-04 | Scope note (boundary) | P1 has ten hard-kill calls (OP L2579, L2611, L2944, L2988, L3042, L3101, L3219, L3229, L3268, L3305), used for FP-07's counts. The calls at OP L3626, L3647 and L3702 and the after-check caller at OP L3763 (FH-14) are AU2's and are not counted or audited here. | OP L3626, L3647, L3702, L3763 |
> | SN-05 | Open point (contested intent) | OP-LM3's CO_PLUS_TGT TGT rule ("soft success … identical to OPC4 BrokerError on TGT path") against CO's comments ("Propagate to OrderPlacer for hard_kill (position unprotected)"; "empty tgt broker_order_id is a silent failure") and OP's CO-exit docstring. FP-19 records two tenable readings of OP-LM3 and gives none; Claude may decide whether this needs Rama (section 8, Q-05). | docs/locked_decisions.yaml L686-688; CO L220, L222; OP L3148-3155 |
> | SN-06 | Scope note (cited fact outside the slice) | FP-16 relies on FH-37 (the fill-map rehydration, OP L773-839) and on the monitor's rehydration (A04's), both outside AU1's slice; restart is consolidated by AU7 (Q7). AU1 kept FP-16 UNKNOWN / NOT ESTABLISHED for that reason. | OP L790-794, L818-820; main.py L3952, L3955 |
> | SN-07 | Scope note (security wording) | One legacy document cited as an intent source (IS-062) has a stock symbol in its file name; the path is quoted as it stands. It is not an account identifier or personal name; no broker order numbers from it are copied. | docs/incident/2026-09-03_naked_position_ANANTRAJ.md L184-185, L199-200 |
> | SN-08 | Process note (write rule) | At about 20:08 IST one read-only shell command (sed/rev on my own draft and a grep of the allocation inputs) did not return within the tool's limit; the harness moved it to the background and wrote its own output file under its task directory in /tmp. I wrote nothing there myself; I stopped the task by its id and re-ran the reads in other forms. Recorded here and in the part's progress log because the prompt forbids writing under /tmp. | the part's progress log (20:10 IST line) |
> | SN-09 | Open point (added side) | R-15 (A09 PD-04): AU1's A11-side facts (2.3) say the low-trigger ValueError arises before the SL call, so no order is placed and OP's generic route follows (emergency exit, hard kill); disposition in AU3 (primary). AU1 opened no separate record (FP-14 cites it in part). | LIM L374-379; main.py L3021 |

The check's section F (F.12) on draft section 12:

> ### F.12 Draft section 12 (scope notes and open points)
>
> | Item | Verdict | Note |
> |---|---|---|
> | SN-01 | CONFIRMED | The checker read the five existing technical records under the same reading (grep of named files only; descriptive; no intent source taken). Section H repeats this for Claude. |
> | SN-02 | CORRECTED (extended; the open point stays for Claude) | OP-BL8e is a BL-8 text ("locked 2026-04-19", OP L54) about place(). Its reason "the protocol or place() already cancelled the broker side" (L80-81) holds only at entry. It predates OP-NS1 ("locked 2026-04-24", OP L115-116), which moved SL and TGT to fill time. The legacy itself marks a sibling BL-19 example as superseded for exactly that reason: OP L106-111, "[EXAMPLE SUPERSEDED 2026-07-22, doc-only ...] ... predates OP-NS1 (two-phase, 2026-04-24)". No such note is on OP-BL8e. OP-EF2b (OP L189-192) also invokes OP-BL8e. On the LIMIT_TRIPLE route the 2026-07-22 OP-NS5 update (L146-160) replaces it by date and subject. On the CO route a replacement is not established (G-9). FP-19 now carries OPC4 and OP-BL8f (IS-415, -002) as entry-time texts. |
> | SN-03 | CORRECTED | The emergency exit's adapter call `self._adapter.place_order(` is at OP L3929, not L3928. The boundary note is otherwise right. |
> | SN-04 | CONFIRMED | The `git grep` counts of G-7. The after-check callers are OP L3120 and L3322 (P1) and L3763 (P2's). |
> | SN-05 | CONFIRMED (extended) | The added sources (OPC4, OP-BL8e/f, forensics L141-143, OP-NS5 update L152-157) leave both readings tenable (G-4). |
> | SN-06 | CONFIRMED (narrowed) | The UNKNOWN on the protection stays. The static silent drop rests on OP's own handler code in AU1's slice (FH-01, OP L1775-1780, L1813-1815, L1945-1946) and is proposed as FP-41. |
> | SN-07 | CONFIRMED | The checker also copies no broker order numbers from that document. |
> | SN-08 | NOT VERIFIABLE BY THE CHECKER (no verdict on the facts) | the part's progress log is outside the checker's read list. The note is taken as the writer's statement and has no effect on any record. |
> | SN-09 | CONFIRMED | With the precision of section E, R-15: the 0.0-limit case is refused inside the SL call by the adapter's validation (L2106-2109). |
>
> Section F totals:
> - Section 5: 24 rows; CONFIRMED 17, CORRECTED 7.
> - Section 6: totals recomputed (above).
> - Section 7: 13 items; CONFIRMED 12, CORRECTED 1; 2 added.
> - Section 8: 5 items; CONFIRMED 5; 2 added.
> - Section 9: 55 entries; CONFIRMED 46, CORRECTED 9.
> - Section 10: CONFIRMED.
> - Section 11: 4 observations; CONFIRMED 3, CORRECTED 1.
> - Section 12: 9 notes; CONFIRMED 6, CORRECTED 2, not verifiable 1.
>
> STATUS: DONE (13-Dec-2026 21:44 IST)

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: FP-01, FP-07, FP-19, FP-05, FP-02, FP-16, FP-14. RESOLUTION items naming one of them: 4 (FP-41), 5.9, 9.1, 9.2.

#### Part AU2

The draft's section 12 (draft line 1581 onward):

> ## 12. Scope notes and open points for Claude
> STATUS: DONE
>
> AU2 decides nothing for the project; each point below is for Claude.
>
> 1. Q7 (AU2 share): sources of truth and divergence points on the failure paths.
>    - TGT-retry state: the trades table (flag, count, last stamp) is the source of truth and survives a restart
>      (RQ-33, RQ-34); its writes carry no status predicate (RQ-04).
>    - "SL standing" and "TGT live": read from the local orders table only, never from the broker (Guard 1, Guard 2,
>      the exit retry's SL-exists check, the resting-exit cancel). Divergence arises when a leg is live but unrecorded
>      (RQ-28, RQ-29), when a cancel's outcome is unknown (RQ-23), when two threads race (RQ-24), or when A12's G5b SL
>      lands (H-3's accepted residual; RQ-40).
>    - Exit-retry queue: memory only; lost at a restart (RQ-27).
>    - Emergency exit: the broker's net position decides side and quantity (RQ-49), but across products (RQ-16) and
>      with a silent fallback (RQ-17); EXITING is written after the order with no predicate (RQ-14); the close is stored
>      as EOD_SQUAREOFF (RQ-21).
>    - Kill state: A13's. P2's exit paths do not read it (RQ-13); the kill record names the wrong trigger for P2's
>      calls (RQ-31).
>    - Stored values: the TGT price is pre-snap (RQ-26); the fill-map protocol label overrides the ENTRY product at the
>      exit fill (RQ-25).
> 2. SQ-1 and SQ-2 stay P7-S119 and P7-S120, allocation notes, unchanged. RQ-25 records the A11 facts of SQ-1's
>    subject (no protocol or DELIVERY test on the TGT-only chain; P2-M02 as adopted); RQ-10 and RQ-40 meet SQ-2's
>    subject (the G5b recovery SL against a queued exit retry). Neither is a question for Rama.
> 3. RQ-07: KNOWN DEFECT (provisional) is given, where EV-P2's check of P2-S085 to P2-S087 left condition (c) not
>    established. Evidence for (c): the adapter's _resolve_tick keeps unknown symbols placeable (ZA L1383-1390,
>    IS-118), the 23-Jun record shows silver/ETF names absent from instruments.csv being traded (docs/SYSTEM_MAP.md
>    L1415, IS-129), and LIMIT_TRIPLE, the only protocol with this queue, is the placer's default (OP L555, L961).
>    For Claude: keep or withdraw the classification.
> 4. Records beyond the 29 points: RQ-30 (from P2-S031) and RQ-31 (from P2-S119 and P2-S120) are AUDIT findings on
>    facts the STUDY states but does not index; the MATCH records RQ-32 to RQ-49 cover statements and inherited items.
> 5. Contested KNOWN DEFECT readings, no classification given: RQ-06 (condition (d): "NEVER raises" absolute or scoped)
>    and RQ-26 (condition (d): "gate-approved (clamped) price" against "actually placed at the broker").
> 6. Reachability-dependent records: RQ-25 (whether A12's recovery adoption flags a CO or CNC trade), RQ-29 (inputs or a
>    shutdown abort), RQ-28 (a non-committed product_map). Their severity is "latent" on that basis.
> 7. Deviations, recorded in the part's progress log:
>    - (a) The planned MATCH IDs were shifted by one (RQ-31 to RQ-48 became RQ-32 to RQ-49) when RQ-31 was found. No
>      MATCH record had been written; only forward references in sections 1 to 3 moved, consistently, and backups
>      before 20:14 IST carry the old forward references. the common brief section 6 says "no ID reused or
>      renumbered": for Claude to accept or have the IDs restored.
>    - (b) One python3 -I -B helper was run from standard input rather than from the part's tools folder, on this part's own draft
>      only (19:46 IST).
>    - (c) The backup-result lines for 19:51 to 20:01 IST were appended to the progress log together at 20:03 IST; each
>      backup had printed SAVED AND VERIFIED at the time.
> 8. Draft Rama questions D-01 to D-05 (section 8) are drafts only; nothing was raised.
> 9. Boundaries kept: FH-36 cited only; A04 contract only; A09 call, inputs, value and use only; A13 call and
>    consequence; A12 pointers; live branch only. No credential, account or exposure subject was examined (D-07).

The check's section F (F.8) on draft section 12:

> ### F.8 Section 12 (scope notes and open points; 9 points)
> | Point | Verdict | Note |
> |---|---|---|
> | 1 (Q7) | CORRECTED | Each statement and record reference right (trades table RQ-33, RQ-34, RQ-04; orders-table reads only: Guard 1 SS `get_sl_order_for_trade`, Guard 2 OP L2697-2700, the exit retry's SL read OP L3536, the resting cancel OP L3835-3840; RQ-28, RQ-29, RQ-23, RQ-24, RQ-40; RQ-27; RQ-49, RQ-16, RQ-17, RQ-14, RQ-21; RQ-13, RQ-31; RQ-26, RQ-25). Incomplete: (a) a further divergence point, an accepted emergency order whose persist, registration or track step fails, leaving the order without an orders row or fill-map entry while the trade is EXITING (proposed RQ-50); (b) on the emergency exit, the hard kill's broker-position sweep acts on the same symbol whatever the local status (KS L1911-2010; section A, RQ-14, RQ-17); (c) "Kill state ... P2's exit paths do not read it" is right for the exit retry and the emergency exit, while the TGT retry reads it with the entry default (RQ-01). Section G, point 9. |
> | 2 | CONFIRMED | SQ-1 and SQ-2 stay P7-S119 and P7-S120 (STUDY L984, L986). |
> | 3 | CORRECTED | KNOWN DEFECT for RQ-07 is not supported: (c) not established (section A, RQ-07; section G, point 1). The evidence named shows that a symbol missing from the cache can be placed (ZA L1383-1390; SYSTEM_MAP L1415), but the case needs a broker LTP-validation reject whose form is not established (A04 OA-04) and, for any effect on other entries, a tick for an earlier subscribed entry; "the placer's default (OP L555, L961)" should cite the constructor default OP L572 (stored L617, used L961; L555 is the class docstring's example). |
> | 4 | CONFIRMED | RQ-30 (P2-S031) and RQ-31 (P2-S119, P2-S120) checked (section G, point 4). |
> | 5 | CONFIRMED | Both readings checked; "contested" stands for RQ-06 and RQ-26 (section G, point 2). |
> | 6 | CORRECTED | The list names RQ-25, RQ-29 and RQ-28 only; add the exit-retry records whose reachability rests on a broker LTP-validation reject (RQ-07, RQ-08, RQ-09, RQ-10, RQ-11, RQ-24, RQ-31; RQ-27 already states it). |
> | 7 | CONFIRMED | (a) the IDs as they stand are consistent: every reference in sections 1, 2 and 5 to 12 points to the record with that subject except FH-36 and STUDY 4.10 (section G, point 3); the renumbering itself is for Claude (scope note H-6). (b), (c): the progress log is outside this check's read set (the part's progress log not opened); recorded as the writer states. |
> | 8 | CONFIRMED | D-01 to D-05 drafts only; F.4 adds D-06 for Claude and corrects D-01 and D-05 sources. |
> | 9 | CONFIRMED | Boundaries kept in the records checked; no credential, account or exposure subject examined. |

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: RQ-33, RQ-34, RQ-04, RQ-28, RQ-29, RQ-23, RQ-24, RQ-40, RQ-27, RQ-49, RQ-16, RQ-17, RQ-14, RQ-21, RQ-13, RQ-31, RQ-26, RQ-25, RQ-10, RQ-07, RQ-30, RQ-32, RQ-06, RQ-48. RESOLUTION items naming one of them: 3.1, 3.5, 3.6, 5.9, 9.1, 9.2.

#### Part AU3

The draft's section 12 (draft line 1668 onward):

> ## 12. Scope notes and open points for Claude
> STATUS: DONE (14-Dec-2026 13:38 IST)
>
> Nothing here is decided; each point is for Claude.
>
> Open points (classification):
> 1. SB-02, two readings of STM's dormancy. The record is ISSUE because the committed configuration (SYS L642; 13
>    strategy files) and the design texts (STM L5-L7; OP L2201-L2203; CO L12) intend CO trades to be trailed while the
>    code makes every entry LIMIT_TRIPLE (OP L572, L2204-L2208). A "MATCH with a recorded conflict" reading is tenable:
>    the later registry (config/expected_managers.yaml L4, L184-L190) names STM "expected-dormant", but its rule 3
>    (L11-L13) defers the change to "the decision that makes the new behaviour intended". Claude decides which reading
>    the AUDIT keeps (Rama question Q2 drafted, section 8).
> 2. SB-03 and SB-04 treat BEM's and SBM's absence as MATCH with a recorded conflict (the later registry, L335-L342, and
>    PATHS.md L408 name both classes and intend them absent), consistently with A10 AX-07 (R-53, MATCH). If Claude reads
>    the registry as a telemetry expectation only (as point 1 does for STM), the absence would become an ISSUE part;
>    the two readings should be applied the same way to all three classes.
> 3. Every KNOWN DEFECT test fails at condition (c) (STM has no registrable trade; BEM and SBM are not constructed). If
>    Claude reads SB-33's production unknown (`smart_tgt_state` rows that `start()` would recover, STM L161-L205) as
>    able to make STM's paths reachable, SB-05, SB-07, SB-10, SB-12, SB-15, SB-16 (where (a), (b) and (d) hold or (d) is
>    contested) would
>    need the test again; no evidence for such rows was available.
> 4. SB-38's "Fast path: dict lookup" (STM L24) against a scan of `_tracked` (STM L367-L370) is treated as a performance
>    wording with no behaviour difference and not recorded as an ISSUE part.
>
> Scope notes (boundaries):
> 5. SBM's 'EOD' orders row (SBM L270-L283) is written directly to the table; SBM never hands the order to OP or the
>    order monitor, whose fill map is filled only by OP's own placements (OP L30, OP8; L163, OP-AR1). Who would close
>    the trade after an emergency fill is A10's (fill handling) and A12's (closure, and the FIX-155 guard ORC
>    L2884-L2891); SB-28 and SB-29 record only A11's side.
> 6. BEM never reads the SL row's current trigger before a milestone move (BEM L263-L283; SB-24). This matters only
>    with another SL writer on the same leg; the only one in the code is structure exit, which the start-up guard keeps
>    apart from `trailing_sl_enabled` (core/config_auditor.py L222-L238; main.py L3436-L3443). Structure exit is in
>    AU4's area; AU3 records BEM's side only (SB-30).
> 7. The races across parts (SB-08, SB-30, the unlocked SBM cache in SB-43) are recorded at A11's side; AU7 consolidates
>    them (the writer's brief section 2 item 7).
> 8. The topic of the expected-managers registry and its declared consumer (config/expected_managers.yaml L22-L23,
>    "Consumer: core/effect_telemetry") is taken as A15's in section 5 and SB-04; Claude may assign it elsewhere.
> 9. P7-S121 to P7-S125 (P3's scope questions; STUDY section 19.3, the STUDY's L988-L996) are carried unchanged as
>    allocation notes; nothing in AU3 contradicts them (P7-S121 reachability first and no KNOWN DEFECT: SB-03, SB-04,
>    section 6.2; P7-S122 the A12 CHECK9 pointer: SB-28; P7-S123 request side only: SB-31; P7-S124 the docstring's route
>    recorded, nothing designed: SB-04; P7-S125 the unused import: SB-21).
> 10. The three added sides (L1-025, L1-091, R-09) have their A11-side facts in SB-15 and SB-28, SB-02, and SB-27; their
>     dispositions are AU5's, AU1's and AU2's.
> 11. A11-U-12 and A11-U-13 stay UNKNOWN / NOT ESTABLISHED (SB-31, SB-32); settling them needs broker evidence (A04's
>     side; ZA L1131-L1137 shows only the request) or a run of classes that the committed wiring never constructs.
>
> Conduct notes:
> 12. AGENTS.md in the legacy clone was not used; no file excluded by D-07 was opened; every git grep carried the D-07
>     exclusions; no legacy file was executed, imported or tested; no endpoint was contacted.
> 13. Deviation (the part's progress log 13:05 IST): once, a shell command that would have run python from standard input was
>     issued; the permission system blocked it before it ran, nothing executed, and it was not repeated. No helper
>     script was written (no the part's tools folder folder exists).
> 14. the part's progress log correction (13:35 IST): a "section 8 done" line was logged at 13:34 before section 8 was written (an
>     edit had failed and a duplicate section 8 heading was left by the section 7 edit); the backup 60aea182 of that
>     minute held section 8 still IN PROGRESS. Corrected in the draft and recorded in the log; no content was lost.

The check's section F (F.8) on draft section 12:

> ### F.8 Draft section 12 (scope notes and open points)
> | Point | Verdict | Note |
> |---|---|---|
> | 1 | CORRECTED | The evidence supports the MATCH-with-a-recorded-conflict reading (section A SB-02; open point 1, section G). The "telemetry expectation only" premise is contradicted by the contract (IS-451 L204-L206). |
> | 2 | CORRECTED | The same reading for STM and BEM (both named by the 24-Jul closure; both registry reasons "exits thread CLOSED"); SBM's absence is an ISSUE part (finding only). The draft's request to apply one reading to all three classes does not fit the evidence, which differs for SBM (open point 2). |
> | 3 | CORRECTED | Narrowed: recovered rows would reach SB-12, SB-13 and SB-15, but SB-05, SB-07, SB-10 and SB-16 also need candles, which no committed path supplies (SB-33 as corrected; proposed SB-46). Condition (c) still fails everywhere (open point 3). |
> | 4 | CONFIRMED | Open point 8. |
> | 5 | CONFIRMED | SBM L270-L283; no AU3 record depends on P7-S132 (open point 7). |
> | 6 | CONFIRMED | |
> | 7 | CONFIRMED | If accepted, SB-44 and SB-45 join the AU7 list. |
> | 8 | CORRECTED | Open point 9: the registry's consumer is A15's; the registry file is A02's by path. |
> | 9 | CONFIRMED | STUDY L988-L996 hold P7-S121 to P7-S125 as allocation notes (19.3); nothing in AU3 contradicts them. |
> | 10 | CONFIRMED | Section E rows 34 to 36. |
> | 11 | CONFIRMED | |
> | 12 to 14 | CONFIRMED as the writer's own statements | The checker may not open the part's progress log or the part's start log; nothing in the draft contradicts the notes. |
>
> F totals: section 5, 14 rows (10 CONFIRMED, 4 CORRECTED: A02, A12, A15, A19); section 6, 3 items (6.1 and 6.2
> CORRECTED, 6.3 CONFIRMED); section 7, 6 items (4 CONFIRMED, 2 CORRECTED); section 8, 5 questions (2 CONFIRMED, 3
> CORRECTED); sections 9, 10 CONFIRMED; section 11, 8 items CONFIRMED; section 12, 14 points (10 CONFIRMED, 4 CORRECTED:
> 1, 2, 3, 8).

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: SB-02, SB-03, SB-04, SB-33, SB-05, SB-07, SB-10, SB-12, SB-15, SB-16, SB-38, SB-28, SB-29, SB-24, SB-30, SB-08, SB-43, SB-31, SB-21, SB-27, SB-32. RESOLUTION items naming one of them: 2.2, 3.3, 3.5, 4 (SB-45), 4 (SB-46), 5.9, 7.3, 8.4, 8.6, 9.2.

#### Part AU4

The draft's section 12 (draft line 1842 onward):

> ## 12. Scope notes and open points for Claude
> STATUS: DONE (7 points; nothing decided here)
>
> 1. OWN_KILL is never passed. close_trade's comment says a caller declares OWN_KILL by passing `closure_source` (OM
>    L623-625), and the value is defined at core/closure_source.py L46. No non-test caller passes it: the only caller of
>    close_trade, OP L2369-2378, passes no closure_source. A git grep of "OWN_KILL" over *.py (with the D-07
>    exclusions) finds only core/closure_source.py L46, L50, L55, the OM comment, and tests
>    (tests/unit/test_w8_closure_source_writer.py L112-119; tests/unit/test_closure_source_contract.py). So a
>    kill-switch or structure-exit flatten whose exit leg fills is classified by the filled leg (OWN_SL, OWN_TGT or
>    OWN_EOD; XF-58). Closure classification is A12's, and the kill path is A13's. Point for Claude: whether this goes to
>    A12 or A13 as a pointer. AU4 assesses nothing on it.
> 2. XF-54: ISSUE or MATCH for A11's private-attribute route. OP `_resolve_adapter` (L4568-4574) reaches the adapter
>    through the engine's private `_co` / `_limit` and their `_adapter`. At the committed wiring this is the shared
>    adapter (main.py L3014, L3018, L3040), so XF-54 is MATCH with the weakness examined. A10 AS-09 (L1-092, added side,
>    disposition in AU1; Open Issues Register A10-30) records the same pattern at A10's site. Point for Claude: whether
>    A11's site should carry its own ISSUE record for consistency with AS-09. AU4 has not made one.
> 3. Conflict in A12's header text. orders/eod_squareoff.py L11-13 ("Publishes PositionClosed via order_monitor fill flow
>    (not directly)") and L37 ("Does NOT call fund_manager on exit fills (order_monitor's flow)") say the EOD exits close
>    through the fill flow. OP L403-404 says "eod_squareoff does not currently populate _fill_map", and the dispatcher
>    returns silently for such orders (XF-48). The receiving side is A11's (XF-48, MATCH); the EOD texts are A12's.
>    This bears on P7-S132 SQ1 (section 10) and is not decided here.
> 4. Reachability at the committed configuration. SEM manages only OPEN or PARTIAL trades returned by
>    get_open_intraday_positions, which is ENTRY product MIS or CO, with order_protocol LIMIT_TRIPLE (SEM L229-254;
>    XF-42). The only committed LIMIT_TRIPLE strategies are config/strategies/positional_momentum_long.yaml,
>    positional_sector_rotation.yaml and positional_swing_long.yaml. Each has intent "DELIVERY" (L10), enabled true (L11)
>    and order_protocol "LIMIT_TRIPLE" (L12). Every other committed strategy is CO_PLUS_TGT with intent INTRADAY. So even
>    with structure_exit_enabled true, no committed strategy would produce a trade SEM acts on, unless a DELIVERY trade
>    is stored with product MIS or CO (A10's derivation, not re-traced here). AU4's "latent" bases name the switch
>    setting. Point for Claude: whether the severity bases should also name the strategy set.
> 5. The tick-to-candle feed is documented as deliberately dormant: docs/SYSTEM_MAP.md L82 and
>    docs/audit/tick_candle_dormancy_25jul2026.md L46, L72-73, L109 (IS-256), where structure_exit.on_1m_close is
>    "never called" with the flag off. Whether CandleStore would deliver 1-minute closes to SEM if the flag were on is
>    A05's question. AU4's records take the registered callback (SEM L148-161) as the entry point and note this as
>    UNKNOWN (section 7, point 4). Point for Claude: whether A05 is asked.
> 6. XF-22's KNOWN DEFECT is contested on condition (d). IS-242 (MON L1221-1225) calls the snapshot
>    "broker-authoritative", which the outcome contradicts. It also says the figures are "pulled from `entry`", which the
>    outcome follows. Both readings are tenable, so none is given. The mechanism is A04's (MON L1322-1326), and A11's side
>    is the absent later write. Point for Claude: which reading the AUDIT takes, and whether A04 should be pointed to it.
> 7. Dependencies on OPEN FOR RAMA items: XF-09, XF-18, XF-32 and XF-48 depend on P7-S132 (section 10). No AU4 record
>    depends on P7-S129 or P7-S130, so there is nothing to explain under the writer's brief section 4's last sentence. The three
>    draft intent questions in section 8 (XF-03, XF-09, XF-16) are not asked and do not touch P7-S132.

The check's section F (lines naming section 12) on draft section 12:

(the check's section F has no separate entry on draft section 12)

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: XF-58, XF-54, XF-48, XF-42, XF-22, XF-09, XF-18, XF-32, XF-03, XF-16. RESOLUTION items naming one of them: 3.4, 3.6, 5.7, 5.9, 7.2, 8.7, 9.1, 9.2.

#### Part AU5

The draft's section 12 (draft line 1685 onward):

> ## 12 Scope notes and open points for Claude
> STATUS: DONE (14-Dec-2026 IST)
>
> AU5 decides nothing for the project; each point is for Claude.
>
> 1. Recorded deviation (the common brief section 8): five records, GT-28 to GT-32, were written between two saves
>    (14-Dec-2026 18:21 and 18:22 IST, about one minute apart), more than the three-record limit. The work was saved
>    and backed up at 18:22 IST (SAVED AND VERIFIED) and logged in the part's progress log (18:23 IST line). No work was
>    lost; every other save in this session held three records or fewer.
> 2. Why records depend on the OPEN FOR RAMA items (section 10): each audits static facts that the open question
>    concerns, without answering it. P7-S129 (GT-03): `_place_co_tgt_exit` (OP L3128 onward) has no `is_gtt` test while
>    OP L2951 and L3652 have one; whether any documented option can set CO_PLUS_TGT for a DELIVERY strategy is the open
>    question, and GT-03's reach depends on it. P7-S130 (GT-02, GT-04, GT-06, GT-08, GT-23, GT-32, GT-43, GT-47): the
>    exit-retry queue is memory only (OP L650); a GTT placed without its gtt_state row is met by the adoption prepass
>    (CGM L159-253) and logged by the sweep (CGM L339-346); A12's start-up check reads broker positions only (ORC
>    L755-756). Whether A12 examines the first case at the handoff, or P7's record is enough, is the open question; the
>    records state the A11-side facts only.
> 3. A12 scope (pointer, not audited): what G5b and CHECK9 do for a DELIVERY trade that has no ACTIVE gtt_state row
>    (after a failed recreate, GT-18, or a failed persist, GT-04), given ORC's exclusion builds its set from ACTIVE rows
>    only (ORC L860-870) and calls such an SL "spurious" (ORC L863). A12's side.
> 4. The "Mirrors the reconciler's CHECK1 resolution" claim (CGM L694) was not compared with A12's CHECK1 exit-price
>    code; GT-45 and GT-14 audit the A11 side only. A12's side.
> 5. The ops dashboard reads `needs_review` (ops_dashboard/backend/readers/db_reader.py L972); whether an operator view
>    or tool was meant to clear the latch (GT-20) is outside the A11 code read here. Pointer only.
> 6. The exit retry's TTL comment (OP L444-449) rests on "G5b (~15-30s recovery SL) + the reconciler duplicate-exit/CHECK
>    defense have already protected the position"; for a DELIVERY trade those checks are excluded only when an ACTIVE
>    gtt_state row exists (ORC L860-870), and a dropped DELIVERY retry is found by no A11 code (GT-32). Whether the
>    premise was meant to cover DELIVERY trades is A10's and A12's to examine; GT-32 depends on P7-S130.
> 7. Applicability of the closure vocabulary contract (docs/closure_source_contract.md L3, L14-20, L30-37, L61; created
>    2026-07-26, after the P2 GTT code of 25-Jun-2026) to the GTT monitor is not stated by any source found; GT-13's
>    KNOWN DEFECT is contested on this point and GT-17 records the missing axes. Whether the contract binds the monitor
>    is for Claude (or Rama, if Claude so decides) to settle; nothing is decided here.
> 8. The DUPLICATE_SYMBOL guarantee that adoption's symbol match relies on (CGM L286-287) was not verified (A06's or
>    A10's code). GT-23 records the binding as designed.
> 9. P7-S132 (not audited in AU5): its SQ2 (a rate-limit abort during shutdown routing a first placement to the emergency
>    exit and the hard kill, main.py L1629, L1773-1776) would, for a DELIVERY trade, pass through `place_gtt`'s limiter
>    (ZA L739, before its try) and then the route GT-02 describes. GT-02 does not depend on P7-S132 and does not audit
>    that case; noted so that AU2, AU4 and AU7 can see the GTT leg.
> 10. `round_trip_costs_or_zero` (broker/cost_calculator.py) was not re-audited; GT-42 audits the GTT close's call and
>     arguments only (AU4's and A04's sides).
> 11. P5-S121 (F-17 allocation note, SQ-1 P5 side) is carried unchanged; no new evidence or clear contradiction found
>     (2.6 (c)).
> 12. OP's default protocol LIMIT_TRIPLE (OP L572, L617, L961) with main.py L3061 building OrderPlacer without a
>     protocol argument is relied on for GT-03 (P7-S004); not re-audited beyond those lines.
> 13. No legacy test was run (static reading only); tests are cited as HISTORICAL statements of intent (IS-313 to
>     IS-315).
> 14. Tool and clone checks: both tool pins MATCH at start, on resume (17:56 IST) and before every backup; clone checks at
>     the end are in 1.1 (b).

The check's section F (F.8) on draft section 12:

> ### F.8 Draft section 12 (scope notes and open points; 14 items)
> | Item | Verdict | Note |
> |---|---|---|
> | 1 writer's recorded deviation | NOT CHECKED (outside access) | The writer's logs (the part's start log, the part's progress log) are outside this checker's access. The "three-record limit" the item names is not in the common brief section 8, which asks for a save after every record block; it must come from the writer's prompt, which the checker does not receive. Taken as the writer's statement. |
> | 2 why records depend on the open items | CONFIRMED | With the parts narrowed as F.6 and Section G point 2 state. |
> | 3 A12 scope: G5b and CHECK9 for a DELIVERY trade without an ACTIVE row | CONFIRMED | ORC L860-870 (exclusion from ACTIVE rows), L863 ("spurious SL"), L975-981 (working set). Add the in-flight recovery reach (ORC L4453-4463; orders/tgt_retry_manager.py L313) to this pointer (Section H scope note H-2). |
> | 4 "Mirrors the reconciler's CHECK1 resolution" not compared | CONFIRMED | CGM L694; A12's side. |
> | 5 ops dashboard reader | CONFIRMED | ops_dashboard/backend/readers/db_reader.py L966-979 selects the column at L972 for display only (Section G point 5). |
> | 6 the exit-retry TTL premise | CONFIRMED | OP L444-449; the drop logs a WARNING and returns (OP L3510-3520), no hard kill on that branch. IS-469 (docs/audit/wave7_triage_21jul2026.md L59) states the legacy premise ("explicit reconciler/G5b ownership"), which for a DELIVERY trade holds only without an ACTIVE gtt_state row (ORC L975-981); A10's and A12's to examine. |
> | 7 closure contract applicability | CONFIRMED | Section G point 6. |
> | 8 DUPLICATE_SYMBOL not verified | CONFIRMED | CGM L286-287. A legacy file records the ruling behind it as Rama's (IS-475; HISTORICAL; not a project decision). |
> | 9 P7-S132 SQ2 and the GTT leg | CONFIRMED | main.py L1629 (`_shutdown_event.set()`), L1773-1776 (order monitor stop) are P7-S132's lines; the limiter abort at ZA L739 raises BrokerRateLimitError, a BrokerError (core/exceptions.py L243), which OP's classifier routes as non-LTP (no code 16418, no keyword; broker/rate_limiter.py L191-198, L215-217), so GT-02's fill-path route follows; GT-02 does not depend on P7-S132 (Section C item C-M4). |
> | 10 `round_trip_costs_or_zero` not re-audited | CONFIRMED | broker/cost_calculator.py L303-353 (A04's). |
> | 11 P5-S121 carried unchanged | CONFIRMED | No new evidence or clear contradiction; the A12 recovery reach (GT-08) is an INTERPRETATION about A12's code kept as a pointer, not new evidence that reopens P5-S121 (Section B.5). |
> | 12 OP default protocol relied on | CONFIRMED | OP L572, L617, L961; main.py L3061-3087. |
> | 13 no legacy test run | CONFIRMED | This checker ran none either. |
> | 14 tool and clone checks | CONFIRMED | Draft 1.1 (b) holds the end checks (draft L30 onward); the tool pins and resume time are the writer's statements (logs outside access). |
>
> Count Section F: F.1 18 rows (CONFIRMED 16, CORRECTED 2); F.2 totals CORRECTED (KNOWN DEFECT counts); F.3 11 items
> CONFIRMED (2 checker additions); F.4 9 items CONFIRMED; F.5 67 sources (CONFIRMED 65, CORRECTED 2); F.6 10 rows
> CONFIRMED; F.7 7 items CONFIRMED; F.8 14 items (CONFIRMED 13, NOT CHECKED 1: item 1, outside access).

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: GT-28, GT-32, GT-03, GT-02, GT-04, GT-06, GT-08, GT-23, GT-43, GT-47, GT-18, GT-45, GT-14, GT-20, GT-13, GT-17, GT-42. RESOLUTION items naming one of them: 3.3, 3.5, 3.6, 5.1, 5.9, 7.3, 8.4, 9.1, 9.2.

#### Part AU6

The draft's section 12 (draft line 833 onward):

> ## 12. Scope notes and open points for Claude
>
> 1. Not latent at the committed configuration: SH-22. On the committed placement paths OP places the target recalculated from the fill (orders/order_placer.py L2870-2878, L3164-3172), while the roll-up measures target slippage against `tgt_initial` (orders/slippage_recorder.py L199, L208). Every TGT_HIT trade with entry slippage therefore stores a target slippage that is not a better fill, and an understated `rr_damage_pct`, the stated input to tolerance calibration (docs/slippage_intelligence.md L67-68). Claude may wish to weigh this with A10 (FIX-013).
> 2. SH-17 lies across A04 RD-01's KNOWN DEFECT (provisional): the recorder's post-fill quote (orders/slippage_recorder.py L159) is the A11 route by which RD-01's category default (broker/zerodha_adapter.py L2053-2056) can reach order calls. The cross-topic treatment is Claude's.
> 3. The tracker's ISSUE records (SH-01 to SH-15) are all latent at the committed `enabled: false` (config/system_config.yaml L504), which SYS calls "a switch, not a removal" (L494-495). If the component is ever revived they apply together, and SH-06 (no tick subscription owner) precedes the rest.
> 4. SH-14 (lead P6-S072) and SH-15 (lead P6-S069, E-101) are ISSUE records with no allocated point; they are reported under STUDY coverage 8.3 and 8.9 (orders/shadow_tracker.py L358-361, L553; L689-747).
> 5. Amendments made while writing (all in this draft): SH-11 gained the spec L268-269 conflict (spec against orders/shadow_tracker.py L18-22, L345); SH-16 gained IS-368 (docs/locked_decisions.yaml L434-435); SH-17's and SH-22's line references were corrected; SH-18's event line was corrected to core/events.py L101.
> 6. The five existing technical records were not opened: they are not among the inputs this part was given (section 1.3). Any intent in them is not used here.
> 7. Process notes (also in the part's progress log): (a) at 17:58 IST `python3` was started once with an empty standard-input heredoc (no script body); nothing executed, and it was not repeated; the brief forbids running python from standard input; (b) records SH-25 to SH-28 (four records) were saved in one block, one more than the three-record limit. Neither affects any record's content.
> 8. Production values and every runtime claim stay UNKNOWN / NOT ESTABLISHED (SH-29); the HISTORICAL counts at config/system_config.yaml L497-502 and docs/audit/tick_candle_dormancy_25jul2026.md L123-129 are not evidence.
> 9. No record depends on P7-S129, P7-S130 or P7-S132 (section 10).
>
> STATUS: DONE

The check's section F (F.8) on draft section 12:

> ### F.8 Draft section 12 (scope notes and open points; 9 items)
>
> | Point | Verdict | Note |
> |---|---|---|
> | 1 (SH-22 not latent) | CONFIRMED | Section G, open point 1. |
> | 2 (SH-17 across RD-01) | CONFIRMED | Section G, open point 2. |
> | 3 (SH-01 to SH-15 all latent) | CORRECTED | SH-12 is not latent: its heading and severity say "minor", and the stale registry text exists at the committed values whatever the flag (the draft's own section 6 lists 14 tracker records, without SH-12, as latent). Should read "SH-01 to SH-11 and SH-13 to SH-15". Section G, open point 3. |
> | 4 (SH-14, SH-15 with no allocated point) | CONFIRMED | Section G, open point 7. |
> | 5 (amendments made while writing) | CONFIRMED | Internal to the draft; each amended record checked in section A. |
> | 6 (five technical records not opened) | CORRECTED | They belong to the documents family that the common brief section 4 step 2 names; the checker searched them (section D): no intent statement for AU6's components, one descriptive error (section I). |
> | 7 (writer's process notes) | CONFIRMED as stated | Process notes; the checker does not read AU6's logs; no record's content depends on them. |
> | 8 (runtime UNKNOWN) | CONFIRMED | |
> | 9 (no OPEN FOR RAMA dependency) | CONFIRMED | Section G, open point 13. |
>
> STATUS: DONE

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: SH-22, SH-17, SH-01, SH-15, SH-06, SH-14, SH-11, SH-16, SH-18, SH-25, SH-28, SH-29. RESOLUTION items naming one of them: 2.4, 3.5, 5.4, 5.5, 5.9, 8.6, 9.2.

#### Part AU7

The draft's section 12 (draft line 1372 onward):

> ## 12. Scope notes and open points for Claude
>
> STATUS: DONE
>
> Nothing here is decided, classified or raised; each item is for Claude.
>
> | # | Kind | Item | Evidence (970aabf) |
> |---|---|---|---|
> | 1 | Open point | The checks' proposals that overlap AU7 subjects stay unresolved (the writer's brief section 1); AU7 established the facts itself and wrote its own record where one was needed, without relying on a proposal: proposed SH-57 (AU6 check; the exit-retry tick callback and ST `on_tick` on the same consumer thread): facts only, section 2.6.2 row 2; proposed FP-41 (AU1 check; the post-restart ENTRY fill dropped with no record): overlaps LC-05; proposed SB-44 (AU3 check; precision and invalid values) and proposed XF-60 (AU4 check; non-finite values on the exit path): overlap LC-12 and LC-13; proposed SB-45 (AU3 check; a lock held on a shared thread): overlaps LC-02 and section 2.6.2; proposed GT-51 (AU5 check; the adoption prepass's discarded result and missing alert): overlaps section 2.6.4 row 7 | data/live_feed.py L594-618, L211-232; main.py L2964-2971; OP L3407-3409; OP L819-820, L1778-1780; ORC L437, L687, L705 |
> | 2 | Open point | The parts' OPEN FOR RAMA lists as the checks correct them are followed in section 10 (AU2: RQ-06 removed from P7-S132; AU4: XF-09 removed, three records left); the writers' lists are not changed (observation O-01) | AU2 check section B and F; AU4 check section B row H |
> | 3 | Open point (referenced by LC-24) | The GTT close's compare-and-swap takes `status IN ('OPEN', 'PARTIAL')` (SS L2433), while OM's close and A12's CHECK1 take OPEN, PARTIAL and EXITING (OM L661; SS L1818). For a DELIVERY trade marked EXITING by another path (A13's flatten, KS L1521-1545; OP's emergency exit, OP L3823) whose GTT then fires, CGM's close is refused and the duplicate branch writes the `gtt_state` row CLEANED and returns `gtt_exit_dup` with no close, no release and no PositionClosed (CGM L552-556); the trade is then left to A12's stuck-EXITING check after 30 minutes (ORC L955, L1524). No part record names the difference (GT-22 quotes the predicate only); not classified here | core/state_store.py L2430-2435; orders/order_manager.py L659-661; orders/cnc_gtt_monitor.py L549-556 |
> | 4 | Scope note (A14) | Whether CRITICAL log lines were ever relayed as alerts: an A12 comment says the alert watcher relays a CRITICAL log line to Telegram, while the critical-alert path writes sentinel files; the relay is A14's and outside the A11 allocation (used by LC-08 only for the in-process fact) | orders/order_reconciler.py L4088-4089; alerts/critical.py L65; observation O-02 |
> | 5 | Open point | Both ORC call sites of CGM's `reconcile()` discard the returned list of action labels; the deferral on a broker-gather failure alerts WARNING inside CGM itself. Recorded as a fact in section 2.6.4 row 7 and the A12 row of 2.6.5 (call site only, A12's file), without a result; the prepass's discarded labels are proposed GT-51's subject | orders/order_reconciler.py L435-439, L683-689; orders/cnc_gtt_monitor.py L108-110, L123-125, L441-445 |
> | 6 | Pointer (AU3 check) | The AU3 check's note on BEM's `_consecutive_failures` (no second thread) needs no AU7 record: BEM is constructed nowhere (LC-18) | LC-18 (git grep of BreakevenManager constructors) |
> | 7 | Pointer (AU1 SN-06) | AU1's scope note on FH-37's lines is met by section 2.5 (FH-37 cited only) and LC-05; FH-37 is not re-audited | OP L773-839 (lead), L819-820; main.py L3952, L3955 |
> | 8 | Pointer (EV-P7 P7-S133) | The STUDY's P7 open points (CGM's payload read: no KNOWN DEFECT, (d) fails; the shutdown-abort reachability; the adapter's NaN handling, A04's; the TGT-only route of a DELIVERY trade through A12's writers) are carried by GT-25, LC-07, LC-13 and LC-16 as written; none is re-opened | EV-P7 L2071-2106 |
> | 9 | Pointer (A01 C20) | LC-04 and LC-06 cite main.py L1627's "Reverse-order shutdown (MAIN15)" as a HISTORICAL text; A01 already records the shutdown order against the "reverse of start" texts as a documentation mismatch (C20; IC-55). AU7 records only the A11 effect of the order (the managers stop before the monitor and the feed); A01's record is not changed or re-classified | A01_AUDIT_2026-11-05.md L298, L391; main.py L1627, L1753-1788 |

The check's section F (F.12) on draft section 12:

> ### F.12 Section 12 (scope notes and open points 1 to 9)
>
> | Item | Verdict | Note |
> |---|---|---|
> | 1 | CONFIRMED (with a note) | No proposal is relied on as a disposition (Section G point 3). LC-05 and proposed FP-41 state the same static finding: if Claude adopts both, one finding is counted twice (Section H, H-1). |
> | 2 | CONFIRMED | AU2 check F.6 (RQ-06 removed); AU4 check L253, L512 (XF-09 removed). |
> | 3 | CORRECTED | Facts re-proved: SS L2430-2435 (`OPEN, PARTIAL`), OM L659-661 and SS L1818 (with EXITING), CGM L549-556 (refused branch: CLEANED, `gtt_exit_dup`, return), ORC L955, L1524. Change: "A13's flatten, KS L1521-1545" is not a route for a delivery trade: the flatten skips a trade whose ENTRY product is CNC before any EXITING write (capital/kill_switch.py L1748-1760). Treatment: the writer's brief section 1 asks for an LC record for a cross-part subject that no part record covers; the subject is cross-part (AU5's close against AU2's and AU4's EXITING and close predicates) and the draft says no part record names it, so a record is the expected form: proposed LC-25 (Section C). LC-24's MATCH is consistent with these facts (a refused close is not a double close; Section G point 9). |
> | 4 | CONFIRMED (with a note) | As O-02: the relay channel is e-mail (A14's). |
> | 5 | CONFIRMED (with a note) | ORC L437 and L687 call `reconcile()` as statements (result discarded); ORC L705 discards `adopt_orphan_gtts()` as well; CGM L109 "for logging/tests"; CGM L122-125 returns "deferred:broker_unavailable" after `_gather` alerts WARNING "GTT reconcile deferred" through the notifier (CGM L441-443, L742-748). Note: the adoption prepass does not use `_gather`: its own broker read logs ERROR "cnc_gtt_adoption: get_gtts failed" and returns ["adopt_deferred:broker_unavailable"] with no alert (CGM L173-177), so "the deferral ... alerts WARNING inside CGM" holds for `reconcile()` only (see B.2 Addenda, STUDY section 13). Recorded as facts, no result; GT-51 stays a proposal. |
> | 6 | CONFIRMED | BEM constructed nowhere (LC-18). |
> | 7 | CONFIRMED | FH-37 cited only (2.5). |
> | 8 | CONFIRMED | EV-P7 L2071-2106 (P7-S133) carried by GT-25, LC-07, LC-13, LC-16 as written. |
> | 9 | CONFIRMED (with a note) | A01 AUDIT L298 (IC-55), L391 (C20). Add that MAIN15's step list (IS-497) itself places `smart_tgt.stop()` and `order_reconciler.stop()` before `order_monitor.stop()` and `live_feed.disconnect()`, so the order LC-06 examines is the specified one (Section D). |

Status: open (each note), for Claude's independent check. Record IDs the draft's section 12 names: SH-57, FP-41, LC-05, SB-44, XF-60, LC-12, LC-13, SB-45, LC-02, GT-51, RQ-06, XF-09, LC-24, GT-22, LC-08, LC-18, GT-25, LC-07, LC-16, LC-04, LC-06. RESOLUTION items naming one of them: 3.5, 3.6, 4 (FP-41), 4 (SB-44), 4 (SB-45), 4 (XF-60), 4 (GT-51), 4 (SH-57), 4 (LC-25), 5.2, 5.3, 5.6, 5.8, 5.9, 7.2, 7.3, 8.3, 8.5, 8.6, 9.1, 9.2.

### 15.2 Claude's independent check

Claude's independent check: not yet made (after Round 10).

### 15.3 Points for ChatGPT's review

Carried from the RESOLUTION (questions Q2, Q3, Q5 and Q6 and ChatGPT's answers of 16-Dec-2026, RESOLUTION section 14), for the step-7 review; nothing is decided here:

| # | Point | Where in this AUDIT | As the RESOLUTION states it |
|---|---|---|---|
| 1 | LC-25 adopted as an AU7 cross-part record, explicitly flagged (Q3) | 11.3 LC-25; 1.8 | ISSUE; reach at the committed configuration NOT ESTABLISHED; no severity word; KNOWN DEFECT considered, not given; GT-22 carries a pointer to it (RESOLUTION 4, 5.9; Q3 answered YES "with every qualification") |
| 2 | GT-51's scope reading of Y4 stated as INTERPRETATION, the other reading named (Q5) | 9.3 GT-51; 1.8 | Y4 read as governing the adoption prepass, as INTERPRETATION; the other reading (Y4 written for the monitor's reconcile only) kept (RESOLUTION 5.2; Q5 answered YES) |
| 3 | GT-18 stays contested (Q2) | 9.3 GT-18; 1.8 | "ISSUE; KNOWN DEFECT contested; none given"; the wave-7 triage weighed, not admitted as decisive intent; the reconciler chain of REV1 (RESOLUTION 3.3; Q2 answered YES) |
| 4 | Round 10 re-verification (Q6) | 15.2; section 14 | Round 10 re-verifies every corrected record and every corrected slice-line reference against 970aabf, item by item, not by sample (RESOLUTION 1.3; Q6 answered YES, conditionally) |

### 15.4 The assembler's list of conflicts and open points

Every marker "(CONFLICT, to be resolved at Claude's independent check, section 15.2)" or "(POINT FOR CLAUDE, to be resolved at Claude's independent check, section 15.2)" in the text has a row here and a CONFLICT row in the ledger; none is resolved by the assembler. The AUDIT holds no CONFLICT marker; it holds the POINT FOR CLAUDE markers of rows 1 to 4. Rows 5 onward are open points and deviations of the assembly.

| # | Kind | Subject | Places | The readings in short | Status |
|---|---|---|---|---|---|
| 1 | POINT FOR CLAUDE | XF-60's "latent" basis under RESOLUTION 7.2 | 8.3 XF-60, Severity or impact; ledger AU4 XF-60 (proposal) and RES 7.2 | 7.2: the latent basis of the SEM records whose case needs an open trade is the switch alone, the strategy-set clause not upheld. The adopted XF-60 wording also names a quote value not established. The assembler dropped the strategy-set clause and kept the quote clause as a separate input condition; whether 7.2 also removes it needs a judgement | open |
| 2 | POINT FOR CLAUDE | GT-03's "Depends on" kind (rule 8.1) | 9.3 GT-03; 12.2 (b); ledger AU5 GT-03 and RES 8.1, 9.1 | Rule 8.1 asks the field to say whether the result turns on P7-S129 or the record audits facts it names; RESOLUTION 9.1 lists GT-03 under P7-S129 without saying which; the AU5 check (G point 2, F.6) reads the whole record as auditing P7-S129's facts. Carried as the writer wrote it | open |
| 3 | POINT FOR CLAUDE | Nine further "Depends on" fields not in rule 8.1's words | 12.2 (b): FP-02, RQ-27, RQ-29, XF-18, XF-32, XF-48, LC-03, LC-07, LC-11; ledger RES 8.1 | The words name a part or route (RQ-29, XF-32, XF-48, LC-03, LC-11) or no kind (FP-02, RQ-27, XF-18, LC-07); RESOLUTION 9.1 lists the records without the kind; reading a part named in other words as rule 8.1's clause form needs a judgement. Carried as written; none dropped | open |
| 4 | POINT FOR CLAUDE (method) | AU7's draft headings 2.6.1 to 2.6.5 written "2.6 (1)" to "2.6 (5)" | 11.2.6 tables (five NOTE operations AU7-OP-068 to AU7-OP-072); ledger RES 6 (AU7) | Step C of the method would give five four-part heading numbers, which the backup's identifier scan reads as IPv4 addresses (backup FAIL at 12:07 IST); each heading carries the draft number in words and the marker; text references to "2.6.1" to "2.6.5" mean those tables | open |
| 5 | Open point (method) | MOVE operations whose "new" is empty | AU1-OP-023 (FP-36), AU3-OP-001 (SB-02), AU4-OP-001 (XF-20), AU6-OP-016 (SH-28) | The method asks every MOVE's "new" to carry a marker; each MOVE removes the record from its old place (empty "new") and its paired ADD at the new place carries "(result changed at check: ...; RESOLUTION 2.n)" | open |
| 6 | Open point (coverage) | G-98 has no part | 2.8 G-98 | The manifest's total line (1110 statements, STUDY section 20) names no part; carried as "not a part item", the total not recounted by the assembler | open |
| 7 | Open point (method) | Section 2's disposition cells are shortened quotes | 2.2 to 2.9 | Each cell quotes the first cell of the part's row that carries a disposition or outcome word, cut at 360 characters with "…"; where a part's row holds an unescaped "|" inside code (for example A-015) the quoted cell ends there; the record IDs are taken from the whole row, and the full row is in the part section named | open |
| 8 | Open point (method) | Quoted material outside the part sections | 13, 15.1 | The drafts' sections 11 and 12 and the checks' rows on them are quoted, not carried by operations (operations apply to draft sections 1 to 9 only); in them working references are put in plain words and local IDs mapped to IS numbers by script, counted at the end of 13.2 | open |
| 9 | Open point | The drafts' scope notes are not each matched to a RESOLUTION item | 15.1 | Each note's status is "open"; the RESOLUTION items naming the same record IDs are listed beside each part by script; which item, if any, decides a note needs a judgement | open |
| 10 | Deviation (process) | A-1: one shell command began with an empty `python3 -` (python from standard input), about 10:38 IST | assembler's progress log; 1.11 (to be completed by Claude) | The permission system refused the command before it ran; no python ran. Same slip as C-1, C-4, C-6 to C-8 | open |
| 11 | Deviation (process) | A-2 and A-3: a read-only inspection command piped through rev hung and was stopped by its task id (10:42 and 11:21 IST) | assembler's progress log | Nothing written by the assembler outside ASSEMBLY/; for A-3 the harness kept the command's output in its own task folder under /tmp, not written by the command | open |
| 12 | Deviation (process) | A-4: a shell command carrying an empty `python3 -` placeholder was refused, about 12:12 IST | assembler's progress log | Nothing ran; the command's file writes did not happen | open |
| 13 | Deviation (process) | Six context compactions, each followed by a stop, a backup and a controlled resume with every pin and check (i) to (v) repeated | assembler's progress and start logs (10:45, 11:08, 11:29, 11:51, 12:14 and 12:41 IST; resumes 10:49, 11:13, 11:34, 11:56, 12:18 and 12:46 IST) | No AUDIT text was written from a reconstructed context; work after the last save was redone or kept only as tools (as logged). At the 12:41 IST compaction the header and section 1 fragments were saved but not inserted; after the 12:46 IST resume they were checked against their sources, corrected and inserted by script | open |
| 14 | Deviation (process) | Two backups failed on the identifier scan, both in the assembler's own files, and were rerun after the fix | assembler's progress log (11:03 and 12:07 IST) | 11:03: a JSON escape before the baseline commit id in an operation (fixed in tools/opsbuild.py; earlier parts rebuilt byte-identical); 12:07: row 4 above | open |
| 15 | Deviation (process) | A-5: a shell command began with a stray `python3 -I -B -c` (no code given), about 12:35 IST | assembler's progress log | The permission system refused the whole command before it ran; no python ran and the rest of the command did not run. Same kind of slip as A-1 and A-4 | open |
| 16 | Open point (counts) | Section 14 against the RESOLUTION's expected counts | 14.7 | No difference: records 194/14/125 (333) by part as expected; KNOWN DEFECT given 0 and contested 5 as expected; slice lines 707 as RESOLUTION 1.1 (against the allocation files). The counts are the assembler's script's; Round 10 re-counts them | open |
| 17 | Open point (method) | Two local intent-source IDs that no source carries, mapped "retired" | intent-sources file 1.2 and section 6 (AU4-IS-069, AU6-IS-040); section 3 (column "Retired"); 8.9 and 10.9 (the drafts' rows "AU4-IS-069 \| not used" and "AU6-IS-040 \| not used") | Step B of the method maps to "retired" only the three IDs the RESOLUTION retires (AU1C-IS-010, AU2C-IS-011, AU2C-IS-015). The AU4 and AU6 writers left AU4-IS-069 and AU6-IS-040 unassigned (no source, no record cites them), so they have no IS number; the mapping table, which holds every local ID once, gives them "retired" and the text keeps them as written. Whether another word ("not used") is wanted needs a judgement | open |
