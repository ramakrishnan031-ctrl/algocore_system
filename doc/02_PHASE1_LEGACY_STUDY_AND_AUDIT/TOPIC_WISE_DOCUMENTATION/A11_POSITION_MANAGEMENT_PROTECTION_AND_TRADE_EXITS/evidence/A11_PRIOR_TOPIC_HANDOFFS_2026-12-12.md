# A11 evidence: prior-topic handoffs, M1 records and pointers

**Status:** DRAFT — assembled at Round 9 (run 15), checked at Round 10 (run 16), corrected at Claude's independent final check (13-Dec-2026) and passed by ChatGPT's step-5 review (13-Dec-2026); its Source line corrected before the commit for the validator's check S3 (13-Dec-2026); not approved.
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: built at assembly (D-52 D4) from ledger Revision 3, the inherited-item entries of the seven assembled A11 part evidence files (each holding its part's draft text, its check's notes and the E4 corrections) and the checks' sections C. Nothing is reclassified, and no item is answered here that its part did not answer. Second version, 2026-12-13, at Claude's independent final check after the assembly check (Round 10, run 16); each change is marked with its point in Claude's Round 10 final check record (F-nn): checked at the assembly check and at Claude's final check; no change. Third version, 2026-12-13, before the commit, after ChatGPT's step-5 review: the Source line names the working files by their paths inside the helpers' working tree, saved on the temporary branch `wip/a11-fieldwork`, instead of by machine paths, which the validator's check S3 does not allow in this repository; no other change.
**Purpose and scope:** Gives, once for each, the 100 L1 items, the 9 L2 items, the 54 M1 records, the 6 M2 pointers and the 25 Open Issues Register entries of ledger table L4 (a), with the ledger's own fields, the A11 parts and statements that hold A11's side, the check's verdict on that side and the A11-side disposition; then the ledger's reconciliation notes M3 to M6 and its section 8, as facts. Every item keeps its original topic, ID, owner, classification, status and treatment (D-52 D2 and D3).
**Source:** ledger Revision 3 (`inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt`, SHA-256 b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad); the seven A11 part evidence files in this folder; the seven checks' sections C (`P1/A11_P1_CHECK.md` to `P7/A11_P7_CHECK.md`); Claude's E4 records of Rounds 2, 4, 6 and 8 and the Round 8 addendum (`inputs/assembly/`); the part plan's annex 3 (`inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt`, from L399). The paths are inside the helpers' working tree, saved on the temporary branch `wip/a11-fieldwork` (D-52 D4); these working files are not kept in this repository (D-17). Legacy code is cited only as the parts cite it (baseline `970aabf`, D-21).
**Related documents:** the A11 STUDY (`A11_STUDY_2026-12-12.md`, section 15); the seven A11 part evidence files (EV-P1 to EV-P7, listed in the STUDY, section 20); `A11_SOURCE_FILE_INVENTORY_2026-12-12.md`; the Decision Register, D-42, D-48, D-49, D-52 (D2, D3); the approved A01 to A10 RECONCILED TOPIC RECORDS (their A11 owner rows); the Audit Findings Register and the Open Issues Register (the items' and entries' own records).

## 1. Conventions

(a) Sources. Ledger Revision 3 gives every item and its fields. The A11 side comes from the parts' inherited-item
entries: EV-P1 section 10, EV-P2 section 11, EV-P3 section 10, EV-P4 section 12, EV-P5 section 12, EV-P6 section 11
and EV-P7 section 13 (P7's entries sit inside its statements P7-S113 to P7-S115). The checks' sections C give the
verdicts (quoted in (h)). D-52, as the Decision Register gives it:

> (D2) Option (a): A11 examines its own side of 109 inherited items: the 100 items of the A11 owner rows of the approved
> A01 to A10 RECONCILED TOPIC RECORDS (A01 section 15, the others section 15.2: A01 9, A02 6, A03 17, A04 24, A05 12,
> A06 2, A07 none, A08 11, A09 9, A10 10), and nine items that A10 disposed of as pointers to A11 and that no A11 owner
> row lists: seven of D-49's eleven items (A05 IN-07; A04 PR-10, PR-11, CG-02, CG-05 and CG-07; A09 FL-27) and A05
> LF-13 and LF-17 (A10 AUDIT, section 8.2.3). (D3) Option (a), the form of D-42: A11 examines its own side of the 54
> AUDIT records of A01 to A10 whose Owner text names A11 and which no owner row hands to A11 (16 ISSUE or UNKNOWN and
> 38 MATCH: A01 2, A02 8, A03 17, A04 11, A05 3, A07 1, A08 4, A09 3, A10 5), and lists with pointers the six Audit
> Findings Register rows that name A11 in another field (A04 CL-10 and OA-07; A05 CA-10 and HA-03; A08 FC-16; A09
> PD-03). Under D2 and D3, every item and record keeps its original topic, ID, owner, classification, status and
> treatment; earlier topics' Open Issues Register entries stay with their topics; A11 records its own side only.

(b) Each item appears exactly once, in ledger order: 100 L1 items (section 2), 9 L2 items (section 3), 54 M1 records
(section 4), 6 M2 pointers (section 5) and 25 L4 (a) entries (section 6). The four L4 (b) entries, which the ledger
counts apart, are copied after the 25. Counts made by script (tools/build_ho.py): 100, 9, 54, 6, 25; 200 part entries
in the seven evidence files, each placed under its item.

(c) Fields. The ledger ID, the original topic and ID, the owner text, the classification, the status and the
treatment are copied unchanged from Revision 3, with its own "…" truncation marks and its line; so are the "Sources"
line and the receiving-side question of each L1 and L2 item, and each M1 record's header, title and owner text.
Nothing is reclassified.

(d) Parts. For L1 and L2 items, the parts named in the ledger's receiving-side question, the first named answering
(primary) and any later one adding its side; for M1 records and M2 pointers, the plan's annex 3 (primary first).

(e) Statements holding the A11 side. The statement IDs cited in the part's entry, from its final text only (not its
Check, Resolution or draft-wording lines), in the order of citation and with ranges as written; for P1 the entry's
answering statements are included; for P7 the holding statement (P7-S113, P7-S114 or P7-S115) comes first. Where
the entry sits: "EV-Pn s.x (Lnnn)" is the section and line in the assembled evidence file.

(f) Check verdicts. P1, P2, P5, P6 and P7 give a table in section C: the item's row is copied cell for cell, each
cell after its column heading, with the check's line. P3 and P4 give section C in prose: the general verdict is
quoted in (h), and any sentence of section C that names the item is quoted at the item.

(g) Disposition. One of: "pointer to" the statements (the six M2 pointers, D-52 D3); "stays UNKNOWN" (an item or
record whose ledger classification or status is UNKNOWN / NOT ESTABLISHED, or whose entry says the record stays
UNKNOWN: the A11-side facts are recorded and the UNKNOWN stays with its topic); otherwise "answered", with the labels
that the cited statements carry in their assembled form. Then, where they apply: the correction marks in the entry
(fields or answer text corrected at check or at E4, with the reference); for P7's L1-085, R-08 and R-06, the
correction of the holding statement (P7 CHECK section C; upheld in the Round 8 record, section 2); for P5's L1-016,
L1-034, L1-088, R-19 and R-10, the precision notes accepted in the Round 6 record, section 2 (assembly ledger row
C130); and the cited statements that carry a correction at check or at E4. The disposition gives the parts' answers;
it adds no fact and decides nothing.

(h) The checks' sections C, other than their table rows, as the checks give them:

- P1 CHECK section C (P1/A11_P1_CHECK.md, L248-L279), its text other than the table rows:

  > Compared: the draft's section 10 (fields copied, it says, from ledger Revision 1) against ledger Revision 2
  > (inputs/A11_INHERITED_HANDOFF_LEDGER_REV2_2026-12-11.txt, table L1 L716-777 and section 7 L1191, L1329, L1341,
  > L1345), and, for every item, the register lines the ledger cites in algocore_system at 1c164c9
  > (doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md, "AFR";
  > A10_AUDIT_2026-12-09.md; A09_AUDIT_2026-12-06.md; OPEN_ISSUES_REGISTER_2026-11-05.md, "OIR"). AFR cells were split
  > with escaped pipes respected (the Rev2 method).
  > Result: every ID exists at the cited line and belongs to the stated topic; no owner, classification, status or treatment
  > was changed by the writer. The one inherited-item discrepancy is L1-093 (A10 AS-11): the draft's Classification,
  > Status and Treatment are Revision 1's shifted fields; Revision 2 and the register give the values above, and section 10
  > must carry those (Owner is right). The plan's answering order quoted in 10.2 (R-15, R-52, R-53: P3 first; R-49: P5
  > first) matches annex 3 of the plan. The draft's section 10 preamble says "Revision 1"; with Revision 2 the only change
  > for P1's items is L1-093.
  > STATUS: DONE

- P2 CHECK section C (P2/A11_P2_CHECK.md, L304-L385), its text other than the table rows:

  > STATUS: DONE (16 L1/L2 items, 6 M1 records, 1 M2 pointer; one field discrepancy, L1-090; line references are Revision 1's)
  > ### C.1 Basis and completeness
  > - Ledger Revision 2 (header). P2's allocation: part plan Revision 1, P2 section (L152-165), annex 2 (L386-396) and
  >   annex 3 (L399-418), with Revision 2's corrected L3 ranges (ledger L14-17).
  > - L1/L2: Revision 2 gives P2 a bracket on 16 items (receiving-side questions at ledger L91, L126, L161, L224, L399,
  >   L672, L714, L756, L763, L777, L784, L799, L806, L813, L848, L855): the 11 primary items of the part plan (L164-165)
  >   and five added-side items ([P4, P2] L1-011, L1-045; [P5, P2] L1-084; [P1, P2] L1-097, L1-099). The draft lists
  >   exactly these 16 (draft section 11.1, 11.2): none missing, none extra.
  > - M1: annex 3 gives P2 four primary records, R-09, R-21, R-28, R-29 ("P2 4", L413), and two added sides, R-38 ("P6
  >   (P2)") and R-49 ("P5 (P1, P2 cite the carve-out calls)"); M2: A04 OA-07 to P2 (L417). The draft lists exactly these
  >   (section 11.3, 11.4).
  > - Each item's ID and topic exist in Revision 2 as the draft states them. Owner, classification, status and treatment
  >   were compared field by field (whitespace-normalised) with the draft's copies; where Revision 2 was checked against the
  >   register it cites (algocore_system doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md,
  >   split on unescaped pipes), the register agrees with Revision 2: GA-02 (AFR L1748) and OA-16 (AFR L780).
  > - The draft reclassifies nothing: no statement carries ISSUE, MATCH or KNOWN DEFECT (provisional) (draft L6-11,
  >   L1162-1163, L1279-1280).
  > ### C.2 Item by item (Revision 2 line, with the draft's "ledger" line in brackets)
  > ### C.3 Discrepancies
  > 1. L1-090 (draft L1180-1185): the draft's classification, status and treatment are not Revision 2's. Revision 2
  >    (L711-712): Classification "UNKNOWN / NOT ESTABLISHED, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. UNKNOWN
  >    parts (a) to (f): no source states which P&L, which day key, w…"; Status "UNKNOWN / NOT ESTABLISHED (no
  >    treatment)"; Treatment "None (UNKNOWN / NOT ESTABLISHED items receive no treatment)". The register agrees (AFR
  >    L1748). The draft's three values are three other cells of that AFR row (the evidence cell "FACT (re-read): …", the
  >    discussion cell "07-Dec-2026, A09 issue discussion batch 1 …" and the cell "not established. (AUDIT line 3395)"):
  >    the Revision 1 field shift that Revision 2 corrects (ledger L9-13). The owner text matches. The three fields must be
  >    replaced by Revision 2's; no A11-side statement rests on them (the six statements cite only the code).
  > 2. Line references: every "ledger Lnnn" in the draft (section 11; the OIR entries; FH-35 "L909-912" and FH-36
  >    "L913-916" at draft L974 and L1140; M2 "L1092-1094" at draft L1262) is a Revision 1 line number, 12 below Revision 2's (for
  >    example L1-001 L74 against L86, R-09 L1155 against L1167, FH-36 L913-916 against L925-928). Section 11's STATUS says
  >    the fields were copied from "Revision 1" (draft L1161). Apart from L1-090, the copied fields are the same in
  >    Revision 2; the line numbers should be Revision 2's.
  > 3. R-49 (draft L1255-1258): the owner text replaces a parenthesis with "(…)", while section 11's STATUS says a "…" is
  >    the ledger's own truncation (draft L1161-1162). Minor; no field changes.
  > ### C.4 L3 rows as P2 uses them (Revision 2, section 4)
  > - FH-08: Revision 2 corrects the DELIVERY branch to FEE L151-177 with its comment L146-150; the draft still gives
  >   FEE L150-175 and the routing at FEE L178-179 (actual L179-180) at P2-S103 and P2-S209 (j) (draft L516, L1381):
  >   corrected in section A.
  > - FH-11: Revision 2 keeps "TgtOnlyResult LIM:113-133"; the dataclass is LIM L112-128 (decorator L112, class L113,
  >   fields L121-128; L129-133 are blank lines and the "Helpers" banner). The draft follows the ledger (P2-S064,
  >   corrected; draft L240). The over-extension is the ledger's own.
  > - FH-21: OP L453-472 (decorator L453, class L454, fields L463-472) as Revision 2 corrects it (ledger L16-17); the
  >   draft uses this range (P2-S077; draft L377). Open point 9.
  > - FH-24: Revision 2 gives OP:3491-3778; the body ends at L3776 (L3777 blank, L3778 a separator comment). The draft's
  >   L3491-3777 is equivalent.
  > - FH-35 (Rev 2 L921-924) and FH-36 (Rev 2 L925-928): quoted right; line numbers Revision 1's (C.3 (2)). The FH-36
  >   calls the draft cites (LIM L560; OP L2715, L2720, L3565, L3570) are the row's (calc_tgt_price OP L2715, L3565;
  >   _resolve_fill_rr OP L2720, L3570) and annex 2's P2 list (LIM L560; OP L3565, L2715).
  > - FH-12, FH-14 (caller OP L3763), FH-17 (calls OP L2753, L2776, L3698, L3856), FH-18 to FH-20, FH-22, FH-23 and FH-25
  >   to FH-29: the draft's ranges match Revision 2.

- P3 CHECK section C (P3/A11_P3_CHECK.md, L173-L202), its text other than the table rows:

  > STATUS: DONE
  > Checked against ledger Revision 2 (SHA-256 d24dceb6...9b0cba, MATCH) and, for the M2 pointer, the A05 AUDIT record.
  > - Allocation: the ledger's L1 items whose receiving-side question names P3 are exactly the 23 the draft answers (21
  >   primary: L1-004, L1-005, L1-009, L1-010, L1-015, L1-026, L1-030, L1-031, L1-035, L1-040, L1-044, L1-047, L1-053,
  >   L1-058, L1-059, L1-060, L1-062, L1-068, L1-083, L1-087, L1-094; added side: L1-025 [P5, P6, P3], L1-091 [P1, P3]);
  >   no L2 item names P3. Table L3: FH-05 (P1, P3) and FH-38 (P3 cited: "CO:123-133 ... C9") as the draft records.
  > - Fields: for every one of the 23 items the ID, the title, the owner text, the classification, the status and the
  >   treatment in draft section 10 match Revision 2 word for word (ledger L107-L742 entries); nothing is reclassified,
  >   and the topics' own IDs are unchanged.
  > - Answers (A11-side facts): all supported by the code as checked in section A, with these qualifications:
  >   (i) L1-004: "none of them is a registration condition" is inexact: `_enabled` (STM L254-258) and the duplicate test
  >   (L260-264) act at registration; what STM lacks is any selection condition (protocol, CO-ness) at registration.
  >   (ii) L1-009: the OP4 part rests on P3-S113, whose interpretation is corrected (OP4's "inside place()" is right about
  >   the call chain, OP L996 -> OM L208); the unused import stands.
  >   (iii) L1-059 and L1-060: the answers are right ("synthetic gap candles carry the previous close"); the conflicting
  >   sentence is in P3-S046 (corrected), and P3-S034's third case cannot occur (corrected).
  >   (iv) L1-026, L1-031: add P3-M01 (rows left by an untracked unregistration in the shutdown and start-up windows).
  > - M1 records: R-07, R-13, R-15, R-24, R-30, R-40, R-42, R-43, R-44, R-52, R-53 (P3 first) and R-09 (added side)
  >   exist in ledger section 7 with the topic, ID, classification, status and owner text the draft copies; the plan's
  >   annex allocates them as the brief says (P3 primary count 11). R-07 stays UNKNOWN (multiplicity is A10's); its A11
  >   facts (STM's CO-row read, BEM's SL-row read, SBM's product subquery: `LIMIT 1`, no ORDER BY) are right.
  > - M2 pointer A05 HA-03: the quoted text is in A05_AUDIT_2026-11-15.md L1557 ("whether a consumer elsewhere did is its
  >   owner's (A08, A11, A18)"); the P3 pointer statements are right.
  > - Open Issues Register entries cited (A04-26, A05-02, A05-14, A05-20, A05-21, A05-22, A05-55, A09-38, A10-17,
  >   A10-39) appear in ledger table L4 with the subjects the draft gives; they stay with their topics.
  > - Inherited-item discrepancies: none in IDs, owners, classifications, statuses or treatments.

- P4 CHECK section C (P4/A11_P4_CHECK.md, L219-L226), its text other than the table rows:

  > STATUS: DONE (no discrepancy)
  > - Primary items (27; draft 12.1): L1-007, L1-008, L1-011, L1-014, L1-028, L1-029, L1-033, L1-043, L1-045, L1-049, L1-061, L1-071 to L1-081, L1-086, L2-04 to L2-07. Added side (5; draft 12.2): L1-048, L1-052, L1-059, L1-089, L1-092. Each title, original owner text, classification, status and treatment in the draft matches ledger Revision 2 exactly (compared line by line), and the set matches BRIEF_P4's allocation (L64-73), including the part tags of the shared items ([P4, P2] on L1-011 and L1-045, [P4, P7] on L1-028).
  > - M1 records (13; draft 12.3 and 12.4): P4 first R-10, R-16, R-23, R-45, R-46, R-47, R-48, R-51; added side R-07, R-09, R-15, R-41, R-43. Header lines, summaries and owner text match ledger Revision 2 exactly. R-07 and R-16 stay UNKNOWN (P4-S060, P4-S135, P4-S185 (d) and (k)); the A11-side facts recorded for each record were checked under the statements the draft names (P4-S183 and P4-S184 confirmed here).
  > - FH items: FH-02 (P4-S078, P4-S079) and FH-03 (P4-S081 to P4-S084; the draft uses the ledger's corrected ranges OP:1817-1830 and OP:1948-1959, docstring OP:1931-1933) confirmed. FH-04 was checked as study statements (D-52 D1 governs despite the ledger's "P4 (cited)", BRIEF_P4 L30-31): P4-S085 to P4-S088 confirmed against OM L148-171 and L741-752 and MON L895-908, L989-994. FH-37 is cited with one fact proved (OP L773-839; P4-S173 confirmed); FH-36 and FH-38 are not relied on (see P4-M03 for an omitted FH-38 site).
  > - M2 pointers A05 HA-03 (P4-S183) and A08 FC-16 are present (draft 12.5).
  > - Discrepancies with ledger Revision 2: none found.

- P5 CHECK section C (P5/A11_P5_CHECK.md, L155-L198), its text other than the table rows:

  > STATUS: DONE
  > Copy check. Method: a `python3 -I` comparison (output to the terminal only) of draft section 12 against ledger Revision 3 (inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt, SHA-256 matched at start). It covered all 31 IDs: 20 primary L1 items, L1-040, and 10 M1 records. Result: each header line (ID, record, title) is identical to the ledger's. Every other ledger line of each block (owner, classification, status and treatment, receiving-side question; for M1 records the record line, title and owner text) appears verbatim in the draft's block, except the "Sources:" lines, which the draft omits by design. The ledger's [P5]-tagged items are exactly L1-016, -022, -023, -024, -025, -032, -034, -036, -037, -039, -040 ([P3, P5]), -041, -042, -046, -050, -051, -052, -055, -084, -088 and -089: 20 primary items plus L1-040's added side, matching the draft. The M2 pointer A04 CL-10 matches ledger section 6, M2 (main.py L3034, `_resolve_tick`). No item is reclassified, and no UNKNOWN item is presented as resolved. There was no doubt about the ledger copy, so the algocore_system register was not opened for these items.
  > A11-side answers (verdict | note):
  > Inherited-item discrepancies: one answer is incomplete (L1-046, above). There are precision notes on L1-016, L1-034, L1-088, R-19 and R-10. No ID, owner, classification, status or treatment discrepancy was found.

- P6 CHECK section C (P6/A11_P6_CHECK.md, L195-L228), its text other than the table rows:

  > STATUS: DONE
  > Ledger: inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt (SHA-256 MATCH). For every item below the ID exists in
  > Revision 3, belongs to the stated topic and record, and the draft's owner, classification, status and treatment are
  > copied unchanged (compared field by field with the ledger entries for L1-010, L1-017, L1-018, L1-019, L1-021, L1-025,
  > L1-027, L1-038, L1-048, L1-056, L1-057, L1-069, L1-070, L1-082 and section 7's R-02, R-04, R-22, R-25, R-34, R-38). Nothing
  > is reclassified; L1-027 stays UNKNOWN / NOT ESTABLISHED. No discrepancy with Revision 3 was found, so the A03 to A09
  > registers were not consulted.

- P7 CHECK section C (P7/A11_P7_CHECK.md, L218-L265), its text other than the table rows:

  > STATUS: DONE
  > **Method.** Revision 3 is used as given: its SHA-256 matched at the start, b9aa527d...44ad, and nothing gave cause to
  > doubt it, so the algocore_system register was not needed. For each L1 item, the draft's title, Original owner,
  > Classification and Status/Treatment lines were compared character by character with the ledger entry. For each M1
  > record, the header line (topic ID, record/AFR lines, classification, status) and the Owner text were compared the same
  > way. The M2 pointers were compared with ledger L1112-1116. Allocation to P7 follows BRIEF_P7 L85-92.
  > **Result.** No inherited-item discrepancy: every ID, owner, classification, status and treatment is unchanged from
  > Revision 3, and nothing was reclassified. Three A11-side answer texts are corrected, all as in section A: L1-085,
  > R-08 and R-06 (minor).

(i) Ledger sections used: table L1 (section 2), table L2 (section 3), table L4 (section 5), sections 6 (M1 to M6),
7 (the M1 records) and 8 (A10 closure items). Table L3 (section 4, rows FH-01 to FH-38) is carried in
`A11_SOURCE_FILE_INVENTORY_2026-12-12.md` (INV-S03, INV-S09, INV-S10).

## 2. The 100 L1 items

Ledger Revision 3, section 2 (table L1, from L89); one entry per item, in ledger order.

### L1-001  A01 C11 — Market-open, holiday, time, token and path rules are repeated with different rules.

- Ledger: Revision 3 L93 (table L1). Original topic and ID: A01 C11.
- Original owner (AUDIT Owner text): A01 for `main.py`, `core/market_windows.py` and `utils/holiday_guard.py`; the consumers' constants belong to A04 (token monitor), A11 (TGT retry), A12 (reconciler), A15 (dashboard, watchman), A20 (pre-flight).
- Classification: ISSUE; FACT, INTERPRETATION, OPEN QUESTION
- Status: AGREED in part; OPEN QUESTION in part (A01-09: the exact calendar failure behaviour)  |  Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions); A01-09 (OPEN)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L810 (record), Owner L834; AFR L73; A11 handoff text in A01 AUDIT L2158
- A11 receiving-side question [P2]: Which market-hours, holiday and time rules does orders/tgt_retry_manager.py apply (its own module defaults beside core.market_windows), how do they differ from the shared derivation, and what does the retry loop do outside its window?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1615). Statements holding the A11 side: P2-S014 to P2-S019, P2-S184, P2-S011 to P2-S013.
  Check (P2 CHECK section C): row "L1-001 A01 C11" (check L328): Rev 2 (draft): L86 (L74); ID, topic: exists, A01; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S011 to P2-S019, P2-S184 (f): CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-002  A01 C14 — The stop-signal handlers are set only after 7 to 12 threads have started; no failed start runs the shutdown routine.

- Ledger: Revision 3 L100 (table L1). Original topic and ID: A01 C14.
- Original owner (AUDIT Owner text): A01 (A03 for the close semantics; A17 for the unit).
- Classification: ISSUE; FACT, INTERPRETATION
- Status: AGREED  |  Treatment: Group B (AGREED, 06-Nov-2026)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L859 (record), Owner L867; AFR L76; A11 handoff text in A01 AUDIT L2161
- A11 receiving-side question [P7]: Which A11 start-up calls run after the worker threads have started (SmartTgtManager.start, CncGttPlacer.hydrate_from_store, TGTRetryManager.start, StructureExitManager.start, the SlippageRecorder construction), which of them can raise (RateLimitAbortedError included), and what A11 state is left if start-up stops part-way?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1615, within P7-S113). Statements holding the A11 side: P7-S113, P7-S080, P7-S081, P7-S082, P7-S083, P7-S084.
  Check (P7 CHECK section C): row "L1-002 A01 C14" (check L230): Ledger line: L100; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; Group B); A11-side facts in the draft: confirmed (P7-S080 to P7-S084; main.py L3960-3977, L2187-2190, L4285-4293)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S081, P7-S113.

### L1-003  A01 C15 — The late start-up steps are unguarded; a failure there leaves the workers and the webhook server running.

- Ledger: Revision 3 L107 (table L1). Original topic and ID: A01 C15.
- Original owner (AUDIT Owner text): A01 for the orchestration; which calls can raise is for A12, A04, A05, A06, A07, A11 and A15.
- Classification: ISSUE; FACT, INTERPRETATION
- Status: AGREED  |  Treatment: Group B (AGREED, 06-Nov-2026)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L870 (record), Owner L878; AFR L77; A11 handoff text in A01 AUDIT L2161
- A11 receiving-side question [P7]: Same receiving side as C14: which of those late A11 steps are unguarded, and what A11 threads, subscriptions or registrations stay live if a later step fails?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1620, within P7-S113). Statements holding the A11 side: P7-S113, P7-S082, P7-S083, P7-S084, P7-S091.
  Check (P7 CHECK section C): row "L1-003 A01 C15" (check L231): Ledger line: L107; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; Group B); A11-side facts in the draft: confirmed (main.py L3976-3977, L3988-4000)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S091, P7-S113.

### L1-004  A01 C36a — A configuration switch (smart_tgt.enabled) is overridden in code and used by nothing.

- Ledger: Revision 3 L114 (table L1). Original topic and ID: A01 C36a.
- Original owner (AUDIT Owner text): A01 (L2979 against MAIN8); A10 (the placer never checks the switch) and A11 (the manager).
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Group H (AGREED, 06-Nov-2026, with its exceptions)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L1068 (record), Owner L1076; AFR L94; A11 handoff text in A01 AUDIT L2181
- A11 receiving-side question [P3]: SmartTgtManager is built with enabled=True whatever smart_tgt.enabled says (main.py L2979): which gates inside the manager decide whether a trade is trailed (registration conditions, CO-only checks, its own enabled flag, disable()), and is any of them reachable on the committed wiring?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1376). Statements holding the A11 side: P3-S001, P3-S011, P3-S012, P3-S017, P3-S022, P3-S028, P3-S030, P3-S031, P3-S044, P3-S084, P3-S097.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(i) L1-004: "none of them is a registration condition" is inexact: `_enabled` (STM L254-258) and the duplicate test (L260-264) act at registration; what STM lacks is any selection condition (protocol, CO-ness) at registration."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: reworded at E4: Round 4 record, section 2, inherited items.

### L1-005  A01 C37 — A failing optional feature can leave half its wiring in place.

- Ledger: Revision 3 L121 (table L1). Original topic and ID: A01 C37.
- Original owner (AUDIT Owner text): A01 wiring; A18, A08, A06, A05 and A11 for the internals.
- Classification: ISSUE; FACT, INTERPRETATION
- Status: AGREED  |  Treatment: Group B (AGREED, 06-Nov-2026)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L1101 (record), Owner L1109; AFR L97; A11 handoff text in A01 AUDIT L2184
- A11 receiving-side question [P3]: The reconnect chain (main.py L2993: candle_store.mark_reconnect, then smart_tgt.on_reconnect): what does on_reconnect do on the A11 side, and what state is the smart-target manager left in if the chain fails part-way?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1388). Statements holding the A11 side: P3-S003, P3-S044, P3-S045, P3-S046, P3-S047, P3-S103.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S046.

### L1-006  A01 B-36 — The market-calendar search is capped at 30 days, against its specification's 10.

- Ledger: Revision 3 L128 (table L1). Original topic and ID: A01 B-36.
- Original owner (AUDIT Owner text): A01; the callers' owners (A05 live feed, A06 signal processor and webhook receiver, A10 order placer, A11 shadow tracker, A12 EOD, A18 regime and V3 capture) for their call sites.
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Group D (AGREED, 06-Nov-2026, with its exceptions)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L1222 (record), Owner L1230; AFR L108; A11 handoff text in A01 AUDIT L2193
- A11 receiving-side question [P2]: Do the A11 callers of MarketWindows (the TGT-retry manager and any other A11 caller found) pass IST-aware 'now' values, as MarketWindows leaves to its callers?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1621). Statements holding the A11 side: P2-S014, P2-S020, P2-S201.
  Check (P2 CHECK section C): row "L1-006 A01 B-36" (check L329): Rev 2 (draft): L121 (L109); ID, topic: exists, A01; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S014, P2-S020, P2-S201: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-007  A01 M-28 — Unknown product types fall back to "INTRADAY", "" or nothing, depending on the place.

- Ledger: Revision 3 L135 (table L1). Original topic and ID: A01 M-28.
- Original owner (AUDIT Owner text): A01 (the constant, which defines no fallback); the sites' owners A09, A10, A11, A12, A13 (pointers: each site's posture is the owner's to examine, section 8).
- Classification: ISSUE; FACT, INTERPRETATION
- Status: AGREED  |  Treatment: Group I (AGREED, 06-Nov-2026, with its exceptions); A01's part only; the site postures are their owners'
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L1685 (record), Owner L1693; AFR L146; A11 handoff text in A01 AUDIT L2224
- A11 receiving-side question [P4]: What does each A11 site do with an unknown product (the exit-fill path's protocol-to-product map with its 'MIS' fallback, OP L2328-2337; the SL-breach monitor's PRODUCT_TO_INTENT; the CNC GTT monitor)?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1525). Statements holding the A11 side: P4-S094, P4-S095, P4-S156, P4-S184.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-008  A01 M-31 — Stale descriptions of a module's users; an unused import.

- Ledger: Revision 3 L142 (table L1). Original topic and ID: A01 M-31.
- Original owner (AUDIT Owner text): A01; A10, A11.
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Group I (AGREED, 06-Nov-2026, with its exceptions)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L1718 (record), Owner L1726; AFR L149; A11 handoff text in A01 AUDIT L2227
- A11 receiving-side question [P4]: Is the 'lockstep' comment beside _PROTOCOL_TO_PRODUCT (OP L421-428), which the exit-fill path uses, accurate for the A11 exit path, and is any unused import named by M-31 in A11 code? (Text facts only.)
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1530). Statements holding the A11 side: P4-S156, P4-S159.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P4-S159.

### L1-009  A01 M-44 — Consumer map (AUDIT flow 14)

- Ledger: Revision 3 L149 (table L1). Original topic and ID: A01 M-44.
- Original owner (AUDIT Owner text): A01; A11, A10
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A01 RTR (A01_RECONCILED_TOPIC_RECORD_2026-11-06.md) L307 (A11 owner row); A01_AUDIT_2026-11-05.md L597 (MATCH table row); not in AFR (MATCH); A11 handoff text in A01 AUDIT L2231
- A11 receiving-side question [P3]: Establish from code the status of orders/sl_breach_monitor.py (no non-test importer; what would construct and feed it) and record the unused new_trade_id import (OP4) at A11's side.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1395). Statements holding the A11 side: P3-S008, P3-S009, P3-S010, P3-S071, P3-S072, P3-S113.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(ii) L1-009: the OP4 part rests on P3-S113, whose interpretation is corrected (OP4's "inside place()" is right about the call chain, OP L996 -> OM L208); the unused import stands."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S008, P3-S113.

### L1-010  A02 T-14 — Strategy fields that are configured and that nothing reads (A02's part of the A07 handoff)

- Ledger: Revision 3 L156 (table L1). Original topic and ID: A02 T-14.
- Original owner (AUDIT Owner text): A02 (fields and files); A06, A07, A10, A11 (consumers).
- Classification: ISSUE; FACT; OPEN QUESTION
- Status: AGREED  |  Treatment: Batch T3 group G3 (AGREED, 09-Nov-2026)
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L1156 (record), Owner L1166; AFR L267; A11 handoff text in A02 AUDIT L1313, L2440
- A11 receiving-side question [P3, P6]: For each strategy field an A11 module could read (the three smart_tgt_* fields; the shadow tracker's strategy-derived fields at shadow_tracker.py L144, L327, L666; the BreakevenManager units, T-07), which A11 reader reads it on the committed wiring (main.py L2946-2958 passes no strategies) and what value is used instead?
- A11 parts: P3 (primary), P6 (added side).
- P3: EV-P3 s.10.2 (L1402). Statements holding the A11 side: P3-S054, P3-S055, P3-S061, P3-S094, P3-S095, P3-S097.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P6: EV-P6 s.11.3 (L1486). Statements holding the A11 side: P6-S066, P6-S003, P6-S065, P6-S110.
  Check (P6 CHECK section C): row "L1-010 A02 T-14 [P3, P6]" (check L220): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S003, P6-S065, P6-S066, P6-S110); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-011  A02 K-07 — `emergency_exit_buffer_pct` and `sl_limit_offset_pct` bypassed by constants

- Ledger: Revision 3 L163 (table L1). Original topic and ID: A02 K-07.
- Original owner (AUDIT Owner text): A02 (the keys); A12 (EOD, reconciler); A11 (structure exit); A19 (t2 script); A13 and A10 (configured consumers).
- Classification: ISSUE; FACT
- Status: AGREED in part; OPEN QUESTION in part (the SL offset's design details, A02-11; the emergency exit buffer part AGREED, group G2)  |  Treatment: Two parts: the SL offset decided with Open Issues Register A02-11 (AGREED in part, 08-Nov-2026: the Phase 2 input as re…
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L1904 (record), Owner L1914; AFR L303; A11 handoff text in A02 AUDIT L2358, L2440
- A11 receiving-side question [P4, P2]: Which buffer and offset does each A11 exit builder use (the structure-exit flatten, the emergency exit, any SL-limit offset): the configured emergency_exit_buffer_pct / sl_limit_offset_pct or the code constants?
- A11 parts: P4 (primary), P2 (added side).
- P4: EV-P4 s.12.1 (L1535). Statements holding the A11 side: P4-S044, P4-S045, P4-S064, P4-S166.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P2: EV-P2 s.11.2 (L1668). Statements holding the A11 side: P2-S145, P2-S148, P2-S184, P2-S186.
  Check (P2 CHECK section C): row "L1-011 A02 K-07 [P4, P2]" (check L339): Rev 2 (draft): L156 (L144); ID, topic: exists, A02; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S145, P2-S148, P2-S184 (g) (h), P2-S186: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-012  A02 K-12 — Consumer-side floors and fallbacks replace values that the loader accepts

- Ledger: Revision 3 L170 (table L1). Original topic and ID: A02 K-12.
- Original owner (AUDIT Owner text): A02 (keys; the missing loader bounds are part L's, STUDY 13.2 item 7); A06 (receiver, throttle); A11 (smart TGT); A12 (MIS).
- Classification: ISSUE; INTERPRETATION
- Status: AGREED  |  Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L1974 (record), Owner L1984; AFR L308; A11 handoff text in A02 AUDIT L2362, L2440
- A11 receiving-side question [P7]: Which A11 consumers apply their own floors, casts or fallbacks to values the loader accepts (TGT-retry, smart-target, structure-exit, shadow-tracker and GTT settings), and what are the code-effective values?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1625, within P7-S113). Statements holding the A11 side: P7-S113, P7-S064, P7-S065, P7-S066.
  Check (P7 CHECK section C): row "L1-012 A02 K-12" (check L232): Ledger line: L170; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; T5 G3); A11-side facts in the draft: confirmed (TRM L78-80, STM L107, SEM L127-134, CG L74-76, SR L104, L109)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S064, P7-S113.

### L1-013  A02 K-21 — The `_pct` suffix means a fraction in some keys and a percentage in others

- Ledger: Revision 3 L177 (table L1). Original topic and ID: A02 K-21.
- Original owner (AUDIT Owner text): A02 (key names); the consumers' owners for unit handling (A08, A11, A10, A12, A18, A04).
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L2100 (record), Owner L2110; AFR L317; A11 handoff text in A02 AUDIT L2370, L2440
- A11 receiving-side question [P7]: In each A11 consumer of a *_pct key (smart_tgt trigger/step, structure_exit.sl_buffer_pct, emergency_exit_buffer_pct, slippage bands and others found), is the value used as a fraction or as a percentage, and does that agree with the key's committed value?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1630, within P7-S113). Statements holding the A11 side: P7-S113, P7-S064, P7-S067.
  Check (P7 CHECK section C): row "L1-013 A02 K-21" (check L233): Ledger line: L177; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; T5 G3); A11-side facts in the draft: confirmed (SEM L287, L526-528; BEM L248)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S064, P7-S113.

### L1-014  A02 K-22 — The SL-buffer keys: a misnamed path and an untied duplicate

- Ledger: Revision 3 L184 (table L1). Original topic and ID: A02 K-22.
- Original owner (AUDIT Owner text): A02; A08 (detector, flags, retest); A06 (signal processor); A11 (structure exit).
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Batch T5 group G3 (AGREED, 09-Nov-2026)
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L2114 (record), Owner L2124; AFR L318; A11 handoff text in A02 AUDIT L2371, L2440
- A11 receiving-side question [P4]: Which SL buffer does the structure exit use, from which key, and does anything tie structure_exit.sl_buffer_pct ('match Phase A') to sr_detector.sl_buffer_pct?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1540). Statements holding the A11 side: P4-S057, P4-S058, P4-S161.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-015  A02 K-28 — `smart_tgt.enabled`: the required master switch reaches no acting consumer

- Ledger: Revision 3 L191 (table L1). Original topic and ID: A02 K-28.
- Original owner (AUDIT Owner text): A02 (key); A01 (L2979); A10 (placer); A11 (manager).
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: Batch T5 group G1 (AGREED, 09-Nov-2026)
- Sources: A02 RTR (A02_RECONCILED_TOPIC_RECORD_2026-11-09.md) L344 (A11 owner row); A02_AUDIT_2026-11-08.md L2198 (record), Owner L2208; AFR L324; A11 handoff text in A02 AUDIT L2375, L2440
- A11 receiving-side question [P3]: Does any A11 code read smart_tgt.enabled, and what in practice turns the smart-target trail on or off?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1410). Statements holding the A11 side: P3-S001, P3-S011, P3-S012, P3-S017, P3-S028, P3-S094, P3-S097, P1-M03.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-M03.

### L1-016  A03 H-05 — UNKNOWN: whether more than one ACTIVE `gtt_state` row can exist for an open trade

- Ledger: Revision 3 L198 (table L1). Original topic and ID: A03 H-05.
- Original owner (AUDIT Owner text): A11 (the flows); A03 (the DDL).
- Classification: UNKNOWN / NOT ESTABLISHED; FACT
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L784 (record), Owner L794; AFR L387; A11 handoff text in A03 AUDIT L1087, L5380
- A11 receiving-side question [P5]: UNKNOWN at A03: can CncGttPlacer.place_for_fill or the monitor's _recreate leave more than one ACTIVE gtt_state row for an open trade, and which A11 path writes each GTT status (ACTIVE, TRIGGERED, EXPIRED; REJECTED is never written)? The UNKNOWN stays unless A11 code establishes it.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1510). Statements holding the A11 side: P5-S031, P5-S095, P5-S078, P5-S081, P5-S097, P5-S028, P5-S073, P5-S061, P5-S087, P5-S090, P5-S059, P5-S094.
  Check (P5 CHECK section C): row "L1-016" (check L164): Verdict: CONFIRMED; Note: core/schema.sql L1220, L1240-1244 (no unique index); (a)-(c) rest on P5-S031, P5-S078, P5-S081, P5-S095, P5-S097, all confirmed in substance. Status writers: CG L210-221, CGM L234-240, L621/L631, L533/L687, L555, L605; CANCELLED only at scripts/t2_cnc_gtt_realtest.py L345. Precision: P5-S095's start-up ordering is corrected (P5-M04). At main.py L3880, (b) cannot race a placement (no fill thread yet); it can at ORC L442 and on the poll thread. UNKNOWN kept.
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION); precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, R-19 and R-10 follow the corrections above and are accepted."; ledger row C130); cited statements corrected at check or at E4: P5-S095.

### L1-017  A03 H-10 — Comments, banners and defaults that differ from the DDL or from what the writers do

- Ledger: Revision 3 L205 (table L1). Original topic and ID: A03 H-10.
- Original owner (AUDIT Owner text): A03 (comments); A15 (items 6 and 7), A11 (item 8), A09 or A18 (item 3), A20 (item 5), A01 (item 2, with W-18), A10 and A12 (item 9, the values).
- Classification: ISSUE; FACT; HISTORICAL
- Status: AGREED  |  Treatment: A03 treatment group TG13 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L854 (record), Owner L873; AFR L392; A11 handoff text in A03 AUDIT L1087, L5380
- A11 receiving-side question [P6]: Item 8: where does the shadow tracker take its innings cap from (configuration key, code default), and does that agree with the schema comment?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1390). Statements holding the A11 side: P6-S107, P6-S113, P6-S114, P6-S092, P6-S070, P6-S041.
  Check (P6 CHECK section C): row "L1-017 A03 H-10 (item 8)" (check L208): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S107, P6-S113, P6-S114; P6-S092, P6-S070, P6-S041); Note: P6-M01 adds one more docstring difference at A11's side (ST L108).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-018  A03 H-17 — Tables written but never read in non-test code

- Ledger: Revision 3 L212 (table L1). Original topic and ID: A03 H-17.
- Original owner (AUDIT Owner text): A11 (`market_execution_context`), A15 (`trade_journal`, Control Tower), A12 (`eod_broker_reconciliation`), A05 (`fno_ban`); A03 (tables).
- Classification: ISSUE; FACT
- Status: AGREED  |  Treatment: A03 treatment group TG7 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L961 (record), Owner L971; AFR L399; A11 handoff text in A03 AUDIT L1087, L5380
- A11 receiving-side question [P6]: Which A11 code writes market_execution_context, and does any A11 code read it?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1398). Statements holding the A11 side: P6-S025, P6-S027, P6-S089, P6-S087, P6-S131.
  Check (P6 CHECK section C): row "L1-018 A03 H-17" (check L209): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S025, P6-S027, P6-S089, P6-S087, P6-S131); Note: "once per Live `OrderFilled`" holds for each event that reaches a successfully constructed recorder and gets past the row build (SR L127-148); the insert itself is best-effort (P6-S091).
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P6-S087.

### L1-019  A03 P-01 — `update_eod_squareoff_log_complete` does not signal a missing row, so the documented fallback cannot run on the route it exists for

- Ledger: Revision 3 L219 (table L1). Original topic and ID: A03 P-01.
- Original owner (AUDIT Owner text): A03 (the method's contract and rowcount); A12 (the `_fire` fallback and `_check_restart_recovery`); A01 (`detect_startup_scenario`); A11 (`ShadowTracker`); A15 (freshness).
- Classification: ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1577 (record), Owner L1587; AFR L423; A11 handoff text in A03 AUDIT L1810, L5380
- A11 receiving-side question [P6]: How does the shadow tracker learn that the EOD square-off completed (EodSquareoffComplete and the eod_squareoff_log row), and what happens to its open innings when the row is missing (_eod_fired stays False)?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1404). Statements holding the A11 side: P6-S099, P6-S101, P6-S102, P6-S061 to P6-S064, P6-S078, P6-S100.
  Check (P6 CHECK section C): row "L1-019 A03 P-01" (check L210): Fields vs Revision 3: unchanged; A11-side facts cited: right, with P6-S102's last sentence corrected (section A); Note: A raise before step 6 on the no-row recovery route ends the start-up (orders/eod_squareoff.py L1887; main.py L3866), so no "window" with a running tracker remains on that route.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: Answer corrected at check: P6 CHECK section C, L1-019; cited statements corrected at check or at E4: P6-S102, P6-S078.

### L1-020  A03 P-05 — The TGT-retry flag writes have no status predicate and move `updated_at`, which the stuck-EXITING reader treats as the moment of entering EXITING

- Ledger: Revision 3 L226 (table L1). Original topic and ID: A03 P-05.
- Original owner (AUDIT Owner text): A03 (the setters); A11 (the retry manager); A12 (stuck-EXITING reader); A09 (governor windows).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1632 (record), Owner L1642; AFR L427; A11 handoff text in A03 AUDIT L1810, L5380
- A11 receiving-side question [P2]: Which TGT-retry flag writes does the retry manager make (tgt_retry_manager.py L330-358), with which status predicates, and how do they move updated_at that the stuck-EXITING reader treats as the entry into EXITING?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1626). Statements holding the A11 side: P2-S030 to P2-S037.
  Check (P2 CHECK section C): row "L1-020 A03 P-05" (check L330): Rev 2 (draft): L219 (L207); ID, topic: exists, A03; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S030 to P2-S037: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-021  A03 Q-04 — `_best_effort_insert` swallows every failure without a trace, and every caller discards its result

- Ledger: Revision 3 L233 (table L1). Original topic and ID: A03 Q-04.
- Original owner (AUDIT Owner text): A03 (the store method); A11 (the recorder's use of the result).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG9 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1941 (record), Owner L1951; AFR L439; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P6]: Does the slippage recorder read the result of the best-effort inserts it makes, and what trace is left when one fails?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1420). Statements holding the A11 side: P6-S022, P6-S027, P6-S029, P6-S091, P6-S121.
  Check (P6 CHECK section C): row "L1-021 A03 Q-04" (check L211): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S022, P6-S027, P6-S029, P6-S091, P6-S121); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-022  A03 Q-06 — The GTT exit is a sequence of separate commits: a stop or a failure after the CLOSED gate leaves a closed trade without financials or capital release, which no later pas…

- Ledger: Revision 3 L240 (table L1). Original topic and ID: A03 Q-06.
- Original owner (AUDIT Owner text): A11 (sequence and alert); A09 (capital release); A03 (the separate transactions and the guard predicates); the closure-axis wiring with part P (`set_trade_closure_axes`).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1969 (record), Owner L1979; AFR L441; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P5]: In the CNC GTT close path, in what order are the CLOSED gate, the financials, the capital release and the 'Capital released.' alert committed, and what does a stop or failure between them leave?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1530). Statements holding the A11 side: P5-S071, P5-S063, P5-S067, P5-S068, P5-S069, P5-S070, P5-S091.
  Check (P5 CHECK section C): row "L1-022" (check L165): Verdict: CONFIRMED; Note: CGM L552, L581-587, L591-593, L597-601, L605, L606, L610-612; ORC L1340; scripts/backfill_closure_source_w8.py L246.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S091.

### L1-023  A03 Q-07 — The GTT recreate commits the old row's status before the new GTT is placed; a persist failure of the new row is only logged; the failure mark can land on a row the recon…

- Ledger: Revision 3 L247 (table L1). Original topic and ID: A03 Q-07.
- Original owner (AUDIT Owner text): A11; A03 (the separate transactions).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1983 (record), Owner L1993; AFR L442; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P5]: Trace _recreate: the old row's status write, the new place_gtt, the new row's persist and the failure mark; which row does the next reconcile read?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1543). Statements holding the A11 side: P5-S073, P5-S028, P5-S029, P5-S074, P5-S092, P5-S075.
  Check (P5 CHECK section C): row "L1-023" (check L166): Verdict: CONFIRMED; Note: CGM L631, L632, L633-636, L646; CG L222-227.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-024  A03 Q-08 — The `needs_review` latch has a clear operation in the API but no code path clears it

- Ledger: Revision 3 L254 (table L1). Original topic and ID: A03 Q-08.
- Original owner (AUDIT Owner text): A11; A03 (the setter).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L1997 (record), Owner L2007; AFR L443; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P5]: Which A11 code sets or reads the needs_review latch, and does any A11 path clear it?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1554). Statements holding the A11 side: P5-S093, P5-S052, P5-S073, P5-S086, P5-S074, P5-S097, P5-S100.
  Check (P5 CHECK section C): row "L1-024" (check L167): Verdict: CONFIRMED; Note: Set only at CGM L646 and L661; read at CGM L495 and by A15's ops_dashboard/backend/readers/db_reader.py L972; no clear.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-025  A03 Q-09 — Status setters without a from-state predicate or a match check (GTT, PB-01, retest, innings, order reconciliation), and the GTT legs update against its caller's "ACTIVE"…

- Ledger: Revision 3 L261 (table L1). Original topic and ID: A03 Q-09.
- Original owner (AUDIT Owner text): A03 (setters); A11 (GTT, innings, smart target), A18 (PB-01), A08 (retest), A12 (order reconciliation status).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2011 (record), Owner L2021; AFR L444; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P5, P6, P3]: For each A11 status setter (GTT state, innings, smart-target state), which from-state predicate or match check exists, and what can a late or repeated call overwrite?
- A11 parts: P5 (primary), P6 (added side), P3 (added side).
- P5: EV-P5 s.12.1 (L1563). Statements holding the A11 side: P5-S090, P5-S028, P5-S091, P5-S063, P5-S068, P5-S092, P5-S095.
  Check (P5 CHECK section C): row "L1-025" (check L168): Verdict: CONFIRMED; Note: Rests on P5-S028, P5-S063, P5-S068, P5-S090 to P5-S092, P5-S095 (SS L2345-2421, L2430-2434, L2459-2465).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S091, P5-S095.
- P6: EV-P6 s.11.3 (L1493). Statements holding the A11 side: P6-S057, P6-S090, P6-S092, P6-S093, P6-S048.
  Check (P6 CHECK section C): row "L1-025 A03 Q-09 [P5, P6, P3]" (check L221): Fields vs Revision 3: unchanged; A11-side facts cited: facts right (P6-S048, P6-S057, P6-S090, P6-S092, P6-S093); Note: KNOWN DEFECT condition analysis corrected: (a) and (c) fail, (b) holds (P6-S093, section A).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: Answer corrected at check: P6 CHECK section C, L1-025; cited statements corrected at check or at E4: P6-S093, P6-S048.
- P3: EV-P3 s.10.3 (L1549). Statements holding the A11 side: P3-S049, P3-S050, P3-S051, P3-S080, P3-S081.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-026  A03 Q-12 — Memory changes before unwrapped store calls (smart target), a memory-only removal (gate), and an unused delete

- Ledger: Revision 3 L268 (table L1). Original topic and ID: A03 Q-12.
- Original owner (AUDIT Owner text): A11 (smart target), A07 (gate); A03 (the methods).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG2 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2053 (record), Owner L2063; AFR L447; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P3]: In the smart-target manager, which in-memory changes happen before store calls that can raise, and what is left inconsistent when such a call fails?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1417). Statements holding the A11 side: P3-S022, P3-S023, P3-S024, P3-S025, P3-S040, P3-S105, P3-M01.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(iv) L1-026, L1-031: add P3-M01 (rows left by an untracked unregistration in the shutdown and start-up windows)."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: added at check, Round 4 record, section 2.

### L1-027  A03 Q-25 — UNKNOWN: open shadow innings at a restart

- Ledger: Revision 3 L275 (table L1). Original topic and ID: A03 Q-25.
- Original owner (AUDIT Owner text): A11.
- Classification: UNKNOWN / NOT ESTABLISHED
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2223 (record), Owner L2232; AFR L459; A11 handoff text in A03 AUDIT L2303, L5380
- A11 receiving-side question [P6]: UNKNOWN at A03: what does the shadow tracker do at start-up with innings left open by an earlier process (load, close or ignore)? The UNKNOWN stays unless A11 code establishes it.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1426). Statements holding the A11 side: P6-S099, P6-S100.
  Check (P6 CHECK section C): row "L1-027 A03 Q-25" (check L212): Fields vs Revision 3: unchanged (UNKNOWN / NOT ESTABLISHED; Treatment OPEN); A11-side facts cited: right (P6-S099, P6-S100); Note: The A11 side establishes the code's behaviour only; production rows stay UNKNOWN.
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT).

### L1-028  A03 R-02 — Raw `trades` status writes without a from-state predicate: the trigger stops only terminal origins, by design, so edges outside the documented transition map remain poss…

- Ledger: Revision 3 L282 (table L1). Original topic and ID: A03 R-02.
- Original owner (AUDIT Owner text): A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2420 (record), Owner L2430; AFR L462; A11 handoff text in A03 AUDIT L2663, L5380
- A11 receiving-side question [P4, P7]: Which raw trades-status writes do the A11 paths make (structure exit, emergency exit, exit fill, GTT close, TGT retry and others), with which from-state predicates, and how does the terminal-state trigger treat each?
- A11 parts: P4 (primary), P7 (added side).
- P4: EV-P4 s.12.1 (L1545). Statements holding the A11 side: P4-S035, P4-S036, P4-S104, P4-S105, P4-S143 to P4-S146.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P7: EV-P7 s.13.2 (L1635, within P7-S113). Statements holding the A11 side: P7-S113, P7-S009, P7-S010, P7-S011, P7-S021.
  Check (P7 CHECK section C): row "L1-028 A03 R-02 (added side; P4 first)" (check L234): Ledger line: L282; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; TG5); A11-side facts in the draft: confirmed (OM L661, SS L2433, OP L3823, SEM L354; OP L3826-3829, SEM L358-363)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S009, P7-S010, P7-S113.

### L1-029  A03 R-03 — `orders` CANCELLED writes without a terminal guard, beside guarded writes for the same purpose; `orders.status` has no trigger

- Ledger: Revision 3 L289 (table L1). Original topic and ID: A03 R-03.
- Original owner (AUDIT Owner text): A12 (EOD); A11 (structure exit); A03 (no trigger or guard on `orders.status`).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2434 (record), Owner L2444; AFR L463; A11 handoff text in A03 AUDIT L2663, L5380
- A11 receiving-side question [P4]: Which A11 paths write orders.status = CANCELLED (the structure exit's cancel helper, sibling and resting-exit cancels), and does any guard against overwriting a filled order?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1550). Statements holding the A11 side: P4-S037 to P4-S039, P4-S088, P4-S123, P4-S143, P4-S145.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-030  A03 R-34 — Kill-switch flatten writes and dormant classes

- Ledger: Revision 3 L296 (table L1). Original topic and ID: A03 R-34.
- Original owner (AUDIT Owner text): A13; A11
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2640 (MATCH table row); not in AFR (MATCH); A11 handoff text in A03 AUDIT L2663, L5380
- A11 receiving-side question [P3]: Record the SQL in BreakevenManager and SlBreachMonitor and their reachability (no non-test construction).
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1426). Statements holding the A11 side: P3-S066, P3-S073, P3-S080, P3-S007, P3-S008, P3-S010.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S007, P3-S008.

### L1-031  A03 U-06 — `eod_cleanup.py` step 3 deletes `smart_tgt_state` rows of trades that are not terminal

- Ledger: Revision 3 L303 (table L1). Original topic and ID: A03 U-06.
- Original owner (AUDIT Owner text): A12 (the rule); A11 (smart-target manager); A03 (the DELETE).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A03 treatment group TG5 (AGREED, 11-Nov-2026)
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L2825 (record), Owner L2835; AFR L481; A11 handoff text in A03 AUDIT L3180, L5380
- A11 receiving-side question [P3]: What does the smart-target manager rely on smart_tgt_state rows for (restart recovery), and what happens to a non-terminal trade's trail after eod_cleanup step 3 deletes them?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1432). Statements holding the A11 side: P3-S017, P3-S029, P3-S051, P3-S089, P3-S090, P3-S091, P3-M01.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(iv) L1-026, L1-031: add P3-M01 (rows left by an untracked unregistration in the shutdown and start-up windows)."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: added at check, Round 4 record, section 2.

### L1-032  A03 U-28 — UNKNOWN: whether modules imported by `t2_cnc_gtt_realtest.py` open the live database

- Ledger: Revision 3 L310 (table L1). Original topic and ID: A03 U-28.
- Original owner (AUDIT Owner text): A19 (A11 for the placer).
- Classification: UNKNOWN / NOT ESTABLISHED
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A03 RTR (A03_RECONCILED_TOPIC_RECORD_2026-11-11.md) L408 (A11 owner row); A03_AUDIT_2026-11-10.md L3123 (record), Owner L3133; AFR L501; A11 handoff text in A03 AUDIT L3180, L5380
- A11 receiving-side question [P5]: UNKNOWN at A03: at the A19 boundary, which store use of CncGttPlacer would scripts/t2_cnc_gtt_realtest.py exercise (static reading only; the script is not run)? The UNKNOWN stays unless A11 code establishes it.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1575). Statements holding the A11 side: P5-S114, P5-S115, P5-S116.
  Check (P5 CHECK section C): row "L1-032" (check L169): Verdict: CONFIRMED; Note: P5-S114 to P5-S116 confirmed; UNKNOWN kept (A19, A03).
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, HISTORICAL).

### L1-033  A04 OA-12 — The same "SL" limit is rounded past the trigger by `place_order` but to the nearest tick by `modify_order`

- Ledger: Revision 3 L317 (table L1). Original topic and ID: A04 OA-12.
- Original owner (AUDIT Owner text): A04.
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2227 (record), Owner L2237; AFR L776; A11 handoff text in A04 AUDIT L2481, L5044
- A11 receiving-side question [P4]: How does the structure exit snap its trailed SL before modify_order, and how does that meet the adapter's nearest-tick rounding in modify_order (A04 mechanics not re-studied)?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1555). Statements holding the A11 side: P4-S057, P4-S064, P4-S068, P4-S069.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-034  A04 OA-17 — Broker answers taken unchecked: `str()` of the order id, `place_gtt`'s "trigger_id" fallback and `get_gtts`' `list(res or [])` hide a missing answer from the callers' ow…

- Ledger: Revision 3 L324 (table L1). Original topic and ID: A04 OA-17.
- Original owner (AUDIT Owner text): A04 (the conversions); A10, A11 (the callers' checks).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG10 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2297 (record), Owner L2307; AFR L781; A11 handoff text in A04 AUDIT L2481, L5044
- A11 receiving-side question [P5]: How do CncGttPlacer and CncGttMonitor handle a 'None' or missing GTT id and an empty get_gtts answer, against the monitor's own no-data rule?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1585). Statements holding the A11 side: P5-S025, P5-S026, P5-S029, P5-S028, P5-S040, P5-S033, P5-S046, P5-S047, P5-S060, P5-S078.
  Check (P5 CHECK section C): row "L1-034" (check L170): Verdict: CONFIRMED; Note: ZA L750, L945; CG L134-149; P5-S046, P5-S047, P5-S078. The cited P5-S060 is corrected (over-generalised), and the pointer stands.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, R-19 and R-10 follow the corrections above and are accepted."; ledger row C130); cited statements corrected at check or at E4: P5-S060.

### L1-035  A04 OA-22 — Varieties: `modify_order` always sends "regular" while the design trails a cover order's stop through it; `cancel_order` defaults to "regular" for callers that pass no v…

- Ledger: Revision 3 L331 (table L1). Original topic and ID: A04 OA-22.
- Original owner (AUDIT Owner text): A04 (the methods); A10 (CO activation), A11 (the trail).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG14 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2367 (record), Owner L2377; AFR L786; A11 handoff text in A04 AUDIT L2481, L3208, L5044
- A11 receiving-side question [P3]: Which variety does the smart-target trail's modify_order send for a cover-order stop, and what does the manager do with the answer?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1439). Statements holding the A11 side: P3-S037, P3-S039, P3-S040, P3-S043, P3-S105, P3-S110, P3-S112.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, UNKNOWN / NOT ESTABLISHED).

### L1-036  A04 OA-24 — `place_gtt` accepts a `tag` and uses it nowhere, so the callers' tags are dropped and a GTT placed under an unknown outcome carries no caller-chosen identifier

- Ledger: Revision 3 L338 (table L1). Original topic and ID: A04 OA-24.
- Original owner (AUDIT Owner text): A04 (the parameter); A11 (the GTT placer and monitor).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2395 (record), Owner L2405; AFR L788; A11 handoff text in A04 AUDIT L2481, L5044
- A11 receiving-side question [P5]: When place_gtt raises or its outcome is unknown, does CncGttPlacer retry or re-place, and how could a duplicate GTT be told apart without a tag?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1598). Statements holding the A11 side: P5-S027, P5-S025, P5-S032, P5-S036, P5-S037, P5-S039, P5-S024, P5-S073, P5-S078, P5-S081, P5-S082, P5-S083.
  Check (P5 CHECK section C): row "L1-036" (check L171): Verdict: CONFIRMED; Note: CG L120-149 (no try); OP L2909-2912, L3345-3359; CGM L224-231, L304-311, L339-346. In this scenario (a raise before the cache write) adoption is indeed the only binder; P5-S110's correction concerns the persist-failure case.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S027, P5-S039.

### L1-037  A04 OA-25 — No validation in the GTT, cancel and modify actions, and no tick snapping in the GTT actions, although FIX-181 calls the snap the net for "ALL placements"

- Ledger: Revision 3 L345 (table L1). Original topic and ID: A04 OA-25.
- Original owner (AUDIT Owner text): A04.
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG13 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2409 (record), Owner L2419; AFR L789; A11 handoff text in A04 AUDIT L2481, L5044
- A11 receiving-side question [P5]: Which rounding and trigger-distance checks does CncGttPlacer apply to the GTT legs before place_gtt (_validate_trigger_distance, _safe_tick)?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1614). Statements holding the A11 side: P5-S017, P5-S018, P5-S019, P5-S020, P5-S021, P5-S022, P5-S023.
  Check (P5 CHECK section C): row "L1-037" (check L172): Verdict: CONFIRMED; Note: CG L114-121, L229-262. The tick is always positive (NaN -> DEFAULT_TICK; P5-S017 correction).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S017.

### L1-038  A04 RD-01 — `get_quote_raw`: a broker 429 freezes and counts the `order` bucket, not the `quote` bucket the call took

- Ledger: Revision 3 L352 (table L1). Original topic and ID: A04 RD-01.
- Original owner (AUDIT Owner text): A04 (part RD for this read; part OA for the translator's default category, P02-S327; part RL for the freeze and the bucket budget).
- Classification: ISSUE; KNOWN DEFECT (provisional); FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG11 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2614 (record), Owner L2624; AFR L792; A11 handoff text in A04 AUDIT L2898, L5044
- A11 receiving-side question [P6]: Where does the slippage recorder call get_quote_raw, and what does it do with a failed or rate-limited read?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1432). Statements holding the A11 side: P6-S025, P6-S026, P6-S027, P6-S134, P6-S135.
  Check (P6 CHECK section C): row "L1-038 A04 RD-01" (check L213): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S025, P6-S026, P6-S027, P6-S134, P6-S135); Note: Open point 1 confirmed (section D).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-039  A04 RD-08 — UNKNOWN: the order of the broker's order-history and trades lists, on which "the last element is the latest" rests

- Ledger: Revision 3 L359 (table L1). Original topic and ID: A04 RD-08.
- Original owner (AUDIT Owner text): A04 (part RD); part MO, A11 and A12 for the callers' reading.
- Classification: UNKNOWN / NOT ESTABLISHED
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2712 (record), Owner L2722; AFR L799; A11 handoff text in A04 AUDIT L2898, L5044
- A11 receiving-side question [P5]: UNKNOWN at A04: where does the CNC GTT monitor rely on the order of the broker's trades or order-history lists ('the last element is the latest')? The broker-side UNKNOWN stays.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1625). Statements holding the A11 side: P5-S065, P5-S066, P5-S047, P5-S079.
  Check (P5 CHECK section C): row "L1-039" (check L173): Verdict: CONFIRMED; Note: CGM L696-701, L449-451, L268-269. Broker-side UNKNOWN kept.
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S079.

### L1-040  A04 RD-12 — `get_quote`: an absent price becomes 0.0 while absent optional fields become `None`, and some callers read the 0.0 as a price; a requested symbol missing from the answer…

- Ledger: Revision 3 L366 (table L1). Original topic and ID: A04 RD-12.
- Original owner (AUDIT Owner text): A04 (part RD, the convention); A11 (smart-target manager), A12 (G5b) and A07 (screener) for the callers' handling (boundary; part CS maps the callers).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG15 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2768 (record), Owner L2778; AFR L803; A11 handoff text in A04 AUDIT L2898, L3208, L5044
- A11 receiving-side question [P3, P5]: How do the smart-target manager's start-up check (_startup_ltp_check) and the CNC GTT monitor treat a 0.0 price from get_quote?
- A11 parts: P3 (primary), P5 (added side).
- P3: EV-P3 s.10.2 (L1447). Statements holding the A11 side: P3-S019, P3-S020, P3-S021.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P5: EV-P5 s.12.1 (L1635). Statements holding the A11 side: P5-S065, P5-S066, P5-S021.
  Check (P5 CHECK section C): row "L1-040" (check L174): Verdict: CONFIRMED; Note: CGM L704-712; CG L238-248 (0.0/None/missing -> BrokerError).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-041  A04 RD-16 — UNKNOWN: holdings rows with a negative total, a non-CNC product or a repeated symbol are passed through as they come

- Ledger: Revision 3 L373 (table L1). Original topic and ID: A04 RD-16.
- Original owner (AUDIT Owner text): A04 (part RD); A11 for the GTT monitor's use.
- Classification: UNKNOWN / NOT ESTABLISHED
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2824 (record), Owner L2834; AFR L807; A11 handoff text in A04 AUDIT L2898, L5044
- A11 receiving-side question [P5]: UNKNOWN at A04: how does the CNC GTT monitor sum and filter holdings rows (product, sign, repeated symbol)? The broker-side UNKNOWN stays.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1645). Statements holding the A11 side: P5-S048, P5-S049, P5-S058, P5-S053, P5-S072.
  Check (P5 CHECK section C): row "L1-041" (check L175): Verdict: CONFIRMED; Note: CGM L453-482.
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION).

### L1-042  A04 RD-22 — `get_holdings`: translation and the carried-holdings design

- Ledger: Revision 3 L380 (table L1). Original topic and ID: A04 RD-22.
- Original owner (AUDIT Owner text): A04; A11 (caller)
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L2875 (MATCH table row); not in AFR (MATCH); A11 handoff text in A04 AUDIT L2898, L5044
- A11 receiving-side question [P5]: How does the CNC GTT monitor combine get_holdings (carried T+1 holdings) with same-day positions in its reconcile?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1654). Statements holding the A11 side: P5-S048, P5-S049, P5-S055, P5-S075.
  Check (P5 CHECK section C): row "L1-042" (check L176): Verdict: CONFIRMED; Note: CGM L453-482, L466-481 (comment), L515, L631-636.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-043  A04 CS-01 — Two cancel helpers mark resting exits CANCELLED without reading the `CancelResult`

- Ledger: Revision 3 L387 (table L1). Original topic and ID: A04 CS-01.
- Original owner (AUDIT Owner text): A13 (the kill switch's helper) and A11 (the structure exit manager's helper); boundary issue; A04 for the result contract (OA-20, OA-21).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3027 (record), Owner L3037; AFR L810; A11 handoff text in A04 AUDIT L3208, L5044
- A11 receiving-side question [P4]: Does StructureExitManager._cancel_trade_resting_exits read the CancelResult before marking orders CANCELLED, and what follows when a cancel fails?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1560). Statements holding the A11 side: P4-S037, P4-S038, P4-S039.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-044  A04 CS-04 — Two callers decide an order's state from substrings of the cancel or modify `reason` text, with lists that differ

- Ledger: Revision 3 L394 (table L1). Original topic and ID: A04 CS-04.
- Original owner (AUDIT Owner text): A12 (the reconciler's markers) and A11 (the smart-target manager's keywords); boundary issue; A04 for the untyped `reason` (OA-20).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3069 (record), Owner L3079; AFR L813; A11 handoff text in A04 AUDIT L3208, L5044
- A11 receiving-side question [P3]: How does the smart-target manager classify a modify failure from the reason text (_is_terminal_order_error), and what does each class lead to?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1455). Statements holding the A11 side: P3-S039, P3-S064, P3-S084, P3-S105.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-045  A04 CS-10 — The marketable-exit price is built in two ways for one gesture: the kill switch leaves the rounding to the adapter's nearest-tick snap, the other callers round away from…

- Ledger: Revision 3 L401 (table L1). Original topic and ID: A04 CS-10.
- Original owner (AUDIT Owner text): A13 (the kill switch's builder) and A10, A11, A12 for their builders' tick sources (boundary); A02 for the buffer key (K-07); A04 for the snap rule (OA-12, OA-36).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG18 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3133 (record), Owner L3143; AFR L817; A11 handoff text in A04 AUDIT L3208, L5044
- A11 receiving-side question [P4, P2]: How do the structure exit and the emergency exit (order_placer.py, D-49 item) build a marketable exit price: tick source, buffer source and rounding direction?
- A11 parts: P4 (primary), P2 (added side).
- P4: EV-P4 s.12.1 (L1565). Statements holding the A11 side: P4-S040, P4-S044, P4-S045.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P2: EV-P2 s.11.2 (L1673). Statements holding the A11 side: P2-S144, P2-S145, P2-S148, P2-S149.
  Check (P2 CHECK section C): row "L1-045 A04 CS-10 [P4, P2]" (check L340): Rev 2 (draft): L394 (L382); ID, topic: exists, A04; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S144, P2-S145, P2-S148: CONFIRMED; P2-S149 CORRECTED (one shared InstrumentCache; OP and the adapter differ only for a NaN tick)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P2-S149.

### L1-046  A04 CS-12 — `get_gtts` hands the SDK's own GTT payload to the CNC GTT monitor, which parses the broker's schema itself

- Ledger: Revision 3 L408 (table L1). Original topic and ID: A04 CS-12.
- Original owner (AUDIT Owner text): A04 (the GTT reads' untranslated return) and A11 (the monitor's parsing); boundary.
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG17 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3161 (record), Owner L3171; AFR L819; A11 handoff text in A04 AUDIT L3208, L5044
- A11 receiving-side question [P5]: Which fields of the broker's GTT payload does CncGttMonitor parse itself, and what does it do with an unexpected shape?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1663). Statements holding the A11 side: P5-S047, P5-S050, P5-S059, P5-S079, P5-S083, P5-S078, P5-S082, P5-M03, P5-S051.
  Check (P5 CHECK section C): row "L1-046" (check L177): Verdict: CORRECTED; Note: The answer is incomplete on unexpected shapes. Besides the skipped and None cases, a truthy non-dict `condition` or an unsized `trigger_values`/`orders` raises at CGM L262/L265, outside the try (CGM L267-275), and ends the adoption prepass (ORC L706-707). The same shape read at CGM L738 ends a monitor pass (ORC L438/L688). (P5-S079 correction; P5-M03.)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: Answer corrected at check: P5 CHECK section C, L1-046; cited statements corrected at check or at E4: P5-S079, P5-M03.

### L1-047  A04 RL-04 — The target manager takes its own `order` token before the adapter's `modify_order` takes another: two tokens for one broker request, and the two wait failures are counte…

- Ledger: Revision 3 L415 (table L1). Original topic and ID: A04 RL-04.
- Original owner (AUDIT Owner text): A11 (the manager's own `acquire`); A04 (the bucket's accounting, RL1).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG19 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3421 (record), Owner L3431; AFR L823; A11 handoff text in A04 AUDIT L3612, L5044
- A11 receiving-side question [P3]: Where does the smart-target manager take its own 'order' rate-limiter token before modify_order, and what happens when that wait fails?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1464). Statements holding the A11 side: P3-S038, P3-S084, P3-S105.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-048  A04 MO-05 — On COMPLETE, a zero broker quantity or price is silently replaced by the requested quantity or the expected price

- Ledger: Revision 3 L422 (table L1). Original topic and ID: A04 MO-05.
- Original owner (AUDIT Owner text): A04 (A10 and A11 for the consumers).
- Classification: ISSUE; FACT; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG20 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3829 (record), Owner L3839; AFR L839; A11 handoff text in A04 AUDIT L5044, L4202
- A11 receiving-side question [P6, P4]: When the monitor substitutes a zero broker quantity or price on COMPLETE, do the slippage recorder and the exit-fill path receive the substituted figures, and can they tell?
- A11 parts: P6 (primary), P4 (added side).
- P6: EV-P6 s.11.2 (L1438). Statements holding the A11 side: P4-S096, P4-S097, P6-S038, P6-S039, P6-S096.
  Check (P6 CHECK section C): row "L1-048 A04 MO-05 [P6, P4]" (check L214): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S038, P6-S039, P6-S096 item 7); Note: P4-S096 and P4-S097 are CONFIRMED in P4's check (leads only).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P4: EV-P4 s.12.2 (L1662). Statements holding the A11 side: P4-S096, P4-S097.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-049  A04 MO-16 — The stuck-PARTIAL timeout has three descriptions that disagree with each other and with the code; the six paths test the leg in four different ways

- Ledger: Revision 3 L429 (table L1). Original topic and ID: A04 MO-16.
- Original owner (AUDIT Owner text): A04 (A02 for the configuration comment and schema docstring).
- Classification: ISSUE; FACT; INTERPRETATION; OPEN QUESTION
- Status: AGREED  |  Treatment: A04 treatment group TG21 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L3983 (record), Owner L3993; AFR L850; A11 handoff text in A04 AUDIT L5044, L4202
- A11 receiving-side question [P4]: What does A11 code do with an exit leg (SL or TGT) that stays PARTIAL, which the monitor never cancels: any A11 timeout, re-placement or alert?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1570). Statements holding the A11 side: P4-S090, P4-S127.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S090, P4-S127.

### L1-050  A04 PR-01 — The resolver is declared the single source of product codes, but two A04 order paths act on the literal "CNC": the delivery lock compares it and every OCO-GTT sends it (…

- Ledger: Revision 3 L436 (table L1). Original topic and ID: A04 PR-01.
- Original owner (AUDIT Owner text): A04 (the adapter's lock and GTT default); A02 (the keys, K-06); A11 (`orders/cnc_gtt.py`, which passes no product).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG24 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4347 (record), Owner L4357; AFR L863; A11 handoff text in A04 AUDIT L4579, L5044
- A11 receiving-side question [P5]: Which product does each GTT action from orders/cnc_gtt.py carry (none passed, so the adapter's literal 'CNC'), and is it consistent with the trade's product?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1683). Statements holding the A11 side: P5-S024, P5-S025, P5-S067, P5-S080.
  Check (P5 CHECK section C): row "L1-050" (check L178): Verdict: CONFIRMED; Note: ZA L713, L768; CGM L577, L584; SYS L157-160.
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-051  A04 PR-13 — A symbol's broker position is derived by at least four rules: the helper sums every row, end of day keeps the last intraday row's absolute quantity, the reconciler keeps…

- Ledger: Revision 3 L443 (table L1). Original topic and ID: A04 PR-13.
- Original owner (AUDIT Owner text): A04 (the helper's docstring and its role); A13 (`_is_position_flat`, unused; the sweep); A12 (end of day's map; the reconciler's snapshot; the two reconcile scripts' maps); A11 (the CNC GTT monitor).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4515 (record), Owner L4525; AFR L875; A11 handoff text in A04 AUDIT L4579, L5044
- A11 receiving-side question [P5]: How does the CNC GTT monitor derive a symbol's broker position (sum of rows, product filter, upper-casing at cnc_gtt_monitor.py L296, L461)?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1694). Statements holding the A11 side: P5-S048, P5-S049, P5-S080.
  Check (P5 CHECK section C): row "L1-051" (check L179): Verdict: CONFIRMED; Note: CGM L453-482, L461, L296.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-052  A04 CG-06 — One calculator, three sources for its `product`: the normal exit path derives it from the order protocol (never "CNC"; an unknown protocol defaults to "MIS"), the reconc…

- Ledger: Revision 3 L450 (table L1). Original topic and ID: A04 CG-06.
- Original owner (AUDIT Owner text): A10 (the normal path's derivation and default); A12 (the reconciler's pass-through); A11 (the GTT literal); A04 side: one calculator with three input contracts.
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4798 (record), Owner L4808; AFR L883; A11 handoff text in A04 AUDIT L4986, L5044
- A11 receiving-side question [P5, P4]: Which product does the GTT close pass to the cost calculator (literal 'CNC'), how is its exit price resolved, and what product does the exit-fill path in order_placer.py derive (protocol map with a 'MIS' default; D-49 item)?
- A11 parts: P5 (primary), P4 (added side).
- P5: EV-P5 s.12.1 (L1703). Statements holding the A11 side: P5-S067, P5-S065, P5-S066, P4-S095.
  Check (P5 CHECK section C): row "L1-052" (check L180): Verdict: CONFIRMED; Note: CGM L577, L692-712.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P4: EV-P4 s.12.2 (L1667). Statements holding the A11 side: P4-S094, P4-S095.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-053  A04 CG-11 — The slippage module says it "Does not handle live mode", yet its three private rounding helpers are Live order-path code, imported under their underscore names by the sm…

- Ledger: Revision 3 L457 (table L1). Original topic and ID: A04 CG-11.
- Original owner (AUDIT Owner text): A04 (the slippage module); A11 (the smart-target manager's import).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG27 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4868 (record), Owner L4878; AFR L888; A11 handoff text in A04 AUDIT L4986, L5044
- A11 receiving-side question [P3]: Which private rounding helpers of broker/slippage_engine.py does the smart-target manager import, for which prices and in which direction?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1471). Statements holding the A11 side: P3-S041, P3-S107.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-054  A04 CG-12 — Tick rounding exists twice (the slippage module's helpers and `orders/price_math.round_to_tick`), the 0.05 fallback is resolved by seven separate tick functions and held…

- Ledger: Revision 3 L464 (table L1). Original topic and ID: A04 CG-12.
- Original owner (AUDIT Owner text): A04 (the slippage module's helpers and the adapter's `_resolve_tick`); A09 (`orders/price_math.py`); A10 and A11 (the callers' own tick functions and the literal 0.05); A12 (`DEFAULT_TICK` at end of day and in the reconciler, CS-…
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG27 (AGREED, 13-Nov-2026)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4882 (record), Owner L4892; AFR L889; A11 handoff text in A04 AUDIT L4986, L5044
- A11 receiving-side question [P7]: For each A11 tick function (the _tick_for copies in the breakeven, SL-breach and structure-exit managers, the GTT placer's _safe_tick and fallback, the smart target's literal 0.05, OrderPlacer._tick_for on the emergency exit), what is the tick source and the fallback?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1640, within P7-S113). Statements holding the A11 side: P7-S113, P7-S097, P7-S098, P7-S099.
  Check (P7 CHECK section C): row "L1-054 A04 CG-12" (check L235): Ledger line: L464; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; TG27); A11-side facts in the draft: confirmed (P7-S097 to P7-S099)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S113.

### L1-055  A04 CG-15 — UNKNOWN: in Live every stored charge is an estimate from configured rates (on CHECK1, CHECK4 and GTT closes sometimes on an estimated exit price), never a broker-reporte…

- Ledger: Revision 3 L471 (table L1). Original topic and ID: A04 CG-15.
- Original owner (AUDIT Owner text): A04 (the estimate); A09 and A13 (its use in capital and the daily-loss limit); A12 and A11 (the exit-price resolution and its label).
- Classification: UNKNOWN / NOT ESTABLISHED; HISTORICAL; OPEN QUESTION
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4924 (record), Owner L4934; AFR L892; A11 handoff text in A04 AUDIT L4986, L5044
- A11 receiving-side question [P5]: UNKNOWN at A04: where does the GTT close take its exit price (a fill or an estimate) and how is the estimated charge stored? The UNKNOWN stays.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1712). Statements holding the A11 side: P5-S065, P5-S066, P5-S067, P5-S068.
  Check (P5 CHECK section C): row "L1-055" (check L181): Verdict: CONFIRMED; Note: CGM L567-593, L692-712; SS L2459-2465.
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION).

### L1-056  A04 CG-26 — The other "slippage" settings are not this part's modules'

- Ledger: Revision 3 L478 (table L1). Original topic and ID: A04 CG-26.
- Original owner (AUDIT Owner text): A04 (A10, A11 for their settings)
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A04 RTR (A04_RECONCILED_TOPIC_RECORD_2026-11-14.md) L417 (A11 owner row); A04_AUDIT_2026-11-13.md L4966 (MATCH table row); not in AFR (MATCH); A11 handoff text in A04 AUDIT L4986, L5044
- A11 receiving-side question [P6]: Record at A11's side the execution-slippage recorder's own settings and tables (a separate raw-data layer).
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1445). Statements holding the A11 side: P6-S109, P6-S111, P6-S112, P6-S087, P6-S088.
  Check (P6 CHECK section C): row "L1-056 A04 CG-26" (check L215): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S109, P6-S111, P6-S112, P6-S087, P6-S088); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P6-S087.

### L1-057  A05 LF-12 — LTP mode only: in the published parser an LTP tick has no exchange time, volume or depth, so the LF6 fallback key matches nothing, the dispatcher substitutes the dispatc…

- Ledger: Revision 3 L485 (table L1). Original topic and ID: A05 LF-12.
- Original owner (AUDIT Owner text): A05 (the feed); A01 (the dispatcher in `main.py`); part CA (what the candle store does with time and volume); A11 (the shadow tracker's use of `bid` and `ask`).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG2 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L581 (record), Owner L591; AFR L970; A11 handoff text in A05 AUDIT L732, L3330
- A11 receiving-side question [P6]: Where does the shadow tracker use bid and ask, and what does it do when they are 0.0 (always, in LTP mode)?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1450). Statements holding the A11 side: P6-S049, P6-S050, P6-S051, P6-S052, P6-S128.
  Check (P6 CHECK section C): row "L1-057 A05 LF-12" (check L216): Fields vs Revision 3: unchanged; A11-side facts cited: right (P6-S049, P6-S050, P6-S051, P6-S052, P6-S128); Note: "Always 0.0 in LTP mode" rests on A05 LF-12 (INTERPRETATION at A11's side; P6-S051 correction).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P6-S051.

### L1-058  A05 CA-01 — Live candle volume: the store sums each tick's `volume` argument (FIX-135), against LF11's "not tracked" and comments that still say "always 0"; in LTP mode every real c…

- Ledger: Revision 3 L492 (table L1). Original topic and ID: A05 CA-01.
- Original owner (AUDIT Owner text): A05 (the store and the dispatcher's value); A01 (the dispatcher in `main.py`); A11 (the volume-dependent trail, switched off); A18 (PB-01's choice).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG4 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L856 (record), Owner L866; AFR L979; A11 handoff text in A05 AUDIT L1100, L3330
- A11 receiving-side question [P3]: What does the smart-target manager's volume-dependent trail read, and is it off on the committed wiring (main.py L2986)?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1477). Statements holding the A11 side: P3-S030, P3-S034, P3-S094.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S034.

### L1-059  A05 CA-05 — Synthetic flat candles are made as FIX-020 intends, but they continue without limit and with no session check, stay in the 500-candle history until they can push out eve…

- Ledger: Revision 3 L499 (table L1). Original topic and ID: A05 CA-05.
- Original owner (AUDIT Owner text): A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG6 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L912 (record), Owner L922; AFR L983; A11 handoff text in A05 AUDIT L1100, L3330
- A11 receiving-side question [P3, P4]: Do the smart-target trail and recompute and the structure exit distinguish synthetic candles, and which decisions can synthetic candles drive?
- A11 parts: P3 (primary), P4 (added side).
- P3: EV-P3 s.10.2 (L1484). Statements holding the A11 side: P3-S030, P3-S034, P3-S046, P3-S060.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(iii) L1-059 and L1-060: the answers are right ("synthetic gap candles carry the previous close"); the conflicting sentence is in P3-S046 (corrected), and P3-S034's third case cannot occur (corrected)."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S034, P3-S046.
- P4: EV-P4 s.12.2 (L1672). Statements holding the A11 side: P4-S031, P4-S073.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: INTERPRETATION).

### L1-060  A05 CA-11 — Reconnect: the open candles are discarded at the first attempt, as LF7, LF16 and G6 intend; the gap minutes become synthetic candles and nothing is backfilled, against G…

- Ledger: Revision 3 L506 (table L1). Original topic and ID: A05 CA-11.
- Original owner (AUDIT Owner text): A05 (the store); A11 (the smart target's recompute); A01 (the reconnect lambda).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG6 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L996 (record), Owner L1006; AFR L989; A11 handoff text in A05 AUDIT L1100, L3330
- A11 receiving-side question [P3]: What does the smart-target recompute after a reconnect read (390 candles), and what happens when those candles are synthetic?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1492). Statements holding the A11 side: P3-S034, P3-S045, P3-S046.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "(iii) L1-059 and L1-060: the answers are right ("synthetic gap candles carry the previous close"); the conflicting sentence is in P3-S046 (corrected), and P3-S034's third case cannot occur (corrected)."
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S034, P3-S046.

### L1-061  A05 HA-16 — The six-flag build of the closure

- Ledger: Revision 3 L513 (table L1). Original topic and ID: A05 HA-16.
- Original owner (AUDIT Owner text): A05; A01 (wiring); A08, A11, A18 (the consumers)
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L1669 (MATCH table row); not in AFR (MATCH); A11 handoff text in A05 AUDIT L1679, L3330
- A11 receiving-side question [P4]: Record at the A11 interface where the structure exit's zones come from (the ZoneCache and the structure fetcher, not the committed build values).
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1575). Statements holding the A11 side: P4-S003, P4-S017, P4-S024.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-062  A05 IN-03 — Other values `load` lets through without notice: negative tokens, any `exchange` text, unrecognised `is_fno` text read as False, `nan` and `inf` ticks, and repeated symb…

- Ledger: Revision 3 L520 (table L1). Original topic and ID: A05 IN-03.
- Original owner (AUDIT Owner text): A05 (the load); A04 and A11 (their guard forms); part IR (what the writer can produce).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A05 treatment group TG11 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L1844 (record), Owner L1854; AFR L1018; A11 handoff text in A05 AUDIT L2010, L3330
- A11 receiving-side question [P3]: How does the smart-target manager guard values from the instrument cache (its '<= 0' form; NaN, inf), and what do the breakeven and SL-breach managers do with the cache?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1499). Statements holding the A11 side: P3-S041, P3-S042, P3-S063, P3-S107, P3-S108.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-063  A05 FB-01 — A list for the day can be stored in part with nothing to mark it: a row that fails to store is only logged, and rows the parser skips or a body cut after a complete line…

- Ledger: Revision 3 L527 (table L1). Original topic and ID: A05 FB-01.
- Original owner (AUDIT Owner text): A05 (the script); A03 (the transaction helper, U-24's storage side, interface only).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG16 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L2838 (record), Owner L2848; AFR L1054; A11 handoff text in A05 AUDIT L2969, L3330
- A11 receiving-side question [P7]: Confirm that no A11 entry-side or exit decision reads the F&O ban list at the baseline (FB-01, FB-02, FB-07, FB-14 together).
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1645, within P7-S113). Statements holding the A11 side: P7-S113, P7-S109.
  Check (P7 CHECK section C): row "L1-063 A05 FB-01" (check L236): Ledger line: L527; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; TG16); A11-side facts in the draft: confirmed (P7-S109)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S113.

### L1-064  A05 FB-02 — A second successful run on the same date replaces the rows it lists and deletes none, so the stored list can be the union of two lists; a fail-closed sentinel written by…

- Ledger: Revision 3 L534 (table L1). Original topic and ID: A05 FB-02.
- Original owner (AUDIT Owner text): A05 (the script); A03 (the table and key, interface only).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG16 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L2852 (record), Owner L2862; AFR L1055; A11 handoff text in A05 AUDIT L2969, L3330
- A11 receiving-side question [P7]: As FB-01: no A11 exit decision reads the list.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1650, within P7-S113). Statements holding the A11 side: P7-S113, P7-S109.
  Check (P7 CHECK section C): row "L1-064 A05 FB-02" (check L237): Ledger line: L534; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; TG16); A11-side facts in the draft: confirmed (P7-S109)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S113.

### L1-065  A05 FB-07 — UNKNOWN, with a MATCH part: the parser handles the documented format and rejects the documented bad bodies; what it does with forms outside that format (a leading byte-o…

- Ledger: Revision 3 L541 (table L1). Original topic and ID: A05 FB-07.
- Original owner (AUDIT Owner text): A05.
- Classification: UNKNOWN / NOT ESTABLISHED; FACT; INTERPRETATION; HISTORICAL
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: OPEN
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L2922 (record), Owner L2932; AFR L1060; A11 handoff text in A05 AUDIT L2969, L3330
- A11 receiving-side question [P7]: As FB-01 (A05's UNKNOWN stays).
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1655, within P7-S113). Statements holding the A11 side: P7-S113, P7-S109.
  Check (P7 CHECK section C): row "L1-065 A05 FB-07" (check L238): Ledger line: L541; ID / owner / classification / status / treatment: unchanged (UNKNOWN / NOT ESTABLISHED; treatment OPEN); A11-side facts in the draft: confirmed; stays UNKNOWN
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT); cited statements corrected at check or at E4: P7-S113.

### L1-066  A05 FB-14 — Readers of the list; equity trading unaffected (D6; A03 H-17's A05 side)

- Ledger: Revision 3 L548 (table L1). Original topic and ID: A05 FB-14.
- Original owner (AUDIT Owner text): A05; A03 (H-17 unchanged); A07, A11 (any future gating)
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L2959 (MATCH table row); not in AFR (MATCH); A11 handoff text in A05 AUDIT L2969, L3330
- A11 receiving-side question [P7]: As FB-01: record that the A11 readers of the list, if any, are none.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1660, within P7-S113). Statements holding the A11 side: P7-S113, P7-S109.
  Check (P7 CHECK section C): row "L1-066 A05 FB-14" (check L239): Ledger line: L548; ID / owner / classification / status / treatment: unchanged (MATCH; n/a); A11-side facts in the draft: confirmed (no A11 reader)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S113.

### L1-067  A05 XC-04 — Symbol text, `NSE:<symbol>` quote keys and the 0.05 tick fallback are each handled separately at several sites; no shared helper normalises a symbol or builds a key

- Ledger: Revision 3 L555 (table L1). Original topic and ID: A05 XC-04.
- Original owner (AUDIT Owner text): A05 (the cache, the refresh, the daily script, the ban-list parser and the alias tool); A04 (the adapter's keys); A06 (the webhook); A09 (`DEFAULT_TICK`); A10, A11, A12, A13 and A19 (their own keys, literals and fallbacks).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG17 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L3159 (record), Owner L3169; AFR L1065; A11 handoff text in A05 AUDIT L3276, L3330
- A11 receiving-side question [P7]: Where does A11 code build its own 'NSE:<symbol>' quote keys and tick literals?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1665, within P7-S113). Statements holding the A11 side: P7-S113, P7-S100.
  Check (P7 CHECK section C): row "L1-067 A05 XC-04" (check L240): Ledger line: L555; ID / owner / classification / status / treatment: unchanged (ISSUE; AGREED; TG17); A11-side facts in the draft: confirmed (P7-S100)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S113.

### L1-068  A05 XC-06 — Three consumers are documented as fed by the live feed or its candles, but nothing constructs them: the shadow engine's and the breach monitor's docstrings say "on_tick…

- Ledger: Revision 3 L562 (table L1). Original topic and ID: A05 XC-06.
- Original owner (AUDIT Owner text): A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15 (the registry); A05 (the feed and the candle store as their producers, interface only).
- Classification: ISSUE; FACT; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG8 (AGREED, 17-Nov-2026)
- Sources: A05 RTR (A05_RECONCILED_TOPIC_RECORD_2026-11-17.md) L469 (A11 owner row); A05_AUDIT_2026-11-15.md L3187 (record), Owner L3197; AFR L1067; A11 handoff text in A05 AUDIT L3276, L3330
- A11 receiving-side question [P3]: What do the SL-breach monitor's and the breakeven manager's docstrings claim about their wiring ('on_tick from live feed', 'Wired into the tick dispatcher'), against the code and the registry's 'expected-absent'?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1506). Statements holding the A11 side: P3-S007, P3-S008, P3-S010, P3-S015, P3-S058, P3-S071.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S007, P3-S008.

### L1-069  A06 PQ-12 — Worker-side expiry: order of checks, limit, time zone, base

- Ledger: Revision 3 L569 (table L1). Original topic and ID: A06 PQ-12.
- Original owner (AUDIT Owner text): MATCH. Owner A06. Not counted here: the two base times and the stored `expires_at` (WA-10, IC-12), the missing lower bound (WA-06), the retry's re-test against the original age (PQ-04), the stale 60 s and 90 s texts (PQ-08); STUD…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A06 RTR (A06_RECONCILED_TOPIC_RECORD_2026-11-20.md) L534 (A11 owner row); A06_AUDIT_2026-11-18.md L3989 (MATCH table row); not in AFR (MATCH); A11 handoff text in A06 AUDIT L4013, L6631
- A11 receiving-side question [P6]: What does ShadowTracker.is_tracking decide when the signal processor calls it (signals/signal_processor.py L1992), and what state does it read?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1457). Statements holding the A11 side: P6-S081, P6-S082, P6-S083, P6-S119, P6-S120.
  Check (P6 CHECK section C): row "L1-069 A06 PQ-12" (check L217): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S081 to P6-S083, P6-S119, P6-S120); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-070  A06 PQ-13 — Expiry on the resume paths (A07's gate path, A18's retest path; the A06 expiry rule)

- Ledger: Revision 3 L576 (table L1). Original topic and ID: A06 PQ-13.
- Original owner (AUDIT Owner text): MATCH (no age check, as the retest docstring states and the gate docstring's list of checks implies). Owners A07 (gate) and A18 (retest); A06 (the expiry rule). The stale ":607 60s" text is PQ-08 (4); STUDY question 22's resumpti…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A06 RTR (A06_RECONCILED_TOPIC_RECORD_2026-11-20.md) L534 (A11 owner row); A06_AUDIT_2026-11-18.md L3990 (MATCH table row); not in AFR (MATCH); A11 handoff text in A06 AUDIT L4013, L6631
- A11 receiving-side question [P6]: As PQ-12, on the two resume paths: what does the shadow guard read and return?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1465). Statements holding the A11 side: P6-S082, P6-S083.
  Check (P6 CHECK section C): row "L1-070 A06 PQ-13" (check L218): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S082, P6-S083); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-071  A08 CZ-01 — HIGH confidence: the "≥2 distinct method-types" condition is always met by two votes that both come from the swing pivots, so a zone is HIGH on swing agreement across ti…

- Ledger: Revision 3 L583 (table L1). Original topic and ID: A08 CZ-01.
- Original owner (AUDIT Owner text): A08 (the scorer). The consumers that act on HIGH, at the interface: part VO (the flags), part RT (the divert), A11 (the structure exit), A18 (the V3 records).
- Classification: ISSUE, with MATCH parts; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L823 (record), Owner L833; AFR L1502; A11 handoff text in A08 AUDIT L1063, L3427
- A11 receiving-side question [P4]: Which zones does the structure exit select (min_zone_confidence HIGH) and from which confidence values (A08's scoring not re-studied)?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1580). Statements holding the A11 side: P4-S025, P4-S026, P4-S027.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S026.

### L1-072  A08 CZ-12 — The confidence class: the label meant to say which layer may be trusted is `ANCHOR_ONLY` everywhere and read by no consumer; the zones the live-capital consumers would a…

- Ledger: Revision 3 L590 (table L1). Original topic and ID: A08 CZ-12.
- Original owner (AUDIT Owner text): A08 (the class and its default: this part; its assignment in the detector: part VO); part RT (the divert's zone filter), part SC (the export's copy), A11 (the structure exit), A18 (the V3 records and gates), at the interface. Cou…
- Classification: ISSUE (latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 2, group CZ-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L977 (record), Owner L987; AFR L1513; A11 handoff text in A08 AUDIT L1063, L3427
- A11 receiving-side question [P4]: As CZ-01: the structure exit reads 'confidence' on zones that carry no confidence class; what does its selection do with them?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1585). Statements holding the A11 side: P4-S026, P4-S027.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S026.

### L1-073  A08 FC-05 — A `ZoneSet`'s age counts from its `put`, not from its candles' fetch: at the committed values a set reported at most about 1500 s old can rest on candles about 3000 s ol…

- Ledger: Revision 3 L597 (table L1). Original topic and ID: A08 FC-05.
- Original owner (AUDIT Owner text): A08 (the zone cache, the warmer and the interplay of the two TTLs); A02 (the two keys, interface); part RT and A11 (the readers, interface).
- Classification: UNKNOWN / NOT ESTABLISHED; FACT; HISTORICAL; INTERPRETATION
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: None (UNKNOWN / NOT ESTABLISHED items receive no treatment)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L1319 (record), Owner L1329; AFR L1521; A11 handoff text in A08 AUDIT L1533, L3427
- A11 receiving-side question [P4]: UNKNOWN at A08: what age check does the structure exit apply to the zone set it reads, and on which timestamp? A08's UNKNOWN stays.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1590). Statements holding the A11 side: P4-S024.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT).

### L1-074  A08 FC-06 — Partial and empty results are stored like complete ones: `warm` stores whatever non-empty subset of the intervals came back, and an empty zone set, returning `True`; whe…

- Ledger: Revision 3 L604 (table L1). Original topic and ID: A08 FC-06.
- Original owner (AUDIT Owner text): A08 (the zone builder's choice at L99; `warm`); part VO (the V1 detector's use and row); part CZ (the effect on the scores); A18 (the capture's call without a daily series and its record, interface).
- Classification: ISSUE (minor), with a MATCH part; KNOWN DEFECT (provisional) for part (i)'s prior-day vote; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 3, group FC-C, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L1333 (record), Owner L1343; AFR L1522; A11 handoff text in A08 AUDIT L1533, L3427
- A11 receiving-side question [P4]: Does the structure exit check how many intervals a zone set rests on?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1595). Statements holding the A11 side: P4-S024, P4-S027.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-075  A08 FC-11 — The zone cache is filled only from signal arrivals: the warmer's only feeds are the dispatcher's hook and its own re-warm scan, and neither reader enqueues, so a positio…

- Ledger: Revision 3 L611 (table L1). Original topic and ID: A08 FC-11.
- Original owner (AUDIT Owner text): A08 (the warmer's feed); A11 (the structure exit's read and fallback, interface); A06 (the dispatcher's hook, interface); A01 (the wiring, interface).
- Classification: ISSUE (latent), with an UNKNOWN part; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 3, group FC-B, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L1403 (record), Owner L1413; AFR L1527; A11 handoff text in A08 AUDIT L1533, L3427
- A11 receiving-side question [P4]: What does the structure exit do for an open position whose symbol has no zone set (None), for example after a restart?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1600). Statements holding the A11 side: P4-S021, P4-S174.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S174.

### L1-076  A08 VO-11 — Three stop-buffer keys for one formula: the V1 proposal's stop uses `retest_sl_buffer_pct` (a loader field with no committed key; 0.3), the V2 structure stop the committ…

- Ledger: Revision 3 L618 (table L1). Original topic and ID: A08 VO-11.
- Original owner (AUDIT Owner text): A08 (the V1 proposal and the comparison: this part); A02 (the keys, K-22); part RT (the V2 values, cited); A11 (the structure exit's use of its key, interface); part XW (A08-Q-23, cited).
- Classification: ISSUE (minor), with MATCH parts; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 4, group VO-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L1867 (record), Owner L1877; AFR L1544; A11 handoff text in A08 AUDIT L2020, L3427
- A11 receiving-side question [P4]: As K-22: the structure exit's own structure_exit.sl_buffer_pct with the V1/V2 stop formula; record its use.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1605). Statements holding the A11 side: P4-S057, P4-S058, P4-S161.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-077  A08 RT-02 — The strong close: five texts describe the threshold as "the UPPER frac", "the strong `confirm_strong_close_frac`", "the strong 60%" or "the strong N" of the range, which…

- Ledger: Revision 3 L625 (table L1). Original topic and ID: A08 RT-02.
- Original owner (AUDIT Owner text): A08 (the predicate and its texts in A08's file); A02 (the configuration and loader comments, interface); A11 (the reuse, interface).
- Classification: ISSUE (minor, latent), with a MATCH part; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 5, group RT-A, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L2246 (record), Owner L2256; AFR L1553; A11 handoff text in A08 AUDIT L2555, L3427
- A11 receiving-side question [P4]: How does the structure exit's break test use the privately imported _strong_close and its break_strong_close_frac?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1610). Statements holding the A11 side: P4-S028, P4-S029, P4-S030, P4-S164.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-078  A08 XW-01 — No range or sign check on the `sr_detector` block's numbers: the schema validates three fields by set membership and none of its 38 numeric fields, and the readers only…

- Ledger: Revision 3 L632 (table L1). Original topic and ID: A08 XW-01.
- Original owner (AUDIT Owner text): A02 (the schema and the file, interface); A08 (the readers and the mechanisms that receive the values; the core's side, CZ-11); A11 (the structure exit's checked fraction, interface).
- Classification: ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L3150 (record), Owner L3160; AFR L1584; A11 handoff text in A08 AUDIT L3299, L3427
- A11 receiving-side question [P4]: Which structure_exit keys does the exit range-check itself, and which does it take unchecked?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1615). Statements holding the A11 side: P4-S013, P4-S168.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P4-S168.

### L1-079  A08 XW-02 — The four A08 V2 objects never register with the effect telemetry, so the census would print "NEVER-CONSTRUCTED [expected]" for the zone cache, the warmer, the monitor an…

- Ledger: Revision 3 L639 (table L1). Original topic and ID: A08 XW-02.
- Original owner (AUDIT Owner text): A08 (the four classes' missing registration: parts FC's and RT's files; counted here as cross-cutting, the registration wiring, by Claude's decision of 29-Nov-2026); A15 (the telemetry mechanism, interface); A02 (the registry fil…
- Classification: ISSUE (minor, latent); FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A08 batch 6, group XW, T1: carried forward as a Phase 2 input ("A08 treatment decisions", above)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L3164 (record), Owner L3174; AFR L1585; A11 handoff text in A08 AUDIT L3299, L3427
- A11 receiving-side question [P4]: Does StructureExitManager register with the effect telemetry, and what would the census report for it?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1620). Statements holding the A11 side: P4-S018, P4-S019.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-080  A08 XW-18 — The switch combinations: what `sr_detector.enabled`, `wait_for_retest_enabled` and `structure_exit_enabled` build and start, and the structure exit al

- Ledger: Revision 3 L646 (table L1). Original topic and ID: A08 XW-18.
- Original owner (AUDIT Owner text): MATCH: each combination builds and starts what the later comments describe, row 4 included. How zones reach a position with no signal in the current process is FC-11's ISSUE (cited); whether the structure exit was meant to be use…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L3278 (MATCH table row); not in AFR (MATCH); A11 handoff text in A08 AUDIT L3299, L3427
- A11 receiving-side question [P4]: Under which switch combinations is StructureExitManager built and started (main.py L3426-3441, L3806-3837), and can it run without the retest switch?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1625). Statements holding the A11 side: P4-S001 to P4-S006, P4-S010.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-081  A08 XW-20 — The structure exit's use of A08 objects at the interface: the zone cache, the zone fields and the strong-close predicate (A08-Q-23's consumer half; th

- Ledger: Revision 3 L653 (table L1). Original topic and ID: A08 XW-20.
- Original owner (AUDIT Owner text): MATCH at the interface: the exit receives the zone set, the zone fields and the predicate it expects, and uses the predicate as its comments say. Handed to A11 (section 5): the import of a private A08 name, which the July legacy…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A08 RTR (A08_RECONCILED_TOPIC_RECORD_2026-11-30.md) L510 (A11 owner row); A08_AUDIT_2026-11-29.md L3280 (MATCH table row); not in AFR (MATCH); A11 handoff text in A08 AUDIT L3299, L3427
- A11 receiving-side question [P4]: Record the structure exit's reads of the zone cache, the zone fields and the strong-close predicate at the interface.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1630). Statements holding the A11 side: P4-S024, P4-S025, P4-S026, P4-S029.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P4-S026.

### L1-082  A09 PD-01 — The module's "Single source of truth for SL and target price calculations" against the copies: the signal-time stop and targets written inline in the processor, the shad…

- Ledger: Revision 3 L660 (table L1). Original topic and ID: A09 PD-01.
- Original owner (AUDIT Owner text): A09 (the module and its claim; the processor's formulas as A09 decision content, D-44 P1); A11 (the shadow tracker's derivation and its reachability); A13 (the kill switch's formula); A10 (its calls), interface.
- Classification: ISSUE (minor), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the docstring's headline, "Single source of truth for SL and target pr…
- Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-B, T3: treatment OPEN (Open Issues Register A09-38)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L905 (record), Owner L915; AFR L1659; A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P6]: Where does the shadow tracker derive its stop and target (the FIXED_PCT path, shadow_tracker.py L813-861), and is that path reachable on the committed wiring?
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.2 (L1472). Statements holding the A11 side: P6-S065, P6-S066, P6-S067, P6-S068, P6-S044.
  Check (P6 CHECK section C): row "L1-082 A09 PD-01" (check L219): Fields vs Revision 3: unchanged (OPEN QUESTION; A09-38 stays with A09); A11-side facts cited: right (P6-S044, P6-S065 to P6-S068); Note: A09 formulas not re-audited.
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-083  A09 PD-02 — `DEFAULT_TICK`'s comment confines the constant to the case where "a caller has no cache wired (recovery paths, tests)", while live exit paths whose caller holds an adapt…

- Ledger: Revision 3 L667 (table L1). Original topic and ID: A09 PD-02.
- Original owner (AUDIT Owner text): A09 (the constant and its comment); A10 and A12 (the calls that pass no tick or the constant; handoff); A04 (the snap; OA-36, CG-12).
- Classification: ISSUE (minor), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE part: the comment confines the constant to the case where "a caller has no c…
- Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-B, T3: treatment OPEN (Open Issues Register A09-38)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L919 (record), Owner L929; AFR L1660; A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P3]: When does the smart-target manager fall back to its literal 0.05 tick (smart_tgt_manager.py L747), and for which prices?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1515). Statements holding the A11 side: P3-S041, P3-S063, P3-S077, P3-S107.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-084  A09 PD-05 — `marketable_limit_price`'s "Raises" omits the negative-buffer error, and its result is not checked: a SELL at an LTP of about one tick, like a GTT SELL leg at a trigger…

- Ledger: Revision 3 L674 (table L1). Original topic and ID: A09 PD-05.
- Original owner (AUDIT Owner text): A09 (the helpers); A10, A11 and A12 (the callers' handling of the result; handoff); A04 (the adapter's refusal of a price of 0 or less, interface).
- Classification: ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISSUE parts: the "Raises" omits the negative-buffer error (wording) (…) (AUDIT line 970)
- Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-A, T3: treatment OPEN (Open Issues Register A09-37)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L961 (record), Owner L971; AFR L1663; A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P5, P2]: How do the GTT placer (_safe_tick; a 0.0 SELL leg, cnc_gtt.py L114-118, L229-234) and the emergency exit (marketable_limit_price at OP L3905; D-49 item) handle a non-positive or invalid helper result?
- A11 parts: P5 (primary), P2 (added side).
- P5: EV-P5 s.12.1 (L1721). Statements holding the A11 side: P5-S017, P5-S019, P5-S020, P5-S027, P5-S034, P5-S037.
  Check (P5 CHECK section C): row "L1-084" (check L182): Verdict: CONFIRMED; Note: CG L117-118; orders/price_math.py L241-252; P5-S020 arithmetic re-done.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S017, P5-S027.
- P2: EV-P2 s.11.2 (L1677). Statements holding the A11 side: P2-S145, P2-S146, P2-S147, P2-S197.
  Check (P2 CHECK section C): row "L1-084 A09 PD-05 [P5, P2]" (check L341): Rev 2 (draft): L667 (L655); ID, topic: exists, A09; Owner / classification / status / treatment against Revision 2: unchanged (the "(…)" in its classification is the ledger's own, L669); A11-side facts: statements and section A verdicts: P2-S145 to P2-S147, P2-S197: CONFIRMED; KNOWN DEFECT not supported at P2-S147
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-085  A09 PD-14 — Non-finite inputs: no A09-side function refuses a NaN or infinite price; `_derive_prices` returns NaN or infinity past its `<= 0` reject, against the M-4 comment's "inva…

- Ledger: Revision 3 L681 (table L1). Original topic and ID: A09 PD-14.
- Original owner (AUDIT Owner text): A09 (the functions); A06 (the receiver and the routing; WA-07 unchanged); A07 (screening, interface); part PS (the sizer's handling, cited); A10, A11 and A12 (the exit callers; handoff).
- Classification: ISSUE (latent), with MATCH parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) no A09-side function refuses a non-finite price, and several ret…
- Status: OPEN QUESTION  |  Treatment: A09 batch 2, group PD-E, T3: treatment OPEN (Open Issues Register A09-41)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L1087 (record), Owner L1097; AFR L1672; A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P7]: How do the A11 exit paths handle a non-finite (NaN or inf) price from a helper or a quote?
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1670, within P7-S113). Statements holding the A11 side: P7-S113, P7-S101, P7-S102, P7-S103, P7-S091.
  Check (P7 CHECK section C): row "L1-085 A09 PD-14" (check L241): Ledger line: L681; ID / owner / classification / status / treatment: unchanged (ISSUE (latent) with MATCH parts; OPEN QUESTION; A09-41); A11-side facts in the draft: corrected: the answer's "flows into P&L and records" does not hold for OP's exit fill with a positive entry value (OM L588-611); and +inf is band-clamped on the first placement when circuit data exists (P7-S101, P7-S102)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text corrected at check (P7 CHECK section C, Result: "Three A11-side answer texts are corrected, all as in section A: L1-085, R-08 and R-06 (minor)."; P7-S113: corrected at check: P7 CHECK A, P7-S113; corrected at E4: Round 8 record, section 5, P-1; upheld at E4, Round 8 record, section 2); cited statements corrected at check or at E4: P7-S101, P7-S102, P7-S091, P7-S113.

### L1-086  A09 PD-20 — The two default constants: `EMERGENCY_EXIT_BUFFER_PCT` and `DEFAULT_SL_LIMIT_OFFSET_PCT` (components of STUDY section 3.1; A02 K-47's `capital` keys a

- Ledger: Revision 3 L688 (table L1). Original topic and ID: A09 PD-20.
- Original owner (AUDIT Owner text): MATCH (A09 side): the constants hold the committed values their comments name, the offset's constant serves the recovery path its comment names, and the helpers take the configured value wherever a caller passes it, as "Overridab…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L1157 (MATCH table row); not in AFR (MATCH); A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P4]: Which buffer does the structure exit use for its flatten (EMERGENCY_EXIT_BUFFER_PCT, structure_exit_manager.py L438) and for its stop-limit (the configured key passed at main.py L3829-3830)?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1635). Statements holding the A11 side: P4-S044, P4-S045, P4-S064, P4-S166.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-087  A09 PD-28 — Helper calls inside classes that no non-test code constructs (A09-AP-18)

- Ledger: Revision 3 L695 (table L1). Original topic and ID: A09 PD-28.
- Original owner (AUDIT Owner text): MATCH (A09 side): no A09-side difference arises from these calls; whether the classes were meant to run, and their reachability, are A11's (handoff). Owner A11 (the classes); A09 (the helpers). A09-AP-18; PD-04; PD-05
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L1165 (MATCH table row); not in AFR (MATCH); A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P3]: Reachability of BreakevenManager and SlBreachMonitor (no non-test construction), and whether anything else calls their helper paths.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1525). Statements holding the A11 side: P3-S007, P3-S008, P3-S009, P3-S010, P3-S057, P3-S063, P3-S066, P3-S071, P3-S077, P3-S082.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S007, P3-S008.

### L1-088  A09 PD-29 — A01 C36d's A09 side: the adapter's private `_resolve_tick` as the GTT placer's tick function, and the risk engine's private `_max_open`

- Ledger: Revision 3 L702 (table L1). Original topic and ID: A09 PD-29.
- Original owner (AUDIT Owner text): MATCH (A09 side): the private tick function hands the helpers a positive tick, so their contracts hold on this route; the coupling itself is A01's (C36d: ISSUE (minor; a design coupling); group I, AGREED; unchanged); the risk eng…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L1166 (MATCH table row); not in AFR (MATCH); A11 handoff text in A09 AUDIT L1185, L3919
- A11 receiving-side question [P5]: How does CncGttPlacer use the tick function it is given (the adapter's private _resolve_tick, main.py L3034), and what is its fallback?
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.1 (L1732). Statements holding the A11 side: P5-S001, P5-S017, P5-S114.
  Check (P5 CHECK section C): row "L1-088" (check L183): Verdict: CONFIRMED; Note: main.py L3034; CG L229-234. Precision: `_safe_tick` keeps only a result for which `t > 0` is true, so a NaN also falls back to DEFAULT_TICK, and `_resolve_tick` itself returns DEFAULT_TICK in four cases (ZA L1383-1407). "The tick used is `_resolve_tick`'s own value" holds except for a NaN cache tick (P5-S017 correction).
  A11-side disposition: answered (labels of the statements cited: FACT); precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, R-19 and R-10 follow the corrections above and are accepted."; ledger row C130); cited statements corrected at check or at E4: P5-S017.

### L1-089  A09 FL-09 — `release_used` frees the committed margin of the caller's bucket and quantity, with no check against the commit, no exactly-once guard of its own and no validation of it…

- Ledger: Revision 3 L709 (table L1). Original topic and ID: A09 FL-09.
- Original owner (AUDIT Owner text): A09 (`release_used`, `_committed_release_margin`); A03 (the store method; Q-18 unchanged); A10 (the placer's 0.0 default and its exit quantity), A11 (the GTT gate; Q-06 unchanged) and A12 (CHECK1, CHECK4), handed off; part LR (th…
- Classification: ISSUE, with MATCH parts and latent parts. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (viii) a conflict between sources that the code resolves one…
- Status: OPEN QUESTION  |  Treatment: A09 batch 5, group FL-D, T3: treatment OPEN (Open Issues Register A09-54)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L2412 (record), Owner L2423; AFR L1716; A11 handoff text in A09 AUDIT L2645, L3919
- A11 receiving-side question [P5, P4]: Which entry price and quantity do the GTT close (its entry_price > 0 test, cnc_gtt_monitor.py L567) and the exit-fill path (the 0.0 default, OP L2323; D-49 item) use for P&L and release, and what happens with a 0.0 or missing entry price?
- A11 parts: P5 (primary), P4 (added side).
- P5: EV-P5 s.12.1 (L1741). Statements holding the A11 side: P5-S064, P5-S067, P5-S069, P5-S070, P5-S063, P5-S071.
  Check (P5 CHECK section C): row "L1-089" (check L184): Verdict: CONFIRMED; Note: CGM L560-561, L567, L581-593, L597-612.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P4: EV-P4 s.12.2 (L1677). Statements holding the A11 side: P4-S093, P4-S101, P4-S112, P4-S113.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-090  A09 GA-02 — UNKNOWN: the governor's measure of a strategy's day (today's gross P&L of the trades whose `updated_at` falls today, against the mean of the losing dates' gross totals o…

- Ledger: Revision 3 L716 (table L1). Original topic and ID: A09 GA-02.
- Original owner (AUDIT Owner text): A09 (the two queries); A03 (the column's use as a clock, R-13; the writers' SQL); A10, A11, A12 and A13 (the callers that stamp `updated_at`, interface); A07 (SL-13, the script's day key).
- Classification: UNKNOWN / NOT ESTABLISHED, with MATCH parts. FACT; HISTORICAL; INTERPRETATION. UNKNOWN parts (a) to (f): no source states which P&L, which day key, w…
- Status: UNKNOWN / NOT ESTABLISHED (no treatment)  |  Treatment: None (UNKNOWN / NOT ESTABLISHED items receive no treatment)
- Sources: A09 RTR (A09_RECONCILED_TOPIC_RECORD_2026-12-08.md) L638 (A11 owner row); A09_AUDIT_2026-12-06.md L3384 (record), Owner L3395; AFR L1748; A11 handoff text in A09 AUDIT L3521, L3919
- A11 receiving-side question [P2]: Can the TGT-retry flag writes (tgt_retry_manager.py L330-358) run on a closed trade row on a later day and move its updated_at?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1629). Statements holding the A11 side: P2-S034, P2-S035, P2-S038, P2-S039, P2-S127, P2-S153.
  Check (P2 CHECK section C): row "L1-090 A09 GA-02" (check L331): Rev 2 (draft): L709 (L697); ID, topic: exists, A09; Owner / classification / status / treatment against Revision 2: owner unchanged; classification, status and treatment NOT Revision 2's: C.3 (1); A11-side facts: statements and section A verdicts: P2-S034, P2-S035, P2-S038, P2-S039, P2-S127, P2-S153: CONFIRMED
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION); answer text or fields changed: Fields corrected at check: P2 CHECK section C, C.3 (1); corrected at E4: Round 2 record, section 8.

### L1-091  A10 AS-01 — Protocol selection: the strategy files' `order_protocol` (13 of 16 CO_PLUS_TGT) is validated but read by no placement code; every entry takes the OrderPlacer's unwired d…

- Ledger: Revision 3 L723 (table L1). Original topic and ID: A10 AS-01.
- Original owner (AUDIT Owner text): A10 (the selection, OP L961, and the absent reader); A02 (the field's definition, A02 T-14 unchanged); A07 (the field in the strategy files, A07 XS-19 unchanged); A04 (the CO variety at the adapter, OA-22 unchanged); A11 (the sma…
- Classification: ISSUE. FACT (the wiring and the absent reader); HISTORICAL (the sources); INTERPRETATION (no effect of the strategy field). Basis: the sources confli…
- Status: OPEN QUESTION  |  Treatment: A10 batch 4, item 1, T3: treatment OPEN (Open Issues Register A10-17); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1175 (record), Owner L1185; AFR L1864; A11 handoff text in A10 AUDIT L1439, L1846, L2214
- A11 receiving-side question [P1, P3]: Under which conditions does the registration reach SmartTgtManager.register_trade (gated on CO_PLUS_TGT, OP L2204-2208, never reached while every entry is LIMIT_TRIPLE), and what does the manager then do?
- A11 parts: P1 (primary), P3 (added side).
- P1: EV-P1 s.10.1 (L1645). Statements holding the A11 side: P1-S143, P1-S025, P1-S030, P1-S028, P1-S012, P1-S123, P1-S124, P1-S029, P1-S120.
  Check (P1 CHECK section C): row "L1-091 A10 AS-01" (check L259): ID exists, topic: Yes: A10 AUDIT L1175 (record), Owner L1185; AFR L1864; topic A10; Owner: as Rev2; Classification: as Rev2 (= AFR L1864); Status: as Rev2, "OPEN QUESTION" (= AFR); Treatment: as Rev2, A10 batch 4 item 1, OIR A10-17 (= AFR); A11-side facts in the draft: P1-S143 right (note: the key is read for the alert line, P1-M03).
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P1-S123, P1-S124, P1-S029, P1-S120.
- P3: EV-P3 s.10.3 (L1558). Statements holding the A11 side: P3-S022, P3-S023, P3-S030 to P3-S043, P3-S044 to P3-S047, P3-S084, P3-S085, P3-S011, P3-S012.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S032, P3-S034, P3-S036, P3-S046.

### L1-092  A10 AS-09 — The entry-failure cancels reach the adapter through the protocols' private attributes by a duplicated lookup, beside the injected `self._adapter` that the comment says t…

- Ledger: Revision 3 L730 (table L1). Original topic and ID: A10 AS-09.
- Original owner (AUDIT Owner text): A10 (the placer's holdings, comment and cancel arguments); A04 (the cancel's default, OA-22 unchanged; the injection contract, CS-11 unchanged).
- Classification: ISSUE (minor, with a latent part). FACT; HISTORICAL; INTERPRETATION. Part (i): two routes to one adapter, one through private attributes, against the…
- Status: OPEN QUESTION  |  Treatment: A10 batch 6, item 3, T3: treatment OPEN (Open Issues Register A10-30); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1289 (record), Owner L1301; AFR L1872; A11 handoff text in A10 AUDIT L1439, L2214
- A11 receiving-side question [P1, P4]: How do the exit-side cancels reach the adapter (_cancel_oco_siblings passing a variety, OP L4531; the one-argument _cancel_broker_orders call at OP L3267), and what happens at that call?
- A11 parts: P1 (primary), P4 (added side).
- P1: EV-P1 s.10.1 (L1665). Statements holding the A11 side: P1-S144, P1-S108, P1-S110, P1-S104, P1-S105, P1-S106, P1-S107, P1-S055, P1-S012, P1-S042, P1-S088, P1-S103 to P1-S110.
  Check (P1 CHECK section C): row "L1-092 A10 AS-09" (check L260): ID exists, topic: Yes: A10 AUDIT L1289, Owner L1301; AFR L1872; A10; Owner: as Rev2; Classification: as Rev2 (= AFR L1872); Status: as Rev2, "OPEN QUESTION"; Treatment: as Rev2, batch 6 item 3, OIR A10-30; A11-side facts in the draft: P1-S144: facts right; its KNOWN DEFECT wording and the TypeError-as-FACT corrected (P1-S055).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: corrected at check: P1 CHECK A, P1-S144; cited statements corrected at check or at E4: P1-S144, P1-S108, P1-S055.
- P4: EV-P4 s.12.2 (L1682). Statements holding the A11 side: P4-S120, P4-S122, P4-S125.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L1-093  A10 AS-11 — The "ORDER PLACED" alert: sent on acceptance, as OP2's synchronous placement intends, but its body states a "Fill" price and marks the stop and the target as done when n…

- Ledger: Revision 3 L737 (table L1). Original topic and ID: A10 AS-11.
- Original owner (AUDIT Owner text): A10 (the body and the log); A14 (delivery); A11 (the protective orders and the smart-target registration, unchanged).
- Classification: ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…
- Status: OPEN QUESTION  |  Treatment: A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1319 (record), Owner L1329; AFR L1874; A11 handoff text in A10 AUDIT L1439, L1846, L2214
- A11 receiving-side question [P1]: When are the protective orders actually placed relative to the 'ORDER PLACED' alert's SL and TGT tick marks, and does any A11 alert report the real protection state?
- A11 parts: P1 (primary).
- P1: EV-P1 s.10.1 (L1697). Statements holding the A11 side: P1-S145, P1-S024, P1-S139, P1-S140, P1-S004 to P1-S008, P1-S098, P1-S100, P1-S045, P1-S085, P1-S091, P1-S021, P1-S028, P1-M03, P1-S102.
  Check (P1 CHECK section C): row "L1-093 A10 AS-11" (check L261): ID exists, topic: Yes: A10 AUDIT L1319, Owner L1329; AFR L1874; A10; Owner: as Rev2 (= A10 AUDIT L1329); Classification: DISCREPANCY: the draft gives "TGT: Rs <tgt_price> (tick)", "Smart TGT monitoring (…) (AUDIT line 1324)" (Rev1's shifted field); Rev2 and AFR L1874 (Classification column; A10 AUDIT L1326) give "ISSUE (minor), with a MATCH part. FACT; HISTORICAL; INTERPRETATION. MATCH part: the alert's timing and title (sent at successful dispatch, "ORDER PLA…"; Status: DISCREPANCY: the draft gives "minor, basis above. (AUDIT line 1328)" (that is AFR's Severity column); Rev2 and AFR L1874 (Status column) give "OPEN QUESTION"; Treatment: DISCREPANCY: the draft gives the classification text; Rev2 and AFR L1874 (treatment column) give "A10 batch 6, item 4, T3: treatment OPEN (Open Issues Register A10-31); its finalised Phase 2 consideration carried forw…" (OIR L5945: A10-31, Treatment OPEN QUESTION (T3)); A11-side facts in the draft: P1-S145 corrected: the PARTIAL FILL alert omitted from its INTERPRETATION; the smart-target line of the alert, whose announced registration is never reached, not stated (P1-M03).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: Fields corrected at check: P1 CHECK section C, L1-093; corrected at check: P1 CHECK A, P1-S145; corrected at E4: Round 2 record, section 5; corrected at E4: Round 2 record, section 2 (F-1); cited statements corrected at check or at E4: P1-S145, P1-S100, P1-S021, P1-M03, P1-S102.

### L1-094  A10 AL-06 — The two post-fill registrations: the breakeven registration's guard reads a `strategy_obj` that `_FillEntry` cannot hold, so it can never be true even with a manager wir…

- Ledger: Revision 3 L744 (table L1). Original topic and ID: A10 AL-06.
- Original owner (AUDIT Owner text): A10 (the guard, the registration conditions, `_FillEntry`); A11 (the managers' behaviour); A01 (the wiring, C36a unchanged); A02 (the key and the strategy fields, K-28 and T-14 unchanged); A05 (token 0, IN-02 unchanged).
- Classification: ISSUE, with a MATCH part. FACT; HISTORICAL; INTERPRETATION. ISSUE parts: (i) the breakeven guard's `strategy_obj` condition can never hold, so FIX-13…
- Status: OPEN QUESTION  |  Treatment: A10 batch 8, item 4, T3: treatment OPEN (Open Issues Register A10-39); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1738 (record), Owner L1748; AFR L1884; A11 handoff text in A10 AUDIT L1841, L1846, L2214
- A11 receiving-side question [P3]: What do BreakevenManager.register_trade (breakeven_manager.py L116) and SmartTgtManager.register_trade (smart_tgt_manager.py L237-264) do with what they receive, and what do they require?
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.2 (L1536). Statements holding the A11 side: P3-S014, P3-S022, P3-S023, P3-S054, P3-S055, P3-S056.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S014.

### L1-095  A10 AL-08 — A fill price of 0.0 can reach `commit_to_used`, `record_entry_fill` (as `entry_actual_price`), the protective handoff and, through it, the fill-time target computation a…

- Ledger: Revision 3 L751 (table L1). Original topic and ID: A10 AL-08.
- Original owner (AUDIT Owner text): A10 (the conversion and the absent check); A04 (the published figures, MO-12 unchanged); A09 (`commit_to_used`, `calc_tgt_price` with 0.0); A11 (the protective legs).
- Classification: ISSUE (latent). FACT; HISTORICAL; INTERPRETATION. Basis: A10 accepts a price that FIX-013 and the schema describe as the actual fill and, on the fall…
- Status: OPEN QUESTION  |  Treatment: A10 batch 8, item 2, T3: treatment OPEN (Open Issues Register A10-37); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1767 (record), Owner L1780; AFR L1886; A11 handoff text in A10 AUDIT L1841, L1846, L2214
- A11 receiving-side question [P1]: What does LimitTripleProtocol.place_exits do when entry_fill is 0.0 (the fail-open default, LIM L281-282), and which protective prices result?
- A11 parts: P1 (primary).
- P1: EV-P1 s.10.1 (L1746). Statements holding the A11 side: P1-S146, P1-S010, P1-S019, P1-S032, P1-S074, P1-S081, P1-S075, P1-S097, P1-S098, P1-S037.
  Check (P1 CHECK section C): row "L1-095 A10 AL-08" (check L262): ID exists, topic: Yes: A10 AUDIT L1767, Owner L1780; AFR L1886; A10; Owner: as Rev2; Classification: as Rev2 (= AFR L1886); Status: as Rev2, "OPEN QUESTION"; Treatment: as Rev2, batch 8 item 2, OIR A10-37; A11-side facts in the draft: P1-S146 right; the clamp-down case is conditional (P1-S081 corrected).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-S010, P1-S074, P1-S081, P1-S097, P1-S037.

### L1-096  A10 AL-09 — The FIX-028 docstring states a retry and a soft_kill for exit-placement failure, against OP-NS5's later-dated hard_kill (ISSUE (minor)) (corrected at check: AL check A.1…

- Ledger: Revision 3 L758 (table L1). Original topic and ID: A10 AL-09.
- Original owner (AUDIT Owner text): A10 (the texts); A11 (what the protective methods do on failure).
- Classification: ISSUE (minor). FACT; HISTORICAL. The FIX-028 text describes behaviour differently in a way that changes meaning: its "on final failure, trigger soft_…
- Status: OPEN QUESTION  |  Treatment: A10 batch 8, item 5, T3: treatment OPEN (Open Issues Register A10-40); its finalised Phase 2 consideration carried forw…
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1784 (record), Owner L1796; AFR L1887; A11 handoff text in A10 AUDIT L1841, L1846, L2214
- A11 receiving-side question [P2]: What do the protective methods actually do on failure (retries, limits, escalation to hard_kill), against the FIX-028 docstring's 'retry up to 4 times ... soft_kill' (OP L1802-1804) and OP-NS5?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1640). Statements holding the A11 side: P2-S104 to P2-S108, P2-S119 to P2-S124, P2-S134, P2-S146, P2-S150, P2-S151, P2-S032, P2-S033, P2-S188.
  Check (P2 CHECK section C): row "L1-096 A10 AL-09" (check L332): Rev 2 (draft): L751 (L739); ID, topic: exists, A10; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S032, P2-S033, P2-S104 to P2-S108, P2-S119 to P2-S124, P2-S134, P2-S146, P2-S150, P2-S151, P2-S188: CONFIRMED. Related OIR A10-40: Rev 2 L1090 (draft L1078), cited only
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION, HISTORICAL).

### L1-097  A10 AL-15 — Failure continuation after a commit or record failure (A10-AP-29; A09 FL-07, FL-16, LR-05: A10 side)

- Ledger: Revision 3 L765 (table L1). Original topic and ID: A10 AL-15.
- Original owner (AUDIT Owner text): MATCH (continuation as the docstring and the BL-4 comment state); failure handling; owner A10 (the continuation); A09 (LR-05, FL-16, FL-07 unchanged: the ledger consequences); A04 (CG-02 unchanged; disposed as an A11 pointer unde…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1824 (MATCH table row); not in AFR (MATCH); A11 handoff text in A10 AUDIT L1841, L2214
- A11 receiving-side question [P1, P2]: After a commit or record failure the handler continues: does protective placement still run, and what protection is placed after a kill switch fires (A13 owns the kill switch)?
- A11 parts: P1 (primary), P2 (added side).
- P1: EV-P1 s.10.1 (L1765). Statements holding the A11 side: P1-S147, P1-S015, P1-S016, P1-S019, P1-S137, P1-S089.
  Check (P1 CHECK section C): row "L1-097 A10 AL-15" (check L263): ID exists, topic: Yes: A10 AUDIT L1824 (MATCH row); not in AFR (MATCH); A10; Owner: as Rev2; Classification: MATCH, as Rev2; Status: n/a (MATCH); Treatment: n/a (MATCH); A11-side facts in the draft: P1-S147 right.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-S015.
- P2: EV-P2 s.11.2 (L1682). Statements holding the A11 side: P2-S011 to P2-S013, P2-S125, P2-S126, P2-S172.
  Check (P2 CHECK section C): row "L1-097 A10 AL-15 [P1, P2]" (check L342): Rev 2 (draft): L758 (L746); ID, topic: exists, A10; Owner / classification / status / treatment against Revision 2: unchanged (MATCH; n/a; n/a); A11-side facts: statements and section A verdicts: P2-S011 to P2-S013, P2-S125, P2-S126, P2-S172: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L1-098  A10 AL-18 — The protective-placement handoff point and the synchronous delivery (STUDY 5.8; A10-AP-39; A01 M-08, A04 MO-26: A10 side)

- Ledger: Revision 3 L772 (table L1). Original topic and ID: A10 AL-18.
- Original owner (AUDIT Owner text): MATCH (the handoff where and as OP-NS1 to NS3 state; the synchronous mode as OP:690-691 states); flow and state, failure handling; owner A10 (the call sites); A11 (whether its methods raise; their duration); A04 and A01 (the watc…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1827 (MATCH table row); not in AFR (MATCH); A11 handoff text in A10 AUDIT L1841, L2214
- A11 receiving-side question [P1]: Can an exception leave _place_limit_triple_exits or _place_co_tgt_exit into A10's handlers, and what work runs synchronously on the publisher's thread (static facts; duration stays UNKNOWN, A10 AL-10)?
- A11 parts: P1 (primary).
- P1: EV-P1 s.10.1 (L1783). Statements holding the A11 side: P1-S148, P1-S034, P1-S131, P1-S041, P1-S084, P1-S087, P1-S093, P1-S098, P1-S049, P1-S054, P1-S055, P1-S022, P1-S149, P1-S001, P1-S017, P1-S150, P1-S004 to P1-S006, P1-S023, P1-S126 to P1-S128.
  Check (P1 CHECK section C): row "L1-098 A10 AL-18" (check L264): ID exists, topic: Yes: A10 AUDIT L1827 (MATCH row); A10; Owner: as Rev2; Classification: MATCH, as Rev2; Status: n/a (MATCH); Treatment: n/a (MATCH); A11-side facts in the draft: P1-S148 (one clause relabelled INTERPRETATION), P1-S149 (route (c) consequence missing, P1-M02), P1-S150 right.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); answer text or fields changed: corrected at check: P1 CHECK A, P1-S148; cited statements corrected at check or at E4: P1-S148, P1-S131, P1-S055, P1-S023, P1-S126.

### L1-099  A10 AL-20 — Caller-side facts at the seven carve-out calls (STUDY 5.9; D-44 P4; D-49 carve-out (ii)); A09 PD-02, PD-06, PD-07, PD-10, A07 RP-09, RP-16: A10 side

- Ledger: Revision 3 L779 (table L1). Original topic and ID: A10 AL-20.
- Original owner (AUDIT Owner text): MATCH (A10's calls against A10's own texts: the fill-based target, the ratio fallback, the fill as the gate reference, the fail-open precondition, `placeable` read everywhere); logic and calculation (inputs and use), flow and sta…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L1829 (MATCH table row); not in AFR (MATCH); A11 handoff text in A10 AUDIT L1841, L1846, L2214
- A11 receiving-side question [P1, P2]: With A10's caller-side facts cited (A10 STUDY 5.9; not repeated), what does the protective implementation do with the clamped prices and the 'placeable' results (A09's formulas not re-audited)?
- A11 parts: P1 (primary), P2 (added side).
- P1: EV-P1 s.10.1 (L1824). Statements holding the A11 side: P1-S151, P1-S072, P1-S131, P1-S075, P1-S073, P1-S077, P1-S082, P1-S092, P1-S097, P1-S041, P1-S043, P1-S033, P1-S114, P1-S071, P1-S083, P1-S081, P1-S049, P1-S125, P1-S071 to P1-S077, P1-S081 to P1-S083.
  Check (P1 CHECK section C): row "L1-099 A10 AL-20" (check L265): ID exists, topic: Yes: A10 AUDIT L1829 (MATCH row); A10; Owner: as Rev2; Classification: MATCH, as Rev2; Status: n/a (MATCH); Treatment: n/a (MATCH); A11-side facts in the draft: P1-S151 right.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-S131, P1-S097, P1-S081, P1-S074.
- P2: EV-P2 s.11.2 (L1688). Statements holding the A11 side: P2-S060 to P2-S062, P2-S067, P2-S073, P2-S102, P2-S117, P2-S195, P2-S202 to P2-S204.
  Check (P2 CHECK section C): row "L1-099 A10 AL-20 [P1, P2]" (check L343): Rev 2 (draft): L772 (L760); ID, topic: exists, A10; Owner / classification / status / treatment against Revision 2: unchanged (MATCH; n/a; n/a); A11-side facts: statements and section A verdicts: P2-S061, P2-S062, P2-S067, P2-S073, P2-S102, P2-S117, P2-S195, P2-S202, P2-S204: CONFIRMED; P2-S060 and P2-S203 CORRECTED (price_math L321 is blank; the contract is at L326 and L333)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P2-S060, P2-S203.

### L1-100  A10 AX-09 — Locks and contexts (STUDY 8.1), beyond A10-AP-26

- Ledger: Revision 3 L786 (table L1). Original topic and ID: A10 AX-09.
- Original owner (AUDIT Owner text): MATCH: the lock use, the synchronous subscription and the transaction rule are as stated. Counted elsewhere: the unlocked sector counters (AE-10); the get-then-pop window (AX-02); the synchronous protective work inside `publish()…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A10 RTR (A10_RECONCILED_TOPIC_RECORD_2026-12-10.md) L491 (A11 owner row); A10_AUDIT_2026-12-09.md L2100 (MATCH table row); not in AFR (MATCH); A11 handoff text in A10 AUDIT L2115, L2214
- A11 receiving-side question [P2]: Is the exit-retry LTP-callback registration (_ltp_callback_registered, OP L3407-3409) protected against a concurrent registration, and what lock covers the exit-retry map?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1647). Statements holding the A11 side: P2-S079, P2-S090, P2-S092, P2-S190.
  Check (P2 CHECK section C): row "L1-100 A10 AX-09" (check L333): Rev 2 (draft): L779 (L767); ID, topic: exists, A10; Owner / classification / status / treatment against Revision 2: unchanged (MATCH; n/a; n/a); A11-side facts: statements and section A verdicts: P2-S079, P2-S090, P2-S092, P2-S190: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

## 3. The 9 L2 items

Ledger Revision 3, section 3 (table L2, from L795); basis as the ledger states it (L797-L800): "Basis: D-49 ("A11 pointers, explained": the owner rows stay as approved; the code is exit work that D-48 B2 and Q1 give to A11) for L2-01 to L2-07; A10 AUDIT section 8.2.3 dispositions for L2-08 and L2-09 (see M5). Each item stays with its owner topic, ID, classification, status and treatment; A11 examines its own side. "

### L2-01  A05 IN-07 (D-49) — The exit-retry path tests `get_by_symbol(...)` for `None`, which the cache never returns: its "not in cache" branch cannot run, and a queued retry for a missing symbol m…

- Ledger: Revision 3 L801 (table L2). Original topic and ID: A05 IN-07 (D-49).
- Original owner (AUDIT Owner text): A10 (the consumer's code and its classification); A05 (the cache's contract, which the record finds kept).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A05 treatment group TG12 (AGREED, 17-Nov-2026)
- Sources: A05_AUDIT_2026-11-15.md L1900 (record), Owner L1910; AFR L1022; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P2]: What does the exit-retry path do for a symbol missing from the instrument cache (its 'is None' test of get_by_symbol)?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1652). Statements holding the A11 side: P2-S085 to P2-S087.
  Check (P2 CHECK section C): row "L2-01 A05 IN-07" (check L334): Rev 2 (draft): L794 (L782); ID, topic: exists, A05; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S085 to P2-S087: CONFIRMED; KNOWN DEFECT not supported (section A, section D point 5)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L2-02  A04 PR-10 (D-49) — `broker_net_qty` nets every row of a symbol across products (and, having no exchange, across exchanges), while each caller exits under one product's intent; the recorded…

- Ledger: Revision 3 L808 (table L2). Original topic and ID: A04 PR-10 (D-49).
- Original owner (AUDIT Owner text): A04 (the helper's symbol-net contract); A13 (the kill switch's flatten and retry decisions; boundary); A10 (the emergency exit; boundary).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026)
- Sources: A04_AUDIT_2026-11-13.md L4473 (record), Owner L4483; AFR L872; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P2]: How does the emergency exit decide the quantity to flatten (broker_net_qty nets across products), and what does that give for a symbol with rows in more than one product?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1655). Statements holding the A11 side: P2-S137 to P2-S139.
  Check (P2 CHECK section C): row "L2-02 A04 PR-10" (check L335): Rev 2 (draft): L801 (L789); ID, topic: exists, A04; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S137 to P2-S139: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P2-S139.

### L2-03  A04 PR-11 (D-49) — The helpers discard a failed positions read without any record, and their fallback result cannot be told from a broker-confirmed one; the reader they replaced logged the…

- Ledger: Revision 3 L815 (table L2). Original topic and ID: A04 PR-11 (D-49).
- Original owner (AUDIT Owner text): A04 (the helpers; the adapter's unlogged failure classes are parts RD and RL); A13 and A10 (the callers' logs; boundary).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG25 (AGREED, 13-Nov-2026)
- Sources: A04_AUDIT_2026-11-13.md L4487 (record), Owner L4497; AFR L873; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P2]: What does the emergency exit do when the positions read fails or returns the helper's fallback result?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1658). Statements holding the A11 side: P2-S140 to P2-S142.
  Check (P2 CHECK section C): row "L2-03 A04 PR-11" (check L336): Rev 2 (draft): L808 (L796); ID, topic: exists, A04; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S140 CORRECTED (`except Exception`; BrokerRateLimitError; parse errors after the adapter's try); P2-S141 CORRECTED (which payloads read as flat); P2-S142 CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P2-S140, P2-S141.

### L2-04  A04 CG-02 (D-49) — Quantity and price are documented as "must be > 0" but never checked: a zero is costed as zero, a negative as negative charges, a missing value raises an undocumented ex…

- Ledger: Revision 3 L822 (table L2). Original topic and ID: A04 CG-02 (D-49).
- Original owner (AUDIT Owner text): A04 (the calculator's contract); A10 (the normal exit path's 0.0 default and the gross P&L against it).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
- Sources: A04_AUDIT_2026-11-13.md L4742 (record), Owner L4752; AFR L879; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P4]: In _handle_exit_fill and close_trade, which entry price is used when entry_actual_price is missing (the 'or 0.0' at OP L2323; the skipped ceiling at OM L588-593), and what P&L and charges result?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1640). Statements holding the A11 side: P4-S093, P4-S101.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L2-05  A04 CG-05 (D-49) — Every round trip is costed as a BUY at the entry and a SELL at the exit, so for a SHORT trade the sell-side STT and the buy-side stamp duty fall on the opposite legs

- Ledger: Revision 3 L829 (table L2). Original topic and ID: A04 CG-05 (D-49).
- Original owner (AUDIT Owner text): A04 (the round-trip contract); A10 and A12 (callers that pass SHORT trades without a direction).
- Classification: ISSUE; FACT; INTERPRETATION
- Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
- Sources: A04_AUDIT_2026-11-13.md L4784 (record), Owner L4794; AFR L882; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P4]: Does the exit-fill cost call pass the trade's direction (OP L2347-2352), and how is a SHORT trade costed?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1645). Statements holding the A11 side: P4-S098, P4-S099.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L2-06  A04 CG-07 (D-49) — The fail-open zero: a costing failure books `charges = 0.0` and a gross `pnl_delta`, as E4's wrapper intends, but against the fund manager's NET-contract text, and the s…

- Ledger: Revision 3 L836 (table L2). Original topic and ID: A04 CG-07 (D-49).
- Original owner (AUDIT Owner text): A04 (the wrapper and its contract); A10 (the normal path's branch); A09 (the NET contract's readers).
- Classification: ISSUE; FACT; INTERPRETATION; HISTORICAL
- Status: AGREED  |  Treatment: A04 treatment group TG26 (AGREED, 13-Nov-2026)
- Sources: A04_AUDIT_2026-11-13.md L4812 (record), Owner L4822; AFR L884; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P4]: What does the exit-fill path store when costing fails (charges 0.0, gross P&L), and is the failure marked?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1650). Statements holding the A11 side: P4-S098, P4-S102.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### L2-07  A09 FL-27 (D-49) — `release_used`'s release and P&L arithmetic (L1264 to L1326, L1376 to L1401); the A09 sides of A04 CG-07 and CG-15

- Ledger: Revision 3 L843 (table L2). Original topic and ID: A09 FL-27 (D-49).
- Original owner (AUDIT Owner text): MATCH (A09 sides; CG-07 and CG-15 keep their records) for the arithmetic against the code's texts; whether the NET contract was adopted is IC-524, counted as an ISSUE part in FL-09 (viii); owner A09; the cost wording against FM17…
- Classification: MATCH (an AUDIT MATCH record; the AFR holds ISSUE and UNKNOWN records only)
- Status: n/a (MATCH)  |  Treatment: n/a (MATCH)
- Sources: A09_AUDIT_2026-12-06.md L2625 (MATCH table row); not in AFR (MATCH); A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P4]: Where and with which amounts does the exit path call release_used, and what happens on failure (A09 owns the release semantics)?
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.1 (L1655). Statements holding the A11 side: P4-S112, P4-S113.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### L2-08  A05 LF-13 (A10 AUDIT pointer) — The callback registry's identity tests cannot match a bound method, so LF5's "register is no-op if already registered" fails for bound methods and a bound method cannot…

- Ledger: Revision 3 L850 (table L2). Original topic and ID: A05 LF-13 (A10 AUDIT pointer).
- Original owner (AUDIT Owner text): A05.
- Classification: ISSUE; INTERPRETATION; FACT; HISTORICAL
- Status: AGREED  |  Treatment: A05 treatment group TG3 (AGREED, 17-Nov-2026)
- Sources: A05_AUDIT_2026-11-15.md L595 (record), Owner L605; AFR L971; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P2]: The exit-retry path registers a bound method (_on_ltp_tick_for_retry) as a LiveFeed callback (OP L3407-3409): can it be registered twice, and can it be removed?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1661). Statements holding the A11 side: P2-S090 to P2-S093, P2-S189.
  Check (P2 CHECK section C): row "L2-08 A05 LF-13" (check L337): Rev 2 (draft): L843 (L831); ID, topic: exists, A05; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S090 to P2-S092, P2-S189: CONFIRMED; P2-S093 CORRECTED (an entry re-queued by the first registration can fire twice in one batch)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P2-S093.

### L2-09  A05 LF-17 (A10 AUDIT pointer) — The "deliberately dormant" tick-feed decision against a live code path that can subscribe a token; the tripwire that "ENFORCES" the decision only counts calls and report…

- Ledger: Revision 3 L857 (table L2). Original topic and ID: A05 LF-17 (A10 AUDIT pointer).
- Original owner (AUDIT Owner text): A05 (the feed); A10 (the subscribing caller); A15 (the census).
- Classification: ISSUE; FACT; HISTORICAL; INTERPRETATION
- Status: AGREED  |  Treatment: A05 treatment group TG8 (AGREED, 17-Nov-2026)
- Sources: A05_AUDIT_2026-11-15.md L651 (record), Owner L661; AFR L975; A10 AUDIT section 2.4 / 8.2.3 disposition 'pointer to A11'; A10 evidence A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md (P5-S054/S056)
- A11 receiving-side question [P2]: Under which conditions does _add_to_exit_retry subscribe a token to the live feed (OP L3404), and is that path reachable on the committed wiring?
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.1 (L1663). Statements holding the A11 side: P2-S084, P2-S088, P2-S089.
  Check (P2 CHECK section C): row "L2-09 A05 LF-17" (check L338): Rev 2 (draft): L850 (L838); ID, topic: exists, A05; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S084, P2-S088, P2-S089: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT).

## 4. The 54 M1 records

Ledger Revision 3, section 6, M1 (L1104), as the ledger gives it:

> M1  54 AUDIT records whose own Owner text names A11 but which no approved owner row hands to A11 (and which are not D-49
> or A10 pointer items). Examples: A03 R-09 "A12, A11, A13, A10 (the sets)"; A04 RD-07 "A11, A12 and part MO for the
> callers' decisions"; A10 AL-10 (one of A10's five UNKNOWN items) "A04, A09, A11 for their sides"; A02 K-59 (the
> tgt_retry configuration block, MATCH) "A11". The first scan (Owner-headed columns only) found 43; widening it to
> MATCH-table cells headed "Result; owner; ..." found 11 more (A07 XS-19; A08 FC-24, XW-12, XW-15, XW-22; A09 PD-19,
> XC-10; A10 AS-28, AX-04, AX-07, AX-10). Precedent: D-42 for A08 (16 Owner-field records: "A08 examines its own side
> of each"; 43 records that touch A08 code without naming A08: "listed with pointers"). The full list is in
> section 7. Decision for Rama: point D3 of the checkpoint file.

D-52 D3 (a) applies the D-42 form: A11 examines its own side of each record; each record keeps its topic, ID, owner, classification and status. Parts: the plan's annex 3 (plan L399 onwards), primary first. Records: ledger Revision 3, section 7 (from L1139).

### R-01  A02 T-07 [record L1058; AFR L260] ISSUE; FACT; INTERPRETATION | AGREED

- Ledger: Revision 3 L1143 (section 7). Original topic and ID: A02 T-07.
- The `*_pct` unit convention differs inside the schema
- Owner text: A02 (schema and files); consumers A06, A10, A11.
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1683, within P7-S114). Statements holding the A11 side: P7-S114, P7-S064, P7-S067.
  Check (P7 CHECK section C): row "R-01 A02 T-07" (check L242): Ledger line: L1143; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S064, P7-S114.

### R-02  A03 H-03 [record L756; AFR L385] ISSUE; FACT; INTERPRETATION | AGREED

- Ledger: Revision 3 L1147 (section 7). Original topic and ID: A03 H-03.
- "All FK relationships are explicit" against identifier columns without a FOREIGN KEY
- Owner text: A03; A09 (`fm_ledger` meaning), A11 (slippage tables), A20 (pre-flight tables).
- Plan annex 3: P6.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.4 (L1507). Statements holding the A11 side: P6-S090, P6-S018, P6-S020, P6-S022.
  Check (P6 CHECK section C): row "R-02 A03 H-03" (check L222): Fields vs Revision 3: unchanged (ISSUE; FACT; INTERPRETATION / AGREED); A11-side facts cited: right (P6-S090, P6-S018, P6-S020, P6-S022); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-03  A03 H-09 [record L840; AFR L391] ISSUE; FACT; INTERPRETATION | AGREED

- Ledger: Revision 3 L1151 (section 7). Original topic and ID: A03 H-09.
- The terminal-state trigger covers status UPDATEs only, while its comment claims every writer
- Owner text: A03; A10, A11, A12 (the transitions).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1686, within P7-S114). Statements holding the A11 side: P7-S114, P7-S009, P7-S021, P7-S111.
  Check (P7 CHECK section C): row "R-03 A03 H-09" (check L243): Ledger line: L1151; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S009, P7-S111, P7-S114.

### R-04  A03 Q-22 [record L2183; AFR L456] ISSUE; FACT | AGREED

- Ledger: Revision 3 L1155 (section 7). Original topic and ID: A03 Q-22.
- Eight methods without a non-test caller, two of them with docstrings that describe a wiring that does not exist
- Owner text: A03; A07 (screener), A11 (innings), A12 (reconciliation readers), A16 (heartbeat reader).
- Plan annex 3: P6.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.4 (L1514). Statements holding the A11 side: P6-S136, P6-S099.
  Check (P6 CHECK section C): row "R-04 A03 Q-22" (check L223): Fields vs Revision 3: unchanged (ISSUE; FACT / AGREED); A11-side facts cited: right (P6-S136, P6-S099); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-05  A03 R-01 [record L2406; AFR L461] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED

- Ledger: Revision 3 L1159 (section 7). Original topic and ID: A03 R-01.
- OrderManager is documented as the owner of all `trades` and `orders` INSERT and UPDATE SQL, while six other runtime modules issue their own, one of t…
- Owner text: A10 (OrderManager and the order placer); A11, A12, A13 (their raw writers); A03 (storage).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1689, within P7-S114). Statements holding the A11 side: P7-S114, P7-S111, P7-S009.
  Check (P7 CHECK section C): row "R-05 A03 R-01" (check L244): Ledger line: L1159; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: confirmed (OP L2494-2502, L3823; SBM, SEM lines)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S111, P7-S009, P7-S114.

### R-06  A03 R-09 [record L2518; AFR L469] ISSUE; FACT; INTERPRETATION | AGREED

- Ledger: Revision 3 L1163 (section 7). Original topic and ID: A03 R-09.
- Order and trade status sets are copied as literals in the runtime raw SQL and differ between sites
- Owner text: A12, A11, A13, A10 (the sets); A03 (the stored vocabulary).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1692, within P7-S114). Statements holding the A11 side: P7-S114, P7-S111.
  Check (P7 CHECK section C): row "R-06 A03 R-09" (check L245): Ledger line: L1163; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: minor: the SEM L75-76 tuples are unused; the same sets are inline at L372 and L609 (P7-S111)
  A11-side disposition: answered (labels of the statements cited: FACT); answer text corrected at check (P7 CHECK section C, Result: "Three A11-side answer texts are corrected, all as in section A: L1-085, R-08 and R-06 (minor)."; P7-S114: corrected at check: P7 CHECK A, P7-S114; upheld at E4, Round 8 record, section 2); cited statements corrected at check or at E4: P7-S111, P7-S114.

### R-07  A03 R-14 [record L2587; AFR L474] UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED (no treatment)

- Ledger: Revision 3 L1167 (section 7). Original topic and ID: A03 R-14.
- UNKNOWN: `LIMIT 1` and single-row reads of a trade's ENTRY or SL order without ORDER BY
- Owner text: A10 (multiplicity); A13, A11.
- Plan annex 3: P3 (P4).
- A11 parts: P3 (primary), P4 (added side).
- P3: EV-P3 s.10.5 (L1577). Statements holding the A11 side: P3-S051, P3-S066, P3-S067, P3-S073.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "R-07 stays UNKNOWN (multiplicity is A10's); its A11 facts (STM's CO-row read, BEM's SL-row read, SBM's product subquery: `LIMIT 1`, no ORDER BY) are right."
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION).
- P4: EV-P4 s.12.4 (L1723). Statements holding the A11 side: P4-S022, P4-S023, P4-S060, P4-S124.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); item-specific: "R-07 and R-16 stay UNKNOWN (P4-S060, P4-S135, P4-S185 (d) and (k))"
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION).

### R-08  A04 CL-17 [record L732; AFR L712] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED

- Ledger: Revision 3 L1171 (section 7). Original topic and ID: A04 CL-17.
- No broker-adapter interface: the design's abstract `BrokerBase` was never built, and the callers are bound to the Zerodha adapter
- Owner text: A04 (the adapter contract); the consumers' owners for their annotations and branches (A10, A11, A12, A13; A01 for `main.py`).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1695, within P7-S114). Statements holding the A11 side: P7-S114, P7-S112.
  Check (P7 CHECK section C): row "R-08 A04 CL-17" (check L246): Ledger line: L1171; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: corrected: the wiring list omits main.py L2974 (STM's adapter) and L3098 (SR's adapter) (P7-S112)
  A11-side disposition: answered (labels of the statements cited: FACT); answer text corrected at check (P7 CHECK section C, Result: "Three A11-side answer texts are corrected, all as in section A: L1-085, R-08 and R-06 (minor)."; P7-S114: corrected at check: P7 CHECK A, P7-S114; upheld at E4, Round 8 record, section 2); cited statements corrected at check or at E4: P7-S112, P7-S114.

### R-09  A04 OA-16 [record L2283; AFR L780] ISSUE; FACT; INTERPRETATION; OPEN QUESTION | AGREED

- Ledger: Revision 3 L1175 (section 7). Original topic and ID: A04 OA-16.
- The protection band is opt-in at the chokepoint: only the MIS auto-square-off sends one, and every other MARKET request leaves the adapter without it…
- Owner text: A04 (the chokepoint's default); A10, A11, A12, A13 (each caller's order type and fallback).
- Plan annex 3: P2 (P3, P4).
- A11 parts: P2 (primary), P3 (added side), P4 (added side).
- P2: EV-P2 s.11.3 (L1695). Statements holding the A11 side: P2-S150, P2-S152.
  Check (P2 CHECK section C): row "M1 R-09 A04 OA-16" (check L344): Rev 2 (draft): L1167 (L1155); ID, topic: exists, A04 (record L2283; AFR L780); Owner / classification / status / treatment against Revision 2: "ISSUE; FACT; INTERPRETATION; OPEN QUESTION / AGREED" and owner text unchanged (the AFR row agrees); P2 first (P3, P4), as annex 3; A11-side facts: statements and section A verdicts: P2-S150, P2-S152: CONFIRMED ("omits the field" rests on the adapter's comment on kiteconnect, ZA L531-534, L650-652). Related OIR A04-17: Rev 2 L1005 (draft L993), cited only, as M3 provides (Rev 2 L1110-1112)
  A11-side disposition: answered (labels of the statements cited: FACT).
- P3: EV-P3 s.10.5 (L1616). Statements holding the A11 side: P3-S077, P3-S078, P3-S079.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P4: EV-P4 s.12.4 (L1727). Statements holding the A11 side: P4-S047.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-10  A04 RD-05 [record L2670; AFR L796] ISSUE; FACT; INTERPRETATION | AGREED

- Ledger: Revision 3 L1179 (section 7). Original topic and ID: A04 RD-05.
- `get_positions` turns a `None` or unexpected response, and five other list reads a `None` one, into `[]`, the same value as "no positions" or "no ord…
- Owner text: A04 (part RD); A11, A12, A13 and part PR for the consumers' decisions (boundary).
- Plan annex 3: P4 (P5).
- A11 parts: P4 (primary), P5 (added side).
- P4: EV-P4 s.12.3 (L1689). Statements holding the A11 side: P4-S041, P4-S042.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P5: EV-P5 s.12.2 (L1806). Statements holding the A11 side: P5-S046, P5-S060, P5-S048.
  Check (P5 CHECK section C): row "R-10" (check L194): Verdict: CONFIRMED; Note: CGM L437-440, L453-482. The cited P5-S060 is corrected (over-generalised).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, R-19 and R-10 follow the corrections above and are accepted."; ledger row C130); cited statements corrected at check or at E4: P5-S060.

### R-11  A04 RD-07 [record L2698; AFR L798] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED

- Ledger: Revision 3 L1183 (section 7). Original topic and ID: A04 RD-07.
- `get_open_orders` keeps `OPEN` and `TRIGGER PENDING` only, while its own docstring and its callers use it as the list of orders that still exist
- Owner text: A04 (part RD, the filter); A11, A12 and part MO for the callers' decisions (boundary).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1698, within P7-S114). Statements holding the A11 side: P7-S114, P7-S110.
  Check (P7 CHECK section C): row "R-11 A04 RD-07" (check L247): Ledger line: L1183; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: confirmed: no A11 caller of `get_open_orders` in any form (P7-S110)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S114.

### R-12  A04 MO-25 [record L4099; AFR L858] ISSUE; FACT; INTERPRETATION; HISTORICAL | AGREED

- Ledger: Revision 3 L1187 (section 7). Original topic and ID: A04 MO-25.
- Status vocabularies and sets across files: three vocabularies, four "broker open" sets with three memberships, differing terminal and "still open" se…
- Owner text: A04 (the monitor's, the state machine's and the adapter's sets; the mapping); A10, A11, A12, A13, A20 (their sets, boundary); A03 (the stored vocabulary).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1701, within P7-S114). Statements holding the A11 side: P7-S114, P7-S111, P7-S009, P7-S014, P7-S017.
  Check (P7 CHECK section C): row "R-12 A04 MO-25" (check L248): Ledger line: L1187; ID / owner / classification / status / treatment: unchanged; A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S111, P7-S009, P7-S014, P7-S114.

### R-13  A05 CA-14 [record L1038; AFR L992] ISSUE; FACT; HISTORICAL | AGREED

- Ledger: Revision 3 L1191 (section 7). Original topic and ID: A05 CA-14.
- Documents and comments about the candle store that do not describe the code: LF11 to LF14, the "always 0" comments, the module's "Single source of tr…
- Owner text: A05; A15 (the registry's references); A02 and A11 (their comments).
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1582). Statements holding the A11 side: P3-S034.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: INTERPRETATION); cited statements corrected at check or at E4: P3-S034.

### R-14  A05 IN-09 [record L1928; AFR L1024] UNKNOWN / NOT ESTABLISHED | UNKNOWN / NOT ESTABLISHED (no treatment)

- Ledger: Revision 3 L1195 (section 7). Original topic and ID: A05 IN-09.
- UNKNOWN: whether one rule was intended for a symbol missing from the cache; the consumers handle a miss in five different ways and the cache raises n…
- Owner text: A05 (the contract); the consumers' owners (A04, A06, A08, A09, A10, A11).
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1704, within P7-S114). Statements holding the A11 side: P7-S114, P7-S097, P7-S099.
  Check (P7 CHECK section C): row "R-14 A05 IN-09" (check L249): Ledger line: L1195; ID / owner / classification / status / treatment: unchanged (UNKNOWN); A11-side facts in the draft: confirmed; stays UNKNOWN
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S114.

### R-15  A09 PD-04 [record L947; AFR L1662] ISSUE (minor, latent). FACT; HISTORICAL; INTERPRETATION. ISS | OPEN QUESTION

- Ledger: Revision 3 L1199 (section 7). Original topic and ID: A09 PD-04.
- `calc_sl_limit_price`'s "Always > 0 for a positive trigger" fails for a SELL trigger below about 0.0503 at the default offset and tick; its "Raises"…
- Owner text: A09 (the helpers); A02 (the loader's caps), A10, A11 and A12 (the callers), interface.
- Plan annex 3: P3 (P4, P1).
- A11 parts: P3 (primary), P4 (added side), P1 (added side).
- P3: EV-P3 s.10.5 (L1586). Statements holding the A11 side: P3-S063, P3-S114.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).
- P4: EV-P4 s.12.4 (L1731). Statements holding the A11 side: P4-S065.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: INTERPRETATION).
- P1: EV-P1 s.10.2 (L1844). Statements holding the A11 side: P1-S152, P1-S075, P1-S123, P1-S135, P1-S131.
  Check (P1 CHECK section C): row "M1 R-15 A09 PD-04" (check L266): ID exists, topic: Yes: A09 AUDIT L947 (record); AFR L1662; A09; Owner: as Rev2 L1193; Classification: as Rev2 L1191 (= AFR L1662, "ISSUE (minor, latent)..."); Status: "OPEN QUESTION" (= AFR); Treatment: not quoted in the draft; AFR L1662: A09 batch 2, group PD-A, T3 (OIR A09-37); unchanged; A11-side facts in the draft: P1-S152 right.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-S123, P1-S131.

### R-16  A10 AL-10 [record L1800; AFR L1888] UNKNOWN / NOT ESTABLISHED. (AUDIT line 1808) | UNKNOWN / NOT ESTABLISHED (no treatment)

- Ledger: Revision 3 L1203 (section 7). Original topic and ID: A10 AL-10.
- UNKNOWN: the runtime of the fill lifecycle: partial fills, cancels by each B1 route and their failures, rejections, fills, events dropped for want of…
- Owner text: A10 (its handlers' runtime); A04, A09, A11 for their sides.
- Plan annex 3: P4 (P7).
- A11 parts: P4 (primary), P7 (added side).
- P4: EV-P4 s.12.3 (L1693). Statements holding the A11 side: P4-S127 to P4-S135, P4-S135.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); item-specific: "R-07 and R-16 stay UNKNOWN (P4-S060, P4-S135, P4-S185 (d) and (k))"
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, INTERPRETATION, UNKNOWN / NOT ESTABLISHED); cited statements corrected at check or at E4: P4-S127.
- P7: EV-P7 s.13.2 (L1707, within P7-S114). Statements holding the A11 side: P7-S114, P7-S091, P7-S033, P7-S041, P7-S096.
  Check (P7 CHECK section C): row "R-16 A10 AL-10 (added side; P4 first)" (check L250): Ledger line: L1203; ID / owner / classification / status / treatment: unchanged (UNKNOWN); A11-side facts in the draft: confirmed; stays UNKNOWN
  A11-side disposition: stays UNKNOWN (the record keeps its classification; A11-side facts at the statements listed, labels: FACT, UNKNOWN / NOT ESTABLISHED); cited statements corrected at check or at E4: P7-S091, P7-S114.

### R-17  A01 S-28 [table L521; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1209 (section 7). Original topic and ID: A01 S-28.
- 7 Construction
- Owner text: A01 (call site); A05, A11
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1710, within P7-S114). Statements holding the A11 side: P7-S114, P7-S080, P7-S006.
  Check (P7 CHECK section C): row "R-17 A01 S-28" (check L251): Ledger line: L1209; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S114.

### R-18  A01 S-29 [table L522; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1213 (section 7). Original topic and ID: A01 S-29.
- 7 Construction
- Owner text: A01 (call site); A04, A10, A11, A12
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1713, within P7-S114). Statements holding the A11 side: P7-S114, P7-S080, P7-S006.
  Check (P7 CHECK section C): row "R-18 A01 S-29" (check L252): Ledger line: L1213; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S114.

### R-19  A02 K-42 [table L2309; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1217 (section 7). Original topic and ID: A02 K-42.
- `delivery_enabled` (L155; 1)
- Owner text: A04, A09, A11
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1754). Statements holding the A11 side: P5-S003, P5-S010, P5-S102.
  Check (P5 CHECK section C): row "R-19" (check L185): Verdict: CONFIRMED; Note: main.py L3031 -> CG L76; never read. The readers listed in P5-S010 are incomplete (P5-M01); classification kept.
  A11-side disposition: answered (labels of the statements cited: FACT); precision note accepted at E4 (Round 6 record, section 2: "The precision notes on L1-016, L1-034, L1-088, R-19 and R-10 follow the corrections above and are accepted."; ledger row C130); cited statements corrected at check or at E4: P5-S010.

### R-20  A02 K-47 [table L2314; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1221 (section 7). Original topic and ID: A02 K-47.
- `capital` (L196; 13)
- Owner text: A09, A10, A11, A13
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1716, within P7-S114). Statements holding the A11 side: P7-S114, P7-S064.
  Check (P7 CHECK section C): row "R-20 A02 K-47" (check L253): Ledger line: L1221; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed (SYS L204-206)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S064, P7-S114.

### R-21  A02 K-59 [table L2326; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1225 (section 7). Original topic and ID: A02 K-59.
- `tgt_retry` (L486; 4)
- Owner text: A11
- Plan annex 3: P2.
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.3 (L1699). Statements holding the A11 side: P2-S001 to P2-S003, P2-S027, P2-S183, P2-S184.
  Check (P2 CHECK section C): row "M1 R-21 A02 K-59" (check L345): Rev 2 (draft): L1217 (L1205); ID, topic: exists, A02; Owner / classification / status / treatment against Revision 2: "MATCH (AUDIT table; not in AFR)", "`tgt_retry` (L486; 4)", owner "A11": unchanged; A11-side facts: statements and section A verdicts: P2-S001 to P2-S003, P2-S183, P2-S184 (a) to (d): CONFIRMED; P2-S027 CORRECTED (CL L1934 and L1940, not L1938)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P2-S027.

### R-22  A02 K-60 [table L2327; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1229 (section 7). Original topic and ID: A02 K-60.
- `shadow_tracker` (L492; 3)
- Owner text: A11
- Plan annex 3: P6.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.4 (L1519). Statements holding the A11 side: P6-S106, P6-S107, P6-S108, P6-S115, P6-S012, P6-S013.
  Check (P6 CHECK section C): row "R-22 A02 K-60" (check L224): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S106 to P6-S108, P6-S115, P6-S012, P6-S013); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-23  A02 K-66 [table L2333; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1233 (section 7). Original topic and ID: A02 K-66.
- `structure_exit` (L633; 6)
- Owner text: A11, A02
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1697). Statements holding the A11 side: P4-S160 to P4-S165, P4-S168.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P4-S168.

### R-24  A02 K-67 [table L2334; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1237 (section 7). Original topic and ID: A02 K-67.
- `smart_tgt` (L641; 5)
- Owner text: A10, A11
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1590). Statements holding the A11 side: P3-S094, P3-S097.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-25  A02 K-69 [table L2336; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1241 (section 7). Original topic and ID: A02 K-69.
- `slippage_bands` (L712; 1)
- Owner text: A10, A11, A15
- Plan annex 3: P6.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.4 (L1522). Statements holding the A11 side: P6-S109, P6-S115, P6-S036, P6-S084, P6-S085.
  Check (P6 CHECK section C): row "R-25 A02 K-69" (check L225): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S109, P6-S115, P6-S036, P6-S084, P6-S085); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-26  A03 H-28 [table L1056; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1245 (section 7). Original topic and ID: A03 H-28.
- `trades.status` and the terminal trigger
- Owner text: A03; A10, A11, A12
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1719, within P7-S114). Statements holding the A11 side: P7-S114, P7-S009, P7-S011, P7-S021.
  Check (P7 CHECK section C): row "R-26 A03 H-28" (check L254): Ledger line: L1245; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed (pointers only)
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S009, P7-S114.

### R-27  A03 H-47 [table L1075; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1249 (section 7). Original topic and ID: A03 H-47.
- Status CHECKs of three newer tables
- Owner text: A11, A08, A18; A03
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1760). Statements holding the A11 side: P5-S090, P5-S059, P5-S094.
  Check (P5 CHECK section C): row "R-27" (check L186): Verdict: CONFIRMED; Note: core/schema.sql L1229-1231.
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-28  A03 P-36 [table L1792; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1253 (section 7). Original topic and ID: A03 P-36.
- TGT retry reads and SL lookup
- Owner text: A03; A10, A11
- Plan annex 3: P2.
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.3 (L1701). Statements holding the A11 side: P2-S021, P2-S048 to P2-S051, P2-S100, P2-S101, P2-S179, P2-S051, P2-S132.
  Check (P2 CHECK section C): row "M1 R-28 A03 P-36" (check L346): Rev 2 (draft): L1245 (L1233); ID, topic: exists, A03; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S021, P2-S048 to P2-S051, P2-S100, P2-S101, P2-S179: CONFIRMED (P2-S100 and P2-S101 omit the reads' exception path: P2-M01). Related OIR A03-33 Rev 2 L980 (draft L968) and A03-34 Rev 2 L985 (draft L973): cited only, as M3 provides
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-29  A03 P-37 [table L1793; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1257 (section 7). Original topic and ID: A03 P-37.
- TGT flag setters (contract part)
- Owner text: A03; A11
- Plan annex 3: P2.
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.3 (L1704). Statements holding the A11 side: P2-S024, P2-S030 to P2-S034.
  Check (P2 CHECK section C): row "M1 R-29 A03 P-37" (check L347): Rev 2 (draft): L1249 (L1237); ID, topic: exists, A03; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S024, P2-S030 to P2-S034: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-30  A03 Q-32 [table L2259; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1261 (section 7). Original topic and ID: A03 Q-32.
- Smart-target trail persistence and restart
- Owner text: A11; A03
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1592). Statements holding the A11 side: P3-S017, P3-S018, P3-S040, P3-S050, P3-S089, P3-S090, P3-S091.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S018.

### R-31  A03 Q-33 [table L2260; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1265 (section 7). Original topic and ID: A03 Q-33.
- GTT row insert and reads
- Owner text: A11; A03
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1766). Statements holding the A11 side: P5-S028, P5-S078, P5-S090, P5-S044, P5-S097, P5-S077, P5-S083.
  Check (P5 CHECK section C): row "R-31" (check L187): Verdict: CONFIRMED; Note: CG L174, L210-221; CGM L128, L190, L224, L234-240, L339, L683.
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-32  A03 Q-34 [table L2261; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1269 (section 7). Original topic and ID: A03 Q-34.
- GTT close gate
- Owner text: A11; A03
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1773). Statements holding the A11 side: P5-S063, P5-S091, P5-S071.
  Check (P5 CHECK section C): row "R-32" (check L188): Verdict: CONFIRMED; Note: CGM L552-555; SS L2430-2434.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S091.

### R-33  A03 Q-35 [table L2262; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1273 (section 7). Original topic and ID: A03 Q-35.
- GTT close financials
- Owner text: A11; A03
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1778). Statements holding the A11 side: P5-S067, P5-S068, P5-S091.
  Check (P5 CHECK section C): row "R-33" (check L189): Verdict: CONFIRMED; Note: CGM L567, L581-596; SS L2459-2465.
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P5-S091.

### R-34  A03 Q-44 [table L2271; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1277 (section 7). Original topic and ID: A03 Q-44.
- Innings
- Owner text: A11; A03
- Plan annex 3: P6.
- A11 parts: P6 (primary).
- P6: EV-P6 s.11.4 (L1525). Statements holding the A11 side: P6-S046, P6-S055, P6-S056, P6-S057, P6-S089 to P6-S093, P6-S099, P6-S100, P6-S113, P6-S114.
  Check (P6 CHECK section C): row "R-34 A03 Q-44" (check L226): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S046, P6-S055 to P6-S057, P6-S089 to P6-S093, P6-S099, P6-S100, P6-S113, P6-S114); Note: 
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P6-S093.

### R-35  A03 R-25 [table L2631; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1281 (section 7). Original topic and ID: A03 R-25.
- Trigger-abort handling at the raw `trades` status writers
- Owner text: A10, A11, A12, A13
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1722, within P7-S114). Statements holding the A11 side: P7-S114, P7-S009, P7-S021.
  Check (P7 CHECK section C): row "R-35 A03 R-25" (check L255): Ledger line: L1281; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P7-S009, P7-S114.

### R-36  A03 R-42 [table L2648; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1285 (section 7). Original topic and ID: A03 R-42.
- Runtime reads (trades, orders, ledger, kill state, shadow, slippage, GTT, EOD pre-alert)
- Owner text: A06, A09, A10, A11, A12, A13
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1725, within P7-S114). Statements holding the A11 side: P7-S114, P7-S054, P7-S106.
  Check (P7 CHECK section C): row "R-36 A03 R-42" (check L256): Ledger line: L1285; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed (TRM L275)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S054, P7-S106, P7-S114.

### R-37  A04 RD-29 [table L2881; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1289 (section 7). Original topic and ID: A04 RD-29.
- `get_trades`: translation of the day's fills
- Owner text: A04 (A11, A12 callers)
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1783). Statements holding the A11 side: P5-S065, P5-S066.
  Check (P5 CHECK section C): row "R-37" (check L190): Verdict: CONFIRMED; Note: CGM L696-701 (the only `get_trades` caller in P5 code).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-38  A04 RD-34 [table L2886; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1293 (section 7). Original topic and ID: A04 RD-34.
- `get_quote_raw`: the raw return contract
- Owner text: A04 (A10, A11, A13 callers)
- Plan annex 3: P6 (P2).
- A11 parts: P6 (primary), P2 (added side).
- P6: EV-P6 s.11.4 (L1528). Statements holding the A11 side: P6-S025, P6-S026, P6-S027, P6-S134, P2-S143.
  Check (P6 CHECK section C): row "R-38 A04 RD-34" (check L227): Fields vs Revision 3: unchanged (MATCH); A11-side facts cited: right (P6-S025, P6-S026, P6-S027, P6-S134); Note: P2-S143 CONFIRMED in P2's check (lead only).
  A11-side disposition: answered (labels of the statements cited: FACT).
- P2: EV-P2 s.11.3 (L1706). Statements holding the A11 side: P2-S143.
  Check (P2 CHECK section C): row "M1 R-38 A04 RD-34 (P6 first)" (check L348): Rev 2 (draft): L1285 (L1273); ID, topic: exists, A04; Owner / classification / status / treatment against Revision 2: unchanged; A11-side facts: statements and section A verdicts: P2-S143: CONFIRMED
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-39  A04 CS-18 [table L3184; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1297 (section 7). Original topic and ID: A04 CS-18.
- A11's call sites (smart target, CNC GTT placer and monitor, structure exit, slippage recorder)
- Owner text: A11
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1728, within P7-S114). Statements holding the A11 side: P7-S114, P7-S112, P7-S100.
  Check (P7 CHECK section C): row "R-39 A04 CS-18" (check L257): Ledger line: L1297; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed (P7-S112 as corrected, P7-S100)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S112, P7-S114.

### R-40  A04 CS-28 [table L3194; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1301 (section 7). Original topic and ID: A04 CS-28.
- Broker calls in the two A11 modules that no non-test code constructs (`orders/breakeven_manager.py`, `orders/sl_breach_monitor.py`)
- Owner text: A11
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1594). Statements holding the A11 side: P3-S063, P3-S064, P3-S077, P3-S078, P3-S010.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-41  A04 CG-23 [table L4963; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1305 (section 7). Original topic and ID: A04 CG-23.
- The backstop wiring of `round_trip_costs_or_zero` (E4) and the GTT close's "CNC"
- Owner text: A04 (the wrapper); A12, A11 (the calls)
- Plan annex 3: P5 (P4).
- A11 parts: P5 (primary), P4 (added side).
- P5: EV-P5 s.12.2 (L1789). Statements holding the A11 side: P5-S067.
  Check (P5 CHECK section C): row "R-41" (check L191): Verdict: CONFIRMED; Note: CGM L572-580; main.py L3120.
  A11-side disposition: answered (labels of the statements cited: FACT).
- P4: EV-P4 s.12.4 (L1735). Statements holding the A11 side: P4-S098, P4-S102.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-42  A04 CG-27 [table L4967; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1309 (section 7). Original topic and ID: A04 CG-27.
- The tick helpers' behaviour on the Live paths (FIX-014, FIX-181)
- Owner text: A04 (A11 for the smart-target guard)
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1597). Statements holding the A11 side: P3-S041, P3-S042, P3-S107.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-43  A05 CA-25 [table L1092; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1313 (section 7). Original topic and ID: A05 CA-25.
- The read API
- Owner text: A05; A11 (the caller)
- Plan annex 3: P3 (P4).
- A11 parts: P3 (primary), P4 (added side).
- P3: EV-P3 s.10.5 (L1599). Statements holding the A11 side: P3-S002, P3-S045, P3-S046, P3-S103.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S046.
- P4: EV-P4 s.12.4 (L1739). Statements holding the A11 side: P4-S015, P4-S016, P4-S183.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-44  A07 XS-19 [table L4305; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1317 (section 7). Original topic and ID: A07 XS-19.
- `order_protocol` and A07 (A04 OA-22's A07 side)
- Owner text: MATCH (A07's side): A07 neither reads nor checks the field, and no source says it should; the placer's use is A04's and A10's (OA-22 not counted again). Owner A07 (the absence); A04, A10, A11 (OA-22's owners). INH A04 O…
- Plan annex 3: P3.
- A11 parts: P3 (primary).
- P3: EV-P3 s.10.5 (L1602). Statements holding the A11 side: P3-S037, P3-S011, P3-S012.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-45  A08 FC-24 [table L1517; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1321 (section 7). Original topic and ID: A08 FC-24.
- The zone cache's store, its TTL test and its readers' fall-through
- Owner text: MATCH (the store, the TTL test and the fall-through, as the docstrings state). Owner A08 (the cache); part RT and A11 (the readers, interface). The age's clock is FC-02; no eviction FC-03; the re-warm scan FC-04; the "P…
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1701). Statements holding the A11 side: P4-S024, P4-S174.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S174.

### R-46  A08 XW-12 [table L3272; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1325 (section 7). Original topic and ID: A08 XW-12.
- Units at the point of use (A02 K-21's A08 side)
- Owner text: MATCH (A08 side): within the A08 keys each `_pct` is a percentage and each `_frac` and `_mult` a fraction or multiple, as the comments say; the comment that describes the strong-close fraction as a region ("the strong 6…
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1705). Statements holding the A11 side: P4-S029, P4-S057, P4-S161 to P4-S164.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-47  A08 XW-15 [table L3275; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1329 (section 7). Original topic and ID: A08 XW-15.
- The switches, the structure-exit boot guard, the processor's arguments and the structure-exit block at the interface (A01 S-33 and A02 V-22 at A08's…
- Owner text: MATCH: the switches, the guard and the structure-exit block behave as their comments state; at the committed values the guard and the structure-exit block do not run. A01 S-33, S-35 and A02 V-22 keep their records. Cite…
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1709). Statements holding the A11 side: P4-S001 to P4-S010.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-48  A08 XW-22 [table L3282; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1333 (section 7). Original topic and ID: A08 XW-22.
- The consumer interfaces of A08 code as a whole: the importers, the consumers that receive A08 objects or values, and the readers of A08's tables, sta…
- Owner text: MATCH at the interface: no consumer outside these lists was found, and each receives the A08 object or value that its call names; the consumers' internal logic is their owners' (D-41, P3). Owner the consumers' topics (A…
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1713). Statements holding the A11 side: P4-S024 to P4-S029, P4-S183.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P4-S026.

### R-49  A09 PD-19 [table L1156; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1337 (section 7). Original topic and ID: A09 PD-19.
- `calc_sl_price`, `calc_tgt_price` and `calc_gtt_limit_price`: formulas and contracts (components of STUDY section 3.1)
- Owner text: MATCH: the formulas and the GTT helper's contract are coded as their docstrings state (the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's). Owner A09; A10 and A11 (the callers, interface). The copies of t…
- Plan annex 3: P5 (P1, P2 cite the carve-out calls).
- A11 parts: P5 (primary), P1 (added side), P2 (added side).
- P5: EV-P5 s.12.2 (L1794). Statements holding the A11 side: P5-S019, P5-S020, P5-S027, P5-S018.
  Check (P5 CHECK section C): row "R-49" (check L192): Verdict: CONFIRMED; Note: CG L117-118; OP L2872-2879; `calc_sl_price` occurs 0 times in CG and CGM.
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P5-S027.
- P1: EV-P1 s.10.2 (L1854). Statements holding the A11 side: P1-S153, P1-S033, P1-S049, P1-S034, P1-S081, P1-S138.
  Check (P1 CHECK section C): row "M1 R-49 A09 PD-19" (check L267): ID exists, topic: Yes: A09 AUDIT table L1156; not in AFR; A09; Owner: as Rev2 L1331; Classification: MATCH, as Rev2 L1329; Status: n/a; Treatment: n/a; A11-side facts in the draft: P1-S153 right (no `calc_sl_price` / `calc_gtt_limit_price` in P1's files).
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION); cited statements corrected at check or at E4: P1-S081, P1-S138.
- P2: EV-P2 s.11.3 (L1708). Statements holding the A11 side: P2-S054, P2-S103, P2-S195, P2-S202 to P2-S204.
  Check (P2 CHECK section C): row "M1 R-49 A09 PD-19 (P5 first)" (check L349): Rev 2 (draft): L1329 (L1317); ID, topic: exists, A09; Owner / classification / status / treatment against Revision 2: classification and status unchanged; owner text quoted with the draft's own "(…)" for Revision 2's "(the GTT helper's "Raises" is complete, unlike PD-04's and PD-05's)": C.3 (3); A11-side facts: statements and section A verdicts: P2-S054, P2-S195, P2-S202, P2-S204: CONFIRMED; P2-S103 CORRECTED (FEE L179-180; DELIVERY gate L151-177, Rev 2 FH-08); P2-S203 CORRECTED (price_math L326, L333)
  A11-side disposition: answered (labels of the statements cited: FACT); answer text or fields changed: Owner text restored as ledger Revision 3 gives it: P2 CHECK section C, C.3 (3); Round 2 record, section 8; cited statements corrected at check or at E4: P2-S103, P2-S203.

### R-50  A09 XC-10 [table L3807; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1341 (section 7). Original topic and ID: A09 XC-10.
- The three delivery switches `force_intraday_only` (SYSCFG L142, false), `trade_type` (L149, BOTH) and `delivery_enabled` (L155, true) at A09's side (…
- Owner text: MATCH (A09 side of K-40 to K-42): the switches gate strategies and the broker boundary, as their comments state, and A09 code does not read them; K-05's ISSUE (the readers' predicates and defaults) has no A09 reader amo…
- Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.2 (L1801). Statements holding the A11 side: P5-S003, P5-S010, P5-S102.
  Check (P5 CHECK section C): row "R-50" (check L193): Verdict: CONFIRMED; Note: No P5 read of the three switches (P5-S003, P5-S103).
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P5-S010.

### R-51  A10 AS-28 [table L1419; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1345 (section 7). Original topic and ID: A10 AS-28.
- The entry row's product posture for an unknown product (A01 M-28's A10 side)
- Owner text: MATCH (A10 side: no fallback, as HIGH #7 states); failure handling; owner A10 (the entry site); A01 (M-28 unchanged); A11 (the exit site's "MIS" fallback)
- Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.3 (L1717). Statements holding the A11 side: P4-S094, P4-S095.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT, INTERPRETATION).

### R-52  A10 AX-04 [table L2095; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1349 (section 7). Original topic and ID: A10 AX-04.
- `smart_tgt.trigger_pct` and `step_pct` read without a fallback (OP L2230-L2231; the A10-AP-04 remainder)
- Owner text: MATCH (the consumer side of the two keys). The `smart_tgt.enabled` half of A10-AP-04 is held by part AL (A10-AP-34; A02 K-28: AL-06 (ii)) and AS-11 (iii); the liquidity and drift half by AE-12. Categories examined: inte…
- Plan annex 3: P3 (P1).
- A11 parts: P3 (primary), P1 (added side).
- P3: EV-P3 s.10.5 (L1607). Statements holding the A11 side: P3-S022, P3-S031, P3-S094.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT).
- P1: EV-P1 s.10.2 (L1866). Statements holding the A11 side: P1-S154, P1-S029, P1-S123, P1-S028, P1-S124, P1-S120.
  Check (P1 CHECK section C): row "M1 R-52 A10 AX-04" (check L268): ID exists, topic: Yes: A10 AUDIT table L2095; not in AFR; A10; Owner: as Rev2 L1343; Classification: MATCH, as Rev2 L1341; Status: n/a; Treatment: n/a; A11-side facts in the draft: P1-S154 corrected: `smart_tgt.enabled` is read (OP L1749; ops_dashboard display), only not by the gate; R-52's own owner text assigns the `enabled` half to AL-06 (ii) and AS-11 (iii), consistent with P1-M03.
  A11-side disposition: answered (labels of the statements cited: FACT); answer text or fields changed: corrected at check: P1 CHECK A, P1-S154; corrected at E4: Round 2 record, section 2 (F-1); cited statements corrected at check or at E4: P1-S154, P1-S029, P1-S123, P1-S124, P1-S120.

### R-53  A10 AX-07 [table L2098; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1353 (section 7). Original topic and ID: A10 AX-07.
- The placer's `breakeven_manager` (A05 XC-06's A10 side)
- Owner text: MATCH (A10 side of XC-06): the placer's reference stays `None`, as the later "expected-absent" texts and the manager's own comment state; the guard's second unreachable condition (`strategy_obj`, which `_FillEntry` cann…
- Plan annex 3: P3 (P1).
- A11 parts: P3 (primary), P1 (added side).
- P3: EV-P3 s.10.5 (L1612). Statements holding the A11 side: P3-S007, P3-S053, P3-S055.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); no item-specific qualification
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P3-S007.
- P1: EV-P1 s.10.2 (L1887). Statements holding the A11 side: P1-S155, P1-S121, P1-S026, P1-S027.
  Check (P1 CHECK section C): row "M1 R-53 A10 AX-07" (check L269): ID exists, topic: Yes: A10 AUDIT table L2098; not in AFR; A10; Owner: as Rev2 L1347; Classification: MATCH, as Rev2 L1345; Status: n/a; Treatment: n/a; A11-side facts in the draft: P1-S155 right.
  A11-side disposition: answered (labels of the statements cited: FACT).

### R-54  A10 AX-10 [table L2101; not in AFR] MATCH (AUDIT table; not in AFR)

- Ledger: Revision 3 L1357 (section 7). Original topic and ID: A10 AX-10.
- Restart recovery, entry side (STUDY 8.2), beyond A10-AP-24 and A10-AP-27
- Owner text: MATCH: the rebuild does what its docstring states, in the stated order. Counted elsewhere: the dropped post-restart entry events and the PENDING_FILL / UNKNOWN_IN_FLIGHT trades no start-up query reads (A10-AP-27, part A…
- Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1731, within P7-S114). Statements holding the A11 side: P7-S114, P7-S087, P7-S088, P7-S037.
  Check (P7 CHECK section C): row "R-54 A10 AX-10" (check L258): Ledger line: L1357; ID / owner / classification / status / treatment: unchanged (MATCH); A11-side facts in the draft: confirmed (pointers)
  A11-side disposition: answered (labels of the statements cited: FACT); cited statements corrected at check or at E4: P7-S037, P7-S114.

## 5. The 6 M2 pointers

Ledger Revision 3, section 6, M2 (L1112), as the ledger gives it:

> M2  6 AFR rows that name A11 in a cell other than an owner field and are on no A11 owner row: A04 CL-10 (main.py L3034
> gives the adapter's private _resolve_tick to CncGttPlacer, "A11"); A04 OA-07 (a broker 429 on "an exit placed by A11
> to A13" is raised once to its caller); A05 CA-10 ("A11 managers stopped early", main.py L1739, L1753); A05 HA-03
> (whether a consumer mixes live and historical candles is "its owner's (A08, A11, A18)"); A08 FC-16 (the structure
> exit reads both zone sides, "A11's"); A09 PD-03 (round_to_tick callers in three A11 files). Proposed: list with
> pointers (the D-42 (2) form), no extra fieldwork unless a part is silent (point D3).

### A04 CL-10 (main.py L3034 gives the adapter's private _resolve_tick to CncGttPlacer, "A11")

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P5.
- A11 parts: P5 (primary).
- P5: EV-P5 s.12.3 (L1814). Statements holding the A11 side: P5-S001, P5-S017, P5-S114.
  Check (P5 CHECK section C): row "M2 A04 CL-10" (check L195): Verdict: CONFIRMED; Note: main.py L3034; pointers to P5-S001, P5-S017, P5-S114.
  A11-side disposition: pointer to P5-S001, P5-S017, P5-S114 (labels of the statements: FACT); cited statements corrected at check or at E4: P5-S017.

### A04 OA-07 (a broker 429 on "an exit placed by A11 to A13" is raised once to its caller)

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P2.
- A11 parts: P2 (primary).
- P2: EV-P2 s.11.4 (L1717). Statements holding the A11 side: P2-S065, P2-S105, P2-S150, P2-S161, P2-S193, P2-S205.
  Check (P2 CHECK section C): row "M2 A04 OA-07" (check L350): Rev 2 (draft): L1105-1106 (draft "M2, L1092-1094"); ID, topic: in M2 (Rev 2 L1104-1109); P2's pointer (annex 3 L417); Owner / classification / status / treatment against Revision 2: quoted words match Rev 2 L1105-1106; A11-side facts: statements and section A verdicts: P2-S065, P2-S105, P2-S150, P2-S161, P2-S205: CONFIRMED; P2-S193 CORRECTED; the limiter's own BrokerRateLimitError is P2-M05
  A11-side disposition: pointer to P2-S065, P2-S105, P2-S150, P2-S161, P2-S193, P2-S205 (labels of the statements: FACT); cited statements corrected at check or at E4: P2-S193.

### A05 CA-10 ("A11 managers stopped early", main.py L1739, L1753)

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1740, within P7-S115). Statements holding the A11 side: P7-S115, P7-S085, P7-S086, P7-S027.
  Check (P7 CHECK section C): row "M2 A05 CA-10" (check L259): Ledger line: L1114; ID / owner / classification / status / treatment: pointer as in ledger; A11-side facts in the draft: confirmed (main.py L1739, L1753, L1758, L1774, L1788)
  A11-side disposition: pointer to P7-S085, P7-S086, P7-S027 (labels of the statements: FACT, INTERPRETATION).

### A05 HA-03 (whether a consumer mixes live and historical candles is "its owner's (A08, A11, A18)")

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P3, P4.
- A11 parts: P3 (primary), P4 (added side).
- P3: EV-P3 s.10.6 (L1624). Statements holding the A11 side: P3-S013, P3-S030, P3-S045, P3-S046, P3-S058.
  Check (P3 CHECK section C): general verdict (section 1, item (h)); item-specific: "M2 pointer A05 HA-03: the quoted text is in A05_AUDIT_2026-11-15.md L1557 ("whether a consumer elsewhere did is its owner's (A08, A11, A18)"); the P3 pointer statements are right."
  A11-side disposition: pointer to P3-S013, P3-S030, P3-S045, P3-S046, P3-S058 (labels of the statements: FACT, INTERPRETATION); cited statements corrected at check or at E4: P3-S046.
- P4: EV-P4 s.12.5 (L1745). Statements holding the A11 side: P4-S183.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); item-specific: "M2 pointers A05 HA-03 (P4-S183) and A08 FC-16 are present (draft 12.5)."
  A11-side disposition: pointer to P4-S183 (labels of the statements: FACT).

### A08 FC-16 (the structure exit reads both zone sides, "A11's")

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P4.
- A11 parts: P4 (primary).
- P4: EV-P4 s.12.5 (L1747). Statements holding the A11 side: P4-S025.
  Check (P4 CHECK section C): general verdict (section 1, item (h)); item-specific: "M2 pointers A05 HA-03 (P4-S183) and A08 FC-16 are present (draft 12.5)."
  A11-side disposition: pointer to P4-S025 (labels of the statements: FACT).

### A09 PD-03 (round_to_tick callers in three A11 files)

- Ledger: Revision 3 L1112 (section 6, M2). Plan annex 3: P7.
- A11 parts: P7 (primary).
- P7: EV-P7 s.13.2 (L1742, within P7-S115). Statements holding the A11 side: P7-S115, P7-S098.
  Check (P7 CHECK section C): row "M2 A09 PD-03" (check L260): Ledger line: L1116; ID / owner / classification / status / treatment: pointer as in ledger; A11-side facts in the draft: confirmed (BEM L280, SEM L529, CG L115-116; helpers as in P7-S098)
  A11-side disposition: pointer to P7-S098 (labels of the statements: FACT).

## 6. The 25 L4 Open Issues Register entries

Ledger Revision 3, section 5 (table L4 (a), from L961), copied unchanged; each entry stays with its topic, and nothing is re-asked. "A11 side" lists where the assembled evidence files cite the entry ID in their final text (not in a Check, Resolution or draft-wording line): the statement or the inherited-item entry that holds it.

> Each entry keeps its ID, owner, history answer, treatment and status. Naming A11 transfers nothing (the A10 rule, A10 RTR
> 15.1, applied in the same way). "Related" marks whether the entry's record is in L1 or only in the M1 list (section 6).

### A03-03 (OIR L766) — H-05 (STUDY question 8, the GTT part): "At most one ACTIVE GTT row per open trade"

- Ledger: Revision 3 L963 (table L4 (a)). Topic: A03.
- Related: H-05 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: A11 (the GTT flows, and whether the fresh-placement path can create a second ACTIVE row); A03 (the DDL).
- Status: History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-17 (OIR L976) — H-06, H-07, H-08, H-10 (STUDY question 8): Status values listed only in schema comments

- Ledger: Revision 3 L968 (table L4 (a)). Topic: A03.
- Related: H-06, H-07, H-08, H-10 (A11 owner row)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: H-06: A12 (writer and meaning); A15 (dashboard mapping); A03 (comment and no CHECK); H-07: A12; A03 (comment, no CHECK); part Q (replacement); H-08: …
- Status: History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-22 (OIR L1051) — P-01 (STUDY question 9, part 2): The completion record when the first write failed

- Ledger: Revision 3 L973 (table L4 (a)). Topic: A03.
- Related: P-01 (A11 owner row)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: P-01: A03 (the method's contract and rowcount); A12 (the `_fire` fallback and `_check_restart_recovery`); A01 (`detect_startup_scenario`); A11 (`Shad…
- Status: History: OPEN QUESTION (Rama answered OPEN on 10-Nov-2026). Treatment: AGREED in part (10-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-30 (OIR L1171) — R-02 (STUDY question 15, part 1(b)): Trade status writes that do not check the current status

- Ledger: Revision 3 L978 (table L4 (a)). Topic: A03.
- Related: R-02 (A11 owner row)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: R-02: A10, A11, A12 (the writers); A03 (the trigger's storage scope; part H owns its DDL).
- Status: History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-31 (OIR L1186) — R-03 (STUDY question 15, part 1(c)): Order CANCELLED writes that do not protect a filled order

- Ledger: Revision 3 L983 (table L4 (a)). Topic: A03.
- Related: R-03 (A11 owner row)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: R-03: A12 (EOD); A11 (structure exit); A03 (no trigger or guard on `orders.status`).
- Status: History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-33 (OIR L1216) — P-17, P-19, P-16, P-24, P-36 (STUDY question 16(b), (c) and (d)): The executed, settled and open trade sets

- Ledger: Revision 3 L988 (table L4 (a)). Topic: A03.
- Related: P-17, P-19, P-16, P-24, P-36 (related record R-list)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: P-17: A03; A09; P-19: A03; A09; P-16: A03; A09; P-24: A03; A09; P-36: A03; A10, A11.
- Status: History: OPEN QUESTION for (b), for (c) and for (d) (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in th…
- A11 side: EV-P2 s.11.3 (entry R-28).

### A03-34 (OIR L1231) — P-06, R-09, P-36 (STUDY question 16(e)): Which order statuses count as finished, and which as still open

- Ledger: Revision 3 L993 (table L4 (a)). Topic: A03.
- Related: P-06, R-09 (related record R-list), P-36 (related record R-list)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: P-06: A03 (the SQL sets); A12 (EOD and MIS cancel flows); A04 and A10 (order monitor and placer, the stored vocabulary); R-09: A12, A11, A13, A10 (th…
- Status: History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: EV-P2 s.11.3 (entry R-28).

### A03-36 (OIR L1261) — H-16, Q-22 (STUDY question 17(a)): The unused daily symbol statistics table

- Ledger: Revision 3 L998 (table L4 (a)). Topic: A03.
- Related: H-16, Q-22 (related record R-list)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: H-16: A07 and A05 (wiring); part Q (the uncalled methods, point 49); A03 (table); Q-22: A03; A07 (screener), A11 (innings), A12 (reconciliation reade…
- Status: History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-37 (OIR L1276) — Q-22, P-21 (STUDY question 17(b)): The other store methods that nothing calls

- Ledger: Revision 3 L1003 (table L4 (a)). Topic: A03.
- Related: Q-22 (related record R-list), P-21
- Owner field: Rama answers; Claude records. AUDIT Owner fields: Q-22: A03; A07 (screener), A11 (innings), A12 (reconciliation readers), A16 (heartbeat reader); P-21: A03.
- Status: History: OPEN QUESTION for (a) and for (b) (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-ba…
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A03-38 (OIR L1291) — Q-04 (STUDY question 18): Slippage-recording failures that leave no trace

- Ledger: Revision 3 L1008 (table L4 (a)). Topic: A03.
- Related: Q-04 (A11 owner row)
- Owner field: Rama answers; Claude records. AUDIT Owner fields: Q-04: A03 (the store method); A11 (the recorder's use of the result).
- Status: History: OPEN QUESTION (Rama answered OPEN on 11-Nov-2026). Treatment: AGREED in part (11-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A04-17 (OIR L1787) — OA-16, OA-15 related (STUDY question 12): The protected-MARKET band: MIS auto-square-off only, or every MARKET order

- Ledger: Revision 3 L1013 (table L4 (a)). Topic: A04.
- Related: OA-16 (related record R-list), OA-15
- Owner field: Rama answers; Claude records. Topic: A04 (the chokepoint's default; the call); A10, A11, A12, A13 (each caller's order type and fallback); A17 (the installed packages).
- Status: History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: EV-P2 s.11.3 (entry R-09).

### A04-19 (OIR L1817) — RD-07 (STUDY question 15): Non-final broker statuses and the open-order list

- Ledger: Revision 3 L1018 (table L4 (a)). Topic: A04.
- Related: RD-07 (related record R-list)
- Owner field: Rama answers; Claude records. Topic: A04 (part RD, the filter); A11, A12 and part MO for the callers' decisions.
- Status: History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A04-20 (OIR L1832) — RD-05, RD-06 (STUDY question 16): A broker response of an unexpected shape

- Ledger: Revision 3 L1023 (table L4 (a)). Topic: A04.
- Related: RD-05 (related record R-list), RD-06
- Owner field: Rama answers; Claude records. Topic: A04 (part RD); A01, A09, A11, A12, A13 and part PR for the consumers' decisions.
- Status: History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A04-26 (OIR L1922) — OA-22 (STUDY question 34): Trailing a cover order's stop through the smart target manager in Live

- Ledger: Revision 3 L1028 (table L4 (a)). Topic: A04.
- Related: OA-22 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: A04 (the methods); A10 (cover-order activation; question 28); A11 (the trail).
- Status: History: OPEN QUESTION (Rama answered OPEN on 13-Nov-2026). Treatment: AGREED in part (13-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-02 (OIR L2179) — IN-09, part a (STUDY question 26): One rule for a symbol missing from the instrument cache

- Ledger: Revision 3 L1033 (table L4 (a)). Topic: A05.
- Related: IN-09 (related record R-list)
- Owner field: Rama answers; Claude records. Topic: A05 (the cache contract); the consumers' owners (A04, A06, A08, A09, A10, A11).
- Status: History: OPEN QUESTION (Rama answered OPEN on 15-Nov-2026). Treatment: AGREED in part (15-Nov-2026: Rama's new-system input, confirmed in the read-back as an accurately …
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-12 (OIR L2329) — LF-12 (STUDY question 4, part a): LTP mode only

- Ledger: Revision 3 L1038 (table L4 (a)). Topic: A05.
- Related: LF-12 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: LF-12: A05 (the feed); A01 (the dispatcher in `main.py`); part CA (what the candle store does with time and volume); A11 (the shadow tracker's use of `bid` and `a…
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A05-13 (OIR L2344) — LF-12 (STUDY question 4, part b): Which time a tick belongs to

- Ledger: Revision 3 L1043 (table L4 (a)). Topic: A05.
- Related: LF-12 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: LF-12: A05 (the feed); A01 (the dispatcher in `main.py`); part CA (what the candle store does with time and volume); A11 (the shadow tracker's use of `bid` and `a…
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A05-14 (OIR L2359) — LF-12, CA-01 (STUDY question 4, part c): Where live tick volume was meant to come from

- Ledger: Revision 3 L1048 (table L4 (a)). Topic: A05.
- Related: LF-12 (A11 owner row), CA-01 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: LF-12: A05 (the feed); A01 (the dispatcher in `main.py`); part CA (what the candle store does with time and volume); A11 (the shadow tracker's use of `bid` and `a…
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-20 (OIR L2449) — CA-01 (STUDY question 9): A live candle's volume

- Ledger: Revision 3 L1053 (table L4 (a)). Topic: A05.
- Related: CA-01 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: CA-01: A05 (the store and the dispatcher's value); A01 (the dispatcher in `main.py`); A11 (the volume-dependent trail, switched off); A18 (PB-01's choice).
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-21 (OIR L2464) — CA-05 (STUDY question 10, limits part): How long synthetic candles continue

- Ledger: Revision 3 L1058 (table L4 (a)). Topic: A05.
- Related: CA-05 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: CA-05: A05 (the store); A11 (the consumers' treatment of synthetic candles); A01 (the process's daily run length).
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-22 (OIR L2479) — CA-11 (STUDY question 11, gap-filling part): The minutes lost during a reconnect

- Ledger: Revision 3 L1063 (table L4 (a)). Topic: A05.
- Related: CA-11 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: CA-11: A05 (the store); A11 (the smart target's recompute); A01 (the reconnect lambda).
- Status: History: OPEN QUESTION (Rama answered OPEN on 16-Nov-2026). Treatment: AGREED in part (16-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: EV-P3 s.10.6 (in the section's text).

### A05-55 (OIR L2944) — XC-06 (STUDY question 39, part a): The shadow engine in the Live system

- Ledger: Revision 3 L1068 (table L4 (a)). Topic: A05.
- Related: XC-06 (A11 owner row)
- Owner field: Rama answers; Claude records. Topic: XC-06: A09 (the shadow engine); A11 (the breach monitor and the breakeven manager); A01 (the dispatcher's wiring); A15 (the registry); A05 (the feed and the candl…
- Status: History: OPEN QUESTION (Rama answered OPEN on 17-Nov-2026). Treatment: AGREED in part (17-Nov-2026: ChatGPT's suggestion, accepted by Rama as a new-system input and conf…
- A11 side: EV-P3 s.10.6 (in the section's text).

### A06-08 (OIR L3120) — STUDY section 17, point 1: The A06-to-A07 hand-over line

- Ledger: Revision 3 L1073 (table L4 (a)). Topic: A06.
- Related: —
- Owner field: Rama decides; Claude records. Topic: A06 and A07 (the boundary). The calls before the screening call keep their owners: A07 (the strategy-control logic of `strategy_will_trade(...)`), A01 (the strate…
- Status: Decision: AGREED (20-Nov-2026, D-38: reading (b); Rama had answered OPEN on 19-Nov-2026). New-system input: AGREED in part (19-Nov-2026: ChatGPT's suggestion, accepted b…
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### A08-22 (OIR L4617) — RT-02, A08-Q-18: whether the strong close meant at least 60 % of the way up or anywhere in the upper 60 %

- Ledger: Revision 3 L1078 (table L4 (a)). Topic: A08.
- Related: RT-02 (A11 owner row), Q-18
- Owner field: Rama answers; Claude records. Topic: A08 (`sr_detector/retest_confirm.py`); A11's reuse at the interface only.
- Status: History: OPEN QUESTION (Rama answered OPEN / not established, on 30-Nov-2026). Not a V2 design decision.
- A11 side: EV-P4 s.2.3 P4-S030.

### A08-31 (OIR L4752) — XW-18 and FC-11, A08-Q-25 (FC-R1 merged): the structure exit on its own, and positions open at a restart

- Ledger: Revision 3 L1083 (table L4 (a)). Topic: A08.
- Related: XW-18 (A11 owner row), FC-11 (A11 owner row), Q-25
- Owner field: Rama answers; Claude records. Topic: A08 (part XW's question, with part FC's FC-R1); A11's structure exit at the interface only.
- Status: History: OPEN QUESTION (Rama answered OPEN / not established, on 30-Nov-2026, both parts). Not a V2 design decision.
- A11 side: no part cites this entry ID (the A11 side of a related item or record, if any, is under that item in sections 2 to 4).

### Entries of L4 (b), outside the 25 (copied as the ledger gives them, L1088-L1099)

> (b) Other fields mention A11 (4)
> A09-10 (OIR L5052) — "A11: The per-strategy count after a top-up (FL-03)". FALSE MATCH: "A11" is the item label of
>       ChatGPT's guide of 07-Dec-2026 ("ChatGPT's wording in its guide of 07-Dec-2026, item A11"), not topic A11. Not an
>       A11 handoff. Reported so that the count is reproducible.
> A10-34 (OIR L6452) — AL-03, a refused cancel of a partly filled entry leaves the trade waiting, unprotected. Resolution
>       text: the accepted consideration leaves "the mechanics left to A11, A12, A13 and Phase 2". Reference only (AL-03 is
>       not on A10's A11 row); the consideration is a Phase 2 input, not an A11 requirement.
> A10-37 (OIR L6497) — AL-08 (in L1), a missing fill price can be used as 0.0. Evidence text cites A04 CG-02 as "an A11
>       pointer under D-49" (L2-04). Reference only.
> A10-40 (OIR L6542) — AL-09 (in L1), an old description promises a retry and a soft kill that do not happen. Evidence
>       text: "whether the protective methods retry is A11's (pointer)". Reference only.

## 7. Reconciliation notes M3 to M6 and ledger section 8 (A10 closure items)

Copied unchanged from ledger Revision 3, section 6 (M3 to M6, L1118-L1136) and section 8 (L1362-L1370); facts only, nothing is resolved here.

> M3  8 of the 25 OIR entries in L4 (a) rest on M1 records, not on L1 items: A03-33 (P-36), A03-34 (R-09, P-36), A03-36
>     (Q-22), A03-37 (Q-22), A04-17 (OA-16), A04-19 (RD-07), A04-20 (RD-05), A05-02 (IN-09). They stay with their topics
>     in every option; under D3 option (a) A11 examines its side of the underlying records.
> M4  14 L1 items whose own AUDIT Owner text does not name A11, although the owner row does: A01 C14; A04 MO-16, OA-12,
>     OA-25, RD-01; A05 FB-01, FB-02, FB-07; A06 PQ-12, PQ-13; A08 FC-06; A09 PD-02; A10 AL-20, AS-09. In each, the A11
>     side is stated in the topic's handoff rows (for example A04 L2481: "the structure exit manager's pre-snapped trail
>     (OA-12)"). Informational: as in D-48 for A10, the approved owner rows govern.
> M5  A05 LF-13 and LF-17 (L2-08, L2-09): A10 AUDIT 8.2.3 disposes them as "pointer to A11", but neither A05's A11 owner
>     row nor D-49's eleven names them. Proposed: examine them as A11 handoffs (the code is the exit-retry path, A11's under
>     D-49 Q1 (b)), without changing A05's or A10's records (point D2).
> M6  No mismatch found in these checks:
>     - A07: no A11 owner row, and no A07 record's Owner text names A11 except XS-19's MATCH cell (in M1).
>     - The A10 AX handoff row's "the thirteen pointer items and A04 CG-12 (section 8.2.3)" (A10 AUDIT L2115) agrees with
>       section 2.4: 14 "pointer to A11" dispositions in part AX (13 plus CG-12) and one, A04 CG-02, in part AL (section
>       7.2.3), 15 in all; A10 RTR 4.4 says the same ("ten of the eleven ... in part AX and A04 CG-02 in part AL").
>     - Each RTR's A11 owner row equals the A11 row of its AUDIT's consolidated handoff section.
>     - Every L1 item was found in its owner's AUDIT (83 in the AFR; 17 as MATCH-table rows).
>     - Direction section 5's three receiving-side groups are covered: all protective-leg placement (L3); the eleven D-49
>       items (four in L1, seven in L2); A10 AUDIT section 10 and A10 RTR 15.2 (the ten A10 items in L1).

> 8. A10 CLOSURE ITEMS RELEVANT TO A11 (references only; governed by A10's closure record)
> - A10's 41 OIR entries (A10-01 to A10-41), 5 UNKNOWN items (AE-15, AS-13, AS-14, AL-10, AX-03) and 41 accepted
>   considerations stay under A10. Nothing is reopened, re-asked or transferred; the considerations are not requirements.
> - A11-relevant interfaces among them: AL-10 (UNKNOWN; Owner "A04, A09, A11 for their sides": the runtime of partial
>   fills, cancels, rejections and duration; in M1); OIR A10-34, A10-37, A10-40 (L4 (b)); the L1 A10 items' OIR entries;
>   A10 AL-18's note that the protective work's duration is UNKNOWN (AL-10). The five UNKNOWN items stay UNKNOWN unless A11
>   evidence, inside A11's scope, establishes something; any such evidence is recorded at A11's side only.

