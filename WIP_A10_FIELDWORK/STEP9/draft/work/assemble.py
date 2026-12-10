import os
W="/home/claude/a10_fieldwork/STEP9/draft/work/"
OUT="/home/claude/a10_fieldwork/STEP9/draft/A10_RECONCILED_TOPIC_RECORD_2026-12-10.md"
parts=[("sec_header.md","# A10 — RECONCILED TOPIC RECORD\n\n## 1. How to read this record\nSTATUS: IN PROGRESS\n\n## 2. Scope and coverage\nSTATUS: IN PROGRESS\n"),
("sec_A.md","## Part A — Study findings (reconciled)\n\n## 3. A10 in brief\nSTATUS: IN PROGRESS\n\n## 4. Key study facts by area\nSTATUS: IN PROGRESS\n\n## 5. Cross-topic boundaries\nSTATUS: IN PROGRESS\n\n## 6. Refinements that the AUDIT made to the STUDY\nSTATUS: IN PROGRESS\n\n## 7. The existing technical records (Document 08, section 9)\nSTATUS: IN PROGRESS\n\n## 8. What the study could not establish\nSTATUS: IN PROGRESS\n"),
("sec_B1.md","## Part B — Audit conclusions\n\n## 9. Method and totals\nSTATUS: IN PROGRESS\n\n## 10. KNOWN DEFECTs\nSTATUS: IN PROGRESS\n"),
("sec_B2.md","## 11. The ISSUEs, by part\nSTATUS: IN PROGRESS\n\n## 12. UNKNOWN / NOT ESTABLISHED items\nSTATUS: IN PROGRESS\n"),
("sec_B3.md","## 13. Intent-source conflicts\nSTATUS: IN PROGRESS\n\n## 14. The STUDY's draft questions and the AUDIT's questions\nSTATUS: IN PROGRESS\n\n## 15. Cross-topic handoffs\nSTATUS: IN PROGRESS\n"),
("sec_C.md","## Part C — Rama's decisions\n\n## 16. How the decisions were made\nSTATUS: IN PROGRESS\n\n## 17. Rama's statements about the legacy system\nSTATUS: IN PROGRESS\n\n## 18. Treatments and accepted considerations (Phase 2 input only)\nSTATUS: IN PROGRESS\n"),
("sec_D.md","## Part D — Unresolved OPEN items\n\n## 19. Intent questions and KNOWN DEFECT readings OPEN\nSTATUS: IN PROGRESS\n\n## 20. Treatments OPEN\nSTATUS: IN PROGRESS\n\n## 21. UNKNOWN / NOT ESTABLISHED items carried forward\nSTATUS: IN PROGRESS\n\n## 22. Points carried forward\nSTATUS: IN PROGRESS\n\n## 23. Closure position\nSTATUS: IN PROGRESS\n\n## 24. Evidence index\nSTATUS: IN PROGRESS\n")]
out=[]
for f,ph in parts:
    p=W+f
    out.append(open(p).read().rstrip("\n")+"\n" if os.path.exists(p) else ph)
open(OUT,"w").write("\n".join(out))
print("written", OUT, sum(1 for _ in open(OUT)), "lines")
