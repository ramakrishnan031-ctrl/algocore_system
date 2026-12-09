# A10 AUDIT ASSEMBLY CHECK

Checked files: AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md and AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md
(assembler's final build 20:18 IST, 09-Dec-2026). Checker: read-only; the assembly is not edited.

## A. Completeness
STATUS: DONE

Method: the checker's own scripts (`AUDIT_ASSEMBLY/checkwork/chk_a.py`, `chk_ids.py`; `python3 -I`, standard library; they read only
the AUDIT, the four drafts and the manifest). Every first cell of every table row in AUDIT sections 5.2, 6.2, 7.2 and 8.2.1 to 8.2.3
was normalised (both forms "A04 CS-10" and "CS-10 (A04)") and compared with the 204 manifest rows.

| Check | Result |
|---|---|
| Manifest rows | 204 (AE 52, AS 65, AL 55, AX 32; AP 40, U 24, INH 140) |
| Disposition rows found in the AUDIT | 204 (AE 52, AS 65, AL 55, AX 32); unparsed rows: none |
| Missing / disposed twice / extra / outside the allocated part | none / none / none / none |
| Record IDs defined in the drafts (headings and MATCH rows) | AE 31, AS 32, AL 20, AX 10 = 93 |
| Record IDs defined in the AUDIT | AE 32, AS 32, AL 20, AX 10 = 94; every draft ID present exactly once; the only ID not in a draft is AE-36 (from AE-M01). AS-32's second hit (L2191) is its listing in the section 9 table, not a second definition |
| Missed items | AE-M01 carried as the new record AE-36 (L897), marked "(added at check: AE-M01)", with the check's proposed result (ISSUE (latent)) and an OPEN POINT; AS-M01 carried as a handoff (section 6.5 L1442; section 10 L2218) and as an AS-01 source (L1178-1179), not counted; AL-M01 carried in AL-08 (L1771) and AL-20 (L1826); AL-M02 in AL-12 (L1818), section 7.5 rows A03 and A09 (L1835, L1837) and section 7.2.3 A09 RE-28 (L1651); AX-M01 in AX-01's cross-reference (L2056), section 8.5 row A12 (L2107) and the A04 CS-08 row (L1632, L456). Each is placed where its check said it belongs (AE check D; AS check D; AL check D table "Where it belongs"; AX check D "Fix to the draft") |
| Sections 2.2, 2.3, 2.4 (matrices) | 40, 24 and 140 rows, one per manifest item (re-counted with section I) |

Result: complete. No item omitted, duplicated or placed in the wrong part; every draft record ID present once; every missed item carried.
Whether AL-M01, AL-M02 and AX-M01 leave a finding uncounted is examined in section K, row 16.

## B. Corrections
STATUS: DONE

Method: every CORRECTED verdict, every addition and every NOT SUPPORTED part in the four checks (AE check A.1, A.2, C, D, E.1, E.2;
AS check A.1, A.2, C.1, C.2, D, E.3; AL check A.1, A.2.1 to A.2.8, A.3, C, D, E; AX check A.1 to A.4, C, D, E) was listed and looked
up in the AUDIT; every "(corrected at check" and "(added at check" marker in the AUDIT (126 markers) was listed by script and mapped
back to its check item; every quoted draft wording (60) was compared by script with the part's draft (`checkwork/chk_b.py`).

| Check | Verdicts and additions | Applied in the AUDIT |
|---|---|---|
| AE | 7 CORRECTED (AE-04, AE-05 (1) and (2), AE-06 (1) to (3), AE-07 label, AE-11 narrowing, AE-16 (1) to (4), AE-32 citation); LR-22 inline pointer; E.2 pointer fixes (AE-02 category and cross-reference); E.1 point 3 (WA-07, RT-19 into AE-05); additions to AE-02 (FIX-068 source) and AE-15 (IA26 L1218-1227); AE-M01 | all applied, draft wording kept (L614, L667, L689-698, L720, L733-741, L746-755, L765-772, L823, L871, L886-891, L926, L1039); AE-16's KNOWN DEFECT reading carried as the writer's text with the check's view and an OPEN POINT (L889), as the assembler's brief requires. The check's "AE.9 rows to update" for the adapter line (L2080) and SP:2263 name rows that the draft's AE.9 does not have; both lines were corrected where they occur (AE-05 L733, AE-06 L746, L751) |
| AS | 6 CORRECTED (AS-04, AS-08, AS-09, AS-14 point 8, AS-31, AS-32); A04 CL-17 disposition; additions to AS-01 (two operator guides; AS-M01) and AS-15 (OP L134-L140); AS-M01 handoff; C.1 (a) environment variables "CORRECTED in one respect" | all applied with draft wording (L402, L1093, L1122, L1178-1179, L1220-1225, L1277-1279, L1292-1297, L1366, L1379, L1392, L1421, L1442, L1456), except the C.1 (a) environment-variable correction: **not applied** (finding B-1) |
| AL | 7 CORRECTED (AL-01, AL-04, AL-07, AL-08, AL-09, AL-12, AL-14); precisions AL-03, AL-19; additions AL-10, AL-20; A.2.4 (AE-11 (ii) precisions); A.2.5 (PENDING handoff); A.2.6 (CS-08 pointer); AL.5 row A01; AL.6 tallies; AL-M01, AL-M02 | all applied with draft wording (L456, L475, L1595, L1604, L1632, L1651, L1670-1673, L1699, L1758, L1771-1775, L1781-1790, L1803, L1818-1826, L1834-1843, L1857); AL-04 (i)'s KNOWN DEFECT carried as given by the writer with the check's reasons and an OPEN POINT (L1716), as the assembler's brief requires |
| AX | 4 CORRECTED (AX-01 corrections 1 to 3, AX-03 point (6), AX-05, AX-06); the ten D-49 rows and PR-10; AX.2.4 (three status wordings); AX.5 A01 and A12 lines; AX.6; AX.7; AX.9 entries 4 and 6; AX-02 evidence; AX-M01 | all applied with draft wording (L491-509, L515, L548-550, L1961, L1981-1999, L2002, L2035-2037, L2046-2056, L2065, L2076, L2093-2094, L2107, L2125, L2133, L2152-2154); AX-01 correction 2 and the AX.5 A01 line carried as the writer's text with the check's corrected text and an OPEN POINT (L2052, L2105), as the assembler's brief requires |
| NOT SUPPORTED parts | AL-01 (timeout-queue and lost-attempt routes), AL-09 (rehydrate-key text), AX-01 (the A2-design parenthesis); no record-level NOT SUPPORTED or OUT OF SCOPE verdict in any check | applied as corrections, the checks giving the corrected text, the draft wording kept below each (L1670, L1790, L2052); listed in 15.4 row 18 |

Draft wording: 59 of the 60 quoted draft wordings occur verbatim in the drafts; the 60th (L1818) differs only in "(AL.5)" written
"(section 7.5)" (the assembly's section renaming; no change of meaning). Every "(corrected at check" marker has its draft wording
except the section 3 summary (L341) and the section 9 table (L2191), which state the change inline.

**Finding B-1 (correction not applied).** AS check C.1, row "(a) Environment variables, by key", corrects the writer's statement:
"CORRECTED in one respect: whether the two alerts of this part (ORDER PLACED, ORDER REJECTED) are sent depends on the notifier that
`main.py` L2628 to L2640 builds from the environment key named by `alerts.telegram.bot_token_env` (TELEGRAM_BOT_TOKEN ...) and the
channel keys TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY ... These are A14's; for part AS they decide only alert delivery
(AS-08, AS-11), not any placement route." The AUDIT's section 6.1 (a), L1063, still reads "No environment variable decides any
behaviour in this part's scope (names only would be recorded; there are none to record)", with no marker. The evidence file's
section 5 row (L368) does carry the names (AS and AL checks), so the two files disagree. Correction in section L (L-01).

## C. Fields and categories
STATUS: DONE

Method: `checkwork/chk_c.py` read every record block of sections 5.3, 6.3, 7.3 and 8.3 and every MATCH table header.
- Document 04 section 5.4 fields: all eleven (area and flow; issue category; intended behaviour and source; actual code path; actual
  behaviour and effective value; evidence; result and classification; severity or impact; owner; cross-reference; Rama) are present
  in each of the 44 ISSUE and UNKNOWN records (16 + 1 in AE, 13 + 2 in AS, 9 + 1 in AL, 2 + 1 in AX). AS-32, a records observation,
  carries its own four fields, as the A09 model allows. The MATCH tables carry the fields in short form (ID; area and flow; intended
  behaviour and source; actual code path and behaviour; evidence; result, owner, cross-reference); the AS and AL tables add a
  categories column; the AE and AX tables state the categories in their preambles (L911, L2088: "Each row was examined under the six
  Document 04 section 5.3 categories ...").
- Document 04 section 5.3 categories: each part's method statement says all six were considered for each item (5.1.2, 6.1, 7.1.2,
  8.1.2); every ISSUE record's category field names the categories in which a difference was found (one to six each); the three
  aggregate UNKNOWN records (AE-15, AL-10, AX-03) name a runtime category, as the A09 model's aggregate UNKNOWN records do. The four
  checks confirmed fields and categories in their sections B.
- Gaps by record: none.

## D. Cross-part
STATUS: DONE

- **Splits named in the brief.** A10-AP-04: AE-12 holds the liquidity and drift wiring (L836: "this record holds the liquidity and
  drift wiring half"); AX-04 counts only `trigger_pct` and `step_pct` (MATCH; section 2.2 L145); AL-06 (ii) holds the registration
  that ignores `smart_tgt.enabled`; AS-11 (iii) holds the alert text (L1326: "here only the alert text is counted"), and its pointer
  for the configuration side resolves through AX-04 to AL-06 (ii) (L1326, L1329), as the AX check (A.1, AX-04) required. AE-08 holds
  the method facts of `update_order_status` and `record_entry_fill`; AL-07 and AL-19 cite it without recount (L1757 "AE-08 (method
  facts, cited)"; section 2.5 L332). Each is counted once.
- **Double counts.** The four pairs the assembler marked (AE-21/AS-21, AE-32/AS-26, AL-11/AX-09, AE-02 (iv)/AX-01 (ii)) are the only
  double counts found; the evidence on each is in section K, rows 1 to 4. No other finding is counted in two parts (the "count once"
  statements of sections 2.5, 5.6, 6.6, 7.6 and 8.6 were read against the records).
- **Pointers across parts.** Every pointer to another part's record names the record (script over the phrase "part XX's record for
  A10-AP-nn": every occurrence is followed by the record ID; the draft placeholders survive only inside quoted draft wordings,
  L456, L1632). AS's pointers for A10-AP-04 and A10-AP-24 resolve to AX-04 and AX-01 (L1326, L1329; L1151, L1210); A04 CS-08 names
  AX-01 (iv) (L1632); A08 VO-04's recovery side is held by AX-01 (iv) (L2056), as AS-31 requires.
- **Handoffs addressed to owner topics.** Section 10's rows were compared with the parts' n.5 rows: A14 for the notifier (AS-08,
  AS-11, AL-04, AL-14), A15 for the dashboard reader (AS-M01), A13 for the kill switch, A12 for the reconciler, A06 for
  `webhook_receiver.py` (an A06 path by the index, MASTER_SYSTEM_INVESTIGATION_INDEX L102), A09 for formulas and caps, A03 for the
  sets and queries, A04 for the monitor and adapter, A01 for wiring, A02 for keys, A19 for tests. No handoff is addressed to a topic
  that does not own the subject. (The AL check, A.2.5, names `allocation/portfolio_allocator.py` as an A18 reader of the status sets
  "as the A09 AUDIT's handoff row L2100 records"; the AUDIT's section 7.5 hands the sets to A03 and A09 only, which is consistent with
  that existing A09 handoff; no correction proposed.)
- **Boundaries.** B1: the monitor lines cited in AL-03, AL-04 and AL-08 (MON:86, 773-774, 895-897, 931-939, 1033) are read as the
  interface that decides whether an A10 handler is reached, not audited; no A04 mechanism is classified. B2 and Q1 (b): no protective
  method body is audited; the six P5-S001 calls and P5-S006 are handoff points. Carve-out (ii): AL-20 and the AL-M01 extension of
  AL-08 (OP:2706, the target-retry clamp input) are caller-side facts at the D-49 calls (OP:2715; LIM L560). The eleven D-49 items:
  ten pointers in AX with the owner text verbatim (L491-509) and A04 CG-02 in AL (L465), each with its handoff point. Receiving-side
  rule: other topics' code is cited as interface or handed off; findings in other topics' code are handed off, not counted (for
  example AX-M01, A12's fallback read). No breach found.
- **Contradiction inside one record (carried, not harmonised):** AS-08 — see section K row 17.

## E. Inherited items
STATUS: DONE

Method: `checkwork/chk_e.py` parsed direction Revision 1, section 5 (`A10_INVESTIGATION_DIRECTION_REV1_2026-12-09.txt`, 140 items
with owner, ID, classification, status and treatment) and compared each part's inherited-item table in the AUDIT (sections 5.2.3,
6.2.3, 7.2.3, 8.2.3, copied into section 4.1). Evidence file 5 (`A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md`) map rows cited by the AUDIT
were opened (rows 27, 36, 59, 61, 135: L83, L92, L115, L117/L283, L289).

- IDs and owners: all 140 present with the direction's owner; nothing transferred; no item reclassified (no part changes an inherited
  item's result, classification, status or treatment; A10's results are recorded on A10's side only). Section 4.2's 26 + 6 register
  entries were checked against the AX check's script (A.3) and the register's summary rows; unchanged.
- Part AL: 38 of 38 quote the direction's values exactly. Part AS: 36 exactly, 7 shortened with "..." (A08 VO-04 drops the
  direction's "(A08 treatment decisions, above)"; the six A09 rows elide the long classification texts); no status or treatment word
  changed. Part AE: 26 exactly; 11 shortened. Ten of the eleven are elisions marked "(…)" inside the classification text, but in
  eight A09 rows the treatment field also loses words without an elision mark: PD-11, PD-12, PS-09, RE-07, FL-01, FL-11, FL-19 and
  XC-01 drop ": treatment OPEN" (for example direction L270 "A09 batch 3, group PS-C, T3: treatment OPEN (Open Issues Register A09-44)"
  against AUDIT L659 "A09 batch 3, group PS-C, T3 (Open Issues Register A09-44)"), and PD-11 also drops its part-by-part treatment
  "T3 for part (i) and T3 for part (ii) ... the MATCH and UNKNOWN parts not treated" (direction L260; AUDIT L653). A07 RP-01 drops
  "(A07 treatment decisions, below)". The status column (OPEN QUESTION) is intact, so nothing reads as a different treatment, but the
  rows are not "unchanged" quotations as the table header (L629) and section 4.3 (L557) say. **Finding E-1** (L-04).
- Part AX: its table (L1976-1999; section 4.1 L486-509) quotes no classification, status or treatment; it gives a short label per
  item, "(A01; ISSUE minor)", "(A04; D-49 item)", "(A05; UNKNOWN)". The labels with a severity word follow the owner AUDITs (for
  example A01 AUDIT L584 and L1725: M-31 "ISSUE (minor)"), not the direction's Audit Findings Register text ("ISSUE; FACT"), and the
  ten D-49 rows carry "D-49 item" in place of a classification. Nothing is reclassified. But section 4.1's lead (L349: "the
  classification, status and treatment quoted unchanged from the A10 investigation direction") and section 4.3 (L557: "the checks
  compared every quoted value ... by script: 37, 43, 38 and 22 of 22 equal") are not true for part AX: the AX check (its sections A.2
  and B) compared dispositions, owner texts and the D-49 rows, not quoted classification, status and treatment values, and part AX
  quotes none. **Finding E-2** (L-05).
- The AS table header reads "Classification; treatment; status" (L1115, L395) while its cells give classification; status; treatment
  in the direction's order (for example A01 M-28: "ISSUE; FACT, INTERPRETATION"; "AGREED"; "Group I (AGREED, ...)"); a reader taking
  the header literally would read "AGREED" as the treatment. **Finding E-3** (L-06; wording that changes how the cells are read).

## F. Intent-source completeness (M-01)
STATUS: DONE

Method: `checkwork/chk_f.py`, `chk_f2.py` parsed every IS row of the evidence file and every row of the AUDIT's sections 5.9, 6.9,
7.9 and 8.9; every source the four checks added (AE check C and D; AS check A.1, C.1, C.2, D; AL check A.2, C, D; AX check A.1, C, D)
was looked up in the catalogue by a pattern of its own (49 patterns).

- Numbering: IS-001 to IS-211, contiguous; 211 primary rows (2.1: 51, 2.2: 37, 2.3: 43, 2.4: 22, 2.5: 17, 2.6 (a): 41), matching
  section 3 of the AUDIT and section 1 of the evidence file; no IS number is assigned twice; no identical source cell carries two
  numbers. Section 2.6 (b) (19 rows, L283-303) is a cross-reference list of existing numbers that a check re-cited, not duplicates.
  IC-001 to IC-028 and RS-01 to RS-12 as stated.
- Part citations: all 233 IS references in the four n.9 tables resolve to an existing row whose file matches (one row, L2174, cites
  two sources with IS-022 and IS-036, correctly).
- Sources added at the checks: all numbered (IS-171 to IS-211, or an existing number listed in 2.6 (b)), including the sources found
  outside the STUDY inventory (for example the M-A2 deadline IS-179 and IS-182, `fail_fast_no_silent` IS-172, the A1/E1 design IS-200,
  IA-P5-04 IS-199, `core/events.py` L252-L258 IS-192, the 15:09 square-off IS-176, FIX-007 IS-175, BL-14 IS-202), except:
  - `docs/v2_design_spec.md` L192 (P11b's v2-spec copy, 2026-04-17 as A04 MO-12 dates it): named in part AX's search record (L1944)
    and cited by the AX check (A.1, AX-06 (1)) as an earlier source; no IS row (section 5's documents row names it, L370, with no
    number). **F-1** (L-07).
  - A02 T-10 (the precedent for a later source replacing a LOCKED value, cited by the AX check, A.1, AX-06 (1), "as cited in the A09
    AUDIT intent file L982"): not carried into the AUDIT and not numbered. A precedent record, not an intent source; noted only.
  - RS-05 (A07 RPQ-1) and RS-09 (Open Issues Register A01-13) are cited by parts AL and AX and carry "—" in their IS column; RS-05 also
    gives no record line, although RPQ-1 is in the approved A07 records (A07 AUDIT; Audit Findings Register L1428). **F-2** (L-08).
  - The A01 AUDIT section 1.6 (the KNOWN DEFECT rule every part applies) has no IS row, while the A09 AUDIT section 1.6 is IS-208,
    attributed only to "AL check C ... AX check A.1" although parts AE, AS and AL cite it in their records (for example AE-16 L889,
    AL-04 L1716). Both are the AUDIT's method rule rather than legacy intent; numbering one and not the other, and attributing IS-208
    to the checks only, is inconsistent. Noted (no correction proposed beyond IS-208's "parts citing" column, L-08).
  - Not numbered and rightly so: `docs/expected_alarms.md` and module 34 (searched; nothing stated), OR L938-L940 and L214 (A12 code,
    reader-side facts, section 8.5).
- Characterisation: rows read against their sources at the baseline where the sources were opened in section H (IS-081 YAML L42,
  L48; IS-176 YAML L44-L74; IS-175 SP L415-L426; IS-185 MW; IS-186 ZA; IS-189 MON L84; IS-161 FM; IS-208 A09 AUDIT L73-L76): correct,
  with one exception: **IS-193** (`ops_dashboard/backend/readers/config_reader.py` L60-L88, L79; evidence file L261) is entered as a
  "comment / docstring" intent source, HISTORICAL, "the dashboard returns each strategy file's declared `order_protocol` for display".
  It is a code line (the AS check, D, AS-M01: "FACT: ... returns `"order_protocol": s.get("order_protocol")` (L79) for display"),
  evidence of A15's actual behaviour at the interface, not a statement of intent. **F-3** (L-09).
- Families (evidence file section 5, L359-376): every Document 04 section 5.1 family has a row — configuration YAML, schema comments,
  JSON and CSV, environment variables by key (names only: TELEGRAM_BOT_TOKEN, TELEGRAM_CHANNEL_PRIMARY, TELEGRAM_CHANNEL_SECONDARY,
  ZERODHA_API_KEY, ZERODHA_ACCESS_TOKEN, WEBHOOK_SECRET, the names configured by `api_key_env` / `api_secret_env`,
  TS_IGNORE_MARKET_WINDOW; no value), strategy files, documents and legacy technical records, comments and docstrings, names, log and
  alert texts, tests as stated expectations, earlier approved records, Rama's recorded intent — and each row names the parts that
  searched it. The AUDIT's own part AS search record disagrees with that row on environment variables (finding B-1).
- Intent kept apart from actual behaviour: yes in the parts' records (intent fields HISTORICAL; behaviour from the code); the
  exception is IS-193 above.

## G. Results and labels
STATUS: DONE

- KNOWN DEFECT tests: every one of the 44 ISSUE and UNKNOWN records carries a KNOWN DEFECT statement (`checkwork/chk_kd.py`): given 1
  as carried (AL-04 (i)); considered and not given 27 by the literal wording; not considered 15; UNKNOWN records "not considered" or
  "no test". Each considered record names the conditions that hold and the one that fails. AL-04 (i), AE-16, AS-08 (i) and AX-01 carry
  the writer's test with the check's test and an OPEN POINT (section K rows 5, 7, 10, 13); AE-36 carries the check's proposed test
  (row 6).
- **G-1 (the "considered and not given" category is applied two ways).** The AUDIT's own convention (section 1.6, L61, from the A09
  AUDIT section 1.6, L73): "where a record concerns a wording or design difference with no mechanism to test, it says 'not
  considered'". Records whose only test is "(a) fails: no mechanism" are classed both ways: as "considered and not given" in AE-10 (i)
  (L810: "(a) fails for the counters as a protection (no lock mechanism exists); not given"), AE-12 (L836: "(a) fails: no mechanism
  carries the keys to the placer") and AS-01 (L1182: "(a) fails — no mechanism reads the strategy's protocol (an absence, not a failing
  mechanism)"); as "not considered" in AE-05 (L738), AE-14 (L862), AL-03 (L1702), AL-05 (L1730) and AL-06 (ii) (section 7.6, L1857). On
  the AUDIT's own convention AE-10 (i), AE-12 and AS-01 are "not considered", which gives 24 (AE 9, AS 9, AL 4, AX 2); by the literal
  result-field wording 27; by the parts' own lists 26 (part AE lists AE-10 and AE-12, part AS omits AS-01). See K row 20; L-10.
- Severity words: "minor" (14) and "latent" (23) each appear with a basis in the record (severity field, or the result field for AS-05,
  AS-09, AS-10, AS-12, AS-15, AX-02); every "minor" basis was read against the meaning in section 1.6 (no admission decision, size,
  capital figure or stored status changes at the committed values): no case found where the record's own evidence shows such a change.
- **G-2 ("latent" bases outside the definition).** Section 1.6 (L59) defines "latent": "the case needs an input value, a configuration
  value, a switch setting or a wiring other than the committed ones, or a server answer whose form is not established". AE-36's basis
  (L904) is only a runtime delay: "the case needs a delay of about six to nine minutes or more between the 15:00 window check and the
  cut-off test (no runtime evidence)". AE-16's corrected basis (L891) is a runtime delay "followed by limiter waits or 429 answers";
  only the 429 answers fit the definition (a server answer). Neither basis names an input, configuration, switch or wiring other than
  the committed ones. Both texts come from the AE check (A.1 AE-16 (1); D, AE-M01). For Claude: whether "latent" stands on these bases
  or the records carry no severity word with the occurrence UNKNOWN (as AL-04 (i) and AL-03 do). L-11.
- UNKNOWNs stay UNKNOWN: AE-15, AS-13, AS-14, AL-10 and AX-03 are UNKNOWN / NOT ESTABLISHED and no part converts a runtime gap into
  a defect or a match; legacy runtime counts (IA26) are kept HISTORICAL throughout.
- No V2 design, recommendation or fix: none found (searches for "recommend", "fix", "V2 design", "should" in both files find only
  quotations of legacy texts and the security rule's "no ... recommendation").

## H. Spot check against the code
STATUS: DONE

Method: `git show 970aabf:<path> | sed -n` in the read-only clone (HEAD `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, `git status
--short` empty before and after); nothing run, imported or tested; the four exclusions on the one `git grep`. 58 record statements,
each CONFIRMED at the cited lines unless stated.

| # | Part / record | Statement checked | Lines at 970aabf | Verdict |
|---|---|---|---|---|
| 1 | AE-21 | OP-LM1 check before the quote I/O, raising after `_handle_placement_failure` | OP L1049-1058 (`is_active("entry")` L1050) | CONFIRMED |
| 2 | AE-21 | A-3 re-check at the top of every loop iteration, raised outside the `try` | OP L1319-1344 (`is_active` L1335, raise L1343, `try` L1344) | CONFIRMED |
| 3 | AE-09 | the A-3 comment's stale "~:944" and "~:959" | OP L1321, L1331 | CONFIRMED |
| 4 | AE-32 | no rounding in `place()`; snap at the adapter | OP L928-931 | CONFIRMED |
| 5 | AE-16 | cut-off tested once with `now_ist()` | OP L1076-1077 | CONFIRMED |
| 6 | AE-16 (4) | force-close at 15:15 wired to a soft kill | `main.py` L3009-3010; L688-701 (`soft_kill`, reason "circuit_breaker_force_close_15:15") | CONFIRMED |
| 7 | AE-16 (c) | FIX-073 texts name "signals delayed in rate limiter" | OP L1073-1075; `core/market_windows.py` L28-30, L181-183; test L4-7 | CONFIRMED |
| 8 | AE-16 (c) | "absolute last moment to place order" | YAML L48 — the full comment also reads "(prevents rate-limiter delays from opening positions after EOD)" (see K row 5) | CONFIRMED, with that addition |
| 9 | AE-16 (c) | FIX-007 re-queue before `place()`, unwired | SP L415-427; `main.py` L3575-3623 passes no `rate_limiter` | CONFIRMED |
| 10 | AE-36 | cut-off 15:15 kept as a separate mechanism | YAML L44-46 (29-Jun) | CONFIRMED |
| 11 | AE-36 | 15:17 "NOT the primary MIS square-off" | YAML L49-53 | CONFIRMED |
| 12 | AE-36 | primary MIS square-off 15:09; "CAS also accepts NO orders 15:15-15:20" | YAML L58-73 | CONFIRMED |
| 13 | AE-05 | adapter validation `_validate_place_order`, ZA13 `ValueError` | ZA L539-540, L555, L560, def L2080 | CONFIRMED |
| 14 | AE-06 | `_fetch_ltp`: five `None` causes, only the exception logs (DEBUG) | OP L4048-4064 | CONFIRMED |
| 15 | AE-02 | `release` returns `False` for an absent reservation | FM L648-653 | CONFIRMED |
| 16 | AE-12 | constructor defaults 0.005, False, 0.5, 500 | OP L585, L589-591 | CONFIRMED |
| 17 | AE-12 | `main.py` passes none of the four | `main.py` L3061-3087 (no match) | CONFIRMED |
| 18 | AE-13 | `NSE:` key built in `place()`'s reader | OP L4051, L4054 | CONFIRMED |
| 19 | AS-01 | default protocol "LIMIT_TRIPLE" | OP L572 | CONFIRMED |
| 20 | AS-01 | `order_protocol = self._default_protocol`, no per-strategy read | OP L961 | CONFIRMED |
| 21 | AS-01 | 13 strategy files CO_PLUS_TGT, 3 LIMIT_TRIPLE | `config/strategies/*.yaml` | CONFIRMED |
| 22 | AS-02 | loop handlers catch only `BrokerError` subclasses | OP L1358, L1403, L1433, L1466 | CONFIRMED |
| 23 | AS-02 | `RateLimitAbortedError(TradingSystemError)` | `core/exceptions.py` L284 | CONFIRMED |
| 24 | AS-04 | both `execute` return `success=True` | CO L156-157; LIM L239-240 | CONFIRMED |
| 25 | AS-07 | the persist-failure comment: "the reconciler cannot detect" | OP L1527-1531 | CONFIRMED |
| 26 | AS-08 | docstring "Cancellation is first" | OP L4406-4408 | CONFIRMED |
| 27 | AS-08 | alert sent before the cancel | OP L4425-4437 (send), L4439-4445 (cancel) | CONFIRMED |
| 28 | AS-08 | M-A2: synchronous sends, 8 s cap | YAML L393-396 | CONFIRMED |
| 29 | AS-08 | the alert is titled "ORDER REJECTED" for every final status | OP L4429-4432 | CONFIRMED |
| 30 | AS-10 | two-id condition, no `else` | OP L1588 | CONFIRMED |
| 31 | AS-11 | body "Fill: ₹{entry_price}", tick marks, smart line from `smart_on` | OP L859-868 | CONFIRMED |
| 32 | AS-21 | "kill_switch_active_last_mile_presubmit" | OP L1335-1343 | CONFIRMED |
| 33 | AS-26 | "the adapter is now the sole snap point" | OP L928-931 | CONFIRMED |
| 34 | AL-01 | bare returns on a missing fill-map entry | OP L1778-1780, L1813-1815, L1945-1946 | CONFIRMED |
| 35 | AL-04 | notifier call without `severity` | OP L1906-1910 | CONFIRMED |
| 36 | AL-04 | `send(self, severity: str, title, body, source_module, ...)` | `alerts/telegram_notifier.py` L348-356 | CONFIRMED |
| 37 | AL-04 | `TypeError` caught and logged | OP L1900, L1911-1912 | CONFIRMED |
| 38 | AL-04 (c) | the partial branch runs only for status "PARTIAL" | MON L86, L773-774 | CONFIRMED |
| 39 | AL-04 (c) | `entry.filled_qty` assigned only in `_handle_partial` | MON L67 (default), L896 (only assignment) | CONFIRMED |
| 40 | AL-04 (c) | `OrderPartiallyTerminated` only when `filled_qty > 0` | MON L1033 | CONFIRMED |
| 41 | AL-06 | `_FillEntry.__slots__` has no `strategy_obj` | OP L498-503 | CONFIRMED |
| 42 | AL-06 (ii) | smart-target registration gate has no `enabled` test | OP L2204-2208 | CONFIRMED |
| 43 | AL-08 | missing price converted to 0.0 | OP L2024 | CONFIRMED |
| 44 | AL-09 | OP-NS5 keeps `hard_kill` "(Rama, Decision 7, 22-Jul)" | OP L141-160 (L152) | CONFIRMED (a legacy attribution; see section J) |
| 45 | AL-14 | FIX-071 Part A: PENDING before the broker call | OP L1061-1065 | CONFIRMED |
| 46 | AL-04 / AL-08 | A04 AUDIT: broker status vocabulary not established; MO-02 "(c) not established" | A04 AUDIT L4239, L3795 | CONFIRMED |
| 47 | AL-07 | A03 R-04's condition (a) names the OMgr10 subscriber; Owner "A10 (the writer)" | A03 AUDIT L2456, L2458 | CONFIRMED |
| 48 | AL-07 | A04 MO-04 carries R-04's KNOWN DEFECT, not a new one | A04 AUDIT L381, L4226 | CONFIRMED |
| 49 | AX-01 | FIX-068 comment; queue write; re-raise; no release | OP L1433-1437, L1457-1465 | CONFIRMED |
| 50 | AX-01 | queue is an in-memory dict built in `__init__` | OP L655-659 | CONFIRMED |
| 51 | AX-01 | prepass gate `if self._order_placer is not None` | OR L844-845; L301, L321 | CONFIRMED |
| 52 | AX-01 | the only `OrderReconciler` construction passes no `order_placer` | `main.py` L3124-3139 | CONFIRMED |
| 53 | AX-01 | FM comment on rebuilding a crashed UNKNOWN_IN_FLIGHT reservation | FM L1042-1050 (the quoted sentence is L1047-1050; part AX cites L1042 in AX-01 and L1044 in section 8.5 and row IS-161; no change of meaning) | CONFIRMED |
| 54 | AX-02 | `get` under the lock, return on `None`, later pop | OP L1775-1780; pops L1810-1811, L1943-1944 | CONFIRMED |
| 55 | AX-04 | `trigger_pct`, `step_pct` read inside the CO-only block | OP L2230-2231 within L2204-2208 | CONFIRMED |
| 56 | AX-06 | "LOCK BEFORE BUILD:" in module 21 | `module_21_order_placer.txt` L9 | CONFIRMED |
| 57 | AX-07 / AX-08 | `breakeven_manager=None` "None = disabled"; unused `new_trade_id` import | OP L577, L622; L232 | CONFIRMED |
| 58 | AX-09 / AX-10 | three `threading.Lock`; ENTRY skipped by the leg test | OP L647, L651, L659; L819-820 | CONFIRMED |

By part: AE 18, AS 15, AL 15, AX 10 (all at least 8). No statement was found wrong at the baseline.

## I. Totals
STATUS: DONE (KNOWN DEFECT tallies discussed in section G and K row 20)

Method: the checker's own scripts (`checkwork/chk_i.py`, `chk_matrix.py`, `chk_kd.py`) over the assembled AUDIT only; the
assembler's scripts in `AUDIT_ASSEMBLY/work/` were not used.

| Count | Section 14 / 1.5 / n.6 | Recomputed | Agree |
|---|---|---|---|
| Items by part | 52 / 65 / 55 / 32 = 204 | 52 / 65 / 55 / 32 = 204 | yes |
| IDs | 94 (AE 32, AS 32, AL 20, AX 10) | 94 (32, 32, 20, 10) | yes |
| ISSUE | 40 (16, 13, 9, 2) | 40 (16, 13, 9, 2) | yes |
| UNKNOWN / NOT ESTABLISHED | 5 (1, 2, 1, 1) | 5 (1, 2, 1, 1) | yes |
| MATCH | 48 (15, 16, 10, 7) | 48 (15, 16, 10, 7) | yes |
| Not counted | 1 (AS-32) | 1 (AS-32, records observation) | yes |
| Section 2.2 / 2.3 / 2.4 rows | 40 / 24 / 140 | 40 / 24 / 140; every item in the manifest, once, in its part | yes |
| Section 2.4 by kind | record 112, pointer 22, inline 6 (AE 36/0/1, AS 36/5/2, AL 35/2/1, AX 5/15/2) | the same | yes |
| "minor" / "latent" tallies | 14 / 23 (AE 6/10, AS 6/8, AL 2/3, AX 0/2) | the same, from each part's n.6 lists (5.6, 6.6, 7.6, 8.6) | yes |
| KNOWN DEFECT given | 1 as carried (AL-04 (i)); 0 on the AL check's reading | the same | yes |
| KNOWN DEFECT considered, not given | 27 by result fields (AE 11, AS 10, AL 4, AX 2); 28 on the AL check's reading; 26 in the parts' own lists | the same 27 by the literal wording of the result fields; but see section G finding G-1: 24 on the AUDIT's own section 1.6 convention | the arithmetic agrees; the category is applied inconsistently |
| Sources | 211 IS (51 + 37 + 43 + 22 + 17 + 41); 28 IC; 12 RS | see section F | see F |

Each part's n.6 agrees with its records after the checks: AE ISSUE 16 (with AE-36; 15 without), UNKNOWN 1, MATCH 15; AS 13 / 2 / 16
and 1 records observation (14 ISSUE if A04 CL-17's inline side were counted); AL 9 / 1 / 10; AX 2 / 1 / 7 and records observations 0.

## J. D-17 and S3
STATUS: IN PROGRESS

## K. The assembler's CONFLICT and OPEN POINT items (section 15.4 rows 1 to 20)
STATUS: IN PROGRESS

## L. Summary counts and corrections for Claude
STATUS: IN PROGRESS
