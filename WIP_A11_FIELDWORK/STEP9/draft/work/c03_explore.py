"""C03 exploration aid: for every record block, the KNOWN DEFECT wording of its 'Result and classification' field
(kept draft wording removed) and the severity words of its 'Severity or impact' field. Writes raw/C03_explore.txt.
Not a count source; the counts are made by work/c03_severity.py."""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

out = lib.Out("C03_explore.txt")
for r in lib.parse_audit_records():
    rf = r["fields"].get("Result and classification")
    t = lib.strip_draft(rf[1]) if rf else ""
    kd = []
    for m in re.finditer(r"[^.;]*(KNOWN DEFECT|[Nn]ot considered|considered|contested)[^.;]*", t):
        kd.append(m.group(0).strip()[:160])
    sv = r["fields"].get("Severity or impact")
    s = lib.strip_draft(sv[1]) if sv else ""
    words = re.findall(r"[^.;:]{0,30}\b(?:latent|Latent|minor|Minor)\b[^.;:]{0,30}", s)
    out.w(r["id"], r["result"], "|| KD:", " ## ".join(kd[:4]) or "-", "|| SEV:", " ## ".join(w.strip() for w in words) or "-")
out.close()
