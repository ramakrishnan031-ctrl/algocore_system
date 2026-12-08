import re, textwrap, sys
src=open(sys.argv[1]).read()
blocks=re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTIONS\n\n(.*?)\n\nYOUR TREATMENT",src,re.S)
assert len(blocks)==3
def join(b): return ' '.join(x.strip() for x in b.split('\n') if x.strip())
S=[join(b) for b in blocks]
rama=open(sys.argv[2]).read()
lim=re.search(r'\n(This acceptance is for consideration during Phase 2 only\..*?automatically\.)\n',rama).group(1)
sep=re.search(r'\n(This acceptance is separate from my treatment decisions\..*?OPEN\.)\n',rama).group(1)
def w(t,ind='  '): return '\n'.join(textwrap.wrap(t,136,initial_indent='',subsequent_indent=ind,break_on_hyphens=False,break_long_words=False))
out=f"""A09 — STEP 8, BATCH 7 (PART GA): READ-BACK OF WHAT WILL BE RECORDED (FOR RAMA'S CONFIRMATION)
Date: 08-Dec-2026, 14:35 IST. Prepared by Claude from Rama's reply of 08-Dec-2026 and ChatGPT's batch 7 plain-English decision guide of
08-Dec-2026 (the batch 7 draft and answer sheet: ChatGPT PASS). Nothing is written to any register until Rama confirms.

1. WHAT RAMA ANSWERED (recorded literally)
| Group | Findings | Treatment | Future-system suggestions |
|---|---|---|---|
| GA-A — The governor's pause: how long it lasts | GA-01 | T3 — OPEN | accepted as a Phase 2 consideration input |
| GA-B — The governor's error and input handling, and its concurrency | GA-03, GA-04 | T3 — OPEN | accepted as a Phase 2 consideration input |
| GA-C — The two modules that are never built: the performance allocator and the shadow engine | GA-05, GA-06 | T3 — OPEN | accepted as a Phase 2 consideration input |
- No finding-specific exceptions. In Rama's words: "All five ISSUE findings in Batch 7 remain OPEN for treatment. None is AGREED."

2. TWO THINGS KEPT APART
(a) Treatment: OPEN (T3) for all 5 findings in all three groups. None is AGREED.
{w('(b) Future-system input: ChatGPT'+"'"+'s three sets of suggestions (section 4, verbatim) accepted as Phase 2 consideration inputs only. Rama'+"'"+'s words, quoted in each record: "'+lim+'" and "'+sep+'" His acceptance answers no earlier historical, intent or records question.')}
Unchanged: GA-02, GA-07 and GA-08 (UNKNOWN / NOT ESTABLISHED, no treatment); every MATCH and UNKNOWN component of the 5 records,
  GA-01's latent label confined to its start-option route; the batch-1 entries that touch these findings (A09-12: your A14;
  A09-16: B4; A09-22: B10 and A13; A09-27: B15), all OPEN, the KNOWN DEFECT readings of GA-01 parts (i) and (iii) included; the batch-1 to
  batch-6 entries A09-01 to A09-61 and their statuses; every earlier topic's record, treatment and Open Issues entry (A03-17 and
  A05-55 included); the AUDIT's results, classifications, severity words, latent labels, evidence and counts (99 A09 register
  entries: 80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED). XC-01 and XC-02 stay pending for batch 8.

3. PROPOSED RECORDING (written only after your confirmation; then the exact register diff goes to ChatGPT and to you for one approval)
- Open Issues Register: checked first: no existing A09 entry records a treatment question for any GA finding (A09-12, A09-16, A09-22
  and A09-27 are KNOWN DEFECT readings and intent or scope questions; A09-13, A09-14 and A09-31 concern the UNKNOWN records GA-07 and
  GA-02), so three new entries, no duplicate:
    A09-62 — group GA-A (GA-01)
    A09-63 — group GA-B (GA-03, GA-04)
    A09-64 — group GA-C (GA-05, GA-06)
  Each entry with the same fields as A09-37 to A09-61: the treatment question; the AUDIT records (section 10.3) and a short evidence
  summary with the earlier items; impact; owner (Rama decides; Claude records); raised 08-Dec-2026, batch 7, read-back confirmed; next
  action: the treatment stays OPEN into the RECONCILED TOPIC RECORD (Document 05, sections 8, 11.2 and 11.3), changing only by Rama's
  later decision recorded in the Decision Register (D-13); Status: "Treatment: OPEN QUESTION (Rama chose T3 on 08-Dec-2026). New-system
  input: AGREED in part (ChatGPT's future-system suggestions, accepted by Rama as a Phase 2 input); OPEN QUESTION in part (their design
  details, left for Phase 2). Not a V2 design decision."; Resolution: the suggestions quoted verbatim (section 4), then Rama's words.
- Audit Findings Register, A09 section, "A09 treatment decisions": a batch 7 paragraph (Rama's words; no history question; the batch-1
  entries OPEN; GA-02, GA-07 and GA-08 untreated) and one entry per group with Rama's choice (T3, OPEN), its Open Issues entry, the
  earlier items unchanged and the suggestions quoted verbatim. The 5 GA ISSUE rows: "Raised with Rama" adds "08-Dec-2026, A09 issue
  discussion batch 7 (treatment decision, group GA-x); read-back confirmed by Rama on 08-Dec-2026" (GA-01, GA-05 and GA-06 keep their
  batch-1 text, "; treatment not yet raised" removed; GA-03 and GA-04 replace "Not yet raised (A09's issue discussion continues)");
  "Treatment" becomes "A09 batch 7, group GA-x, T3: treatment OPEN (Open Issues Register A09-6x)"; "Status" stays "OPEN QUESTION". The
  2 remaining pending ISSUE rows (XC-01, XC-02): "Treatment" becomes exactly "pending (step 8, batch 8)"; nothing else in them changes.
  The batch-1 to batch-6 rows and the 19 UNKNOWN / NOT ESTABLISHED rows: unchanged. The "How this section is built" clause adds batch
  7. Revision note: fifty-fifth version.
- Topic Completion Register, entry A09: "Issues raised with Rama" adds batch 7 (5 GA treatments OPEN, A09-62 to A09-64) and "Batch 8
  remains (2 ISSUE findings pending)"; "Open issues" reads A09-01 to A09-64; the AUDIT field's closing sentence becomes "(batches 1 to
  7 recorded)"; A09 stays IN PROGRESS. Revision note: hundred-and-ninth version. Open Issues Register revision note: sixty-first
  version.

4. THE THREE ACCEPTED SETS OF SUGGESTIONS (ChatGPT's wording under "CHATGPT'S FUTURE-SYSTEM SUGGESTIONS" in its batch 7 plain-English
  decision guide, the one Rama answered on; verbatim, from "Consider during Phase 2:" to the closing note of each set, its line breaks
  joined into running text; Phase 2 consideration inputs only)
{w('- GA-A (decision guide, Q1): "'+S[0]+'"')}
{w('- GA-B (decision guide, Q2): "'+S[1]+'"')}
{w('- GA-C (decision guide, Q3): "'+S[2]+'"')}
Note: ChatGPT's review of the draft also carried shorter "Future-system considerations" in different words; they are not recorded,
  because Rama answered on the plain-English decision guide (as in batches 3, 5 and 6).

5. YOUR CONFIRMATION
Reply "Confirmed as written", or name what to change. Nothing is edited, committed or pushed before that.
"""
open(sys.argv[3],'w').write(out)
