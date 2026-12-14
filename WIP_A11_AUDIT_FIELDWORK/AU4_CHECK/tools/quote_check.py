"""AU4 checker helper: checks the draft's section 2.3 quotes (owner, classification, status and
treatment) against EV-HO at algocore_system 5537631. Reads the draft (argv[1]) and EV-HO through
`git show` (read-only). Writes nothing; prints one line per item. Reads no legacy file."""
import re
import subprocess
import sys

EVHO = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
        "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md")


def norm(s):
    s = s.replace("\\|", "|").replace("`", "")
    return re.sub(r"\s+", " ", s).strip()


def main():
    draft = open(sys.argv[1], encoding="utf-8").read().splitlines()
    ev = subprocess.run(["git", "-C", "/home/user/algocore_system", "show", "5537631:" + EVHO],
                        capture_output=True, text=True, check=True).stdout.splitlines()
    # section map: heading key -> text
    sections = {}
    cur = None
    buf = []
    for line in ev:
        if line.startswith("### ") or line.startswith("## "):
            if cur:
                sections[cur] = "\n".join(buf)
            cur = line[4:] if line.startswith("### ") else None
            buf = [line]
        elif cur:
            buf.append(line)
    if cur:
        sections[cur] = "\n".join(buf)

    # draft section 2.3 rows
    start = next(i for i, l in enumerate(draft) if l.startswith("### 2.3 "))
    end = next(i for i, l in enumerate(draft) if l.startswith("### 2.4 "))
    for l in draft[start:end]:
        if not l.startswith("| ") or l.startswith("| Item") or l.startswith("|---"):
            continue
        cols = [c.strip() for c in re.split(r"(?<!\\)\|", l)[1:-1]]
        if len(cols) < 3:
            continue
        item = cols[0]
        m = re.search(r"\b(L1-\d{3}|L2-\d{2}|R-\d{2})\b", item)
        if m:
            key = m.group(1)
            sec = next((v for k, v in sections.items() if k.startswith(key + " ")), None)
        else:
            m2 = re.search(r"(A0\d [A-Z]{2}-\d{2})", item)
            key = m2.group(1) if m2 else item
            sec = next((v for k, v in sections.items() if k.startswith(key)), None)
        if sec is None:
            print(f"{item[:40]:40s} | EV-HO SECTION NOT FOUND")
            continue
        nsec = norm(sec)
        raw = cols[2]
        raw = raw.replace("Owner text: ", "")
        segs = [s.strip() for s in re.split(r'";\s*"', raw)]
        fails = []
        for s in segs:
            s = s.strip().strip('"').strip()
            ns = norm(s)
            ok = ns in nsec
            if not ok and ns.endswith("…"):
                ok = ns[:-1].rstrip() in nsec
            if not ok:
                # try each piece split on " | " (the draft joins status and treatment with an escaped pipe)
                pieces = [p.strip() for p in ns.split(" | ")]
                ok = all((p in nsec) or (p.endswith("…") and p[:-1].rstrip() in nsec) for p in pieces)
            if not ok:
                fails.append(ns[:90])
        print(f"{item[:40]:40s} | {key:14s} | segments {len(segs)} | " + ("ALL FOUND" if not fails else "NOT FOUND: " + " || ".join(fails)))


if __name__ == "__main__":
    main()
