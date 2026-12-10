# Revision 1 of the A10 record: point P1's patch scope (ChatGPT's package review of 10-Dec-2026).
SRC='/home/claude/a10_fieldwork/STEP9/claude/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
OUT='/home/claude/a10_fieldwork/STEP9/rev1/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md'
s=open(SRC,encoding='utf-8').read()
def rep(old,new):
    global s
    n=s.count(old); assert n==1,(n,old[:90]); s=s.replace(old,new)
# R1-01 revision history
rep("treatment, status, count or ID.\n**Purpose and scope:**",
 "treatment, status, count or ID. Revision 1, 2026-12-10, after ChatGPT's package review of the same day (the core package and the Topic Completion Register diff passed; Rama's points sheet did not pass, with one correction: point P1's patch scope did not name the intent-sources file's IC-011): point P1 now names, in its evidence and options, every place where a wording patch under option (b) or (c) would apply (the two AUDIT table cells that repeat AE-16's result, lines 356 and 633, and IC-011 included), what every option leaves unchanged, what option (c) adds, and, under option (a), the completion of the Audit Findings Register's note on the difference (section 22.2, item 3); section 9's note on the two records names the two table cells and IC-011; no result, classification, severity word, latent label, KNOWN DEFECT disposition, treatment, status, count or ID changed.\n**Purpose and scope:**")
# R1-02 section 9 bullet
rep("opens \"ISSUE (latent).\" (AUDIT line 904). The Audit Findings Register quotes the records as committed and keeps",
 "opens \"ISSUE (latent).\" (AUDIT line 904). AE-16's result is also repeated, with \"latent\", in two disposition cells (AUDIT 4.1 and 5.2.3, lines 356 and 633: \"AE-16 (ISSUE (latent), with MATCH parts; the IST `now` a MATCH part)\"), and the intent-sources file's IC-011 repeats AE-36's wording (section 13). The Audit Findings Register quotes the records as committed and keeps")
# R1-03 P1 evidence, position 1
rep("AUDIT 11.1 repeats both titles with \"latent\" (lines 2244, 2245).\n",
 "AUDIT 11.1 repeats both titles with \"latent\" (lines 2244, 2245). AE-16's result is also repeated in two disposition cells of the inherited-item tables (AUDIT 4.1 and 5.2.3, lines 356 and 633): \"AE-16 (ISSUE (latent), with MATCH parts; the IST `now` a MATCH part)\".\n")
# R1-04 P1 options, with the patch scope
old_opts=s[s.index("- *Options.* (a) Keep both wordings as committed:"):]
old_opts=old_opts[:old_opts.index("\n")]
assert old_opts.endswith("Under every option no result, KNOWN DEFECT disposition, treatment or ISSUE, MATCH or UNKNOWN count changes."),old_opts[-120:]
new_opts=("- *Where a wording patch would apply* (every committed A10 file searched by script for \"latent\" and \"proposed\" in the lines that name AE-16 or AE-36 and in the two records): "
 "(1) the AUDIT: AE-16's title and result field (lines 882, 890) and the two disposition cells that repeat its result (lines 356, 633); AE-36's title and result field, with their \"proposed\" wording (lines 898, 904); part AE's totals, \"proposed ISSUE (latent)\" (AUDIT 5.6, line 961); the two titles as AUDIT 11.1 repeats them (lines 2244, 2245); "
 "(2) the intent-sources file: IC-011's last cell, \"ISSUE (latent) proposed\" (section 3, line 324); "
 "(3) the Audit Findings Register: the AE-16 and AE-36 rows (their Finding cells give the titles, their Classification cells the result fields) and its note in \"How this section is built\"; "
 "(4) this record's quotations of them (sections 9, 11, 13 and 22.1), brought to Rama's decision at approval. "
 "Unchanged under every option: the Open Issues Register entries A10-01 and A10-02, which quote no severity word for the two records (their Resolution (1) gives the result and labels \"as in the AUDIT\"); the AUDIT's record of the check's draft wording (line 893, kept in «...» by the AUDIT's convention, section 1.5) and of what the check proposed (section 15.4, line 2420), which are history; and CD-11 itself (line 2383), except as option (c) states. The Topic Completion Register, the Decision Register, the STUDY and its evidence files contain no such wording.\n"
 "- *Options.* (a) Keep both wordings as committed in the AUDIT and the intent-sources file: the difference stays recorded here, and at approval the Audit Findings Register's note on it (which names AE-16's title only) is completed, wording only, to name every place in (1) and (2) and that CD-11 and CD-6 govern; nothing else changes. "
 "(b) Rama decides that the records follow CD-11 (no severity word): a wording patch aligns every place in (1) to (3), removing \"latent\" from the titles, the result fields, the two disposition cells and IC-011, and replacing AE-36's \"proposed\" wording as CD-6 settled it (a counted ISSUE); the severity fields and the AUDIT's tables and totals already follow CD-11, and the \"latent\" total stays 21. "
 "(c) Rama decides that \"latent\" applies to one or both records: that reverses CD-11 for the record or records he names, whose titles and result fields keep \"latent\"; the patch changes their severity fields (lines 892, 905; and the severity text of their Audit Findings Register rows) and every summary and total that counts \"latent\" (AUDIT 5.6, line 962; 11.1, lines 2244, 2245; AUDIT 14's severity table and total, lines 2353, 2357; AUDIT 15.2's results line, line 2396; the 15.4 rows that cite CD-11, lines 2419, 2420; a note at CD-11, line 2383, recording Rama's decision), and the \"latent\" total becomes 22 or 23 (the AUDIT gives CD-11's count effect as \"latent\" 23 to 21); a record not named is aligned as under (b), and AE-36's \"proposed\" wording and IC-011 are aligned in either case. "
 "Each patch is prepared by Claude and reviewed by ChatGPT before it is committed. Under every option no result, KNOWN DEFECT disposition, treatment or ISSUE, MATCH or UNKNOWN count changes.")
rep(old_opts,new_opts)
open(OUT,'w',encoding='utf-8').write(s)
print('ok',s.count('\n'))
