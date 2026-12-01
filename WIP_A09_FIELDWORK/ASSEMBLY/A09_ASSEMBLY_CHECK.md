# A09 ASSEMBLY — CHECK OF THE ASSEMBLY (second helper)

Working file of the read-only assembly checker, 01-Dec-2026 (IST), under Rama's assembly decision of 01-Dec-2026 (a
helper assembles, a second helper checks the assembly, Claude then checks it independently). Not a project record: it is
kept on the temporary branch `wip/a09-fieldwork` only and is not to be committed (D-17). The checker edits nothing it
checks; Claude applies the corrections in the independent check.

| Field | Entry |
|---|---|
| Role | CHECK of the assembly (BRIEF_ASSEMBLY.md, last section) |
| Checked | `ASSEMBLY/A09_STUDY_2026-12-01.md` (904 lines); the nine files in `ASSEMBLY/evidence/`; `ASSEMBLY/ASSEMBLY_NOTES.md` |
| Against | the seven checked parts (`P01` to `P07`: each a DRAFT and a CHECK; the CHECK governs); the legacy code where a STUDY sentence re-reads it (local read-only clone at `970aabf3c78d777d9d34549e021f7c8e756c7bdb`, read with Read, grep, `git grep` with the four mandatory exclusions, sed and `wc`); the governing records in algocore_system `main` @ `a4a2c12` (read only); ChatGPT's A09 direction, Revision 3 (`tools/CHATGPT_A09_DIRECTION_REV3.txt`) |
| Method | Scripts (Python, `python3 -I`, in `/tmp`, removed at the end) parse every statement of the 7 DRAFT, 7 CHECK and 7 evidence files and every citation of the STUDY; each STUDY unit (bullet, paragraph or table row) was read against the full text of the statements it cites; flagged units were re-read by hand. Nothing in the legacy clone was written, run, imported or tested; no endpoint was contacted; nothing was written to algocore_system |
| Started | 01-Dec-2026 17:37 IST |

Verdict key: **CONFIRMED** (the sentence or group is supported by the statements or records it cites, with the label they
carry); **CORRECTED** (exact replacement text given; Claude applies it); **NOT SUPPORTED** (the cited evidence does not
support it). "Minor" marks a correction of wording, pointer or count that leaves the substance; "substantive" marks a
wrong fact, label or boundary.

## 1. The STUDY, section by section

(pending)

## 2. The evidence files

All results in this section come from scripts that parse every statement of the seven DRAFT, seven CHECK and seven
part evidence files (both statement styles: `- **P0n-Snnn** | LABEL |` and `**P0n-Snnn** — LABEL.`). Each corrected
and each added statement was then read against its CHECK text.

### 2.1 Statement counts per part (in-file totals)

| Part | In the evidence file | Expected | Written (draft) | CORRECTED in the CHECK | Marked corrected | Omissions | Added and marked | Gaps or duplicates |
|---|---|---|---|---|---|---|---|---|
| P01 | 166 | 166 | 157 | 11 | 11 | 9 | 9 (S158 to S166) | none |
| P02 | 195 | 195 | 188 | 10 | 10 | 7 | 7 (S189 to S195) | none |
| P03 | 155 | 155 | 148 | 13 | 13 | 7 | 7 (S149 to S155) | none |
| P04 | 143 | 143 | 136 | 12 | 12 | 7 | 7 (S137 to S143) | none |
| P05 | 95 | 95 | 92 | 6 | 6 | 3 | 3 (S093 to S095) | none |
| P06 | 132 | 132 | 128 | 2 | 2 | 4 | 4 (S129 to S132) | none |
| P07 | 60 | 60 | 57 | 10 | 10 | 3 | 3 (S058 to S060) | none |
| Total | 946 | 946 | 906 | 64 | 64 | 40 | 40 | none |

CONFIRMED. No check marks any statement NOT SUPPORTED. P05's check gives P05-S087 to P05-S092 one grouped CONFIRMED
verdict (P05 CHECK, line 494); every other statement has its own verdict line. Each evidence file's revision history
gives the same kept, corrected and added counts. The two in-place additions inside corrected statements are P05-S029
(two reader rows) and P07-S032 (11 mentions in Table 3.1). No other statement carries an in-place "(added at check)".

### 2.2 Every CORRECTED statement carries the CHECK's wording

CONFIRMED for all 64. The script showed the draft-to-evidence change for each one beside the CHECK's verdict text, and
each change was read against that text. Every corrected fact, line reference, count and example of the CHECK is in the
evidence text. Every statement carries "(corrected at check)" or a variant naming the corrected cell ("(corrected at
check: the shadow allocator row)" P01-S103; "(corrected at check: ...)" P03-S024, P04-S116, P05-S029, P07-S032, P07-S039,
P07-S041, P07-S042, P07-S046, P07-S056).

The substantive corrections are all carried:
- P01-S103's shadow row;
- P04-S104's three-way split of the per-strategy cap effect;
- P06-S054 and P06-S123 (the zero-win weight 0.667);
- P03-S088 (twelve and four of sixteen files);
- P05-S002, P05-S006 and P05-S008 (the threshold, the mid-day zero read and the minus sign of ΔT);
- P07-S034 and P07-S035 (thirteen; 63, 38 and 12).

The P07 check says Table 3.1 "misses 11 mentions in 10 rows". The mentions it names are in 11 rows: A02 K-08, A03 H-04,
A03 H-10, A03 H-49, A04 CG-12, A05 IR-06, A06 ET-05, A06 XA-01, A07 QS-05, A07 RP-09 and A07 RP-16. The script found all
11 mentions, each marked "(added at check)", in the P07 evidence file's Table 3.1 and in the handoffs file. The assembler's
reading (ASSEMBLY_NOTES, section 3, point 4) is CONFIRMED.

### 2.3 Every omission is added

CONFIRMED for all 40. Each added statement carries the number of the part's last written statement + k, and its marker
"(added at check, O-0k)" names the right k. Each one was read against its omission. The facts, lines and arithmetic are
carried in full, and the labels are made explicit inside the statement:
- P01-S158 to P01-S160, P01-S163, P04-S137 to P04-S140 and P05-S093 split FACT from INTERPRETATION;
- P05-S094 and P05-S095 add HISTORICAL for the legacy texts they quote, which the omissions quote too.

One pointer of an omission is not carried: P07-S059 drops "P02 CHECK on P02-S007", the CHECK's own provenance note (see
section 4, doubt 2). Nothing else is dropped.

### 2.4 Statements kept as written

CONFIRMED. Of the 842 statements their checks CONFIRMED, 770 equal the draft text exactly once whitespace and markers
are normalised. The other 72 differ by assembly wording only (the full list is in the script output, summarised here):
- **End-of-section HTML comments and rules removed** (most of the 72).
- **"For the lead" removed:**
  - from the OPEN QUESTIONs P02-S181, P02-S183, P03-S140, P03-S144 and P03-S145;
  - from the label qualifiers of P03-S134, P06-S107, P06-S115, P06-S125 and P06-S127 ("for the lead and Rama" becomes "for Rama" in P06-S083 and P06-S125);
  - from P07-S057.
- **References to a check's omissions rewritten as the added statements:**
  - P03-S040, P03-S071; P04-S072;
  - P05-S041, P05-S050, P05-S083, P05-S084, P05-S085;
  - P07-S003, P07-S004, P07-S006, P07-S009, P07-S010, P07-S013, P07-S016, P07-S024, P07-S047;
  - inside the corrected statements P03-S016, P04-S114 and P07-S041.

The five label differences, in P03-S134, P06-S107, P06-S115, P06-S125 and P06-S127, are only the removal of "for the
lead (to place)" from the qualifier; the base label is unchanged. Every rewritten reference applies the stated rule
(omission O-0k of a part = its last written ID + k), and each target was checked by content (2.3). For example, the P02
check's O-04, which P03-S040 cites across a line break, is the live-margin leverage statement P02-S192. No fact, line or
label of a confirmed statement was changed.

### 2.5 Every ID resolves

CONFIRMED with one correction. Every P0n-Snnn and INV-Snn cited in the STUDY and in the nine evidence files resolves to an
existing statement, and A09-AP-01 to AP-92, A09-U-01 to U-34 and A09-Q-01 to Q-14 are each defined once, without gaps.
Two cited strings do not resolve:
- **"P04-S212"** (P07 evidence L670; handoffs L216) sits inside A03 P-09's owner cell, quoted as written. It is A03's own
  STUDY statement (A03 AUDIT L1697), and both files' prefaces say so (P07 evidence L635-636; handoffs L182). CONFIRMED;
  no change.
- **"P02-S321"** (P01 evidence L1073, in P01-S156) is A04's own statement ID, from the A04 AUDIT's UNKNOWN table, L2034.
  In an A09 evidence file it reads as an A09 P02 statement, which does not exist (P02 ends at S195). CORRECTED (minor).
  In P01-S156 replace "Evidence: A04 AUDIT, OA-36 and P02-S321's row." with "Evidence: A04 AUDIT, OA-36, and the A04
  AUDIT's row for A04's own statement P02-S321 ("stays UNKNOWN", A04 AUDIT L2034)."

### 2.6 Headers and revision histories

CONFIRMED with one correction. All nine files carry Status (DRAFT), Date (2026-12-01), Revision history, Purpose and
scope, Source (the full baseline hash) and Related documents, on the A08 model.

The P03 file's revision history names two mappings of the P02 check's omissions, O-02 and O-04, but P03-S016 also maps
O-03, as P02-S191. CORRECTED (minor). In the P03 revision history replace "Cross-references to the P02 check's
omissions O-02 and O-04 are written as P02-S190 and P02-S192" with "Cross-references to the P02 check's omissions O-02,
O-03 and O-04 are written as P02-S190, P02-S191 and P02-S192".

### 2.7 The source file inventory

CONFIRMED, re-verified read-only against the working tree of the clone at HEAD `970aabf3c78d777d9d34549e021f7c8e756c7bdb`
with `wc`, `sha256sum` and grep.
- **Files:**
  - `capital/` holds ten files;
  - the nine A09 files' lines, bytes and SHA-256 values match INV-S01, with totals of 5,773 lines and 269,860 bytes;
  - `capital/kill_switch.py` has 2,151 lines and 108,965 bytes, and `capital/__init__.py` is empty;
  - the processor has 2,703 lines.
- **Wiring:** the `main.py` lines L846, L856, L2718, L2840, L2896, L3618, L3853 and L3858 match.
- **Top-level contents:** INV-S03's def, class and constant lines match for all nine files (all 51 methods of the fund manager).
- **Call sites in the processor:** the sizer L1112, L2108 and L2455; `approve` L1315, L2145 and L2481; the governor's `check(` L986, L2089 and L2428; `reserve` L1328, L2158 and L2491; 21 `release(` lines; `with ... portfolio_lock` at L1307, L2138 and L2474; L727 and L770; the private reads L730 and L834.
- **Call sites elsewhere:**
  - the placer L971, L1224, L1225, L1230, L1849, L1991, L2040, L2118, L2449 and L4452;
  - the reconciler: 18 call lines over ten methods, six of them `mark_unrealized_mtm_refreshed` (its L31 and L3999 are docstring mentions);
  - the end-of-day square-off L531 and L910; the GTT monitor L582; the allocator L164, L302 and L305; the start-up checks L994;
  - `main.py` L1015, L1016, L2077, L2761, L2815, L2832 and L3643;
  - the invariant: imported at L85, called at L2430, L2444 and L2455.

INV-S11's three differences from the checkpoint are CONFIRMED. Git blob values and file modes were not re-derived (git
object commands were not used). INV-S10 rests on the A06 record (section 4, doubt 3).

### 2.8 The prior-topic handoffs file

CONFIRMED.
- **Rows:** the file has 165 table rows. 161 of them are identical, character for character, to the rows of P07's
  Tables 3.1 (76), 3.2 (22) and 3.3 (63) in the P07 evidence file. The other 4 are built from P07-S058.
- **Counts:** the sections count 7, 5, 21, 9, 4, 11, 16 and 3 items, then 22 entries, 63 rows and 4 rows.
- **Lists:** the 76 IDs match the direction's section 3 list one for one. The 22 entries match the Topic Completion
  Register, entry A09, "Open issues" (19 Owner-field entries and A07-02, A07-21, A07-33).
- **Line references:** each Open Issues Register line cited (L219 to L4242) is the entry's heading line in the register.

## 3. Completeness scripts

The scripts expanded every citation in the STUDY, including ranges ("P01-S054 to P01-S108", "P01-S015 to S017"), and
recorded the STUDY section of each one.

### 3.1 Every part statement cited in the STUDY or deliberately left to the evidence files

CONFIRMED. All 946 statements are cited in the STUDY's body, outside the section 1.9 table and the section 17.2 index:
- **897** are cited individually or as the endpoint of a range.
- **49** are cited only inside a body range of 3 to 11 statements: P01 8, P02 22, P03 6, P04 1, P05 1, P06 11. Examples:
  - P02-S090 to P02-S098, the failed results in section 4.3;
  - P06-S071 to P06-S077, the shadow engine's methods in section 8.4;
  - P03-S024 to P03-S029, the engine's reads in section 5.2.

  Each such range sits in a sentence that summarises the run or says where it is tabulated, so their detail is left to the evidence files on purpose, with a pointer.
- **No statement** is cited only in the 1.9 table.
- **Three statements** are cited only in sections 1.5 and 17.2: P02-S188 and P03-S148 (the drafts' counts by section) and P06-S128 (P06's method). This is the assembler's deliberate choice (doubt 9) and fits their content.

### 3.2 CORRECTED wording, IDs, counts

- **Corrected wording:** carried into the evidence files for all 64 statements (section 2.2). Each STUDY sentence that cites a corrected statement was read against the corrected text, not the draft's; the results are in section 1.
- **IDs:** all resolve, except P01-S156's "P02-S321" (section 2.5).
- **Counts:** the STUDY's section 1.5 table and section 17.2 table match the script's counts (section 2.1). One exception: the P05 file's line count in 17.2 (section 1, STUDY 17).

### 3.3 The 92 points for the AUDIT

CONFIRMED. 92 = 20 (P01's table) + 11 (P02-S177 to P02-S187) + 9 (P03-S139 to P03-S147) + 21 (P04's table, points 1 to
21) + 22 (P05's table) + 8 (P06-S119 to P06-S124, P06-S126, P06-S127) + 1 (P07-S056). The script compared the three
table-based blocks with the parts' tables cell for cell: A09-AP-01 to AP-20, AP-41 to AP-61 and AP-62 to AP-83 are
identical to P01 section 11.2, P04 section 12.2 and P05 section 9.2. Section 1 (STUDY 15) checks the statement-based rows
and the list of "facts added at the parts' checks".

### 3.4 The UNKNOWN items

All 41 statements whose first label is UNKNOWN / NOT ESTABLISHED are cited in section 15.2. Six statements carry an
UNKNOWN clause beside other labels and are not cited there: P01-S104, P05-S019, P05-S036, P05-S041, P05-S044 and P05-S084.
Their subjects are covered by U-04, U-23, U-15, U-25, U-22 and U-19, which cite other statements. CORRECTED (minor, for
traceability), in the "Statements" column of section 15.2:
- U-04: "P01-S153; P02-S175" → "P01-S153, P01-S104; P02-S175"
- U-15: "P04-S130; P05-S091" → "P04-S130; P05-S091, P05-S036, P05-S041"
- U-19: "P04-S134" → "P04-S134; P05-S084"
- U-22: "P05-S088; P05-S009" → "P05-S088; P05-S009, P05-S044"
- U-23: "P05-S089" → "P05-S089, P05-S019"

## 4. The assembler's doubts 1 to 7 (ASSEMBLY_NOTES, section 5)

(pending)

## 5. Labels and records

(pending)

## 6. Identifiers

(pending)

## 7. Residual doubts for Claude

(pending)
