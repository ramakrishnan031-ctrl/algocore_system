# A09 PART P07 — CONFIGURATION KEYS AND CROSS-TOPIC ITEMS (task brief; read BRIEF_COMMON.md first)

## Scope
1. One consolidated table of every configuration key and environment variable (names only) that A09 code reads, built
   from parts P01-P06 (their CHECK files govern) and re-verified in the code: key, file and section, reader
   (file:line), code default or fallback, committed value(s) in config files at the baseline, schema default (A02's
   loader and schema, interface only), and the constructor default vs configured value (A02 K-08, V-33). Production
   values UNKNOWN / NOT ESTABLISHED. Keys read nowhere, and values passed nowhere, listed as facts.
2. The remaining inherited items not covered in P01-P06, each traced from the A09 side (facts only; do not
   reclassify): A06 WA-06 (signal age before the A09 steps), A07 SL-29 and SL-30 (strategy control before sizing on
   the three paths), A07 EG-01 (the gate never fed; gate-path prices), A07 XS-08 (documents vs code where A09 parts are
   cited), A06 PQ-02 if not covered in P04.
3. Coverage matrix: all 76 owner-row items (A01 7, A02 5, A03 21, A04 9, A05 4, A06 11, A07 16, A08 3) and the 22 Open
   Issues entries naming A09, each mapped to the statements (part and ID) that record A09's side, from the checked
   parts; list any item with no covering statement.
4. Intent sources for the later AUDIT, collected (not compared yet): A09-related passages in legacy docs (docs/,
   locked decisions, config guides, CHANGELOG-style files, AGENTS.md as a legacy document only), code docstrings and
   comments that state intended behaviour, and the approved records' A09 statements; each with file:line and date where
   the source gives one. Tests under tests/ as stated expectations only (file names and assertions cited; never run).

## Output
/home/claude/a09_fieldwork/P07/A09_P07_CONFIG_AND_CROSS_TOPIC_DRAFT.md, statements P07-S001..., labelled; sections: 1
configuration table; 2 remaining inherited items; 3 coverage matrix; 4 intent-source list; 5 UNKNOWNs. Save and back up
after each section.

## Checker
/home/claude/a09_fieldwork/P07/A09_P07_CHECK.md, as for the other parts.

## Addendum (lead, 01-Dec-2026): related records outside the 76 owner-row items
The checked parts flagged further approved records that name A09 or touch A09 code without being in an A09 owner
row. In section 3, list each in a separate table "Related records (not in the owner rows)" with: record, its owner
cell as written, what A09 code it touches (file:line), the part/statement that records A09's side, or "context only".
Do not change their owners or treat them as handed off. Candidates found so far: A03 P-22, P-23, P-25, R-12, R-15;
A06 EV-20, PQ-20; A02 K-49, K-72, L-12 (items 3-4), L-42, F-20, F-41; A07 SL-13; A07 IC-011/XS-17 (D-44 P3);
A06-08/D-38 (cite only). Also mark the A03 H-10 item 3 method-name wording point ("record_signal" vs the code's
"record_shadow_trade") as a records observation (no change to A03). Check by script against the approved records and
the Audit Findings Register for any other record naming A09 that is in neither list.
