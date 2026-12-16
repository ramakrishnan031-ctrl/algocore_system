"""Section C: rebuild AUDIT sections 5 to 11 independently from the pinned drafts, the 515 operations,
the mapping table of the intent-sources file and the heading rule (BRIEF_AUDIT_ASSEMBLY section 3), then compare
byte for byte with the assembled AUDIT. Writes only into ASSEMBLY_CHECK/tools/out/.
Usage: python3 -I -B rebuild.py"""
import json, re, os, sys, difflib

FW = "/home/user/a11_audit_fieldwork"
OUT = FW + "/ASSEMBLY_CHECK/tools/out"
os.makedirs(OUT, exist_ok=True)
DRAFTS = {
    1: "AU1/A11_AU1_FIRST_PROTECTION_AUDIT_DRAFT.md",
    2: "AU2/A11_AU2_PROTECTION_FAILURE_RETRIES_EMERGENCY_EXIT_AUDIT_DRAFT.md",
    3: "AU3/A11_AU3_SMART_TARGET_BREAKEVEN_SL_BREACH_AUDIT_DRAFT.md",
    4: "AU4/A11_AU4_STRUCTURE_EXITS_EXIT_FILLS_POSITION_CLOSE_AUDIT_DRAFT.md",
    5: "AU5/A11_AU5_CNC_GTT_PROTECTION_AUDIT_DRAFT.md",
    6: "AU6/A11_AU6_SLIPPAGE_AND_SHADOW_RECORDS_AUDIT_DRAFT.md",
    7: "AU7/A11_AU7_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_AUDIT_DRAFT.md",
}
AUDIT = FW + "/ASSEMBLY/A11_AUDIT_2026-12-16.md"
ISF = FW + "/ASSEMBLY/evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
OPS = FW + "/ASSEMBLY/ASSEMBLY_OPERATIONS.jsonl"


def region(text):
    """offsets of draft sections 1..9: from the '## 1' heading line to the line before '## 10'."""
    m1 = re.search(r"(?m)^## 1[. ]", text)
    m10 = re.search(r"(?m)^## 10[. ]", text)
    return m1.start(), m10.start()


def load_map():
    t = open(ISF, encoding="utf-8").read()
    sec = t[t.index("## 6. Local intent-source IDs and IS numbers"):]
    mp = {}
    dup = []
    for m in re.finditer(r"(?m)^\| (AU[1-7]C?-IS-\d{3}) \| ([^|]+?) \|$", sec):
        if m.group(1) in mp:
            dup.append(m.group(1))
        mp[m.group(1)] = m.group(2).strip()
    return mp, dup


def heading(line, n):
    m = re.match(r"^(#{2,4}) (\d+(?:\.\d+)*)\.?( .*)?$", line)
    if m:
        return "#" + m.group(1) + " " + str(n) + "." + m.group(2) + (m.group(3) or "")
    m = re.match(r"^(#{2,4})( .*)$", line)
    if m and not line.startswith("#####"):
        return "#" + line
    return line


def main():
    ops = [json.loads(l) for l in open(OPS, encoding="utf-8")]
    mp, dup = load_map()
    audit = open(AUDIT, encoding="utf-8").read()
    report = []
    report.append("mapping rows %d; duplicate local IDs in mapping: %s" % (len(mp), dup or "none"))
    opinfo = {}
    for k in range(1, 8):
        part = "AU%d" % k
        n = k + 4
        d = open(FW + "/" + DRAFTS[k], encoding="utf-8").read()
        r0, r1 = region(d)
        spans = []
        for o in [o for o in ops if o["part"] == part]:
            old = o["old"]
            cnt_all = d.count(old)
            cnt_reg = d[r0:r1].count(old)
            pos = d.find(old)
            inside = pos >= r0 and pos + len(old) <= r1
            opinfo[o["op_id"]] = dict(count_all=cnt_all, count_region=cnt_reg, pos=pos, inside=inside)
            spans.append((pos, pos + len(old), o))
        spans.sort(key=lambda s: s[0])
        overl = []
        for a, b in zip(spans, spans[1:]):
            if a[1] > b[0]:
                overl.append((a[2]["op_id"], b[2]["op_id"]))
        for oid in [x for pair in overl for x in pair]:
            opinfo[oid]["overlap"] = True
        report.append("%s: ops %d; old found once in whole draft: %d; inside sections 1-9: %d; overlaps: %s" % (
            part, len(spans), sum(1 for s in spans if opinfo[s[2]["op_id"]]["count_all"] == 1),
            sum(1 for s in spans if opinfo[s[2]["op_id"]]["inside"]), overl or "none"))
        # apply on the full draft, from the end
        t = d
        for a, b, o in sorted(spans, key=lambda s: -s[0]):
            if a < 0:
                continue
            t = t[:a] + o["new"] + t[b:]
        # region of the modified text: recompute by the same markers
        q0, q1 = region(t)
        body = t[q0:q1]
        # mapping
        unmapped = set()

        def rep(m):
            v = mp.get(m.group(0))
            if v is None:
                unmapped.add(m.group(0))
                return m.group(0)
            if v.startswith("retired"):
                return m.group(0)
            return v
        body = re.sub(r"AU[1-7]C?-IS-\d{3}", rep, body)
        # headings
        lines = body.split("\n")
        lines = [heading(l, n) for l in lines]
        product = "\n".join(lines)
        open(OUT + "/rebuilt_%s.md" % part, "w", encoding="utf-8").write(product)
        # AUDIT segment
        hm = re.search(r"(?m)^## %d\. Part %s .*$" % (n, part), audit)
        nx = re.search(r"(?m)^## ", audit[hm.end():])
        seg = audit[hm.end() + 1: hm.end() + nx.start()]
        fh = re.search(r"(?m)^### %d\.1 " % n, seg)
        intro = seg[:fh.start()]
        aprod = seg[fh.start():]
        open(OUT + "/audit_%s.md" % part, "w", encoding="utf-8").write(aprod)
        same = aprod == product
        same_strip = aprod.rstrip("\n") == product.rstrip("\n")
        report.append("%s -> section %d: heading line '%s'; intro %d chars; product equal byte for byte: %s; equal after trailing newlines: %s; unmapped local IDs: %s" % (
            part, n, hm.group(0)[:80], len(intro), same, same_strip, sorted(unmapped) or "none"))
        if not same_strip:
            a = aprod.split("\n")
            b = product.split("\n")
            diff = list(difflib.unified_diff(b, a, "rebuilt", "audit", n=0, lineterm=""))
            open(OUT + "/diff_%s.txt" % part, "w", encoding="utf-8").write("\n".join(diff))
            report.append("   diff lines: %d (out/diff_%s.txt)" % (len(diff), part))
    json.dump(opinfo, open(OUT + "/opinfo.json", "w"), indent=0)
    print("\n".join(report))


main()
