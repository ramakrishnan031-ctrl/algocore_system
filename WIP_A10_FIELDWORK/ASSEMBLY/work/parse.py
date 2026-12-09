import re, sys, json
F = "/home/claude/a10_fieldwork/"
DRAFTS = {
 "P1": F+"P1/A10_P1_ENTRY_HANDOFF_AND_CONSTRUCTION_DRAFT.md",
 "P2": F+"P2/A10_P2_ENTRY_PROTOCOLS_AND_SUBMISSION_DRAFT.md",
 "P3": F+"P3/A10_P3_FILL_AND_ENTRY_LIFECYCLE_DRAFT.md",
 "P3A": F+"P3/A10_P3_CARVEOUT_ADDENDUM.md",
 "P5": F+"P5/A10_P5_BOUNDARY_CONFIG_CONCURRENCY_INHERITED_DRAFT.md",
}
LBL = re.compile(r'^P2-S\d{3} (FACT|INTERPRETATION|UNKNOWN|HISTORICAL|KNOWN|OPEN|AUDIT)')
START = re.compile(r'^(- )?(P[0-9]A?-S\d{3})\b')
def parse(part):
    """Return list of items: ('text', line) or ('stmt', id, [lines]) preserving order."""
    lines = open(DRAFTS[part]).read().split("\n")
    items = []; i = 0; n = len(lines)
    listfmt = part != "P2"
    while i < n:
        m = START.match(lines[i])
        if m and m.group(2).startswith(part+"-") and (part!="P2" or LBL.match(lines[i])):
            sid = m.group(2); blk = [lines[i]]; i += 1
            while i < n:
                l = lines[i]
                if (START.match(l) and (listfmt or LBL.match(l))) or l.startswith("#"): break
                if listfmt:
                    if l.strip()=="" or not l[:1].isspace(): break
                else:
                    if l.strip()=="": break
                blk.append(l); i += 1
            items.append(("stmt", sid, blk))
        else:
            items.append(("text", lines[i])); i += 1
    return items
if __name__ == "__main__":
    part = sys.argv[1]; ids = sys.argv[2:]
    for it in parse(part):
        if it[0]=="stmt" and (not ids or it[1] in ids or "ALL" in ids):
            print("\n".join(it[2])); print("-----")
