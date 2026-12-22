## 4. Inherited items: the A12 side of the A01 to A11 handoffs

### 4.1 Method

- The STUDY's handoff ledger (evidence file `A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md`, HO) marks each inherited item A (the A12 side to be examined in this AUDIT), R (carried by its re-reading statements) or C (context; not examined further unless A12 code carries it) (HO-P03). This section gives every item marked A its A12-side disposition: the AUDIT record(s) that examine it and the result on the A12 side. Each item keeps its owner topic's classification and status as recorded; nothing here re-opens, answers or closes a prior topic's item, and an Open Issues Register entry stays as recorded (D-13).
- Wording of the result column: "ISSUE (record)" — the A12 side is an issue recorded in that record; "MATCH (record)" — the A12 side matches its sources; "no A12-side issue beyond the owner's record" — the A12 code was examined at the statements listed and adds nothing to the owner topic's finding; "UNKNOWN" — runtime not established.
- Counts (step A1 of section 1.5, from the HO tables; a working script, not committed): section 4.2, 6 rows; section 4.4, 80 entries; section 4.5, 33 records; section 4.6, 29 entries; total 148, as HO-P03 states. Items marked R (70 + 18 + 2 + the seventh A11 row) and C (6 + 2 + 3) are carried as recorded (section 4.7).

### 4.2 The six A rows under "Owner topic A12" (A11 AUDIT 13.1; HO section 4)

| # | A11 row (short) | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | AU1, 5.5: the reconciler as backstop in OP comments; the post-restart fill with no rebuilt fill map | RC-S050, RC-S064, RC-S067, RC-S071 | EJ-11; AR-07 | ISSUE (EJ-11: the restart route; AR-07) |
| 2 | AU2, 6.5: the recovery's `needs_tgt_retry` flag; G5b's SL against a queued exit retry | RC-S017, RC-S023, RC-S026 to RC-S028, RC-S052 to RC-S057, RC-S064, RC-S065 | AR-23; AR-17; AR-18 | ISSUE (the flag not reached, AR-23; G5b's gating, AR-17, AR-18) |
| 3 | AU3, 7.5: U-06's EOD rule; checks 8 and 9; `eod_cleanup` step 3 and `smart_tgt_state` | SN-S022, RC-S047 to RC-S050, RC-S062 | AR-15; AR-21; EJ-04 | ISSUE (AR-15, AR-21, EJ-04) |
| 4 | AU4, 8.5: stuck EXITING after a flatten whose fill closes no trade (XF-09); the remainder after a partial close | RC-S017, RC-S023, RC-S028, RC-S033, RC-S038 to RC-S040, EM-S041, INV-S022 | AR-30; AR-12; AR-11; AR-07 | MATCH (stuck EXITING, AR-30); ISSUE (AR-12, AR-11, AR-07) |
| 5 | AU5, 9.5: the GTT monitor's call sites and cadence in ORC; the delivery exclusion and its SL | RC-S004, RC-S006, RC-S065, RC-S066 | AR-22; AR-17; AR-44 | ISSUE (AR-22, AR-17); MATCH (the start-up CNC check, AR-44) |
| 6 | AU6, 10.5: the reconciler's publishes after a failed financials write; EOD's write-ahead row | RC-S018, EM-S041, EM-S064 | AR-06; EQ-39; EQ-04 | ISSUE (AR-06, EQ-04); MATCH (the write-ahead row, EQ-39) |

### 4.3 The seven A11 leads and the fourteen handoff points

| Lead | Subject | AUDIT record(s) | A12-side result |
|---|---|---|---|
| 1 | XF-09: a trade left EXITING by an A11 flatten | AR-30; AR-01 | MATCH with SYSTEM_MAP's design (AR-30); the symbol-keyed test is AR-01 |
| 2 | LC-11: exits placed by A12 do not close the A11-side trade until CHECK1 (and the restart route, HO-P02) | EQ-17; AR-07; EJ-11 | ISSUE; the restart route re-proved on the A12 side (EJ-11) |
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
| 4 | Stuck EXITING | AR-30 |
| 5 | CHECK4 | AR-12 |
| 6 | G5b | AR-17; AR-37 |
| 7 | Duplicate exits | AR-19 |
| 8 | CHECK9 | AR-15; AR-40 |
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
| HO-U02 | whether the restart route of HO-S010 occurred | EJ-11; EJ-13 | UNKNOWN / NOT ESTABLISHED (occurrence; the route itself re-proved on the A12 side by static reading, EJ-11) |

### 4.4 The 80 A entries of the A01 to A10 owner rows (HO section 5)

| HO # | Item | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | A01 C11 | EM-S001, SN-S058 | AM-09; EJ-06; AM-29 | ISSUE (stale timing texts, AM-09; EBR's fixed margin window, EJ-06) |
| 2 | A01 C13 | RC-S003, EM-S065 | EQ-03 | ISSUE (the recovery fire precedes the startup reconcile) |
| 3 | A01 C14 | EM-S012, EM-S036, RC-S003 | — | no A12-side issue beyond the owner's record |
| 4 | A01 C15 | RC-S003, EM-S065 | EQ-03 | ISSUE (EQ-03) |
| 5 | A01 C16 | RC-S003, RC-S005 | AR-34; AR-02 | the flag is A01's; on the A12 side a failed startup reconcile ends in `reconcile_once`'s catch (AR-02) |
| 6 | A01 C19 | EM-S012, EM-S036, RC-S003 | — | no A12-side issue beyond the owner's record |
| 7 | A01 C23 | EM-S045, EM-S048 | EQ-34; EQ-13 | MATCH (EOD selects OPEN and PARTIAL intraday trades); PARTIAL remainders are EQ-13 |
| 8 | A01 C23 (e) and (g) | EM-S045, EM-S048 | EQ-34; EQ-13 | as row 7 |
| 9 | A01 C35 | EM-S038 | EQ-30; AM-29 | MATCH (holiday skips); special sessions stay A01's (OIR A01-18) |
| 10 | A01 C41 | RC-S003 | AR-34 | no A12-side issue beyond the owner's record |
| 11 | A01 B-36 | EM-S038 | EQ-30 | no A12-side issue beyond the owner's record |
| 14 | A01 M-12 | RC-S043, EM-S041 | AR-13 | ISSUE (CHECK5 publishes quantities as a capital event) |
| 15 | A01 M-16 | RC-S050, RC-S064 | AR-23 | ISSUE (the tag-correlating recovery is unwired) |
| 16 | A01 M-19 | EM-S008 | — | no A12-side issue beyond the owner's record |
| 17 | A01 M-20 | — | — | no A12-side issue beyond the owner's record |
| 22 | A02 L-06 | EM-S001, EM-S008 | AM-09 | ISSUE (AM-09) |
| 25 | A02 F-11 | SN-S011, SN-S051 | — | no A12-side issue beyond the owner's record |
| 26 | A02 F-14 | SN-S002, SN-S010, SN-S040 | EJ-01; EJ-02 | ISSUE (the generic credentials of RPL and RP's fallback) |
| 29 | A02 K-12 | — | AR-30 | no A12-side issue beyond the owner's record (ORC's `or 30` fallback equals the committed value) |
| 32 | A03 D-09 | SN-S004 | EJ-02 | no A12-side issue beyond the owner's record (OIR A03-10) |
| 33 | A03 D-14 | EM-S041 | EQ-40 | no A12-side issue beyond the owner's record (OIR A03-44) |
| 36 | A03 H-10 | SN-S015, SN-S032, SN-S056 | EJ-02; EJ-05; EJ-06 | ISSUE (status lists in comments against the writers) |
| 38 | A03 H-17 | SN-S100 | — | no A12-side issue beyond the owner's record |
| 39 | A03 P-01 | EM-S041 | EQ-39 | MATCH on the A12 side; the missing-row signal stays A03's (OIR A03-22) |
| 41 | A03 P-06 | RC-S067, SN-S021, SN-S030 | AR-20; EJ-04; EJ-05 | ISSUE (AR-20, EJ-04) |
| 42 | A03 P-08 | RC-S064 | AR-23 | ISSUE (AR-23; OIR A03-35) |
| 43 | A03 P-11 | RC-S011 to RC-S020 | AR-06 | ISSUE (AR-06) |
| 44 | A03 P-28 | RC-S019 | AR-06 | ISSUE (AR-06) |
| 47 | A03 Q-14 | SN-S013, SN-S030 | EJ-05 | no A12-side issue beyond the owner's record |
| 51 | A03 R-02 | RC-S045 | AR-14 | ISSUE (AR-14) |
| 56 | A03 R-09 | RC-S067, SN-S021, SN-S030, SN-S053 | AR-20; EJ-04 | ISSUE (AR-20, EJ-04) |
| 62 | A03 U-22 | SN-S056, SN-S062 | EJ-06 | ISSUE (EJ-06) |
| 68 | A04 CL-29 | SN-S010, SN-S040, SN-S052 | EJ-02 | no A12-side issue beyond the owner's record |
| 69 | A04 AU-01 | SN-S010 | — | no A12-side issue beyond the owner's record |
| 70 | A04 OA-08 | EM-S056, RC-S050 | AR-15; EQ-38 | ISSUE (a timed-out emergency close blocks the trade, AR-15) |
| 71 | A04 OA-14 | EM-S027, RC-S050 | AM-05 | ISSUE (MIS exits carry no trade identity, AM-05) |
| 74 | A04 RD-04 | RC-S008 | AR-02 | ISSUE (AR-02) |
| 75 | A04 RD-05 | EM-S049, EM-S060 | AR-09; AR-22 | ISSUE (AR-09, latent; AR-22) |
| 76 | A04 RD-06 | RC-S059 | AR-42 | MATCH in part (G3 skips 0.0 outside 09:00-15:45) |
| 79 | A04 RD-09 | — | — | no A12-side issue beyond the owner's record |
| 80 | A04 RD-12 | EM-S051, RC-S055 | EQ-08; AR-16 | ISSUE (a 0.0 price sends EOD to MARKET and G5b to its breach branch) |
| 89 | A04 RL-06 | SN-S053 | — | no A12-side issue beyond the owner's record |
| 90 | A04 MO-09 | RC-S071 | AR-15; EJ-11 | ISSUE (AR-15, EJ-11) |
| 92 | A04 MO-13 | EM-S059, RC-S014 | AR-19; AM-08 | ISSUE (AR-19, latent; AM-08) |
| 93 | A04 MO-23 | — | EQ-16 | ISSUE (minor; EOD's unused state machine) |
| 95 | A04 PR-07 | EM-S056, RC-S050 | AR-03 | no A12-side issue beyond AR-03's stale text (CFG `force_intraday_only: false`) |
| 99 | A04 CG-05 | RC-S018, RC-S038 | EJ-07 | ISSUE (EJ-07; OIR A04-34) |
| 100 | A04 CG-06 | RC-S015, RC-S018 | — | no A12-side issue beyond the owner's record |
| 101 | A04 CG-07 | — | AR-12 | no A12-side issue beyond the owner's record (CHECK1 and CHECK4 call the fail-open helper) |
| 102 | A04 CG-08 | RC-S038, RC-S039 | AR-12 | ISSUE (AR-12; OIR A04-36) |
| 103 | A04 CG-12 | EM-S061 | EQ-10 | ISSUE (minor, latent) |
| 104 | A04 CG-15 | RC-S016 | AR-04; AR-12 | ISSUE on the A12 side (CHECK1's price basis, AR-04; CHECK4's full round trip per slice, AR-12); the owner's UNKNOWN on the estimated charges stays as recorded |
| 106 | A05 XC-04 | EM-S051, EM-S061 | EQ-10 | ISSUE (minor, latent) |
| 107 | A06 EV-04 | RC-S064 | AR-23 | ISSUE (AR-23) |
| 110 | A06 XA-01 | SN-S023 | EJ-36 | no A12-side issue beyond the owner's record |
| 117 | A08 FC-03 | — | — | no A12-side issue beyond the owner's record |
| 120 | A08 RT-08 | EM-S041 | EQ-40 | no A12-side issue beyond the owner's record |
| 121 | A08 RT-09 | — | — | no A12-side issue beyond the owner's record |
| 122 | A08 RT-14 | SN-S023 | EJ-36 | no A12-side issue beyond the owner's record |
| 125 | A09 PD-05 | EM-S061, RC-S036 | — | no A12-side issue beyond the owner's record |
| 126 | A09 PD-14 | — | — | no A12-side issue beyond the owner's record |
| 129 | A09 FL-06 | RC-S064 | AR-23 | ISSUE (AR-23) |
| 131 | A09 FL-09 | RC-S019, RC-S046 | AR-06 | ISSUE (AR-06) |
| 133 | A09 FL-12 | EM-S044 | EQ-14 | ISSUE (EQ-14) |
| 134 | A09 FL-13 | RC-S063 | AR-43 | MATCH on the A12 side |
| 135 | A09 FL-16 | RC-S011 to RC-S020 | AR-06 | ISSUE (AR-06) |
| 136 | A09 FL-19 | — | — | no A12-side issue beyond the owner's record |
| 140 | A09 LR-05 | — | — | no A12-side issue beyond the owner's record |
| 141 | A09 LR-06 | RC-S038 | AR-12 | ISSUE (AR-12) |
| 142 | A09 LR-07 | SN-S054 | EJ-06 | ISSUE (EBR's double count, latent part) |
| 143 | A09 LR-08 | RC-S026 | AR-30 | no A12-side issue beyond the owner's record |
| 144 | A09 LR-09 | — | — | no A12-side issue beyond the owner's record |
| 146 | A09 LR-17 | RC-S066 | AR-44 | MATCH on the A12 side (the start-up check is advisory) |
| 148 | A09 GA-02 | — | — | UNKNOWN as recorded |
| 150 | A10 AS-02 | — | — | no A12-side issue beyond the owner's record |
| 151 | A10 AS-07 | RC-S064 | AR-23 | ISSUE (AR-23) |
| 152 | A10 AS-08 | — | — | no A12-side issue beyond the owner's record |
| 153 | A10 AL-01 | RC-S071 | EQ-17; AR-07 | ISSUE (A12 exits close nothing in process; OIR A11-03 carried) |
| 154 | A10 AL-02 | RC-S045 | AR-14 | ISSUE (AR-14) |
| 155 | A10 AL-03 | EM-S045 | EQ-13 | ISSUE (EQ-13) |

### 4.5 The 33 A records whose Owner text names A12 (HO section 6)

| HO # | Item | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 3 | A02 K-15 | EM-S032, EM-S033, SN-S033, SN-S051 | AM-02 | no A12-side issue beyond the owner's record; MIS's broken call is AM-02 |
| 4 | A02 K-32 | SN-S010, SN-S040, SN-S052 | EJ-02 | no A12-side issue beyond the owner's record |
| 5 | A03 H-04 | SN-S022, SN-S023 | EJ-04 | ISSUE (EJ-04; OIR A03-16) |
| 6 | A03 H-09 | RC-S013, RC-S038 | — | no A12-side issue beyond the owner's record |
| 7 | A03 H-11 | SN-S013, SN-S024 | EJ-04 | ISSUE (minor: EC's `localtime`) |
| 10 | A03 P-09 | RC-S015, RC-S019 | AR-06; EJ-06 | ISSUE (unknown product, AR-06; double count, EJ-06) |
| 11 | A03 P-10 | RC-S013 | — | no A12-side issue beyond the owner's record |
| 12 | A03 Q-03 | EM-S064 | EQ-43 | MATCH on the A12 side |
| 13 | A03 Q-09 | RC-S047, RC-S048 | AR-15 | no A12-side issue beyond the owner's record |
| 14 | A03 Q-22 | SN-S056, SN-S059 | EJ-06 | no A12-side issue beyond the owner's record (OIR A03-37) |
| 15 | A03 R-01 | RC-S013, RC-S038, EM-S062, SN-S021 | AR-14; AR-20; EJ-04 | ISSUE (raw status writes) |
| 16 | A03 R-12 | EM-S063 | EQ-15 | no A12-side issue beyond the owner's record |
| 20 | A03 U-09 | SN-S023 | EJ-36 | no A12-side issue beyond the owner's record |
| 22 | A03 U-17 | SN-S004 | EJ-02 | no A12-side issue beyond the owner's record |
| 23 | A03 U-18 | SN-S004 | EJ-02 | no A12-side issue beyond the owner's record |
| 25 | A03 G-23 | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record |
| 26 | A03 G-29 | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record (BF writes one backup beside the database per committed run, BF L134, with no clean-up; A03's UNKNOWN stays as recorded; OIR A03-46) |
| 29 | A04 CS-03 | RC-S005, RC-S008, RC-S010, EM-S017 | AR-02 | ISSUE (AR-02) |
| 32 | A04 PR-08 | RC-S036, RC-S050 | AR-11 | ISSUE (latent) |
| 33 | A04 PR-14 | EM-S053, EM-S054 | EQ-12 | ISSUE (minor, latent) |
| 35 | A08 RT-21 | EM-S041 | EQ-22 | UNKNOWN |
| 36 | A09 PD-04 | RC-S055 | AR-17 | no A12-side issue beyond the owner's record (G5b calls the helper) |
| 37 | A09 RE-11 | RC-S044, RC-S064 | AR-14; AR-23 | ISSUE (AR-14, AR-23) |
| 39 | A09 LR-02 | RC-S059 | AR-42 | MATCH in part |
| 42 | A11 RQ-50 | RC-S011, RC-S026 | AR-30 | MATCH on the A12 side (stuck EXITING resolves the trade) |
| 43 | A11 XF-38 | — | AR-24 | UNKNOWN |
| 44 | A11 GT-06 | RC-S005, RC-S070 | AR-18 | ISSUE (AR-18) |
| 46 | A11 GT-17 | RC-S017, RC-S024, INV-S022 | AR-08 | ISSUE (minor) |
| 48 | A11 GT-25 | RC-S006, RC-S008 | AR-02 | ISSUE (AR-02) |
| 50 | A11 LC-02 | RC-S052 to RC-S056, RC-S070 | AR-18 | ISSUE (AR-18) |
| 51 | A11 LC-03 | RC-S030 to RC-S034 | AR-10; AR-14 | ISSUE (AR-10, AR-14) |
| 52 | A11 LC-06 | — | — | no A12-side issue beyond the owner's record |
| 53 | A11 LC-08 | — | AR-21 | ISSUE (latent) |

### 4.6 The 29 A entries of the Open Issues Register with Owner A12 (HO section 7)

Each entry stays as recorded; its history question is not answered here.

| HO # | Entry (AUDIT item) | A12 statements | AUDIT record(s) | A12-side result |
|---|---|---|---|---|
| 1 | A01-13 (C23) | EM-S007, EM-S045, EM-S048 | EQ-34; EQ-13 | MATCH (selection); ISSUE (PARTIAL remainders, EQ-13) |
| 2 | A01-18 (C35) | EM-S007, EM-S038 | EQ-30; AM-29 | MATCH (holiday skips) |
| 3 | A01-19 (C41) | RC-S003 | AR-34 | no A12-side issue beyond the owner's record |
| 4 | A02-11 (K-07, SL offset) | RC-S055 | AR-17 | G5b uses the fixed limit offset through `calc_sl_limit_price`; no further A12-side issue |
| 5 | A03-06 (P-04) | RC-S018 | AR-06 | ISSUE (AR-06) |
| 6 | A03-10 (D-09) | SN-S004 | EJ-02 | no A12-side issue beyond the owner's record |
| 8 | A03-16 (H-04) | SN-S022, SN-S023 | EJ-04 | ISSUE (EJ-04) |
| 9 | A03-17 (H-06, H-07, H-08, H-10) | SN-S014, SN-S032, SN-S042, SN-S056 | EJ-01; EJ-02; EJ-05; EJ-06 | ISSUE (status lists) |
| 11 | A03-21 (H-33) | EM-S041, EM-S064 | EQ-39 | MATCH on the A12 side |
| 12 | A03-22 (P-01) | EM-S041 | EQ-39 | MATCH on the A12 side |
| 13 | A03-28 (P-03) | RC-S017 | AR-05; AR-08 | ISSUE (minor) |
| 14 | A03-29 (P-03, derived part) | RC-S017 | AR-05 | ISSUE (minor) |
| 15 | A03-30 (R-02) | RC-S045, EM-S062 | AR-14; EQ-38 | ISSUE (AR-14); MATCH (EQ-38) |
| 16 | A03-31 (R-03) | SN-S021, RC-S067 | AR-20; EJ-04 | ISSUE (AR-20, EJ-04) |
| 17 | A03-34 (P-06, R-09, P-36) | RC-S014, RC-S067, SN-S021, SN-S030 | AR-19; AR-20; EJ-04; EJ-05 | ISSUE |
| 18 | A03-35 (P-08) | RC-S064 | AR-23 | ISSUE (AR-23) |
| 20 | A03-37 (Q-22, P-21) | SN-S056 | EJ-06 | ISSUE (EJ-06) |
| 21 | A03-39 (H-07, Q-05) | SN-S042, SN-S056 | EJ-01; EJ-06 | ISSUE ("VARIANCE" outside the schema list) |
| 23 | A03-44 (D-14) | EM-S041 | EQ-40 | no A12-side issue beyond the owner's record |
| 24 | A03-46 (G-29) | SN-S071 | EJ-12 | no A12-side issue beyond the owner's record (as A03 G-29, section 4.4); the entry stays as recorded |
| 25 | A04-16 (OA-08) | RC-S050, RC-S064 | AR-15; AR-23 | ISSUE (AR-15, AR-23) |
| 26 | A04-17 (OA-16, OA-15) | EM-S027, EM-S056, SN-S090, SN-S091 | AM-26; EQ-08; AR-16 | MATCH (MIS's protected MARKET, AM-26); ISSUE (EQ-08, AR-16); question Q-03 |
| 27 | A04-19 (RD-07) | RC-S044, SN-S053 | AR-14; EJ-06 | ISSUE (AR-14, EJ-06) |
| 28 | A04-20 (RD-05, RD-06) | EM-S049, RC-S059 | AR-09; AR-42 | ISSUE (AR-09, latent); MATCH in part (AR-42) |
| 29 | A04-25 (MO-13) | EM-S024, RC-S014 | AM-08; AR-19 | ISSUE (AM-08, AR-19) |
| 30 | A04-28 (RL-06) | SN-S012, SN-S041, SN-S053 | — | no A12-side issue beyond the owner's record |
| 31 | A04-34 (CG-05) | RC-S018 | EJ-07; AR-04 | ISSUE (EJ-07) |
| 32 | A04-36 (CG-08) | RC-S038 | AR-12 | ISSUE (AR-12) |
| 33 | A04-37 (PR-05) | RC-S015 | AR-01 | ISSUE (latent; M25 RC19 names `product_resolver.intent_for`, the code uses a literal map) |

### 4.7 Items carried without a new disposition

- Items marked R (HO sections 4 to 7: 1 + 70 + 18 + 2) are carried into this AUDIT by their re-reading statements, which the part records cite where they bear on an A12 record; their classification stays the owner topic's.
- Items marked C (6 + 2 + 3) are context; no A12 code found in parts AM, EQ, AR or EJ carries them further.
- The 19 Open Issues Register entries that mention A12 only in other fields (HO section 7, second table; D-62) stay as recorded.
