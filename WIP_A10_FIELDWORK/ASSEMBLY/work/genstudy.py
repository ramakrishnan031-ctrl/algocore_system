import re, glob, os
E = "/home/claude/a10_fieldwork/ASSEMBLY/evidence/"
S = "/home/claude/a10_fieldwork/ASSEMBLY/work/study/"
files = [("A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md", "P1: entry routes, construction, place() before submission", "P1-S001 to P1-S131 (131) + P1-M01 to P1-M07 (7) = 138"),
         ("A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md", "P2: protocols, engines, submission, failure handling, OrderManager writes", "P2-S001 to P2-S144 (144) + P2-M01 to P2-M07 (7) = 151"),
         ("A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md", "P3 and the carve-out addendum (section 14): fill map, handlers, B1, handoff, carve-out facts", "P3-S001 to P3-S134 (134) + P3-M01 to P3-M06 (6); P3A-S001 to P3A-S021 (21) + P3A-M01 (1) = 162"),
         ("A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md", "P5 sections 1-5 and 7-9: A11/A12 pointers, configuration, concurrency, restart, leads, intent sources", "P5-S001 to P5-S053 and P5-S058 to P5-S092 (88) + P5-M01 to P5-M07 (7) = 95"),
         ("A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md", "P5 section 6: the 140-item map; the eleven D-49 items; 26 + 8 Open Issues Register entries", "P5-S054 to P5-S057 (4)"),
         ("A10_SOURCE_FILE_INVENTORY_2026-12-09.md", "the 88 legacy files cited, with line counts at the baseline", "INV-S01 to INV-S04 (4)")]
s13 = ["## 13. Evidence index", "",
       "The six evidence files, in `evidence/` of the topic folder `A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS` (D-25, D-28). SHA-256: to be computed at commit.", "",
       "| File | Content | Statements | Lines | SHA-256 |", "|---|---|---|---|---|"]
for f, c, n in files:
    lines = open(E + f).read().count("\n")
    s13.append(f"| `{f}` | {c} | {n} | {lines} | to be computed at commit |")
s13 += ["", "Statement totals: 522 draft statements (P1 131, P2 144, P3 134, P3A 21, P5 92) and 28 items added at check (P1 7, P2 7, P3 6, P3A 1, P5 7): 550. Of the 522, 33 are carried in corrected form and 1 (P5-S090) is marked superseded by D-49.", ""]
open(S + "s13.md", "w").write("\n".join(s13))
order = ["s00_header.md", "s01_02.md", "s03.md", "s04.md", "s05.md", "s06_08.md", "s09_10.md", "s11_12.md", "s13.md"]
txt = "\n".join(open(S + o).read().rstrip("\n") + "\n" for o in order)
open("/home/claude/a10_fieldwork/ASSEMBLY/A10_STUDY_2026-12-09.md", "w").write(txt)
# verification: every cited ID exists
ev = "".join(open(p).read() for p in glob.glob(E + "*.md"))
defined = set(re.findall(r'^(?:- |  > - |> )?(?:\*\*)?(P[0-9]A?-[SM]\d{2,3}|INV-S\d{2})\b', ev, re.M))
defined |= set(re.findall(r'^(P[0-9]A?-[SM]\d{2,3}) ', ev, re.M))
defined |= set(re.findall(r'^- \*\*(INV-S\d{2})\*\*', ev, re.M))
cited = set(re.findall(r'\b(P[0-9]A?-[SM]\d{2,3}|INV-S\d{2})\b', txt))
# expand ranges "P1-S072 to P1-S074"
print("STUDY lines", txt.count("\n"), "cited IDs", len(cited), "defined IDs", len(defined))
print("cited but not defined:", sorted(cited - defined))
