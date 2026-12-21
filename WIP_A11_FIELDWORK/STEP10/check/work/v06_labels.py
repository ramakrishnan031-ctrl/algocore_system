#!/usr/bin/env python3
"""V06 (check R6): labels, the runtime-evidence limit, the Phase 2 wording and approval words in the record.

Own code. Inputs: the record (SHA-256 checked); Document 04 section 6 and Document 06 section 4.2 (lib.load, SHA-256
checked); the Decision Register and the Topic Completion Register for the approvals the record names.
Output: check/raw/V06_labels.txt. Every place is listed with its line, for reading; the script classifies by the
words around it and lists every place it cannot classify.
A. the six classifications and the form of KNOWN DEFECT; other words used as a label;
B. sentences that speak of runtime or production behaviour, and the qualifier each carries;
C. every "Phase 2", with its wording;
D. every "approv...", "requirement", "AGREED" and "APPROVED".
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


R = lib.record_lines()
SIX = ["FACT", "UNKNOWN / NOT ESTABLISHED", "INTERPRETATION", "HISTORICAL", "KNOWN DEFECT", "OPEN QUESTION"]


def sentences(i, x):
    """(start, end, text) of the sentences of line x (split at '. ' followed by a capital, and at ' | ')"""
    res, s = [], 0
    for m in re.finditer(r"(?<=[.;:])\s+(?=[A-Z(\"'])| \| ", x):
        res.append((s, m.start(), x[s:m.start()]))
        s = m.end()
    res.append((s, len(x), x[s:]))
    return res


def main():
    out("V06 LABELS, RUNTIME LIMIT, PHASE 2 WORDING, APPROVAL WORDS - check R6 (step10-checker, own scripts); "
        "record SHA-256 %s" % lib.RECORD_SHA)
    d04 = lib.lines("D04")
    sec6 = [x for x in d04[100:140] if x.strip()]
    out("Document 04 section 6 (lines 101 to 140, non-empty): %d lines; the six classifications named there: %s" % (
        len(sec6), [w for w in SIX if any(w in x for x in sec6)]))
    out("")
    # A ---------------------------------------------------------------------------------------------------------
    out("A. LABELS")
    txt = "\n".join(R)
    for w in SIX:
        out("A\t%s\t%d occurrences" % (w, len(re.findall(r"\b" + re.escape(w) + r"\b", txt))))
    forms = {}
    for i, x in enumerate(R, 1):
        for m in re.finditer(r"\bKNOWN DEFECTs?\b(.{0,22})", x):
            f = m.group(0)[:34]
            key = re.sub(r"[0-9]", "n", f)
            key = "KNOWN DEFECT (provisional)" if "(provisional)" in f else (
                "KNOWN DEFECT " + (m.group(1).split()[0] if m.group(1).split() else "") if True else f)
            forms.setdefault(key, []).append(i)
    out("A KNOWN DEFECT, by the word that follows (first lines):")
    for k, v in sorted(forms.items(), key=lambda kv: -len(kv[1])):
        out("A-KD\t%d\t%s\tlines %s" % (len(v), k, v[:12]))
    # words in the place of a label: "(WORD)" or "WORD:" at a bullet start, not one of the six
    other = {}
    for i, x in enumerate(R, 1):
        for m in re.finditer(r"(?:^- |\()([A-Z][A-Z /]{3,}[A-Z])(?:\)|: )", x):
            w = m.group(1).strip()
            if w in SIX or w.startswith("KNOWN DEFECT"):
                continue
            other.setdefault(w, []).append(i)
    out("A capitalised words in a label's place ('(WORD)' or '- WORD: '), other than the six (word, count, lines):")
    for k, v in sorted(other.items(), key=lambda kv: -len(kv[1])):
        out("A-other\t%s\t%d\t%s" % (k, len(v), v[:10]))
    out("")
    # B ---------------------------------------------------------------------------------------------------------
    out("B. RUNTIME OR PRODUCTION BEHAVIOUR (sentences with runtime words) and the qualifier found in the sentence")
    rt = re.compile(r"\b(runtime|run time|run-time|in production|production|production-effective|live process|"
                    r"in practice|occurred|happened|was observed|real trades?|at run time|broker answered|in Live)\b",
                    re.I)
    qual = re.compile(r"UNKNOWN / NOT ESTABLISHED|HISTORICAL|not evidence|no runtime evidence|no production|not read|"
                      r"cannot establish|could not establish|not established|not verified|unverified|not runtime|"
                      r"limitation|limit\b|none was read|was not read|were read|no \w+ was read|not opened|"
                      r"whether|unless|UNKNOWN|not proof|is not evidence|only the code|static", re.I)
    n_b = n_q = 0
    unq = []
    for i, x in enumerate(R, 1):
        for s, e, t in sentences(i, x):
            if rt.search(t):
                n_b += 1
                if qual.search(t) or qual.search(x):
                    n_q += 1
                else:
                    unq.append((i, lib.excerpt(x, s, min(e, s + 230))[:230]))
    out("B sentences with a runtime word: %d; with a qualifier in the sentence or its line: %d; others, listed for "
        "reading: %d" % (n_b, n_q, len(unq)))
    for u in unq:
        out("B-\t%d\t%s" % u)
    out("")
    # C ---------------------------------------------------------------------------------------------------------
    out("C. 'PHASE 2' (each place and the wording around it)")
    pw = re.compile(r"carried forward, not approved|CARRIED FORWARD - NOT APPROVED|Phase 2 investigation inputs only|"
                    r"Phase 2 input|Phase 2 consideration only|not a design|Phase 2 inputs?|Phase 2 material|"
                    r"Phase 2 investigation", re.I)
    n_c = 0
    rows = {}
    for i, x in enumerate(R, 1):
        for m in re.finditer(r"Phase 2", x):
            n_c += 1
            win = x[max(0, m.start() - 120):m.end() + 120]
            w = pw.search(win)
            k = w.group(0) if w else "(no such wording within 120 characters)"
            rows.setdefault(k, []).append(i)
    out("C occurrences of 'Phase 2': %d" % n_c)
    for k, v in sorted(rows.items(), key=lambda kv: -len(kv[1])):
        out("C\t%s\t%d\tlines %s" % (k, len(v), v[:40]))
    for i in rows.get("(no such wording within 120 characters)", []):
        x = R[i - 1]
        m = re.search(r"Phase 2", x)
        out("C-\t%d\t%s" % (i, lib.excerpt(x, m.start() - 110, m.end() + 110)[:240]))
    out("")
    # D ---------------------------------------------------------------------------------------------------------
    out("D. APPROVAL WORDS, 'requirement', 'AGREED', 'APPROVED' (each place, for reading)")
    for name, rx in [("approv", r"\b[Aa]pprov\w*|\bAPPROV\w*"), ("requirement", r"\b[Rr]equirements?\b"),
                     ("AGREED", r"\bAGREED\b(?: in part)?")]:
        hits = []
        for i, x in enumerate(R, 1):
            for m in re.finditer(rx, x):
                hits.append((i, m.group(0), lib.excerpt(x, m.start() - 100, m.end() + 80)[:200]))
        forms = {}
        for h in hits:
            forms[h[1]] = forms.get(h[1], 0) + 1
        out("D %s: %d places; forms %s" % (name, len(hits), forms))
        if name != "AGREED":
            for h in hits:
                out("D-%s\t%d\t%s\t%s" % (name, h[0], h[1], h[2]))
        else:
            lines_ = sorted(set(h[0] for h in hits))
            out("D-AGREED lines (%d): %s" % (len(lines_), lines_[:80]))
            for h in hits:
                if h[1] == "AGREED in part":
                    out("D-AGREED-in-part\t%d\t%s" % (h[0], h[2]))
    h = lib.write_raw("V06_labels.txt", OUT)
    print("V06: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
