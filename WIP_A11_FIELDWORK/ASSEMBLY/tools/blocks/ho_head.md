# A11 evidence: prior-topic handoffs, M1 records and pointers

**Status:** DRAFT — assembled at Round 9 (run 15) for the assembly check and Claude's independent check; not reviewed by ChatGPT; not approved.
**Date:** 2026-12-12
**Revision history:** First version, 2026-12-12: built at assembly (D-52 D4) from ledger Revision 3, the inherited-item entries of the seven assembled A11 part evidence files (each holding its part's draft text, its check's notes and the E4 corrections) and the checks' sections C. Nothing is reclassified, and no item is answered here that its part did not answer.
**Purpose and scope:** Gives, once for each, the 100 L1 items, the 9 L2 items, the 54 M1 records, the 6 M2 pointers and the 25 Open Issues Register entries of ledger table L4 (a), with the ledger's own fields, the A11 parts and statements that hold A11's side, the check's verdict on that side and the A11-side disposition; then the ledger's reconciliation notes M3 to M6 and its section 8, as facts. Every item keeps its original topic, ID, owner, classification, status and treatment (D-52 D2 and D3).
**Source:** ledger Revision 3 (`/home/user/a11_fieldwork/inputs/A11_INHERITED_HANDOFF_LEDGER_REV3_2026-12-11.txt`, SHA-256 b9aa527d2631f7759d87b3512cfe06709f3947c00c2179dcf954b990f22344ad); the seven A11 part evidence files in this folder; the seven checks' sections C (`P1/A11_P1_CHECK.md` to `P7/A11_P7_CHECK.md` under `/home/user/a11_fieldwork/`); Claude's E4 records of Rounds 2, 4, 6 and 8 and the Round 8 addendum (`/home/user/a11_fieldwork/inputs/assembly/`); the part plan's annex 3 (`/home/user/a11_fieldwork/inputs/A11_OPENING_CHECKPOINT_AND_STUDY_PART_PLAN_REV1_2026-12-11.txt`, from L399). Legacy code is cited only as the parts cite it (baseline `970aabf`, D-21).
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

@@CONV_H@@
(i) Ledger sections used: table L1 (section 2), table L2 (section 3), table L4 (section 5), sections 6 (M1 to M6),
7 (the M1 records) and 8 (A10 closure items). Table L3 (section 4, rows FH-01 to FH-38) is carried in
`A11_SOURCE_FILE_INVENTORY_2026-12-12.md` (INV-S03, INV-S09, INV-S10).
