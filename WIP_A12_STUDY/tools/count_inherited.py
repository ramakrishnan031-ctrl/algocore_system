import re, sys, glob, os
root = sys.argv[1]
tw = os.path.join(root, "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION")
total = 0
for f in sorted(glob.glob(os.path.join(tw, "A*/A*_RECONCILED_TOPIC_RECORD_*.md"))):
    t = os.path.basename(f)[:3]
    if t == "A11":
        continue
    for line in open(f, encoding="utf-8"):
        if line.startswith("| A12 |"):
            cell = line.split("|")[2]
            # expand "RT-07 to RT-09"
            items = []
            for part in re.split(r"[,;]", cell):
                p = part.strip()
                if not p:
                    continue
                m = re.match(r"^([A-Z]+)-(\d+) to \1-(\d+)$", p)
                if m:
                    for n in range(int(m.group(2)), int(m.group(3)) + 1):
                        items.append(f"{m.group(1)}-{n:02d}")
                    continue
                m = re.match(r"^[A-Z]{2} \((.*)$", p)  # A10 style "AE (AE-36"
                if m:
                    p = m.group(1)
                p = p.rstrip(")").strip()
                items.append(p)
            print(f"{t}: {len(items)} :: {' | '.join(items)}")
            total += len(items)
print("TOTAL A01-A10 owner-row items:", total)
