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

