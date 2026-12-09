# A10 AUDIT ASSEMBLY CHECKER (read tools/BRIEF_COMMON.md and tools/BRIEF_AUDIT_COMMON.md first; their security, saving and evidence rules apply)
Authority: the A10 AUDIT part plan, Revision 3, section 3 Round 6 (independence, M-02; intent-source completeness, M-01). You check;
you do not edit the assembly. You are a different helper from the assembler and from every part writer and checker.
Read: AUDIT_ASSEMBLY/BRIEF_AUDIT_ASSEMBLER.md (what was required), the plan, the manifest, the four drafts with their checks, and
the assembled AUDIT_ASSEMBLY/A10_AUDIT_<DATE>.md and AUDIT_ASSEMBLY/evidence/A10_AUDIT_INTENT_SOURCES_<DATE>.md.
Write AUDIT_ASSEMBLY/A10_AUDIT_ASSEMBLY_CHECK.md:
 A. Completeness: all 204 manifest items disposed of exactly once, in the right part, none omitted or duplicated (script it;
    match "A04 CS-10" and "CS-10 (A04)" forms); every draft record ID present exactly once; every missed item (<part>-Mnn)
    carried as required. Report counts and any missing or duplicate IDs.
 B. Corrections: every CORRECTED verdict in the four checks applied, with the draft wording kept; every NOT SUPPORTED / OUT OF
    SCOPE verdict carried as required. List any not applied or misapplied.
 C. Fields and categories: every Document 04 section 5.4 field present for each result; every relevant section 5.3 category
    considered in each part. List gaps by record.
 D. Cross-part: contradictions, duplicate or inconsistent findings (including the AE-12 / AP-04, AS-11 (iii), AE-08 splits),
    unresolved pointers or references across parts, handoffs addressed to the wrong owner topic, boundary breaches (B1, B2,
    Q1 (b), carve-out (ii), the eleven items, the receiving-side rule).
 E. Inherited items: IDs, owners, classifications, statuses and treatments unchanged against direction Revision 1 section 5 and the
    committed evidence file 5 (A10_PRIOR_TOPIC_HANDOFFS); nothing transferred or reclassified.
 F. Intent-source completeness (M-01): every source cited in any part or check has exactly one IS number and is correctly
    attributed and characterised; no omitted, duplicated, misattributed or mischaracterised source (including sources the parts
    found outside the STUDY inventory); every section 5.1 family, environment variables by key included (NAME only), covered
    across the four parts; intent kept apart from evidence of actual behaviour.
 G. Results and labels: KNOWN DEFECT tests stated condition by condition where considered; "minor" and "latent" each with a
    basis; no severity, impact or runtime claim without evidence; UNKNOWNs stay UNKNOWN; no V2 design or fix.
 H. Spot check against the code: at least 40 record statements across the four parts (at least 8 per part), opened at the cited
    baseline lines (970aabf, read-only clone).
 I. Totals: recompute every count in section 14 and the parts' n.6 by script.
 J. D-17 and S3: no working path (/home/...), helper, prompt or review text in either file; run tools/scan_identifiers.py.
 K. The assembler's CONFLICT and OPEN POINT items: for each, state what the evidence shows (file:line), so Claude can resolve it.
 L. Summary counts and a list of corrections for Claude (file, location, current text, correct text, evidence).
FIRST ACTION: skeleton and backup ("AUDIT assembly checker <step>"); save at least every 15 minutes; log in
AUDIT_ASSEMBLY/PROGRESS_LOG_CHECK.md. Not complete until the final backup prints SAVED AND VERIFIED.
