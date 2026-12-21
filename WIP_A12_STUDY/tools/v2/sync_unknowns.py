"""Replace STUDY section 14 with the UNKNOWN items copied verbatim from the evidence files, and report differences.
Usage: python3 -I -B sync_unknowns.py <topic folder> [--write]"""
import sys, re, os
folder = sys.argv[1]; write = "--write" in sys.argv
ev = os.path.join(folder, "evidence")
order = ["A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md", "A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md",
         "A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md", "A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md"]
items = []
for f in order:
    for line in open(os.path.join(ev, f), encoding="utf-8"):
        if re.match(r"^- (EM|RC|SN|HO)-U\d\d: ", line):
            items.append(line.rstrip("\n"))
sp = os.path.join(folder, "A12_STUDY_2026-12-21.md")
text = open(sp, encoding="utf-8").read()
m = re.search(r"(## 14\. UNKNOWN / NOT ESTABLISHED \(consolidated\)\n\n)(.*?)(\n\n## 15\.)", text, re.S)
current = m.group(2).split("\n")
print(f"EVIDENCE U ITEMS {len(items)}; STUDY SECTION 14 LINES {len(current)}; IDENTICAL {sum(1 for c in current if c in items)}")
if write:
    text = text[:m.start(2)] + "\n".join(items) + text[m.end(2):]
    open(sp, "w", encoding="utf-8").write(text)
    print("SECTION 14 WRITTEN")
