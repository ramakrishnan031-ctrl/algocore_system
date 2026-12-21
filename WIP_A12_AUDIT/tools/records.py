"""Parse ISSUE/UNKNOWN record blocks of the A12 AUDIT part drafts."""
import re, sys, json
FIELDS = ["Area and flow", "Issue category", "Intended behaviour and source", "Actual code path",
          "Actual behaviour and effective value", "Evidence", "Result and classification",
          "Severity or impact", "Owner", "Cross-reference", "Rama"]
def parse(paths):
    recs = []
    for p in paths:
        cur = None
        for line in open(p, encoding="utf-8"):
            m = re.match(r"^##### ([A-Z]{2}-\d\d) — (.*)$", line.rstrip("\n"))
            if m:
                cur = {"id": m.group(1), "title": m.group(2), "file": p, "fields": {}}
                recs.append(cur); continue
            if line.startswith("### ") or line.startswith("## "):
                cur = None; continue
            if cur is not None:
                f = re.match(r"^- \*\*([^*]+):\*\* (.*)$", line.rstrip("\n"))
                if f:
                    cur["fields"][f.group(1)] = f.group(2)
    return recs
if __name__ == "__main__":
    recs = parse(sys.argv[1:])
    for r in recs:
        missing = [f for f in FIELDS if f not in r["fields"]]
        print(r["id"], "missing:" if missing else "ok", ",".join(missing) if missing else "",
              "|", r["fields"].get("Actual code path", "")[:70])
    print("records", len(recs))
