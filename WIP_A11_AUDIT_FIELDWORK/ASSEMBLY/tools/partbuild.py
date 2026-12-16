"""Make one part section of the AUDIT by script (steps A to D of the assembly brief, section 3).
Usage: python3 -I -B partbuild.py AU<k>
(A) applies ASSEMBLY/tools/ops/AU<k>.jsonl to the ORIGINAL pinned draft (each 'old' exactly once in sections 1-9; no
overlaps; stop otherwise); (B) maps every local intent-source ID by the table of the intent-sources file, section 6
(retired IDs left as written; an unmapped ID stops the run); (C) keeps '## 1' to the line before '## 10' and renumbers the
headings; (D) writes ASSEMBLY/tools/out/AU<k>.md and replaces section n of the AUDIT with it.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

AUDIT = os.path.join(C.ASM, "A11_AUDIT_2026-12-16.md")
ISFILE = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")
LOCAL_RX = re.compile(r"\bAU[1-7]C?-IS-\d{3}\b")


def die(msg):
    print("ERROR: " + msg)
    sys.exit(1)


def load_map():
    txt = C.read(ISFILE)
    m = re.search(r"^## 6\. .*$", txt, re.M)
    if not m:
        die("section 6 of the intent-sources file not found")
    mp = {}
    for ln in txt[m.end():].split("\n"):
        mm = re.match(r"^\| (AU[1-7]C?-IS-\d{3}) \| (IS-\d{3}|retired) \|", ln)
        if mm:
            if mm.group(1) in mp:
                die("local ID twice in the mapping table: " + mm.group(1))
            mp[mm.group(1)] = mm.group(2)
    return mp


def apply_ops(part, text):
    rs, re_ = C.region(text)
    body = text[rs:re_]
    ops = C.load_jsonl(os.path.join(C.TOOLS, "ops", part + ".jsonl"))
    spans = []
    for op in ops:
        if body.count(op["old"]) != 1:
            die("%s: old does not occur exactly once" % op["op_id"])
        s = rs + body.index(op["old"])
        spans.append((s, s + len(op["old"]), op))
    spans.sort(key=lambda x: x[0])
    for a, b in zip(spans, spans[1:]):
        if b[0] < a[1]:
            die("overlap: %s and %s" % (a[2]["op_id"], b[2]["op_id"]))
    out, last = [], 0
    for s, e, op in spans:
        out.append(text[last:s])
        out.append(op["new"])
        last = e
    out.append(text[last:])
    return "".join(out), len(ops)


def renumber(lines, n):
    res = []
    for ln in lines:
        m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)\.? (.*)$", ln)
        if m:
            res.append("#" + m.group(1) + " %d.%s %s" % (n, m.group(2), m.group(3)))
            continue
        m = re.match(r"^(#{2,4}) (\D.*)$", ln)
        if m:
            res.append("#" + ln)
            continue
        res.append(ln)
    return res


def main():
    part = sys.argv[1]
    n = C.SECTION_NO[part]
    text = C.draft_text(part)
    newtext, nops = apply_ops(part, text)
    mp = load_map()
    missing = sorted(set(x for x in LOCAL_RX.findall(newtext[C.region(newtext)[0]:C.region(newtext)[1]]) if x not in mp))
    if missing:
        die("unmapped local IDs: " + ", ".join(missing))

    def sub(mo):
        v = mp[mo.group(0)]
        return mo.group(0) if v == "retired" else v
    rs, re_ = C.region(newtext)
    cut = newtext[rs:re_]
    cut = LOCAL_RX.sub(sub, cut)
    lines = cut.rstrip("\n").split("\n")
    lines = renumber(lines, n)
    head = "## %d. Part %s — %s" % (n, part, C.TITLES[part])
    para = ("Made by script from the %s writer's draft (SHA-256 %s) and its check (SHA-256 %s), with the "
            "consolidated resolution applied: %d operations (%s-OP-001 onward, ASSEMBLY_OPERATIONS.jsonl), the local "
            "intent-source IDs mapped to IS numbers (intent-sources file, section 6), the draft's sections 1 to 9 kept "
            "and their headings renumbered (draft section k is section %d.k). The draft's sections 10 to 12 feed "
            "sections 12, 13.2 and 15.1." % (part, C.PINS[part], C.CHECK_PINS[part], nops, part, n))
    section = head + "\n\n" + para + "\n\n" + "\n".join(lines) + "\n"
    os.makedirs(os.path.join(C.TOOLS, "out"), exist_ok=True)
    with open(os.path.join(C.TOOLS, "out", part + ".md"), "w", encoding="utf-8") as f:
        f.write(section)
    audit = C.read(AUDIT)
    m = re.search(r"^## %d\. Part %s .*$" % (n, part), audit, re.M)
    if not m:
        die("AUDIT section %d not found" % n)
    nxt = re.search(r"^## ", audit[m.end():], re.M)
    end = m.end() + nxt.start() if nxt else len(audit)
    audit = audit[:m.start()] + section + "\n" + audit[end:]
    with open(AUDIT, "w", encoding="utf-8") as f:
        f.write(audit)
    print("%s: section %d written (%d lines; %d operations applied)" % (part, n, len(lines), nops))


if __name__ == "__main__":
    main()
