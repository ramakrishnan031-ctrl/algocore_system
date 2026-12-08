import re, textwrap, sys
g=open(sys.argv[1]).read()
blocks=re.findall(r"CHATGPT'S FUTURE-SYSTEM SUGGESTION FOR XC-[AB]\n\(Separate from T1/T2/T3\)\n\n(.*?)\n\nYOUR RESPONSE TO CHATGPT'S XC-[AB] SUGGESTION",g,re.S)
assert len(blocks)==2
def join(b): return ' '.join(x.strip() for x in b.split('\n') if x.strip())
S=[join(b) for b in blocks]
r=open(sys.argv[2]).read()
lim=join(re.search(r'3\. IMPORTANT LIMITS ON THESE ACCEPTANCES\n\n(.*?)\n\n4\. EXPECTED',r,re.S).group(1))
def w(t,ind='  '): return '\n'.join(textwrap.wrap(t,136,subsequent_indent=ind,break_on_hyphens=False,break_long_words=False))
out=f"""A09 — STEP 8, BATCH 8 (PART XC): READ-BACK OF WHAT WILL BE RECORDED (FOR RAMA'S CONFIRMATION)
Date: 08-Dec-2026, 16:58 IST. Prepared by Claude from Rama's reply of 08-Dec-2026 and ChatGPT's batch 8 plain-English decision guide of
08-Dec-2026 (the batch 8 draft, Revision 1, and the answer sheet: ChatGPT PASS). Nothing is written to any register until Rama confirms.

1. RAMA'S FOUR DECISIONS (recorded literally)
| Group | Finding | Treatment | Future-system suggestion |
|---|---|---|---|
| XC-A — A deleted strategy-file line silently takes the code's default | XC-01 | T3 — OPEN | ACCEPT, without amendment: a Phase 2 consideration input only |
| XC-B — The legacy architecture document's account of A09's components | XC-02 | T3 — OPEN | ACCEPT, without amendment: a Phase 2 consideration input only |
- In Rama's words: "There are no exceptions or qualifications to these two answers."

2. TWO THINGS KEPT APART
(a) Treatment: OPEN (T3) for both findings; neither is AGREED.
{w('(b) Future-system input: ChatGPT'+"'"+'s two complete suggestions (section 4, verbatim) accepted as Phase 2 consideration inputs only. Rama'+"'"+'s limits, quoted in each record (his section 3, its bullet points joined into running text): "'+lim+'"')}
Unchanged: XC-03 (UNKNOWN / NOT ESTABLISHED, no treatment); every MATCH and latent component of XC-01 and XC-02, and XC-01 part (2),
  which records no A09-side finding; XC-01's KNOWN DEFECT test (none given on either reading); A02-02 (history OPEN, not re-asked);
  the A09 entries A09-01 to A09-64 and their statuses; every earlier topic's record, treatment and Open Issues entry (A02 T-08, L-04,
  L-11, K-08, A07 XS-08, A06 XA-03 included); the AUDIT's results, classifications, severity words, latent labels, evidence and counts
  (99 A09 register entries: 80 ISSUE, 19 UNKNOWN / NOT ESTABLISHED).

3. PROPOSED RECORDING (written only after your confirmation; then the exact register diff goes to ChatGPT and to you for one approval)
- Open Issues Register: checked at 3ab778c: the last A09 entry is A09-64, and no existing entry records a treatment question for XC-01
  or XC-02 (A02-02 is A02's history question), so two new entries, one per group, no duplicate:
    A09-65 — group XC-A (XC-01)
    A09-66 — group XC-B (XC-02)
  Each with the same fields as A09-62 to A09-64: the treatment question; the AUDIT record (section 11.3) and a short evidence summary
  with the earlier items; impact; owner (Rama decides; Claude records); raised 08-Dec-2026, batch 8, read-back confirmed; next action:
  the treatment stays OPEN into the RECONCILED TOPIC RECORD (Document 05, sections 8, 11.2 and 11.3), changing only by Rama's later
  decision recorded in the Decision Register (D-13); Status: "Treatment: OPEN QUESTION (Rama chose T3 on 08-Dec-2026). New-system input:
  AGREED in part (ChatGPT's future-system suggestion, accepted by Rama as a Phase 2 consideration input); OPEN QUESTION in part (its
  design details, left for Phase 2). Not a V2 design decision."; Resolution: the suggestion quoted verbatim (section 4), then Rama's
  limits. Revision note: sixty-second version.
- Audit Findings Register, A09 section, "A09 treatment decisions": a batch 8 paragraph (Rama's words and limits; no history question;
  A02-02 OPEN; XC-03 untreated) and one entry per group with Rama's choice (T3, OPEN), its Open Issues entry, the earlier items
  unchanged and the suggestion quoted verbatim. The XC-01 and XC-02 rows: "Raised with Rama" replaces "Not yet raised (A09's issue
  discussion continues)" with "08-Dec-2026, A09 issue discussion batch 8 (treatment decision, group XC-x); read-back confirmed by Rama
  on 08-Dec-2026"; "Treatment" becomes "A09 batch 8, group XC-x, T3: treatment OPEN (Open Issues Register A09-6x)"; "Status" stays
  "OPEN QUESTION". No pending treatment cell remains. "How this section is built" adds batch 8. Revision note: fifty-sixth version.
- Topic Completion Register, entry A09: "Issues raised with Rama": "Batch 8 remains (2 ISSUE findings pending)." becomes the batch 8
  sentence (both XC treatments OPEN, A09-65 and A09-66, suggestions accepted as Phase 2 consideration inputs, read-back confirmed by Rama
  on 08-Dec-2026) and "All eight batches recorded: the treatment of every A09 ISSUE finding has been raised with Rama."; "Open issues"
  reads A09-01 to A09-66; the AUDIT field's closing sentence becomes "(batches 1 to 8 recorded)"; A09 stays IN PROGRESS; the RECONCILED
  TOPIC RECORD stays not started. Revision note: hundred-and-tenth version.
- POINT FOR YOUR CONFIRMATION: your reply asks the Topic Completion Register to show the read-back as "pending confirmation until Rama
  confirms it". No register is edited before you confirm, so when the entry is written your confirmation will already exist: it will
  record the read-back as confirmed, as batches 1 to 7 did, and no "pending" state will be written. If you want something else, say so
  with your confirmation.

4. THE TWO ACCEPTED SUGGESTIONS (ChatGPT's wording under "CHATGPT'S FUTURE-SYSTEM SUGGESTION FOR XC-A" and "... FOR XC-B" in its batch
  8 plain-English decision guide, the one Rama answered on; verbatim and complete, from "My recommendation is" to the closing note,
  line breaks joined into running text; Phase 2 consideration inputs only)
{w('- XC-A (decision guide, question 1): "'+S[0]+'"')}
{w('- XC-B (decision guide, question 2): "'+S[1]+'"')}
Note: ChatGPT's earlier review guide carried shorter considerations in different words (its section 5); they are not recorded, because
  Rama answered on the plain-English decision guide (as in batches 3 and 5 to 7).

5. YOUR CONFIRMATION
Reply "Confirmed as written", or name what to change. Nothing is edited, committed or pushed before that.
"""
open(sys.argv[3],'w').write(out)
