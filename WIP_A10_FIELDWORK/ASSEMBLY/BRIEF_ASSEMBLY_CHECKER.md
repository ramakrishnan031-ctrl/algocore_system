# A10 STUDY ASSEMBLY CHECKER (read tools/BRIEF_COMMON.md first; its security, saving and evidence rules apply)
Authority: proposed D-49 (assembly), effective only after Rama's approval. You check; you do not edit the assembly.
Read: ASSEMBLY/BRIEF_ASSEMBLER.md (what was required), the plan (sections 3, 3a, 3b), the four parts with their checks, and the
assembled files in ASSEMBLY/ (STUDY and six evidence files).
Write ASSEMBLY/A10_ASSEMBLY_CHECK.md:
 A. Completeness: per part, every draft statement ID and every check addition present exactly once in the evidence file
    (script it with grep/python on the working files only; report counts and any missing/duplicate IDs).
 B. Corrections: every CORRECTED verdict in the four checks applied in the carried statement, with the draft wording kept;
    P5-S090 marked superseded by D-49. List any not applied or misapplied.
 C. The 140-row map: 140 rows, IDs and owner topics as direction Revision 1 section 5, no reclassification; the eleven D-49
    rows carry the verbatim owner text with its AUDIT line, the handoff point and the A11 explanation.
 D. STUDY sentences: for every cited sentence, the cited statements support it (wording, label, line numbers); flag any
    sentence without a citation, any new fact, any ISSUE/MATCH/KNOWN DEFECT wording, any interpretation or unknown turned into
    fact, any boundary breach (Q1, carve-out limits, eleven items, B1, B2, A04/A09/A03/A13 limits).
 E. The direction-question table (1-28): each answer points to statements that exist.
 F. Spot check against the code: at least 40 statements across all files (at least 8 per evidence file 1-4), opened at the
    cited baseline lines.
 F2. Evidence file 5 (the prior-topic handoff map): verify all 140 rows present exactly once; each row's source topic, ID,
    owner text and AUDIT line match the approved records (A01-A09 RECONCILED TOPIC RECORDS' A10 owner rows and the owner
    topics' AUDITs at /home/claude/algocore_system); each A10-side citation resolves to a real A10 statement ID in the evidence
    files; the eleven D-49 items carry the verbatim owner text, the handoff point and the A11 explanation, with no change to
    prior ownership, classification, status or treatment. Report the method (script or manual) and the counts.
 F3. Evidence file 6 (the source-file inventory): verify every legacy file cited anywhere in the STUDY and evidence files is
    listed; no uncited file is presented as a source; each path is exact; each line count matches `wc -l` on the fixed
    baseline clone; each listed part reference resolves. Report the method and the counts.
 G. Summary counts and a list of corrections for Claude (file, location, current text, correct text, evidence).
FIRST ACTION: skeleton and backup ("ASSEMBLY checker <step>"); save at least every 15 minutes; log in
ASSEMBLY/PROGRESS_LOG_CHECK.md. Not complete until the final backup prints SAVED AND VERIFIED.
 H. The assembler's reported conflicts (marked "CONFLICT" in the files; map rows 94, 102, 3, 61, 123, 130, 132, 139; Open
    Issues Register A03-51 and A08-36; direction lead 3; P5-S092; P5 check C2; P5-M06) and its own additions to map rows (P3
    citations on rows 1, 12, 15, 20, 23, 25, 26, 42, 52, 55, 69, 96, 107, 126, 128; P3-S070/P3-M02 on rows 4, 53, 54, 56;
    P3-S050 on row 12; P3A citations on rows 104, 105, 107): for each, state what the evidence shows (with file:line), so
    Claude can resolve it. Do not edit the files.
