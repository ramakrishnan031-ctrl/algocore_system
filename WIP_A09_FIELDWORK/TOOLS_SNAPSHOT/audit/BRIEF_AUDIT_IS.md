A09 AUDIT — INTENT-SOURCE COLLECTION (IS; preparatory; not a technical part) — two halves, each a writer then a checker
Read also BRIEF_COMMON.md and sections 1, 3 and 4 of any part brief (for example BRIEF_AUDIT_PD.md in the same folder) (restrictions, labels, boundary): they apply.
(a) Project-records half: approved A01-A08 records and registers, the Master System Investigation Index, Documents 01-10,
    Decision Register items, and Rama's statements of intended behaviour (date, exact source or wording), for every A09
    area (STUDY sections 3-11). Rows IS-001.., IC-001.. (conflicts), RS-01.. (Rama's statements).
(b) Legacy-side half: configuration by key (YAML, JSON, CSV; env-var NAMES only); manuals, technical records, README and
    legacy docs; comments and docstrings; function and variable names; log and alert texts; dated labels and commit text
    (shallow clone: where available); tests stating expected behaviour (text only, never run). Start from the STUDY's
    section 12 and the P07 evidence file's intent-source list; rows IS-501.., IC-501.. (conflicts), CD-501.. (code-carried
    descriptions).
Each row: source (file:line or record and date), the A09 item(s) it bears on (manifest IDs), what it says, and whether
it STATES intended behaviour or only gives implementation evidence or historical context (a test, comment or name is
never by itself proof of intent). Conflicts side by side, none chosen; absence recorded as "not established".
Output: /home/claude/a09_fieldwork/AUDIT_IS/A09_AUDIT_INTENT_SOURCES_<half>_DRAFT.md; checker: ..._CHECK.md. Provenance:
algocore_system main 14c9eaf03bbc9e7657a426c69f4536b7d26294cf; legacy 970aabf3c78d777d9d34549e021f7c8e756c7bdb.
