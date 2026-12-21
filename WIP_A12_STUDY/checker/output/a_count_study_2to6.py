"""Helper A scratch: count sentences and table rows in STUDY sections 2 to 6.

Read-only. Usage: python3 -I -B a_count_study_2to6.py <study.md>
A sentence is a run of text ending in '.', split where '. ' is followed by an
upper-case letter, a backtick or '(' (abbreviations like 'L1' are not split).
Table rows exclude the header row and the '|---|' separator.
"""
import re
import sys


def main(path):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    start = end = None
    for i, line in enumerate(lines):
        if line.startswith("## 2. "):
            start = i
        if line.startswith("## 7. "):
            end = i
            break
    section = None
    counts = {}
    header_seen = {}
    for line in lines[start:end]:
        m = re.match(r"^### (\d+\.\d+) ", line)
        if m:
            section = m.group(1)
            counts.setdefault(section, [0, 0])
            header_seen[section] = False
            continue
        if section is None or not line.strip() or line.startswith("## "):
            continue
        if line.startswith("|"):
            if set(line.replace("|", "").strip()) <= set("-: "):
                continue
            if not header_seen[section]:
                header_seen[section] = True
                continue
            counts[section][1] += 1
            continue
        text = line.lstrip("- ").strip()
        parts = re.split(r"(?<=\.)\s+(?=[A-Z`(])", text)
        counts[section][0] += len([p for p in parts if p.strip()])
    tot_s = tot_r = 0
    for sec in sorted(counts, key=lambda s: [int(x) for x in s.split(".")]):
        s, r = counts[sec]
        tot_s += s
        tot_r += r
        print(f"{sec}\tsentences={s}\ttable_rows={r}")
    print(f"TOTAL\tsentences={tot_s}\ttable_rows={tot_r}")


if __name__ == "__main__":
    main(sys.argv[1])
