# A10 AUDIT ASSEMBLY CHECK

Checked files: AUDIT_ASSEMBLY/A10_AUDIT_2026-12-09.md and AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md
(assembler's final build 20:18 IST, 09-Dec-2026). Checker: a read-only helper different from the assembler and from every part writer
and checker; the assembly was not edited. Check started 20:26 IST and finished 21:00 IST, 09-Dec-2026.
Inputs read: the four briefs; the plan (Revision 3); the manifest (204 rows); the four drafts and their checks; the AUDIT and the
evidence file in full where checked; the committed A10 STUDY and evidence files, the Decision Register, the registers and the A01,
A03, A04, A05, A07 and A09 AUDITs at algocore_system `2a43913` (read only, `git status --short` empty); the legacy clone at
`970aabf3c78d777d9d34549e021f7c8e756c7bdb` (read only, static reading, `git status --short` empty before and after; nothing run,
imported or tested; no endpoint contacted; the four excluded patterns never opened). Counts were recomputed by the checker's own
scripts (`AUDIT_ASSEMBLY/checkwork/`), not the assembler's. The checked files were not modified during the check (SHA-256 at the
end: AUDIT 408866d74ff88c143190d201f08733eb7dfb9df20ea2a2c7ff3ef28a78524376; evidence file
8ee196094c12d61047fa3011b1a8bcd60363c34813592e9c9ee39551aea3593d).

Overall: the assembly is complete and its counts reconcile (204 items; 94 IDs: ISSUE 40, UNKNOWN 5, MATCH 48, 1 not counted). 17
corrections or choices for Claude are listed in section L (B 1, D 3, E 3, F 3, G 2, J 3, K 2), and section K gives the evidence on
each of the assembler's 20 conflicts and open points.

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
STATUS: DONE

- `tools/scan_identifiers.py` on copies of both files (outside the fieldwork tree, `python3 -I`): "SCANNED 2 files; FINDINGS 0". No
  working path (no "/home/" path) and no other absolute machine path in either file; no credential value; environment variables by name only.
- Working-material text: "helper", "Round n", "brief" and "manifest" occur only in the method summary (header L5; section 1.5
  L37-53; the part introductions L563, L1052, L1557, L1925; section 12 L2318; evidence file L5), as the assembler's brief allows and
  as the A09 AUDIT's header does; "wip/a10-fieldwork" (L53) is the branch D-48 names. No review discussion, prompt or check-to-helper
  text was found. Two residues, neither a security matter: (i) section 8.1.1 (L1931) gives "FACT (manifest): ... (manifest row "A04
  CG-02 INH AL")", citing a row of the allocation manifest, a working file not kept (D-17), as the basis of a fact; the allocation is
  already reproduced in sections 2.2 to 2.4, so the row quotation can go (L-12); (ii) section 1.3 (L25) says the plan's "incl. the
  eleven D-49 items" was "corrected by Claude during the work (section 1.5)", but section 1.5 says nothing of it (an unresolved internal
  reference; L-13).
- **Text attributing an instruction or decision to Rama without a project record at `2a43913`:**
  1. L37: "The A10 AUDIT part plan, Revision 3 ... was approved by Rama on 09-Dec-2026" (also L52 "the plan's AUDIT method, approved
     by Rama with the plan on 09-Dec-2026", and L569 "(approved by Rama, 09-Dec-2026)"). No record at `2a43913` (the plan was written
     at 16:53 IST, after the STUDY commit); the plan's section 4 says the method is recorded as D-50 with the AUDIT commit. L39 and
     L52 carry "D-50 (to be recorded)"; L37 and L569 do not.
  2. L39: "Rama decided on 09-Dec-2026 that Rounds 4 to 6 ... run on Claude Opus 5.5 at max effort; the decision is part of this
     AUDIT's method, D-50 (to be recorded)". Consistent with the decision as Claude recorded it for this check; no project record yet,
     and the text says so. Evidence for D-50's wording: D-48 (Decision Register L674) reads "The A10 STUDY fieldwork runs on Claude
     Opus 5.5 at high effort. A change to this method or to a scope boundary is brought to Rama and ChatGPT before it is applied", and
     D-49 (L688) carries "Claude Opus 5.5 at high effort" unchanged; the plan, Revision 3 (L49), states "Model: Claude Opus 5.5, high:
     required by D-48 and carried forward unchanged by D-49 (not an open choice)". L39's "as D-48 and D-49 require" for Rounds 1 to 3
     is the plan's reading: D-48's sentence names the STUDY fieldwork.
  3. L1570 (section 7.1.2), L1758 (AL-07 part (iii)) and L1936 (section 8.1.2): "Rama asked that wording-only points not be raised as
     findings unless they change meaning". No project record (Decision Register, registers and Documents searched at `2a43913` for
     "wording-only", "wording only", "cosmetic": no such instruction); none of the four part briefs contains it. The AUDIT already
     marks each place "(OPEN POINT — for Claude ...)" and the evidence file does not number it (L342). See K row 15.
  4. L1790 (AL-09's result field): "OP-NS5 (OP:141-160), whose update of 22-Jul-2026 keeps `hard_kill` (Rama, Decision 7)". The
     attribution is the legacy comment's own (OP L152: "The hard_kill is RETAINED (Rama, Decision 7, 22-Jul)"), HISTORICAL, not a
     project record; the evidence file labels it so (RS-12, "legacy attribution ... (HISTORICAL)"), but the AUDIT's sentence states it
     without that qualification and reads as a decision of Rama. L-14.
  Attributions checked and found to have a project record: L22 Q1 (b) (D-49, Decision Register L688, L692); L519 / L2006 "Rama does
  not remember" (Open Issues Register L40); L531 / L2018 "Rama's additional input (4)" (L2036); "Rama's answer ... OPEN" for A09-23
  (L4872) and A09-07 (L4856, L5019); RS-24 (A07 evidence L842); RPQ-1 (A07 AUDIT; Audit Findings Register L1428). Legacy attributions
  correctly qualified: L749 and L1035 (`docs/SYSTEM_MAP.md` L1348, "per Rama" as the record states), L1949 (`config/system_config.yaml`
  L58-L74, "an objective attributed to Rama"). One qualification to note: L1818 and L2388 say A09-07 was "answered OPEN by Rama ... on
  a premise of PENDING_FILL rows"; the register's question (L5013-5014) is in plain words ("a fill being processed while another entry
  is reserved but not placed, or just after a restart") and does not name PENDING_FILL; the term is RE-28's (A09 AUDIT L2045). See K
  row 12.

## K. The assembler's CONFLICT and OPEN POINT items (section 15.4 rows 1 to 20)
STATUS: DONE

What the evidence shows, row by row, so that Claude can resolve each; nothing is decided here. "A01 rule" = A01 AUDIT section 1.6,
L44-50; "A09 (b)" and "A09 (c)" = the A09 AUDIT section 1.6 readings, L74 and L75; "A09 contested" = L76.

**Row 1 — AE-21 and AS-21 (CONFLICT).**
- Code (section H rows 1, 2): OP-LM1 at OP L1049-1058; the A-3 re-check at OP L1319-1344, raised outside the `try` (L1344).
- AE-21 (L915) covers both checks and the recorded conflict (module 21's mandatory kill switch against the locked optional one);
  AS-21 (L1411) covers only the A-3 re-check (OP L1335-1343) and cites the test `tests/unit/test_a3_entry_kill_recheck.py` L155.
  AS-21's content lies wholly inside AE-21's; AE-21's first check and conflict are not in AS-21.
- Neither record disposes an allocated item: AE check B ("Records defined but cited by no disposition: AE-21 ..."), AS check B
  ("Records not cited in AS.2: AS-16 to AS-19, AS-21").
- The STUDY states the re-check in both parts' sections: P1-S129 (OP:1050 and OP:1335) and P2-S048, P2-S106 (STUDY 4.5). The plan
  puts the submission loop in part AS (plan L19) and the range before submission in part AE (plan L18).
- Count effect: AS-21 cited from AE-21 (or the reverse, with AE-21 narrowed to OP L1049-1058) — MATCH 47 if one record is withdrawn,
  48 if AE-21 is narrowed and AS-21 kept.

**Row 2 — AE-32 and AS-26 (CONFLICT).**
- Code: OP L928-931 (the snap moved to the adapter; section H row 4).
- AE-32 (L926): subject the ten keyword arguments handed to the engine (OP L1345-1356); the rounding is one clause; no allocated item.
  AS-26 (L1416): its whole subject is the unrounded prices; it disposes A04 OA-37 and A09 PD-13 (section 2.4, L220, L295).
- STUDY: P1-S051 and P2-S097 both state it.
- Count effect: none if AE-32's clause cites AS-26 (AE-32 keeps the rest).

**Row 3 — AL-11 and AX-09 (CONFLICT).**
- Overlap: the lock-guarded fill-map access (OP8, OP L30; `_fill_map_lock` OP L647) and the three synchronous subscriptions with
  OrderManager's first (OP L693, L697, L700; P3-S012 / P5-S035).
- AL-11 (L1817) disposes A01 M-07 (section 2.4, L188) and adds the `_FillEntry` slots, the ENTRY key and "A10 publishes no event at a
  fill". AX-09 (L2097) is a coverage row with no allocated item (L2088) and adds the other two locks (OP L651, L659), OMgr11's
  transaction rule, `place()`'s lock-free body and the rehydration order. Each has content the other lacks.
- STUDY: P3-S007, P3-S012 (section 5.1) and P5-S028, P5-S035 (section 8.1) state the same facts.
- Count effect: none unless a record is withdrawn.

**Row 4 — AE-02 (iv) and AX-01 (ii) (CONFLICT and OPEN POINT).**
- Both are MATCH parts inside ISSUE records; no count changes either way.
- Allocation text: A10-AP-02 (part AE) reads "... none on timeout, against OP-LM2 and "SINGULAR ownership" (P1-S114, corrected;
  P1-M01; P2-M02 (c))" (STUDY L388; manifest row A10-AP-02). A10-AP-24 (part AX) does not name OP-LM2 (STUDY L410).
- P2-M02 (c) (evidence file 2, L540-548) states the OP-LM2 / timeout difference and points to "the AUDIT list (P2-S125, P2-S135)";
  P2-S135 is A10-AP-24.
- AS-03 (L1210) routes it: "The comparison of OP-LM2 with the timeout route (P2-M02 (c)) is A10-AP-24's subject (part AX; AX-01
  part (ii))". The AX check (E, open point 1) proposed keeping it in AX-01 on that routing.
- So the STUDY routes it both ways: A10-AP-02's own wording supports AE-02 (iv) as the allocated home; P2-M02 (c) and AS-03 support
  AX-01 (ii). The AX check's proposal rests on AS-03's routing, not on the allocation text.

**Row 5 — AE-16's KNOWN DEFECT reading (OPEN POINT).**
- (a) holds on either reading: the cut-off test, OP L1076-1077.
- (b): the test runs once (OP L1077), before the quote reads (OP:1108, OP:1202) and the loop (OP L1319-1356). At 15:15 the force-close
  callback calls `soft_kill` (`main.py` L3009-3010, L688-701), so `is_active("entry")` is true and A-3 (OP L1335) refuses every later
  iteration. A submission after 15:15 therefore needs the last A-3 check to come before the soft kill took effect (the check's
  "residual"). Under A09 (b) ("fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are
  not certain"), the outcome given an in-call delay is certain only on that residual.
- (c), first limb (does a source say the cut-off handles an in-call delay?):
  - texts whose subject is the signal: OP L1073-1075 ("Prevents signals delayed in rate limiter ..."); MW L28-30 and L181-183 ("...
    rate limiter or entry gate ..."); the test docstring L4-7;
  - a text that is not restricted to the signal: YAML L48, "FIX-073: absolute last moment to place order (prevents rate-limiter
    delays from opening positions after EOD)" (IS-081). The check's (c) argument quotes YAML L48's first half only and does not
    address this parenthesis;
  - a delay mechanism before `place()` existed but is unwired: FIX-007, SP L415-427 (`main.py` L3575-3623 passes no `rate_limiter`).
- (c), second limb (can it arise under the documented set-up?): the in-call delays are limiter waits and 429 answers. Under A09 (c),
  a server answer whose form is not established gives "(c) not established".
- (d) holds on the writer's reading: no source accepts a later submission.
- Treatment of such cases: A09 contested lists records that would carry a KNOWN DEFECT on one reading, with both outcomes stated and
  none given ("the count ranges from 0 to 15"). The writer's framing follows that practice. The A10 AUDIT's section 1.6 lists AE-16
  under "Readings left open" but states no range.
- Both readings give "not given".

**Row 6 — AE-36 from AE-M01 (OPEN POINT).**
- Facts (section H rows 10-12): YAML L44-46 (T5, 29-Jun): "eod_entry_cutoff stays 15:15 (separate mechanism, out of scope) ... Keep
  both"; YAML L49-53: 15:17 is "NOT the primary MIS square-off"; YAML L58-73 (28-Aug and 03-Sep-2026): `mis_squareoff_cutoff`
  "15:09", "CAS also accepts NO orders 15:15-15:20"; MW L185: "Default cutoff is 15:15 IST (2 minutes before EOD squareoff at
  15:17)"; A12's `orders/mis_autosquareoff.py` L26-35 (IS-188): passes at 15:03 and 15:06.
- KNOWN DEFECT: (d) fails on YAML L46, an intent source that keeps 15:15, so the record gives none on any reading of (c). Its
  "(c) arguable" is not one of A09 (c)'s outcomes (holds, fails, not established); the FIX-073 texts name the 15:17 square-off (MW
  L185), and no source ties `eod_entry_cutoff` to `mis_squareoff_cutoff`.
- The "latent" basis is a runtime delay only (section G, G-2).
- Ownership evidence: the record compares two configured values. A02 owns the configuration definitions (boundary in the common
  brief, L38-39), and A02 K-36 matched both keys without comparing their values. A10 owns the use of the cut-off before placement
  (OP L1073-1097). The check proposes A10 as owner, with handoffs to A12, A02 and A01.
- Counted at assembly: ISSUE 40; 39 without AE-36 (section 14, L2342).

**Row 7 — AS-08 part (i), condition (b) (OPEN POINT).**
- Code (section H rows 26-28):
  - the docstring, OP L4406-4408: "Cancellation is first because once we've decided to roll back, leaving live orders at the broker
    is the worst outcome";
  - the order: the alert, OP L4425-4437, comes before the cancel, OP L4439-4445;
  - the send is synchronous: YAML L393-396 (M-A2) and CL L989-992 ("Sends are synchronous on live threads, so this is what stops a
    hung Telegram endpoint from holding an order/kill/signal path"); deadline 8 s (YAML L393; CL L996 default 8.0).
- Broker ids reach the cancel only at three of the fifteen call sites (OP L1517, L1539, L1727; AS check A.1).
- Under A09 (b) the step order is certain whenever the route runs with a notifier and `suppress_alert` False; the delay's length,
  bounded by the deadline, is runtime.
- Under the A01 rule (L50) a comment mismatch is an ISSUE, not a KNOWN DEFECT: the docstring against the code order can be read as
  that (no failing mechanism, "not considered") or as an ordering mechanism that fails for certain. FIX-129's docstring (OP
  L4418-4420) adds the alert without placing it, so it is not a source on the order.
- If (b) holds: (c) the case (a rollback with live broker orders) is one the code says it handles (OP L4403-4408, OP-BL8c); (d) the
  docstring is the only source on the order (AS check E.3, point 2).

**Row 8 — A04 CL-17's count (OPEN POINT).**
- Records:
  - A04 AUDIT L742, Owner: "A04 (the adapter contract); the consumers' owners for their annotations and branches (A10, A11, A12,
    A13; A01 for `main.py`)";
  - A04 RECONCILED TOPIC RECORD L416 lists CL-17 in A10's row;
  - evidence file 5, map row 27 (L83): P2-S024, P2-S036, with no "pointer only" note;
  - A04 CL-17's result (L740): ISSUE; "its consumers depend on Zerodha-only members, codes and fields"; "KNOWN DEFECT not considered:
    an absence".
- The AUDIT's own practice for an inherited ISSUE whose A10 side shows an A10 difference is to count it as an A10 ISSUE record: AE-12
  (A02 K-08, K-29), AE-13 (A05 XC-04), AE-14 (A02 L-14, V-07).
- Inline, uncounted dispositions are used where A10's side is wording (A01 M-31, L488), another topic's text (A09 PS-01, L507), FACT
  only (A03 R-06, L454) or runtime (A06 ET-07, L429).
- The check's suggested inline text itself says "the finding is CL-17's, unchanged, and is not recounted here" (AS check A.2).
- Count: part AS's ISSUE 14 if counted, 13 if not.

**Row 9 — A04 RD-01's A10 side (OPEN POINT).**
- Records: A04 AUDIT L2624, Owner: A04 only (parts RD, OA, RL). A04 RECONCILED TOPIC RECORD L416 lists RD-01 under A10. Map row 36
  (L92): "P1; P2 | P1-S070, P1-S100; P2 CHECK C4 (entry pacing pointer only)"; the "pointer only" note follows the P2 entry.
- The P1 statements' A10 facts are recorded in part AE without naming RD-01: `_fetch_ltp` and the limiter's 30 s wait with the
  swallowed `BrokerRateLimitError` on a quote read (AE-06, L753, added at the AE check); the raw quote reads (AE-13, L842); the waits
  after the cut-off (AE-16, L886).
- RD-01's mechanism (the translator's bucket choice, ZA L2052-2078 as A04 records it) is A04's; A10 has no mechanism in it.
- So no A10 result is lost; what is absent is a cross-reference from the RD-01 row (L1131) to AE-06, AE-13 and AE-16 for the P1 side.

**Row 10 — AL-04 part (i)'s KNOWN DEFECT (OPEN POINT).**
- (a) and (b), section H rows 35-37: the call without `severity`, OP L1906-1910; the signature with `severity` required, no default,
  `alerts/telegram_notifier.py` L348-356; caught and logged, OP L1911-1912. The notifier is built unconditionally (`main.py`
  L2628-2642) and passed at L3078 (AL check A.2.1).
- (c), section H rows 38-40: the step is reached only through `OrderPartiallyTerminated`, published only `if entry.filled_qty > 0`
  (MON L1033); `filled_qty` is assigned only at MON L896, in `_handle_partial`, which runs only for the status in {"PARTIAL"} (MON
  L86, L773-774).
  - A04 AUDIT L4239: which status strings the broker returned, "PARTIAL" included, is not established, and is settled only by "the
    broker API documentation for the SDK version in use, or captured `order_history` responses".
  - A04 MO-02 gave "(c) not established" on the same dependency (A04 AUDIT L3795).
  - A09 (c): "(c) not established" for "a server answer ... whose form is not established".
  - The writer's (c) ("a LIMIT entry partly filled at the broker") does not address the status-string dependency.
  - HISTORICAL only: IA26 L1548, L1693, "no PARTIAL has ever been observed".
- From the user's memory (not a project record): a standing rule (13-Nov-2026) to check authoritative sources, such as the broker's
  official API documentation, before a technical assumption. Together with A04 L4239, this names the evidence that would settle (c);
  this checker contacted no endpoint.
- Count: 1 as carried (sections 1.6 and 14); 0 on the check's reading.

**Row 11 — AL-07's KNOWN DEFECT wording (OPEN POINT).**
- A03 AUDIT L2456: R-04's KNOWN DEFECT (provisional), whose condition (a) names "the OMgr10 subscriber persists each broker-reported
  status snapshot"; L2458, Owner: "A10 (the writer)".
- A04 AUDIT L381 ("MO-04 carries R-04's KNOWN DEFECT for its A04 side (not a new A04 KNOWN DEFECT)") and L4226 ("Carried from A03
  R-04, not counted as an A04 KNOWN DEFECT: 1").
- The check's wording follows that approved precedent. The AUDIT already shows it (L1758) with the draft wording kept, and section 14
  does not count it as a new KNOWN DEFECT.

**Row 12 — AL-M02, the PENDING handoff (OPEN POINT).**
- Code: OP L1061-1065 writes 'PENDING' before the broker call (FIX-071 Part A; section H row 45); the status sets lack 'PENDING'
  (SS L635, L654, L706, L734-736, AL check A.2.5); `commit_to_used` pops the reservation (FM L2206).
- Records: A03 P-07 (A03 AUDIT L1660), A03 P-17 (L1773), A09 RE-11 (A09 AUDIT L1968), A09 RE-28 (L2045, "a reservation-less
  PENDING_FILL row").
- Open Issues Register A09-07 (L4856, L5013-5020): the question put to Rama is in plain words ("a fill being processed while another
  entry is reserved but not placed, or just after a restart"); "Rama answered OPEN on 07-Dec-2026". The term PENDING_FILL is RE-28's,
  not the question's, so "answered OPEN ... on a premise of PENDING_FILL rows" (L1818, L2388; evidence file RS-07) is an
  interpretation through RE-28.
- No A10 count changes and no record changes; whether to raise it through ChatGPT is Claude's (AL check E, open point 3).

**Row 13 — AX-01's KNOWN DEFECT basis (OPEN POINT).**
- Code (section H rows 49-52): no release, the queue write, then re-raise (OP L1433-1465); the queue is a dict built in `__init__`
  (OP L655-659); the prepass gate (OR L844-845, with L301 and L321); the only construction passes no `order_placer` (`main.py`
  L3124-3139).
- A09 (b): "(b) fails only for unwired mechanisms, mechanisms that work as their sources intend, or outcomes that are not certain".
  Both of the check's grounds are of that list: the reader is unwired, and A10's route works as FIX-068 (OP L1434-1437) and the A2
  design state.
- The writer's ground ("A10's write succeeds by language semantics; what fails for certain is the read") is not one of those grounds,
  and on the committed wiring the read is never made.
- Part (v): A09 (c) gives "(c) fails" for "a wiring that the documented set-up does not produce (RE-08 parts (2) and (3))", and the
  restart loss needs a placer-passing wiring.
- Section 8.5's A01 line (L2105) still states "(b) holds for the read on this wiring", which the A09 reading contradicts; the check's
  corrected text is beside it.
- A04 CS-08's own "(b) holds" stays A04's. Outcome on both readings: not given.

**Row 14 — A05 DC-08 as a records observation (OPEN POINT).**
- A05 AUDIT L2636 labels `signals/webhook_receiver.py` L958 "A10's, interface only"; L2641, Owner: "A10 (the stored form of
  `triggered_at`, interface only)".
- MASTER_SYSTEM_INVESTIGATION_INDEX L102 lists `webhook_receiver.py` among A06's paths (heading "### A06").
- No A10 file reads or writes `signals.triggered_at` (AX check A.2; OM L718-724 writes only `trade_id`).
- The A09 AUDIT's definition (section 1.6, L72: "a true discrepancy found in a project record") fits; A05's record is unchanged
  either way.

**Row 15 — the instruction attributed to Rama on wording-only differences (OPEN POINT).**
- No project record: the Decision Register, the registers and the Documents at `2a43913` were searched for "wording-only", "wording
  only" and "cosmetic", and none holds such an instruction; none of the four part briefs contains it.
- From the user's memory (not a project record): a stated standing preference to skip minor and non-value-added points and raise
  only substantive ones, for reviews and handoffs.
- The approved method:
  - A01 rule L50: "a comment mismatch ... is an ISSUE";
  - the A09 AUDIT carries wording parts as minor ISSUE parts (L955-956, "(ii) is wording"; L969);
  - project instruction 12 and Document 05, section 10: minor points are listed for Rama to decide.
- Where the instruction is applied: the method statements L1570 and L1936; AL-07 part (iii) (L1758: the REJECTED and EXPIRED literals,
  which the record also calls a no-effect MATCH part, A03 P-06's A10 side); AL-09's dropped rehydrate-key text (L1790), where the
  check gives a substantive reason (read whole, the docstring states the key, OP L784-788).
- In both places a text was dropped, the AUDIT gives a reason besides the instruction; the instruction itself has no record.

**Row 16 — missed items carried as extensions (OPEN POINT).**
- AL-M01 in AL-08 (L1771) adds a second cause: a NULL `entry_actual_price` left by a failed `record_entry_fill` (AL-15), which A10's
  caller turns into 0.0 (OP:2706, `or 0.0`) and passes to the target-retry clamp (OPL:560).
  - AL-08's KNOWN DEFECT (c) (L1773) and its latent basis (L1775) are written only for the first cause (a PARTIAL poll with a falsy
    average); no condition or basis is stated for the NULL cause; AL-08's (d) is "not tested".
  - OPL:281-282 ("0.0 -> fail open, no polarity check") is a text on the clamp's side bearing on (d).
  - So the finding is counted, inside AL-08's ISSUE, but its tests are not stated for that cause.
- AL-M02 (L1818, L1835, L1837) is handoff wording only: A10's own 'PENDING' write is AL-14's MATCH (OP L1061-1063); the sets and caps
  are A03's and A09's. No A10-side finding is left uncounted.
- AX-M01 (L2056, L2107) is A12's fallback read of A10's private `_fill_map` (OR L3447-3465), unreached on the committed wiring; A10
  has no mechanism in it. Nothing is left uncounted.
- The checks themselves proposed no new record: AL check D ("No new ISSUE, MATCH or UNKNOWN record is needed ... (no new count)") and
  AX check D ("no separate A10 ISSUE ... No count changes"). The assembly followed the checks rather than its own brief's rule.

**Row 17 — AS-08's text left unaligned (OPEN POINT).**
- The corrected INTERPRETATION (L1279) reads: "`notifier.send` is a synchronous call ... the cancel always waits for the send to return,
  up to the configured deadline ...".
- AS-14 point 8 is corrected to the same effect (L1366: "how long the synchronous `notifier.send` call ... delays the broker cancel").
- Still carried, and inconsistent with both: the UNKNOWN part (L1282, "whether the alert can delay the cancel (A10-U-13)"), the
  severity clause (L1282, "(i) could delay a cancel, not established") and section 6.5's A14 row (L1441, "whether `notifier.send` is
  synchronous and can delay the broker cancel").
- The evidence (YAML L393-396; CL L989-992) supports the corrected reading; the three texts follow from it ("how long", not
  "whether").

**Row 18 — NOT SUPPORTED parts applied as corrections (Note).**
- No check gave a record-level NOT SUPPORTED verdict: AL check E, L326-330 ("NOT SUPPORTED 0 as whole records (two parts inside
  corrected records ...)"); AX check E, L359-364 ("one parenthesis inside AX-01 NOT SUPPORTED as written").
- The checks supplied the corrected texts (AL check A.1, AL-01 and AL-09; AX check A.1, correction 1).
- The draft wording is kept below each (L1670-1673, L1790, L2052); nothing is deleted.

**Row 19 — optional suggestions not applied (Note).**
- The AE check's suggestion is less optional than row 19 states. Its D (L112) says "part AS may wish to name the adapter's input
  refusals", but its A.1 (AE-05) says "part AS should be told that AE-05 relies on A10-AP-13's escape route for adapter-refused
  inputs".
- AE-05's cross-reference (L741) points to "AS-02, A10-AP-13" for that route. AS-02's text (L1188-1200) names an unknown protocol's
  `ValueError`, `RateLimitAbortedError`, a raising kill-switch check and the margin-cache call, but not the adapter's ZA13
  `ValueError` (ZA L539-540, L555-560).
- The pointer therefore resolves to AS-02's class of finding (the loop's handlers catch only `BrokerError` subclasses, OP L1358,
  L1403, L1433, L1466), not to a named case.
- The AX check's `core/events.py` L252-258 is optional; it is numbered IS-192, "considered; no record changed"; its example is the
  paper-synth thread.

**Row 20 — the "considered and not given" count, 26 or 27 (Note).**
- By the literal result-field wording: 27 (AE 11, AS 10, AL 4, AX 2); 28 with AL-04 (i) on the check's reading.
- By the parts' own lists: 26. Section 6.6 (L1456) lists nine and omits AS-01, whose result field (L1182) reads "considered and not
  given: (a) fails — no mechanism reads the strategy's protocol (an absence, not a failing mechanism)".
- By the AUDIT's own convention (section 1.6, L61, from A09 L73, "where a record concerns a wording or design difference with no
  mechanism to test, it says 'not considered'"), with the approved A04 AUDIT's same treatment of CL-17 (L740: "KNOWN DEFECT not
  considered: an absence, not a mechanism that fails (condition (a) fails)"):
  - AS-01, AE-10 (i) (L810) and AE-12 (L836) are "not considered";
  - which gives 24 (AE 9, AS 9, AL 4, AX 2), or 25 with AL-04 (i) on the check's reading;
  - AE-05, AE-14, AL-03, AL-05 and AL-06 (ii) already follow that convention.
- The parts are not internally consistent: part AE lists AE-10 and AE-12 as considered while classing AE-05 and AE-14 as not
  considered. The section 1.6 and section 14 figure depends on which classification is applied (section G, G-1).

## L. Summary counts and corrections for Claude
STATUS: DONE

### L.1 Summary counts

| Check | Result |
|---|---|
| A. Items | 204 of 204 disposed once, each in its allocated part; none missing, duplicated or misplaced |
| A. Record IDs | 94 (AE 32, AS 32, AL 20, AX 10): the 93 draft IDs each once, plus AE-36 (AE-M01); five missed items carried where the checks placed them |
| B. Check verdicts | AE 7, AS 6, AL 7, AX 4 CORRECTED records, plus 1 AS and 11 AX disposition rows (A04 CL-17; the ten D-49 rows and PR-10) and the checks' additions: all applied with the draft wording kept, except one (B-1); the four contested KNOWN DEFECT readings (AE-16, AS-08 (i), AL-04 (i), AX-01) and AX.5's A01 line carried as OPEN POINTs, as the assembler's brief requires; 59 of 60 quoted draft wordings verbatim (one with a section renumbering only) |
| C. Fields and categories | all eleven section 5.4 fields in all 44 ISSUE and UNKNOWN records; categories stated for every record and table; no gap |
| D. Cross-part | splits counted once (A10-AP-04 four ways; AE-08; AS-11 (iii)); the four marked double counts the only ones; every pointer resolves; handoffs to the owning topics; no boundary breach; one unresolved internal reference (L-13); one contradiction inside AS-08 (L-02) |
| E. Inherited items | 140 IDs and owners unchanged; nothing reclassified; AL 38/38 and AS 36/43 quote the direction exactly (AS's 7 others marked elisions); AE 26/37 exactly, 8 with treatment words dropped unmarked (E-1); AX quotes no status or treatment (E-2); the AS header's column order reversed (E-3) |
| F. Intent sources | IS-001 to IS-211 contiguous, each once; 233 part references resolve; the check additions numbered except the v2 spec L192 (F-1); RS-05 and RS-09 without IS numbers, RS-05 without a line (F-2); IS-193 a code line entered as intent (F-3); every section 5.1 family covered, environment variables by name |
| G. Results and labels | KNOWN DEFECT given 1 as carried (0 on the AL check's reading); considered and not given 27 by wording, 26 by the parts' lists, 24 on the AUDIT's own section 1.6 convention (G-1); two "latent" bases outside the definition (G-2); UNKNOWNs kept; no design or fix |
| H. Code | 58 record statements at 970aabf (AE 18, AS 15, AL 15, AX 10): all confirmed |
| I. Totals | every count of sections 1.5, 2, 14 and the parts' n.6 recomputed by the checker's own scripts: all agree (ISSUE 40, UNKNOWN 5, MATCH 48, not counted 1; minor 14, latent 23; 112 / 22 / 6 by kind) |
| J. D-17 and S3 | scanner 0 findings on both files; no working path; working-material words only in the method summary; two residues (L-12, L-13); four attributions to Rama without a project record at `2a43913` (J items 1-4; L-14, L-15) |
| K. 15.4 rows 1-20 | evidence given for each; nothing decided |

### L.2 Corrections for Claude (file; location; current text; correct text; evidence)

"AUDIT" = `A10_AUDIT_2026-12-09.md`; "EVID" = `evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md`. Each correction keeps the existing
markers; where a text is replaced, the AUDIT's own convention ("corrected at check" or a Claude marker, with the earlier wording kept)
applies.

| # | From | File; location | Current text | Correct text | Evidence |
|---|---|---|---|---|---|
| L-01 | B-1 | AUDIT section 6.1 (a), L1063 | "No environment variable decides any behaviour in this part's scope (names only would be recorded; there are none to record)." | "No environment variable decides any placement route in this part's scope; whether its two alerts (ORDER PLACED, ORDER REJECTED) are sent depends on the notifier that `main.py` L2628-L2640 builds from the variable named by `alerts.telegram.bot_token_env` (TELEGRAM_BOT_TOKEN, `config/system_config.yaml` L388) and the channel variables TELEGRAM_CHANNEL_PRIMARY and TELEGRAM_CHANNEL_SECONDARY (L416, L419), with `telegram.enabled`; names only; A14's (AS-08, AS-11) (corrected at check: AS check C.1 (a))", the draft wording kept | AS check C.1, row "(a) Environment variables"; EVID L368 |
| L-02 | D; K row 17 | AUDIT AS-08, L1282 (UNKNOWN parts; severity) and section 6.5 row A14, L1441 | "UNKNOWN parts: whether the alert can delay the cancel (A10-U-13)"; "(i) could delay a cancel, not established"; "whether `notifier.send` is synchronous and can delay the broker cancel that follows it" | "UNKNOWN parts: how long the alert delays the cancel (A10-U-13, narrowed)"; "(i) the cancel waits for the send, up to the configured deadline; the wait's length is runtime"; "how long the synchronous `notifier.send` (M-A2 deadline, committed 8 s) delays the broker cancel that follows it" | consequential on AS check A.1 (AS-08) and AS-14 point 8 (L1279, L1366); YAML L393-396; CL L989-992 |
| L-03 | D; K row 19 | AUDIT AS-02, L1188-1200 | the exits named: an unknown protocol's `ValueError`, `RateLimitAbortedError`, a raising kill-switch check or margin-cache call | add the adapter's ZA13 input refusal (`ValueError`, ZA L539-540, L555-560), on which AE-05 (L741) relies — or have AE-05 say that AS-02 holds the class, not the case (Claude's choice) | AE check A.1 (AE-05): "part AS should be told that AE-05 relies on A10-AP-13's escape route for adapter-refused inputs"; AE check D |
| L-04 | E-1 | AUDIT section 5.2.3 L653, L654, L659, L660, L663, L664, L665, L668 and their copies in section 4.1 L376, L377, L382, L383, L386, L387, L388, L391 | treatment fields ending "T3 (Open Issues Register A09-nn)" (PD-11: "A09 batch 2, group PD-D, T3 (Open Issues Register A09-40)") | restore ": treatment OPEN" in each (PD-12, PS-09, RE-07, FL-01, FL-11, FL-19, XC-01), and for PD-11 the direction's full treatment "A09 batch 2, group PD-D, T3 for part (i) and T3 for part (ii): treatment OPEN (Open Issues Register A09-40); the MATCH and UNKNOWN parts not treated" — or mark each shortening "(…)" | direction Revision 1, section 5, L260, L261, L270, L272, L277, L283, L285, L292 |
| L-05 | E-2 | AUDIT section 4.1 lead, L349; section 4.3, L557 | L349 "(the classification, status and treatment quoted unchanged ...)"; L557 "... by script: 37, 43, 38 and 22 of 22 equal" | L349: add "(part AX's table gives each item's owner and a short label, not its status and treatment)"; L557: "37 (with elisions), 43 (with elisions) and 38 equal; part AX quotes no classification, status or treatment, and its check compared dispositions, owner texts and the D-49 rows" | AUDIT L1976-1999; AX check A.2, B |
| L-06 | E-3 | AUDIT section 6.2.3 header L1115; section 4.1 L395 | "Classification; treatment; status" | "Classification; status; treatment" | the cells' order; direction section 5 column order ("ID \| classification \| status \| treatment") |
| L-07 | F-1 | EVID section 2.6 (a) (new row) and section 5, documents row (L370) | no IS row for `docs/v2_design_spec.md` L192 | a new IS row: document; `docs/v2_design_spec.md` L192 (P11b's "force-exit partials"); 2026-04-17 as A04 MO-12 dates it; HISTORICAL; part AX (section 8.1.3) and AX check A.1, AX-06 (1); and its number in L370 | AUDIT L1944; AX check A.1, AX-06 (1) |
| L-08 | F-2 | EVID section 4, RS-05 (L350) and RS-09 (L354); IS-208 (L276) | RS-05 "A07 RPQ-1 (24-Nov-2026, as the A07 records give it)", IS "—"; RS-09 IS "—"; IS-208 "Parts citing it": the AL and AX checks only | RS-05: "A07 RPQ-1 (A07 AUDIT L90; 24-Nov-2026)" with an IS number; RS-09 with an IS number (Open Issues Register L40); IS-208: add parts AE (AE-16), AS (section 6.1), AL (AL-04), AX (AX-01) | A07 AUDIT L90; Open Issues Register L40; AUDIT L889, L1716, L2052 |
| L-09 | F-3 | EVID IS-193, L261 | family "comment / docstring"; label HISTORICAL; "the dashboard returns each strategy file's declared `order_protocol` for display" | family: code at the interface (A15's), FACT (actual behaviour), not an intent source; or remove it from the IS list and keep it as AS-M01's handoff fact | AS check D (AS-M01: "FACT: ... returns `"order_protocol": s.get("order_protocol")` (L79) for display") |
| L-10 | G-1; K row 20 | AUDIT section 1.6 L62; section 14 L2336-2340; section 15.4 row 20; AS-01 L1182, AE-10 L810, AE-12 L836, or section 6.6 L1456 | "Considered and not given: 27 ... (28 ...); the parts' own lists ... name 26" | Claude to choose one classification for "(a) fails: no mechanism" and apply it in every record and tally: on the AUDIT's own convention (L61) AS-01, AE-10 (i) and AE-12 read "KNOWN DEFECT not considered: (a) fails (no mechanism)" and the count is 24 (25 on the AL check's reading); otherwise AE-05, AE-14, AL-03, AL-05, AL-06 (ii) are "considered" and the count rises | AUDIT L61 (A09 AUDIT L73); A04 AUDIT L740 (CL-17); the records cited |
| L-11 | G-2 | AUDIT AE-36 L904; AE-16 L891; section 5.6 L961; section 14 L2349-2353 | "latent: the case needs a delay of about six to nine minutes or more ..."; "latent: the case needs a delay of at least about 12 minutes ... followed by limiter waits or 429 answers" | Claude to decide: keep "latent" with a basis of a kind section 1.6 (L59) lists, or give no severity word with occurrence UNKNOWN (latent tally then 21 or 22) | AUDIT L59 (A09 AUDIT section 1.6) |
| L-12 | J | AUDIT section 8.1.1, L1931 | "FACT (manifest): ... (manifest row "A04 CG-02 INH AL")" | "FACT (the allocation, section 2.4): ... A04 CG-02 is allocated to part AL (section 2.4, L246)" | D-17; AUDIT L246 |
| L-13 | D; J | AUDIT section 1.3, L25 | "... was inexact and was corrected by Claude during the work (section 1.5)" | "(sections 2.5 and 8.1.1)", or state the correction in section 1.5 as the assembler's brief required ("sections 1 and 2 state this split") | AUDIT L35-53 (no such text); L329, L1931 |
| L-14 | J | AUDIT AL-09 result field, L1790 | "keeps `hard_kill` (Rama, Decision 7)" | "keeps `hard_kill` ("Rama, Decision 7, 22-Jul", the legacy comment's own attribution, OP L152; HISTORICAL; not a project record; RS-12)" | OP L141-160 (section H row 44); EVID RS-12 |
| L-15 | J | AUDIT section 1.5, L37; section 5.1.1, L569 | "was approved by Rama on 09-Dec-2026"; "(approved by Rama, 09-Dec-2026)" | add "(to be recorded as D-50 with the AUDIT commit)", as L39 and L52 do; and record in D-50 the Rounds 4-6 effort change against D-48's "high effort" and its clause "A change to this method ... is brought to Rama and ChatGPT before it is applied" | Decision Register L674 (D-48), L688 (D-49) at `2a43913`; the plan, L49 and section 4 |
| L-16 | K row 9 | AUDIT section 6.2.3 row A04 RD-01, L1131 (and L411) | the pointer to A04 with the OPEN POINT | Claude to decide; the evidence supports the pointer, with a cross-reference that the P1 side's A10 facts (P1-S070, P1-S100) are recorded in AE-06, AE-13 and AE-16 | A04 AUDIT L2624; map row 36 (evidence file 5, L92); AUDIT L753, L842, L886 |
| L-17 | K row 16 | AUDIT AL-08, L1773, L1775 | KNOWN DEFECT (c) and the latent basis written for the PARTIAL-poll cause only | Claude to decide: state (c), (d) and the basis for the AL-M01 cause (a NULL `entry_actual_price` left by a failed record, turned into 0.0 at OP:2706), or say that the tests cover the first cause only | AUDIT L1771; OPL:281-282 (as cited in AL-08); AL check D (AL-M01) |

By section: B 1 (L-01); D 3 (L-02, L-03, L-13); E 3 (L-04 to L-06); F 3 (L-07 to L-09); G 2 (L-10, L-11); J 3 (L-12, L-14,
L-15); K 2 (L-16, L-17). Total 17: 12 text corrections that the evidence supports directly (L-01, L-02, L-04 to L-09, L-12 to L-15) and 5 choices
for Claude with the evidence named (L-03, L-10, L-11, L-16, L-17), besides the decisions of section K rows 1 to 15. None changes an ISSUE, UNKNOWN or MATCH count by itself; L-10 and L-11 change only the
KNOWN DEFECT "considered" tally and the "latent" tally; K rows 1, 6 and 8 can change the MATCH or ISSUE totals (MATCH 47 or 48;
ISSUE 39 or 40; part AS 13 or 14).

### L.3 Items for the main session (memory)

Two facts in sections K and J come from the user's memory, not from a project record: the standing preference to skip minor and
non-value-added points in reviews and handoffs (bearing on K row 15), and the standing rule (13-Nov-2026) to check authoritative
sources such as the broker's official API documentation before a technical assumption (bearing on K row 10, AL-04 (i) (c), and
AL-08 (c)). No memory text asked for any action. Nothing new needs saving to memory from this check.
