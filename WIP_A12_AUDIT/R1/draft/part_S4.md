## 4. Inherited items: the A12 side of the A01 to A11 handoffs

### 4.1 Method

- The STUDY's handoff ledger (evidence file `A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md`, HO) marks each inherited item A (the A12 side to be examined in this AUDIT), R (carried by its re-reading statements) or C (context; not examined further unless A12 code carries it) (HO-P03). This section gives every item marked A its A12-side disposition: the AUDIT record(s) that examine it and the result on the A12 side. Each item keeps its owner topic's classification and status as recorded; nothing here re-opens, answers or closes a prior topic's item, and an Open Issues Register entry stays as recorded (D-13).
- Wording of the result column: "ISSUE (record)" — the A12 side is an issue recorded in that record; "ISSUE, as <owner ID>, inherited" — the owner's record already states the A12 part; the A12 record named repeats the fact with the owner's ID, and the item is counted with its owner; "MATCH (record)" — the A12 side matches its sources; "no A12-side issue beyond the owner's record" — the A12 code was examined at the statements, lines or search listed and adds nothing to the owner topic's finding; "UNKNOWN" — runtime not established. Where the owner's record carries KNOWN DEFECT (provisional) for the same fact, the row says so; the label stays the owner's (section 4.7).
- Counts (step A1 of section 1.5, from the HO tables; a working script, not committed): section 4.2, 6 rows; section 4.4, 80 entries; section 4.5, 33 records; section 4.6, 29 entries; total 148, as HO-P03 states. Items marked R (70 + 18 + 2 + the seventh A11 row) and C (6 + 2 + 3) are carried as recorded (section 4.7).

### 4.2 The six A rows under "Owner topic A12" (A11 AUDIT 13.1; HO section 4)

| # | A11 row (short) | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | AU1, 5.5: the reconciler as backstop in OP comments; the post-restart fill with no rebuilt fill map | RC-S050, RC-S064, RC-S067, RC-S071 | EJ-11; AR-07; AR-20; AR-23; AR-28 | ISSUE (the restart route, EJ-11; the recovery that never runs, AR-23; a filled entry with no managed trade, AR-28; AR-07) |
| 2 | AU2, 6.5: the recovery's `needs_tgt_retry` flag; G5b's SL against a queued exit retry | RC-S017, RC-S023, RC-S026 to RC-S028, RC-S052 to RC-S057, RC-S064, RC-S065 | AR-23; AR-17; AR-18; AR-08; AR-30; AR-47 | ISSUE (the flag not reached, AR-23; G5b's gating, AR-17, AR-18; the closure value of an emergency fill, AR-08; orders without a row, AR-47); MATCH (stuck EXITING, AR-30) |
| 3 | AU3, 7.5: U-06's EOD rule; checks 8 and 9; `eod_cleanup` step 3 and `smart_tgt_state` | SN-S022, RC-S047 to RC-S050, RC-S062 | AR-15; AR-19; AR-21; EJ-04 | ISSUE (AR-15, AR-19, AR-21, EJ-04) |
| 4 | AU4, 8.5: stuck EXITING after a flatten whose fill closes no trade (XF-09); the remainder after a partial close | RC-S017, RC-S023, RC-S028, RC-S033, RC-S038 to RC-S040, EM-S041, INV-S022 | AR-30; AR-12; AR-11; AR-08; AR-07; EQ-11; EQ-17; EQ-26 | MATCH (stuck EXITING, AR-30); ISSUE (the other records; by item in the next table) |
| 5 | AU5, 9.5: the GTT monitor's call sites and cadence in ORC; the delivery exclusion and its SL | RC-S004, RC-S006, RC-S065, RC-S066 | AR-22; AR-17; AR-44; AR-51 | ISSUE (AR-22, AR-17; the start-up CNC check, AR-44, with a MATCH part; the adoption pass whose failure is only logged, as A11 GT-51, inherited) |
| 6 | AU6, 10.5: the reconciler's publishes after a failed financials write; EOD's write-ahead row | RC-S018, EM-S041, EM-S064 | AR-06; EQ-39; EQ-04; EQ-16; EQ-03 | ISSUE (AR-06, EQ-04; the publish at step 6, EQ-16; the recovery fire, EQ-03; the fallback for a failed write-ahead, EQ-39, KNOWN DEFECT (provisional) as A03 P-01, inherited); MATCH (the write-ahead row on the normal route, EQ-39) |

The A11 item IDs that these rows name, each with its A12 side (A11 AUDIT, section 13.1, "Owner topic A12"; the seventh A11 row included):

| A11 row | A11 item | A12 side | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | FP-06, FP-16, LC-05 | a filled entry that A11 no longer follows, with the reconciler named as backstop | AR-23; AR-28; EJ-11 | ISSUE: the adoption never runs at the committed wiring (AR-23); CHECK2 leaves the position without a stop (AR-28) |
| 1 | FP-10 | the comment "Mirrors order_reconciler._TERMINAL_ORDER_STATUSES" | AR-20 | ISSUE: the reconciler's set (ORC L108-115) leaves REJECTED out, so the sweep rewrites such rows (AR-20); the comment is A11's |
| 1 | FP-40 | the reconciler's STATE_UNKNOWN class for a timed-out placement | AR-15; AR-07 | MATCH with its docstring (ORC L2743-2751, L3111-3155): a timed-out emergency exit is not repeated and is alerted once. Its order has no row, so a fill is later classified as external (AR-07) |
| 2 | RQ-14 | EXITING also where no order was sent | AR-30 | MATCH: after 30 minutes the stuck-EXITING check closes a flat trade or returns a held one to OPEN; no protection until then |
| 2 | RQ-21 | the emergency fill stored with leg "EOD" | AR-08 | ISSUE: OWN_EOD covers these rows too |
| 2 | RQ-23, RQ-28, RQ-29 | broker orders with no local row; cancels whose failure nobody learns of | AR-47; AR-17 | ISSUE: no reconciler check looks for such an order; only G5b's live-stop test and CHECK2's protective-stop test read the broker's list for it (AR-47) |
| 2 | RQ-24, RQ-25, GT-08, LC-10 | the recovery's `needs_tgt_retry` flag, for a delivery trade too | AR-23 | not reachable at the committed wiring (lead 5 (a)) |
| 2 | RQ-27 | the exit-retry queue lost at a restart | AR-17; AR-37 | G5b then places the stop only (ISSUE as AR-17); no A12 code places the target again (AR-12 states the same after a partial close) |
| 2 | RQ-35, RQ-40 | the TGT and exit retry's own guards against a G5b stop | — | no A12-side issue: A11's guards read the same `orders` rows that G5b writes (AR-37) |
| 3 | SB-08 | CHECK8 as the watcher of a CO stop that drifted | AR-21 | ISSUE (latent) |
| 3 | SB-09 | the reconciler's own terminal markers | AR-19 | ISSUE (the markers are A04 CS-04's, inherited) |
| 3 | SB-13, SB-15 | `eod_cleanup` step 3 and the `smart_tgt_state` rows | EJ-04 | ISSUE |
| 3 | SB-28, SB-30 | CHECK9's guard counts a manager's MARKET 'EOD' row | AR-15; AR-18 | ISSUE: the guard also holds for a row that is PENDING for ever (AR-15) |
| 3 | SB-29 | closure of a trade after a manager's emergency exit | AR-08; AR-04 | ISSUE: CHECK1 is the closer; the closure value is AR-08, the price AR-04 |
| 4 | XF-03 | the managers' exits and the square-offs do not read each other | EQ-26; AR-18 | ISSUE: the residual sweep and the MIS passes test for no other exit that is still working (EQ-26) |
| 4 | XF-05 | a None or unusable positions answer read as flat | AM-16; EQ-29; AR-09 | ISSUE (latent): the same reading in A12's own code |
| 4 | XF-08, XF-48 | EOD's exits: tracked before their row; which code closes the trade | EQ-11; EQ-17; EJ-11 | ISSUE (EQ-11 latent); OIR A11-03 stays OPEN FOR RAMA |
| 4 | XF-09, LC-01, RQ-14 | a trade left EXITING | AR-30; AR-01 | MATCH (AR-30); the symbol key is AR-01 |
| 4 | XF-18, XF-19, XF-32, XF-61 | the backstop where A11 leaves a trade open or skips the capital release | AR-04; AR-06; AR-41; AR-42 | a trade still open is closed by CHECK1 (price: AR-04; release: AR-06). A release that A11 skipped is corrected by no A12 check: CHECK7 covers live reservations only (AR-41), and G3 only alerts beyond its tolerance (AR-42): ISSUE as AR-42 |
| 4 | XF-20, XF-27 | a partly filled exit leg; the remainder after a partial exit fill | AR-12; AR-10 | ISSUE: while the trade is open, CHECK4 reduces it and cancels both legs (AR-12); after the close the remainder is filed as the operator's (AR-10) |
| 4 | XF-24 | a SHORT's charges | AR-04; EJ-07 | ISSUE, as A04 CG-05, inherited |
| 4 | XF-30 | a reversed position left by a fill after the close | AR-11; AR-10; AR-47 | ISSUE: covered once a day by the over-sell cover, otherwise filed as the operator's |
| 4 | XF-31, XF-58, A11's IS-465 | the closure value of a rehydrated flatten row; OWN_KILL; the writer columns of the contract | AR-08; EJ-11 | ISSUE (minor) |
| 4 | XF-60 | re-protection after a raise inside a flatten | AR-30; AR-17 | MATCH (AR-30: back to OPEN after 30 minutes); the stop that G5b then places is AR-17 |
| 5 | GT-04, GT-18, GT-32 | a delivery trade without an ACTIVE `gtt_state` row; the start-up check | AR-22; AR-17; AR-44 | ISSUE: such a trade enters CHECK1, CHECK9 and G5b |
| 5 | GT-13, GT-45 | the monitor's external close and its "mirrors CHECK1" price | AR-04 | no A12-side issue beyond AR-04: CHECK1 does not select a trade that the monitor has closed |
| 5 | GT-36, GT-48 | the monitor's call sites and cadence in the reconciler | AR-34 | no A12-side issue: ORC L428-437, L663-690 call it at start and every 15 minutes in hours, as the monitor's text states |
| 5 | GT-51 | the adoption pass: result discarded, a failure logged only | AR-22; AR-51 | ISSUE, as A11 GT-51, inherited: ORC L691-707, L833; CHECK1 then runs without the adopted row (AR-22), and nobody is told (the pattern of AR-51) |
| 6 | SH-23 | exit price and reason that differ between the records | AR-04; AR-05; AR-06 | ISSUE |
| 6 | SH-31, SH-34, SH-55 | EOD's row and event as the shadow tracker reads them | EQ-04; EQ-05; EQ-16 | ISSUE: the row can stay IN_PROGRESS (EQ-04) or be replaced (EQ-05), and the event precedes the last two steps (EQ-16) |
| 7 | LC-09, LC-11, LC-25 | CHECK9's guard; CHECK4 and CHECK1 on A11 trades; an EXITING delivery trade | AR-15; EQ-17; AR-07; AR-12; AR-22 | ISSUE (leads 2 to 4; AR-22 for LC-25). Row 7 of the A11 table is marked R; its items are answered here for completeness |

### 4.3 The seven A11 leads and the fourteen handoff points

| Lead | Subject | AUDIT record(s) | A12-side result |
|---|---|---|---|
| 1 | XF-09: a trade left EXITING by an A11 flatten | AR-30; AR-01 | MATCH with SYSTEM_MAP's design (AR-30); the symbol-keyed test is AR-01 |
| 2 | LC-11: exits placed by A12 do not close the A11-side trade until CHECK1 (and the restart route, HO-P02) | EQ-17; AR-07; EJ-11 | ISSUE; the restart route re-proved on the A12 side (EJ-11), with its condition: only an order that is still OPEN at the first poll after the restart closes the trade through the order placer (A04 MO-09) |
| 3 | LC-11: CHECK4 leaves at most an SL | AR-12 | ISSUE |
| 4 | LC-09: CHECK9's guard counts only MARKET 'EOD' rows | AR-15 | ISSUE |
| 5 | A delivery trade reaching target-only placement through A12's writers | AR-23 ((a) not reachable at the committed wiring); AR-17, AR-22 ((b) the G5b path) | (a) not reachable; (b) ISSUE as a path; occurrence UNKNOWN (RC-U03) |
| 6 | OIR A11-03: who follows exits placed by A12 | EQ-17; EJ-11 | carried OPEN FOR RAMA; not resolved here (HO-P04) |
| 7 | A11-U-05: which handoffs occurred | EQ-22; AR-24; EJ-13 | UNKNOWN / NOT ESTABLISHED (HO-P04) |

| Point | A11 STUDY P7-S044 row (short) | AUDIT record(s) |
|---|---|---|
| 1 | ORC calls A11's GTT monitor | AR-22; AR-44 |
| 2 | The delivery exclusion by ACTIVE `gtt_state` rows | AR-22; AR-17 |
| 3 | CHECK1: claim, leg cancels, financials | AR-04; AR-05; AR-06; AR-07; AR-36 |
| 4 | Stuck EXITING | AR-30; AR-22 |
| 5 | CHECK4 | AR-12; AR-47 |
| 6 | G5b | AR-17; AR-18; AR-27; AR-37 |
| 7 | Duplicate exits | AR-19; AR-27; AR-49; AR-52 |
| 8 | CHECK9 | AR-15; AR-25; AR-40 |
| 9 | CHECK8 | AR-21 |
| 10 | In-flight entry recovery | AR-23 |
| 11 | EOD square-off | part EQ (section 6) |
| 12 | MIS auto-square-off | part AM (section 5) |
| 13 | Stale-order sweep | AR-20 |
| 14 | Closure classification | AR-07; AR-08; AR-38 |

The two UNKNOWN items of the handoff ledger:

| Item | Subject (short) | AUDIT record(s) | Result |
|---|---|---|---|
| HO-U01 | which inherited mechanisms acted on which days (A11-U-05 included) | AM-12; EQ-22; AR-24; EJ-13 | UNKNOWN / NOT ESTABLISHED (stays; every runtime part stays as its owner recorded it) |
| HO-U02 | whether the restart route of HO-S010 occurred | EJ-11; EJ-13 | UNKNOWN / NOT ESTABLISHED (occurrence; the route itself, with its condition, re-proved on the A12 side by static reading, EJ-11) |

### 4.4 The 80 A entries of the A01 to A10 owner rows (HO section 5)

| HO # | Item | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | A01 C11 | EM-S001, SN-S058, RC-S059 | AM-09; EJ-06; AR-42; AM-29 | ISSUE (stale timing texts, AM-09; EBR's fixed margin window, EJ-06; the reconciler's own 09:00-15:45 window, ORC L117-118: minor, as A01 C11, inherited, AR-42) |
| 2 | A01 C13 | RC-S003, EM-S065 | EQ-03; AM-04 | ISSUE (the recovery fire precedes the startup reconcile, EQ-03; a boot inside the MIS window can place MIS exits before the reconcile and the order monitor, AM-04) |
| 3 | A01 C14 | EM-S012, EM-S036, RC-S003 | — | no A12-side issue beyond the owner's record |
| 4 | A01 C15 | RC-S003, EM-S065 | EQ-03 | ISSUE (EQ-03) |
| 5 | A01 C16 | RC-S003, RC-S005 | AR-34; AR-02 | the flag is A01's; on the A12 side a failed startup reconcile ends in `reconcile_once`'s catch (AR-02) |
| 6 | A01 C19 | EM-S012, EM-S036, RC-S003 | — | no A12-side issue beyond the owner's record |
| 7 | A01 C23 | EM-S045, EM-S048 | EQ-34; EQ-13 | MATCH (EOD selects OPEN and PARTIAL intraday trades, EQ-34); a part-filled entry whose trade is still PENDING is neither selected nor cancelled (EQ-13) |
| 8 | A01 C23 (e) and (g) | EM-S045, EM-S048 | EQ-34; EQ-07 | MATCH on the A12 side: `fire_now` closes intraday trades only, as intended (EQ-34); the alert "Closing all positions" (MAIN L785-788) says more than that, and its text is A13's |
| 9 | A01 C35 | EM-S011, EM-S038 | EQ-30; AM-29 | MATCH (holiday skips); the MIS times and EOD's late branch (EOD L1825) do not follow a special session, which the configuration states as a known limitation (CFG L86-89): ISSUE (latent), as A01 C35, inherited (OIR A01-18) |
| 10 | A01 C41 | RC-S003 | AR-34 | no A12-side issue beyond the owner's record |
| 11 | A01 B-36 | EM-S038 | EQ-30 | no A12-side issue beyond the owner's record |
| 14 | A01 M-12 | EM-S041, RC-S043 | EQ-16; AR-13 | ISSUE (`EodSquareoffComplete` is published before the P&L reset and the resume, against the event's text: minor, EQ-16; CHECK5 publishes share quantities as a capital event, AR-13) |
| 15 | A01 M-16 | RC-S050, RC-S064 | AR-23 | ISSUE (the tag-correlating recovery is unwired) |
| 16 | A01 M-19 | EM-S008 | — | no A12-side issue beyond the owner's record |
| 17 | A01 M-20 | search of the 13 files | — | no A12-side issue beyond the owner's record (no A12 file constructs, raises or catches one of these classes) |
| 22 | A02 L-06 | EM-S001, EM-S008 | AM-09 | ISSUE (AM-09) |
| 25 | A02 F-11 | SN-S011, SN-S051 | — | no A12-side issue beyond the owner's record |
| 26 | A02 F-14 | SN-S002, SN-S010, SN-S040 | EJ-01; EJ-02 | ISSUE (the generic credentials of RPL and RP's fallback) |
| 29 | A02 K-12 | MIS L292; EOD L154 | AM-01 | ISSUE (latent), as A02 K-12, inherited: MIS truncates `limit_grace_sec` to a whole number, EOD keeps the fraction; at the file value (120) there is no difference, and MIS does not use the value (AM-01) |
| 32 | A03 D-09 | SN-S004 | EJ-09 | ISSUE (minor), as the owner's record (EJ-09; OIR A03-10) |
| 33 | A03 D-14 | EM-S041 | EQ-40 | no A12-side issue beyond the owner's record (OIR A03-44) |
| 36 | A03 H-10 | SN-S015, SN-S032, SN-S056 | EJ-02; EJ-05; EJ-06 | ISSUE (status lists in comments against the writers) |
| 38 | A03 H-17 | SN-S100 | — | no A12-side issue beyond the owner's record |
| 39 | A03 P-01 | EM-S041 | EQ-39 | ISSUE: after a failed write-ahead the fallback insert never runs, so the day has no row and a restart can fire again (EQ-39); KNOWN DEFECT (provisional) as A03 P-01, inherited. MATCH for the normal route |
| 41 | A03 P-06 | RC-S067, SN-S021, SN-S030, EM-S018 | AR-20; EJ-04; AM-15; EQ-27; EJ-05 | ISSUE (AR-20, EJ-04; the EOD and MIS cancel reads return EXPIRED legs as resting, which blocks a MIS exit: AM-15, EQ-27) |
| 42 | A03 P-08 | RC-S064 | AR-23 | ISSUE (AR-23; OIR A03-35) |
| 43 | A03 P-11 | RC-S011 to RC-S020, EM-S044, RC-S064 | AR-06; EQ-14; AR-23; EJ-12 | ISSUE (CHECK1, AR-06; EOD's cancel between commit and release, EQ-14; the recovery, AR-23; the backfill's receipt, EJ-12) |
| 44 | A03 P-28 | RC-S019 | AR-06 | ISSUE (AR-06) |
| 47 | A03 Q-14 | SN-S013, SN-S030 | EJ-05 | no A12-side issue beyond the owner's record |
| 51 | A03 R-02 | RC-S045 | AR-14 | ISSUE (AR-14) |
| 56 | A03 R-09 | RC-S067, SN-S021, SN-S030, SN-S053 | AR-20; EJ-04 | ISSUE (AR-20, EJ-04) |
| 62 | A03 U-22 | SN-S056, SN-S062 | EJ-06 | ISSUE (two separate upserts, EJ-06) |
| 68 | A04 CL-29 | SN-S010, SN-S040, SN-S052 | EJ-02 | no A12-side issue beyond the owner's record |
| 69 | A04 AU-01 | SN-S010 | — | no A12-side issue beyond the owner's record |
| 70 | A04 OA-08 | EM-S056, RC-S050 | AR-15; EQ-38 | ISSUE (a timed-out emergency close blocks the trade, AR-15) |
| 71 | A04 OA-14 | EM-S027, RC-S050 | AM-05 | ISSUE (MIS exits carry no trade identity, AM-05) |
| 74 | A04 RD-04 | RC-S008 | AR-02 | ISSUE (AR-02) |
| 75 | A04 RD-05 | EM-S049, EM-S060, EM-S018, RC-S008 | AR-09; AM-16; EQ-29 | ISSUE (latent): the reconciler (AR-09), the MIS checks (AM-16) and EOD's position filter (EQ-29) |
| 76 | A04 RD-06 | RC-S059 | AR-42 | MATCH in part (G3 skips 0.0 outside 09:00-15:45; the rest of G3 is AR-42) |
| 79 | A04 RD-09 | RC-S062 | AR-21 | ISSUE (latent), as A04 RD-09, inherited: CHECK8 converts a `trigger_price` that is present but None and is then skipped (AR-21) |
| 80 | A04 RD-12 | EM-S051, RC-S055 | EQ-08; AR-16; AR-17 | ISSUE (a 0.0 price sends EOD to MARKET, EQ-08, and G5b to its breach branch, AR-17; both without `market_protection`, AR-16) |
| 89 | A04 RL-06 | SN-S053 | — | no A12-side issue beyond the owner's record |
| 90 | A04 MO-09 | RC-S071 | AR-15; EJ-11 | ISSUE (AR-15, EJ-11); the owner's record is KNOWN DEFECT (provisional), inherited |
| 92 | A04 MO-13 | EM-S044, EM-S059, RC-S014, RC-S045 | EQ-13; AR-14; AR-28; AR-19; AM-08 | ISSUE (a part-filled entry whose cancel failed stays PENDING: EOD does not cancel it, EQ-13; CHECK6 does not read it, AR-14; CHECK2 only warns, AR-28; the failed-cancel texts, AR-19, latent; AM-08) |
| 93 | A04 MO-23 | — | EQ-16 | ISSUE (minor; EOD's unused state machine) |
| 95 | A04 PR-07 | EM-S056, RC-S050 | AR-03 | no A12-side issue beyond AR-03's stale text (CFG `force_intraday_only: false`) |
| 99 | A04 CG-05 | RC-S018, RC-S038 | AR-04; AR-12; EJ-07 | ISSUE, as A04 CG-05, inherited: CHECK1 and CHECK4 cost the close of a SHORT trade as a BUY and then a SELL (AR-04); the P&L comparison is EJ-07 (OIR A04-34) |
| 100 | A04 CG-06 | RC-S015, RC-S018 | — | no A12-side issue beyond the owner's record |
| 101 | A04 CG-07 | — | AR-12 | no A12-side issue beyond the owner's record (CHECK1 and CHECK4 call the fail-open helper) |
| 102 | A04 CG-08 | RC-S038, RC-S039 | AR-12 | ISSUE (AR-12; OIR A04-36) |
| 103 | A04 CG-12 | EM-S061 | EQ-10 | ISSUE (minor, latent) |
| 104 | A04 CG-15 | RC-S016 | AR-04; AR-12 | ISSUE on the A12 side (CHECK1's price basis, AR-04; CHECK4's full round trip per slice, AR-12); the owner's UNKNOWN on the estimated charges stays as recorded |
| 106 | A05 XC-04 | EM-S051, EM-S061 | EQ-10 | ISSUE (minor, latent) |
| 107 | A06 EV-04 | RC-S064 | AR-23 | ISSUE (AR-23) |
| 110 | A06 XA-01 | SN-S023 | EJ-36 | no A12-side issue beyond the owner's record |
| 117 | A08 FC-03 | search of the 13 files | — | no A12-side issue beyond the owner's record (no A12 file reads or clears the two caches) |
| 120 | A08 RT-08 | EM-S041 | EQ-46 | no A12-side issue beyond the owner's record |
| 121 | A08 RT-09 | EOD L349-356 | — | no A12-side issue beyond the owner's record (EOD calls the monitor's `clear_all`, logs its count and goes on after an exception) |
| 122 | A08 RT-14 | SN-S023 | EJ-36 | no A12-side issue beyond the owner's record |
| 125 | A09 PD-05 | EM-S061, RC-S036 | — | no A12-side issue beyond the owner's record |
| 126 | A09 PD-14 | EM-S049, EM-S051, RC-S055 | EQ-08; AR-17 | ISSUE (latent), as A09 PD-14, inherited: EOD reads a NaN price as no price and sends MARKET (EOD L1140-1142, L1277); G5b tests only for None, so NaN counts as a breached stop for a LONG and a SHORT trade alike (ORC L3266-3320; AR-17) |
| 129 | A09 FL-06 | RC-S064, RC-S045, EM-S044 | EQ-14; AR-14; AR-23 | ISSUE (a fill after EOD's or CHECK6's release ends in the fund manager's hard kill, EQ-14, AR-14; the unwired recovery, AR-23) |
| 131 | A09 FL-09 | RC-S019, RC-S046 | AR-06 | ISSUE (AR-06) |
| 133 | A09 FL-12 | EM-S044 | EQ-14 | ISSUE (an exception between the CANCELLED commit and the release leaves the reservation held, EQ-14) |
| 134 | A09 FL-13 | RC-S063 | AR-43 | ISSUE (latent), as A09 FL-13, inherited: the whole map is stamped fresh after a partial refresh (AR-43); MATCH for the refresh and the outage route |
| 135 | A09 FL-16 | RC-S011 to RC-S020 | AR-06 | ISSUE (AR-06) |
| 136 | A09 FL-19 | RC-S063 | AR-43 | ISSUE (latent), as A09 FL-19, inherited: a NaN price passes the refresh's guard (AR-43) |
| 140 | A09 LR-05 | RC-S061 | AR-41 | no A12-side issue beyond the owner's record (CHECK7 publishes one event per drifting reservation in each cycle, as its docstring states) |
| 141 | A09 LR-06 | RC-S038 | AR-12 | ISSUE (AR-12) |
| 142 | A09 LR-07 | SN-S054 | EJ-06 | ISSUE (EBR's double count, latent part) |
| 143 | A09 LR-08 | RC-S026 | AR-30 | no A12-side issue beyond the owner's record |
| 144 | A09 LR-09 | SN-S053 | EJ-06 | ISSUE (EBR takes the last row's `balance_after` as the capital total, EJ-06, point (v)) |
| 146 | A09 LR-17 | RC-S059, RC-S066, RC-S013 | AR-42; AR-22; AR-44 | ISSUE (G3's tolerance, AR-42; CHECK1 as the closer of a carried trade, AR-22; the start-up check, AR-44, with a MATCH part) |
| 148 | A09 GA-02 | interface (`updated_at` in A12's status writes) | — | UNKNOWN as recorded; the A12 side is only the time stamp of its status writes |
| 150 | A10 AS-02 | RC-S064 | AR-23 | ISSUE (a trade left PENDING by such an exception is resolved by no A12 code, AR-23) |
| 151 | A10 AS-07 | RC-S064 | AR-23 | ISSUE (AR-23) |
| 152 | A10 AS-08 | RC-S014, RC-S039 | AR-47 | ISSUE (the reconciler is no backstop for a failed cancel, AR-47); part (i) of the owner's record is KNOWN DEFECT (provisional), inherited |
| 153 | A10 AL-01 | RC-S064, RC-S071 | AR-23; AR-28; EJ-11 | ISSUE (after a restart nothing adopts a filled entry, AR-23; CHECK2 files or only warns, AR-28; the restart route of exits, EJ-11) |
| 154 | A10 AL-02 | RC-S045 | AR-28; AR-14 | ISSUE (a FAILED trade whose order fills later is filed as the operator's, AR-28; CHECK6 reads PENDING_FILL only, AR-14) |
| 155 | A10 AL-03 | EM-S044, EM-S045, RC-S045 | EQ-13; AR-14; AR-28 | ISSUE (the trade stays PENDING with a held reservation: not cancelled by EOD, EQ-13; not read by CHECK6, AR-14; CHECK2 only warns, AR-28) |

### 4.5 The 33 A records whose Owner text names A12 (HO section 6)

| HO # | Item | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 3 | A02 K-15 | EM-S032, EM-S033, SN-S033, SN-S051 | AM-02 | no A12-side issue beyond the owner's record; MIS's broken call is AM-02 |
| 4 | A02 K-32 | SN-S010, SN-S040, SN-S052 | EJ-02 | no A12-side issue beyond the owner's record |
| 5 | A03 H-04 | SN-S022, SN-S023 | EJ-04 | ISSUE (EJ-04; OIR A03-16) |
| 6 | A03 H-09 | RC-S013, RC-S038 | — | no A12-side issue beyond the owner's record |
| 7 | A03 H-11 | SN-S013, SN-S024 | EJ-04 | ISSUE (EC's `localtime`, EJ-04); KNOWN DEFECT (provisional) as A03 U-07, inherited |
| 10 | A03 P-09 | RC-S015, RC-S019 | AR-06; EJ-06 | ISSUE (unknown product, AR-06; double count, EJ-06) |
| 11 | A03 P-10 | RC-S013 | AR-06 | ISSUE (minor), as A03 P-10, inherited: CHECK1 writes "already in terminal status" for every refused claim, also for a trade that is not terminal (AR-06) |
| 12 | A03 Q-03 | EM-S064, RC-S064 | AR-23; EQ-43 | ISSUE (minor), as A03 Q-03, inherited: no code writes the RECOVERY event that the schema comment gives to the reconciler (AR-23); MATCH for EOD_SKIPPED_LATE (EQ-43) |
| 13 | A03 Q-09 | RC-S047, RC-S048 | AR-15 | no A12-side issue beyond the owner's record |
| 14 | A03 Q-22 | SN-S056, SN-S059 | EJ-06 | ISSUE ("VARIANCE" and the P&L row, EJ-06; OIR A03-37) |
| 15 | A03 R-01 | RC-S013, RC-S038, EM-S062, SN-S021 | AR-14; AR-20; EJ-04 | ISSUE (raw status writes) |
| 16 | A03 R-12 | EM-S063 | EQ-15 | ISSUE (latent), as A03 R-12, inherited: `DATE(ts)` gives the UTC date (EQ-15) |
| 20 | A03 U-09 | SN-S023 | EJ-36 | ISSUE, as A03 U-09, inherited (the retention value and any `--date` are accepted, EJ-36) |
| 22 | A03 U-17 | SN-S004 | EJ-09 | ISSUE (minor), as the owner's record (EJ-09) |
| 23 | A03 U-18 | SN-S004 | EJ-09 | ISSUE (minor), as the owner's record (EJ-09) |
| 25 | A03 G-23 | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record |
| 26 | A03 G-29 | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record (BF writes one backup beside the database per committed run, BF L134, with no clean-up; A03's UNKNOWN stays as recorded; OIR A03-46) |
| 29 | A04 CS-03 | RC-S005, RC-S008, RC-S010, EM-S017 | AR-02 | ISSUE (AR-02) |
| 32 | A04 PR-08 | RC-S036, RC-S050 | AR-11 | ISSUE (latent) |
| 33 | A04 PR-14 | EM-S053, EM-S054 | EQ-12 | ISSUE (minor, latent) |
| 35 | A08 RT-21 | EM-S041 | EQ-22 | UNKNOWN |
| 36 | A09 PD-04 | RC-S055 | AR-17 | no A12-side issue beyond the owner's record (G5b calls the helper) |
| 37 | A09 RE-11 | RC-S044, RC-S064 | AR-14; AR-23 | ISSUE (AR-14, AR-23) |
| 39 | A09 LR-02 | RC-S059 | AR-42 | MATCH in part (the rest of G3 is AR-42) |
| 42 | A11 RQ-50 | RC-S011, RC-S026 | AR-30 | MATCH on the A12 side (stuck EXITING resolves the trade) |
| 43 | A11 XF-38 | — | AR-24 | UNKNOWN |
| 44 | A11 GT-06 | RC-S005, RC-S070 | AR-18 | ISSUE (AR-18) |
| 46 | A11 GT-17 | RC-S017, RC-S024, INV-S022 | AR-08 | ISSUE (minor) |
| 48 | A11 GT-25 | RC-S006, RC-S008 | AR-02 | ISSUE (AR-02) |
| 50 | A11 LC-02 | RC-S052 to RC-S056, RC-S070 | AR-18 | ISSUE (AR-18) |
| 51 | A11 LC-03 | RC-S030 to RC-S034 | AR-10; AR-14 | ISSUE (AR-10, AR-14) |
| 52 | A11 LC-06 | MAIN L1761-1776 | — | no A12-side issue beyond the owner's record (the reconciler is stopped before the order monitor, as LC-06 states) |
| 53 | A11 LC-08 | — | AR-21 | ISSUE (latent) |

### 4.6 The 29 A entries of the Open Issues Register with Owner A12 (HO section 7)

Each entry stays as recorded; its history question is not answered here.

| HO # | Entry (AUDIT item) | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | A01-13 (C23) | EM-S007, EM-S045, EM-S048 | EQ-34; EQ-13 | MATCH (selection of OPEN and PARTIAL trades); ISSUE (a part-filled entry whose trade is still PENDING, EQ-13) |
| 2 | A01-18 (C35) | EM-S007, EM-S038 | EQ-30; AM-29 | MATCH (holiday skips); ISSUE (latent), as A01 C35, inherited: the MIS times do not follow a special session |
| 3 | A01-19 (C41) | RC-S003 | AR-34 | no A12-side issue beyond the owner's record |
| 4 | A02-11 (K-07, SL offset) | RC-S055 | AR-17 | G5b uses the fixed limit offset through `calc_sl_limit_price`; no further A12-side issue |
| 5 | A03-06 (P-04) | RC-S018 | AR-06 | ISSUE (AR-06) |
| 6 | A03-10 (D-09) | SN-S004 | EJ-09 | ISSUE (minor), as the owner's record (EJ-09) |
| 8 | A03-16 (H-04) | SN-S022, SN-S023 | EJ-04 | ISSUE (EJ-04) |
| 9 | A03-17 (H-06, H-07, H-08, H-10) | SN-S014, SN-S032, SN-S042, SN-S056 | EJ-01; EJ-02; EJ-05; EJ-06 | ISSUE (status lists) |
| 11 | A03-21 (H-33) | EM-S041, EM-S064 | EQ-39 | MATCH on the A12 side (the write-ahead row on the normal route) |
| 12 | A03-22 (P-01) | EM-S041 | EQ-39 | ISSUE (EQ-39); KNOWN DEFECT (provisional) as A03 P-01, inherited |
| 13 | A03-28 (P-03) | RC-S017 | AR-05; AR-08 | ISSUE (minor) |
| 14 | A03-29 (P-03, derived part) | RC-S017 | AR-05 | ISSUE (minor) |
| 15 | A03-30 (R-02) | RC-S045, EM-S044, EM-S062 | EQ-14; AR-14 | ISSUE (EOD's CANCELLED writes, EQ-14; CHECK6's FAILED write, AR-14) |
| 16 | A03-31 (R-03) | SN-S021, RC-S067, EM-S043 | EQ-33; AR-20; EJ-04 | ISSUE, as A03 R-03, inherited: EOD writes CANCELLED on the legs by order ID only (EQ-33); the sweep (AR-20); the clean-up (EJ-04) |
| 17 | A03-34 (P-06, R-09, P-36) | RC-S014, RC-S067, SN-S021, SN-S030, EM-S018 | AR-19; AR-20; AM-15; EQ-27; EJ-04; EJ-05 | ISSUE (the status sets; EXPIRED legs read as resting, AM-15, EQ-27) |
| 18 | A03-35 (P-08) | RC-S064 | AR-23 | ISSUE (AR-23) |
| 20 | A03-37 (Q-22, P-21) | SN-S056 | EJ-06 | ISSUE (EJ-06) |
| 21 | A03-39 (H-07, Q-05) | SN-S042, SN-S056 | EJ-01; EJ-06 | ISSUE ("VARIANCE" outside the schema list) |
| 23 | A03-44 (D-14) | EM-S041 | EQ-40 | no A12-side issue beyond the owner's record |
| 24 | A03-46 (G-29) | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record (as A03 G-29, section 4.4); the entry stays as recorded |
| 25 | A04-16 (OA-08) | RC-S050, RC-S064 | AR-15; AR-23 | ISSUE (AR-15, AR-23) |
| 26 | A04-17 (OA-16, OA-15) | EM-S027, EM-S056, SN-S090, SN-S091 | AM-26; EQ-08; AR-16 | MATCH (MIS's protected MARKET, AM-26); ISSUE (EQ-08, AR-16); question Q-03 |
| 27 | A04-19 (RD-07) | RC-S044, SN-S053 | AR-14; AR-25; EJ-06 | ISSUE (AR-14, AR-25, EJ-06) |
| 28 | A04-20 (RD-05, RD-06) | EM-S049, EM-S018, RC-S008, RC-S059 | AR-09; AM-16; EQ-29; AR-42 | ISSUE (latent; AR-09, AM-16, EQ-29); MATCH in part (AR-42) |
| 29 | A04-25 (MO-13) | EM-S024, RC-S014 | AM-08; AR-19 | ISSUE (AM-08, AR-19) |
| 30 | A04-28 (RL-06) | SN-S012, SN-S041, SN-S053 | — | no A12-side issue beyond the owner's record |
| 31 | A04-34 (CG-05) | RC-S018 | AR-04; EJ-07 | ISSUE, as A04 CG-05, inherited (AR-04); the P&L comparison is EJ-07 |
| 32 | A04-36 (CG-08) | RC-S038 | AR-12 | ISSUE (AR-12) |
| 33 | A04-37 (PR-05) | RC-S015 | AR-01 | ISSUE (latent; M25 RC19 names `product_resolver.intent_for`, the code uses a literal map) |

### 4.7 Items carried without a new disposition

- Items marked R (HO sections 4 to 7: 1 + 70 + 18 + 2) are carried into this AUDIT by their re-reading statements, which the part records cite where they bear on an A12 record; their classification stays the owner topic's.
- Items marked C (6 + 2 + 3) are context; no A12 code found in parts AM, EQ, AR or EJ carries them further.
- KNOWN DEFECT labels of owner topics: five inherited items carry KNOWN DEFECT (provisional) in their owner's AUDIT: A03 P-01 (row 39; EQ-39), A03 E-09 (the blocklist's effect count, R; AM-11), A03 U-07 (the clean-up's time stamp; EJ-04), A04 MO-09 (row 90; EJ-11) and A10 AS-08, part (i) (row 152). The labels stay as recorded and are counted with their owners, not in section 14.
- Items whose first owner is A12 and which are marked R are named by their ID in the A12 record that covers them: A03 R-03 (EQ-27, EQ-33), R-05 (EQ-11), R-06 (EQ-12), R-07 (AR-14), U-04, U-06 and U-07 (EJ-04), U-08 (EJ-36), U-20 and U-21 (EJ-12), U-23 (EJ-02), E-09 (AM-11), A04 CS-02 (AR-02) and CS-04 (AR-19), A09 FL-13 (AR-43).
- The 19 Open Issues Register entries that mention A12 only in other fields (HO section 7, second table; D-62) stay as recorded.
