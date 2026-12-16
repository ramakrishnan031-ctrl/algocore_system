"""Number the intent sources and write the intent-sources file (sections 2 and 6; other sections from fragments).
Usage: python3 -I -B is_build.py
Inputs: ASSEMBLY/tools/is_inventory.tsv (from is_collect.py), the pinned drafts and checks; fragments
ASSEMBLY/tools/frag/is_sec1.md, is_sec3.md, is_sec4.md, is_sec5.md (optional). Rule: two local IDs share an IS number only
where they cite the same passage (same file(s) and the same line list); retired IDs map to "retired".
"""
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402
import is_collect as K  # noqa: E402

RETIRED = {"AU1C-IS-010": "withdrawn by the AU1 check (duplicate of AU1-IS-015); RESOLUTION 6 (AU1), 8.6",
           "AU2C-IS-011": "withdrawn by the AU2 check (duplicate of AU2-IS-059); RESOLUTION 8.6",
           "AU2C-IS-015": "withdrawn by the AU2 check (within AU2-IS-068); RESOLUTION 8.6",
           "AU4-IS-069": "number left unassigned by the AU4 writer (no source carries it); see AUDIT 15.4",
           "AU6-IS-040": "number left unassigned by the AU6 writer (no source carries it); see AUDIT 15.4"}
ISFILE = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")


def norm_key(r):
    if r["part"] == "AU6":
        src = r["source"].replace("`", "")
        if re.match(r"^spec\b", src):
            src = "docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt" + src[4:]
            return K.passage_key(src, "AU6")
    return r["key"]


def expand_abbr(src, part):
    s = src
    if part == "AU6" and re.match(r"^spec\b", s):
        s = "docs/web_claude/01_module_instructions/module_39_shadow_tracker_full_spec.txt (\"spec\")" + s[4:]

    def rep(m):
        a = m.group(1)
        return "%s (%s)" % (K.ABBR[a], a) if a in K.ABBR else a
    s = re.sub(r"(?<![\w/.-])([A-Z][A-Z0-9]{1,4})(?=[ ,]+L\d)", rep, s, count=1)
    return s


def kind_of(src, quote):
    s = (src + " " + quote).lower()
    if "decision register" in s or re.search(r"\bd-\d{2}\b", s):
        return "decision record"
    if "oir" in s or "open issues register" in s or "audit l" in s or "rtr" in s or "reconciled topic record" in s:
        return "earlier project record"
    if "tests/" in s or "test_" in s:
        return "test (stated expectation)"
    if ".yaml" in s or "sys l" in s or "em l" in s or "key" in s:
        return "configuration"
    if "docs/" in s or ".md" in s or "spec" in s or ".txt" in s:
        return "document"
    if "docstring" in s:
        return "docstring"
    if "comment" in s:
        return "comment"
    if "log" in s or "alert" in s:
        return "log or alert text"
    return "code text (comment, docstring or name)"


DATERX = re.compile(r"\b(\d{1,2}-(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?:-\d{4})?|20\d\d-\d\d-\d\d|"
                    r"\d{1,2}(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\d{4})\b", re.I)


def date_of(src, quote):
    m = DATERX.search(src) or DATERX.search(quote)
    return m.group(1) if m else "not stated"


def label_of(src, quote):
    k = kind_of(src, quote)
    if k in ("decision record", "earlier project record"):
        return "project record (as recorded; unchanged)"
    if k == "configuration":
        return "HISTORICAL (a committed value is FACT about the file only)"
    return "HISTORICAL"


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ")


def main():
    rows = []
    with open(os.path.join(C.TOOLS, "is_inventory.tsv"), encoding="utf-8") as f:
        rd = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(rd)
    prim, notes = {}, {}
    for r in rows:
        lid = r["local_id"]
        own = lid[:3]
        isc = lid[3] == "C"
        if r["part"] == own and ((isc and r["origin"] == "check") or (not isc and r["origin"] == "writer")):
            prim.setdefault(lid, r)
        else:
            notes.setdefault(lid, []).append(r)
    # texts for citing parts
    texts = {}
    for p in C.DRAFTS:
        texts[p] = C.draft_text(p) + "\n" + C.check_text(p)
    groups = {}
    for lid, r in prim.items():
        if lid in RETIRED:
            continue
        groups.setdefault(norm_key(r), []).append(lid)

    def sortkey(lid):
        return (int(lid[2]), 1 if lid[3] == "C" else 0, int(lid[-3:]))
    glist = []
    for k, ids in groups.items():
        ids.sort(key=sortkey)
        citing = sorted(p for p in C.DRAFTS if any(re.search(r"\b%s\b" % re.escape(i), texts[p]) for i in ids))
        owners = sorted(set(i[:3] for i in ids))
        multi = len(set(citing) | set(owners)) > 1
        writer = any(i[3] != "C" for i in ids)
        sec = "2.1" if multi else ("2.%d" % (int(ids[0][2]) + 1) if writer else "2.9")
        glist.append({"key": k, "ids": ids, "citing": sorted(set(citing) | set(owners)), "sec": sec})
    order = {"2.1": 0}
    for i in range(2, 10):
        order["2.%d" % i] = i
    glist.sort(key=lambda g: (order[g["sec"]], sortkey(g["ids"][0])))
    mapping = {}
    for n, g in enumerate(glist, 1):
        g["is"] = "IS-%03d" % n
        for i in g["ids"]:
            mapping[i] = g["is"]
    for i in RETIRED:
        mapping[i] = "retired"
    alllocal = sorted(set(re.findall(r"\bAU[1-7]C?-IS-\d{3}\b", "\n".join(texts.values()))), key=sortkey)
    unmapped = [i for i in alllocal if i not in mapping]
    if unmapped:
        print("ERROR unmapped:", unmapped)
        sys.exit(1)
    with open(os.path.join(C.TOOLS, "is_map.tsv"), "w", encoding="utf-8") as f:
        for i in alllocal:
            f.write("%s\t%s\n" % (i, mapping[i]))

    def frag(name):
        p = os.path.join(C.TOOLS, "frag", name)
        return C.read(p).rstrip("\n") if os.path.exists(p) else "STATUS: IN PROGRESS"
    out = []
    out.append("# A11 — AUDIT intent sources: Position management, protection and trade exits\n")
    out.append("**Status:** WORKING DRAFT: assembled in AUDIT Round 9 by a read-only helper; not yet checked (Round 10); "
               "Claude's independent check not yet made; not committed; not approved")
    out.append("**Date:** 2026-12-16")
    out.append("**Companion of:** A11_AUDIT_2026-12-16.md (the AUDIT); IS numbers are cited there.\n")
    out.append("## 1. Scope and method\n")
    out.append(frag("is_sec1.md") + "\n")
    out.append("## 2. Sources by part\n")
    out.append("Columns: IS number | kind | file:lines, key, record or decision (as the citing part gives it; "
               "abbreviations expanded at their first use) | date (as the source gives it, else \"not stated\") | what it "
               "states (quoted words, as the part's draft or check quotes them) | label | parts and records citing it "
               "(local IDs; the records as the defining row lists them; check notes). Generated by script "
               "(tools/is_build.py) from the drafts' section 9 rows and the checks' section D rows.\n")
    titles = {"2.1": "Sources cited by two or more parts", "2.9": "Sources first found at the checks"}
    for i in range(2, 9):
        titles["2.%d" % i] = "AU%d" % (i - 1)
    for sec in ["2.1"] + ["2.%d" % i for i in range(2, 10)]:
        out.append("### %s %s\n" % (sec, titles[sec]))
        gs = [g for g in glist if g["sec"] == sec]
        if not gs:
            out.append("none\n")
            continue
        out.append("| IS | kind | file:lines, key, record or decision | date | what it states (quoted) | label | "
                   "parts and records citing it |")
        out.append("|---|---|---|---|---|---|---|")
        for g in gs:
            r0 = prim[g["ids"][0]]
            srcs = expand_abbr(r0["source"], r0["part"])
            quote = r0["quote"]
            cites = []
            for i in g["ids"]:
                r = prim[i]
                c = r["cited"].strip() or "-"
                cites.append("%s (%s; %s)" % (i, r["def_at"].split("/")[0].replace("_CHECK", " check")
                                              .replace("AU", "AU", 1), c))
                for nr in notes.get(i, []):
                    cites.append("%s check note at %s: %s" % (i, nr["def_at"].split("/")[0].replace("_CHECK", ""),
                                                                (nr["source"] + " " + nr["quote"]).strip()[:400]))
            others = [p for p in g["citing"]]
            line = "| %s | %s | %s | %s | %s | %s | parts: %s. %s |" % (
                g["is"], kind_of(r0["source"], quote), cell(srcs), date_of(r0["source"], quote), cell(quote),
                label_of(r0["source"], quote), ", ".join(others), cell("; ".join(cites)))
            out.append(line)
        out.append("")
    out.append("## 3. Conflicts between sources\n")
    out.append(frag("is_sec3.md") + "\n")
    out.append("## 4. Rama's recorded intent\n")
    out.append(frag("is_sec4.md") + "\n")
    out.append("## 5. Coverage of the Document 04 section 5.1 families across the seven parts\n")
    out.append(frag("is_sec5.md") + "\n")
    out.append("## 6. Local intent-source IDs and IS numbers\n")
    nret = sum(1 for i in alllocal if mapping[i] == "retired")
    out.append("One row per local ID found in any of the seven drafts and seven checks (%d IDs; %d IS numbers, IS-001 to "
               "IS-%03d without gaps; %d IDs \"retired\": %s). Two local IDs share an IS number only where they cite the "
               "same passage (the same file(s) and the same line list), as tools/is_build.py decides from the defining "
               "rows. The part sections of the AUDIT carry the IS numbers in place of the local IDs (retired IDs left as "
               "written).\n" % (len(alllocal), len(glist), len(glist), nret,
                                "; ".join("%s: %s" % (k, v) for k, v in sorted(RETIRED.items(), key=lambda x: sortkey(x[0])))))
    out.append("| Local ID | IS number |")
    out.append("|---|---|")
    for i in alllocal:
        out.append("| %s | %s |" % (i, mapping[i]))
    out.append("")
    with open(ISFILE, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    secs = {}
    for g in glist:
        secs[g["sec"]] = secs.get(g["sec"], 0) + 1
    print("local IDs:", len(alllocal), "IS numbers:", len(glist), "retired:", nret, "by section:", secs)
    shared = [g for g in glist if len(g["ids"]) > 1]
    print("IS numbers shared by two or more local IDs:", len(shared))


if __name__ == "__main__":
    main()
