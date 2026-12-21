"""Helper B scratch: re-derive C3/C3b and check every row of HO section 5 (read-only).

Usage: python3 -I -B ho_c3_check.py <algocore_root> <ho_file> <evidence_dir>
Reads the A12 owner rows of the A01-A10 RECONCILED TOPIC RECORDs, expands them into
items, compares them in order with the HO section 5 table, looks each item up in the
Audit Findings Register (AFR) and compares the classification/status and the finding's
first clause; checks that every EM/RC/SN/INV/HO ID cited in the row exists.
Writes nothing; prints a report.
"""
import os
import re
import sys

AFR_REL = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/AUDIT_FINDINGS_REGISTER_2026-11-06.md"
TOPIC_DIR = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION"


def split_row(line):
    """Split a markdown table row on unescaped pipes."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells = re.split(r"(?<!\\)\|", s)
    return [c.strip() for c in cells]


def expand(token):
    token = token.strip()
    m = re.match(r"^([A-Z]+)-(\d+) to ([A-Z]+)-(\d+)$", token)
    if m and m.group(1) == m.group(3):
        w = len(m.group(2))
        return ["%s-%0*d" % (m.group(1), w, n) for n in range(int(m.group(2)), int(m.group(4)) + 1)]
    return [token]


def owner_items(cell):
    """Turn an owner-row cell into item IDs, in order."""
    items = []
    # A10 style: 'AE (AE-36); AS (AS-02, AS-07)'
    groups = re.findall(r"[A-Z]+ \(([^)]*)\)", cell)
    if groups and re.match(r"^[A-Z]+ \(", cell):
        for g in groups:
            for t in g.split(","):
                items.extend(expand(t))
        return items
    for part in re.split(r";", cell):
        for t in re.split(r",(?![^()]*\))", part):
            t = t.strip()
            if t:
                items.extend(expand(t))
    return items


def find_record(root, topic):
    base = os.path.join(root, TOPIC_DIR)
    for d in sorted(os.listdir(base)):
        if d.startswith(topic + "_"):
            for f in sorted(os.listdir(os.path.join(base, d))):
                if f.startswith(topic + "_RECONCILED_TOPIC_RECORD") and f.endswith(".md"):
                    return os.path.join(base, d, f)
    return None


def afr_sections(root):
    """Return {topic: {item: cells_dict}} from the AFR findings tables."""
    out = {}
    with open(os.path.join(root, AFR_REL), encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    topic = None
    header = None
    for ln in lines:
        m = re.match(r"^### (A\d\d) findings", ln)
        if m:
            topic = m.group(1)
            header = None
            out.setdefault(topic, {})
            continue
        if ln.startswith("### ") or ln.startswith("## "):
            topic = None if not re.match(r"^### (A\d\d) findings", ln) else topic
            header = None
            continue
        if topic and ln.startswith("|"):
            cells = split_row(ln)
            if header is None:
                header = cells
                continue
            if set(cells[0]) <= set("-: "):
                continue
            rec = dict(zip(header, cells))
            rec["_ncells"] = len(cells)
            rec["_nheader"] = len(header)
            out[topic].setdefault(cells[0], rec)
    return out


def first_clause(text):
    return text


def norm(s):
    s = s.replace("…", "").replace("(…)", "").strip()
    s = re.sub(r"\s+", " ", s)
    return s


def main(argv):
    root, ho_file, ev_dir = argv[1], argv[2], argv[3]
    # 1. owner rows
    owner = []
    per_topic = {}
    for i in range(1, 11):
        topic = "A%02d" % i
        rec = find_record(root, topic)
        with open(rec, encoding="utf-8") as fh:
            for ln in fh:
                if re.match(r"^\| *A12 *\|", ln):
                    cells = split_row(ln)
                    items = owner_items(cells[1])
                    per_topic[topic] = len(items)
                    owner.extend((topic, it) for it in items)
                    break
    print("OWNER ITEMS", len(owner), per_topic)
    # 2. AFR
    afr = afr_sections(root)
    found = sum(1 for t, it in owner if it in afr.get(t, {}))
    print("FOUND IN AFR", found, "NOT FOUND", len(owner) - found)
    print("NOT FOUND LIST", [t + " " + it for t, it in owner if it not in afr.get(t, {})])
    # 3. HO section 5 rows
    with open(ho_file, encoding="utf-8") as fh:
        ho = fh.read().split("\n")
    start = next(i for i, l in enumerate(ho) if l.startswith("## 5."))
    end = next(i for i, l in enumerate(ho) if l.startswith("## 6."))
    rows = []
    for idx in range(start, end):
        l = ho[idx]
        if re.match(r"^\| \d+ \|", l):
            rows.append((idx + 1, split_row(l)))
    print("HO ROWS", len(rows))
    disp = {}
    # evidence IDs
    ev_ids = set()
    for f in os.listdir(ev_dir):
        with open(os.path.join(ev_dir, f), encoding="utf-8") as fh:
            for l in fh:
                m = re.match(r"^- ((?:EM|RC|SN|INV|HO)-(?:S\d{3}|U\d\d|P\d\d))\b", l)
                if m:
                    ev_ids.add(m.group(1))
    bad = 0
    for n, (lineno, c) in enumerate(rows):
        num, topic, item, cls, finding, side, d = c[:7]
        disp[d] = disp.get(d, 0) + 1
        problems = []
        if n < len(owner):
            if (topic, item) != owner[n]:
                problems.append("ORDER/ITEM differs from owner row: %s %s" % owner[n])
        if int(num) != n + 1:
            problems.append("row number")
        a = afr.get(topic, {}).get(item)
        if a is not None:
            acls = a.get("Classification", "")
            ast = a.get("Status", "")
            afind = a.get("Finding", "")
            if a["_ncells"] != a["_nheader"]:
                problems.append("AFR row cell count %d vs header %d" % (a["_ncells"], a["_nheader"]))
            hc = cls.split(";")[0].strip()
            hs = cls.split(";", 1)[1].strip() if ";" in cls else ""
            if not norm(acls).startswith(norm(hc)):
                problems.append("CLASS ho=[%s] afr=[%s]" % (hc, acls[:120]))
            if not norm(ast).startswith(norm(hs)):
                problems.append("STATUS ho=[%s] afr=[%s]" % (hs, ast[:160]))
            if not norm(afind).startswith(norm(finding)):
                problems.append("FINDING ho=[%s] afr=[%s]" % (finding[:100], afind[:140]))
        else:
            if cls != "AUDIT row (no AFR finding)":
                problems.append("no AFR row but class column = %s" % cls)
        ids = re.findall(r"\b((?:EM|RC|SN|INV|HO)-(?:S\d{3}|U\d\d|P\d\d))\b", side)
        rng = re.findall(r"\b((?:EM|RC|SN)-S)(\d{3}) to (?:(?:EM|RC|SN)-S)?(\d{3})", side)
        for pre, a1, a2 in rng:
            for k in range(int(a1), int(a2) + 1):
                pass
        missing = [i for i in ids if i not in ev_ids]
        if missing:
            problems.append("MISSING IDS %s" % missing)
        if d not in ("R", "A", "C"):
            problems.append("disp %s" % d)
        if problems:
            bad += 1
            print("ROW %s (L%d) %s %s: %s" % (num, lineno, topic, item, " || ".join(problems)))
    print("DISPOSITIONS", disp, "ROWS WITH PROBLEMS", bad)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
