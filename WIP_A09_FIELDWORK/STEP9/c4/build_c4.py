"""C4 (A09 closure) builder. Working file; never committed (D-17)."""
P='/home/claude/algocore_prep/doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/TOPIC_COMPLETION_REGISTER_2026-11-04.md'
t=open(P,encoding='utf-8').read()
def once(t,o,n):
    assert t.count(o)==1,(o[:90],t.count(o)); return t.replace(o,n)
i=t.index('## A09 — Entry price'); e=t.index('## Topics not yet opened',i); a=t[i:e]
a=once(a,"| Status | APPROVED BY RAMA, on 2026-12-08 (Decision Register, D-47),",
  "| Status | CLOSED, on 2026-12-08, with its 66 Open Issues Register entries (A09-01 to A09-66) and its 19 UNKNOWN / NOT ESTABLISHED items still visible and carried forward (Document 05, sections 11.2 and 11.3; D-24); closing resolves none of them: ChatGPT verified the approval commit `3d46edb` the same day (PASS). APPROVED BY RAMA earlier on 2026-12-08 (Decision Register, D-47),")
a=once(a,"given on 08-Dec-2026; A09 closes once ChatGPT has verified the approval commit. UNDER REVIEW earlier on 2026-12-08:",
  "given on 08-Dec-2026; A09 was to close once ChatGPT had verified the approval commit. UNDER REVIEW earlier on 2026-12-08:")
a=once(a,"The approved topic document is `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md` in that folder; published with the approval commit, to be verified by ChatGPT (Document 07, section 6.3). |",
  "The approved topic document is `A09_RECONCILED_TOPIC_RECORD_2026-12-08.md` in that folder; approved and published at commit `3d46edb5389e14d64cfd9e8aa9cac91f1c48a464`, verified by ChatGPT on 08-Dec-2026 (Document 07, section 6.3). |")
a=once(a,"| Closure date | Not closed. |",
  "| Closure date | 2026-12-08: closed with open issues under Document 05, section 11.2 (D-24), after ChatGPT verified the approval commit (Document 04, section 11). The 66 Open Issues Register entries (A09-01 to A09-66), including the 15 contested KNOWN DEFECT readings kept OPEN with no KNOWN DEFECT given (A09-01 to A09-12, A09-19 and A09-22; FL-13 and FL-15 following A08-01) and the 30 treatment entries left OPEN by T3 (A09-37 to A09-66), the 19 UNKNOWN / NOT ESTABLISHED items and the RECONCILED TOPIC RECORD's Part D stay visible and are carried forward to the topics they name and to Phase 2; closing resolves none of them. |")
t=t[:i]+a+t[e:]
t=once(t,"A09 closes once ChatGPT has verified the approval commit. No other entry or topic changed.",
  "A09 closes once ChatGPT has verified the approval commit. No other entry or topic changed. Hundred-and-thirteenth version, 2026-12-08: A09 CLOSED on 08-Dec-2026, with its 66 open entries and 19 UNKNOWN / NOT ESTABLISHED items carried forward (Document 05, sections 11.2 and 11.3; D-24), after ChatGPT verified the approval commit `3d46edb`; the Status, Publication reference and Closure date recorded, and one closing phrase put in the past tense; closing resolves no open item. A10 is not opened (D-23). No other entry or topic changed.")
open(P,'w',encoding='utf-8').write(t); print('C4 built')
