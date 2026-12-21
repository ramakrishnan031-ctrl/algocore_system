#!/usr/bin/env python3
"""A11 step 10, drafting helper, l13: how the decisions were made (record section 16).
Run: python3 -I -B /home/user/a11_step10_fieldwork/draft/work/l13_decisions.py
Inputs (git show at 10a51ac, SHA-256 checked by lib): the Audit Findings Register (its "### A11 treatment decisions"
paragraphs and its "### A11 findings" table) and the Topic Completion Register (entry A11, its Status row).
Method:
- AFR: every paragraph line that opens "Batch Bnn of A11's issue discussion" or "Part AUn of A11's issue discussion"
  between "### A11 treatment decisions" and "### A11 findings"; for each, its date (the first "), dd-Mmm-yyyy:"), the
  first "N ISSUE finding(s)" it states, and its read-back clause (from "the record was read back to Rama" to
  "; none of these files kept"), as written. The list lines ("- **") that follow a paragraph are its treatment
  answers: a group line "- **Group Bnn-TGn — ... (N findings: IDs).** Rama's choice: Tn" or a record line
  "- **<ID> (item n; group Bnn-TGn — ...).** Rama's choice for the group: Tn". Each record named in a treatment answer
  is checked against the A11 findings table (cell 14, treatment; the group named in cell 13 or 14).
- TCR: the Status row of entry A11; the step-8 text from "Step 8 (Document 04, section 4, step 8)" to "Step 9
  (Document 04, section 4, step 9)", split at "Batch B00 (", "Part AUn (" and "Batch B22 ("; for each unit the date
  answered, the read-back wording, the Open Issues Register range, the findings and groups as stated, and the commit
  that ChatGPT verified, as written; each commit resolved to its full ID with "git rev-parse --verify" and checked as
  an ancestor of 10a51ac with "git merge-base --is-ancestor" (read-only, in REPO).
Units: AFR paragraphs; treatment answers (list lines); records named in treatment answers; treatment groups (distinct
"Bnn-TGn"); register commits (one per unit of the TCR's step-8 text).
Output: raw/L13_decisions.txt with tables L13_BATCHES and L13_COMMITS and the cross-checks.
"""
import re
import subprocess
import sys

sys.path.insert(0, "/home/user/a11_step10_fieldwork/check/repro/work")
import lib  # noqa: E402
import l04_afr  # noqa: E402

DATE = r"\d\d-[A-Z][a-z]{2}-\d{4}"
REC = re.compile(r"\b((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d)\b")
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9,
         "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13}


def git(*args):
    return subprocess.run(["git", "-C", lib.REPO] + list(args), capture_output=True, text=True)


def main():
    A = lib.lines_of("AFR")
    T = lib.lines_of("TCR")
    out = ["L13 decisions: AFR (SHA-256 %s) and TCR (SHA-256 %s) at %s" % (lib.sha_of("AFR"), lib.sha_of("TCR"),
                                                                         lib.COMMIT[:7]), ""]
    s = next(i for i, l in enumerate(A, 1) if l.startswith("### A11 treatment decisions"))
    e = next(i for i, l in enumerate(A, 1) if i > s and l.startswith("### A11 findings"))
    paras = []
    for i in range(s + 1, e):
        l = A[i - 1]
        m = re.match(r"^(Batch B\d\d|Part AU\d) of A11's issue discussion", l)
        if m:
            paras.append([i, m.group(1), l, []])
        elif l.startswith("- **") and paras:
            paras[-1][3].append((i, l))
    out.append("AFR \"### A11 treatment decisions\": lines %d to %d; paragraphs %d" % (s, e - 1, len(paras)))
    named = []
    unparsed = []
    choices = {}
    rows = []
    for ln, label, text, its in paras:
        d = re.search(r"\), (" + DATE + r"):", text)
        n = re.search(r"(\d+) ISSUE findings?", text)
        rb = re.search(r"(the record was read back to Rama .*?); none of these files kept", text)
        groups = []
        cnt = 0
        for iln, it in its:
            m = re.match(r"^- \*\*Group (B\d\d-TG\d+) — ", it)
            if m:
                g = m.group(1)
                m2 = re.search(r"\((\d+) findings?: ([^)]*)\)\.?\*\*", it)
                ids = REC.findall(m2.group(2)) if m2 else []
                if not m2 or len(ids) != int(m2.group(1)):
                    unparsed.append(iln)
                for x in ids:
                    named.append((x, g, iln))
                cnt += len(ids)
            else:
                m = re.match(r"^- \*\*((?:FP|RQ|SB|XF|GT|SH|LC)-\d\d) \(item \d+; group (B\d\d-TG\d+) — ", it)
                if not m:
                    unparsed.append(iln)
                    continue
                g = m.group(2)
                named.append((m.group(1), g, iln))
                cnt += 1
            c = re.search(r"Rama's choice(?: for the group)?: (T\d)", it)
            choices[c.group(1) if c else "none found"] = choices.get(c.group(1) if c else "none found", 0) + 1
            if g not in groups:
                groups.append(g)
        rows.append("| %s | %d | %s | %s | %d | %d | %s |" % (
            label, ln, d.group(1) if d else "-", n.group(1) if n else "-", len(groups), cnt,
            rb.group(1) if rb else "- (no read-back clause in this paragraph)"))
    out.append("BEGIN TABLE L13_BATCHES")
    out.append("| Paragraph | AFR line | Date, as written | ISSUE findings, as the paragraph states | Treatment groups "
               "(counted) | Records named in treatment answers (counted) | Read-back, as written |")
    out.append("|---|---|---|---|---|---|---|")
    out.extend(rows)
    out.append("END TABLE L13_BATCHES")
    out.append("treatment answers by Rama's choice (unit: list lines): " +
               "; ".join("%s %d" % (k, v) for k, v in sorted(choices.items())))
    out.append("list lines not parsed: %d %s" % (len(unparsed), unparsed))
    ids = [x[0] for x in named]
    out.append("records named in treatment answers: %d; distinct %d" % (len(ids), len(set(ids))))
    gs = []
    for x in named:
        if x[1] not in gs:
            gs.append(x[1])
    out.append("treatment groups (distinct Bnn-TGn): %d" % len(gs))
    # cross-check against the findings table
    _, hdr, frows = l04_afr.afr_rows(A)
    tab = {}
    for i, c in frows:
        g = re.search(r"group (B\d\d-TG\d+)", c[12]) or re.search(r"group (B\d\d-TG\d+)", c[13])
        tab[c[0].strip()] = (c[13].strip(), g.group(1) if g else "-", i)
    t1 = sorted(k for k, v in tab.items() if re.search(r"\bT1\b", v[0]))
    out.append("findings table: entries %d; treatment cell (cell 14) naming T1: %d" % (len(tab), len(t1)))
    out.append("records named in treatment answers = findings with T1: %s" % ("YES" if sorted(set(ids)) == t1
                                                                              else "NO"))
    diff = [(x, g, tab.get(x, ("", "-", 0))[1]) for x, g, _ in named if tab.get(x, ("", "-", 0))[1] != g]
    out.append("group in the treatment answer = group in the findings table: %s %s" % (
        "YES, all %d" % len(named) if not diff else "NO", diff))
    out.append("")
    # TCR Status row of entry A11
    k = next(i for i, l in enumerate(T, 1) if l.startswith("| Topic ID | A11 |"))
    st = next(i for i, l in enumerate(T, 1) if i > k and l.startswith("| Status |"))
    row = T[st - 1]
    a = row.index("Step 8 (Document 04, section 4, step 8)")
    b = row.index("Step 9 (Document 04, section 4, step 9)")
    seg = row[a:b]
    out.append("TCR entry A11: Topic ID at TCR line %d; Status row at TCR line %d; step-8 text: characters %d to %d"
               % (k, st, a, b))
    marks = [(m.start(), m.group(1)) for m in re.finditer(r"(Batch B00|Part AU\d|Batch B22) \(", seg)]
    out.append("units in the step-8 text: %d (%s)" % (len(marks), ", ".join(x[1] for x in marks)))
    pc = re.search(r"(By Rama's plan change of " + DATE + r".*?unchanged\.)", seg)
    out.append("plan change, as written: %s" % (pc.group(1) if pc else "not found"))
    out.append("BEGIN TABLE L13_COMMITS")
    out.append("| Unit | Answered, as written | Read-back, as written | ISSUE findings, treatment and groups, as written "
               "| Open Issues Register entries, as written | Decision Register | Commit verified by ChatGPT, as "
               "written | Full commit ID (git rev-parse) | Ancestor of 10a51ac |")
    out.append("|---|---|---|---|---|---|---|---|---|")
    tot_f = 0
    tot_g = 0
    for j, (p, u) in enumerate(marks):
        t = seg[p:marks[j + 1][0]] if j + 1 < len(marks) else seg[p:]
        d = re.search(r"answered by Rama on (" + DATE + r")", t)
        rb = re.search(r"(recorded after the read-backs? he confirmed the same day)", t)
        f = re.search(r"the (\d+) AU\d ISSUE findings given (T\d) in (\w+) treatment groups", t)
        o = re.search(r"Open Issues Register (A11-\d\d to A11-\d\d)", t)
        c = re.search(r"verified (?:that|the B22 register) commit \(`([0-9a-f]{7})`, (?:PUSH VERIFIED, )?(" + DATE +
                      r")\)", t)
        full = "-"
        anc = "-"
        if c:
            r = git("rev-parse", "--verify", "--quiet", c.group(1) + "^{commit}")
            full = r.stdout.strip() if r.returncode == 0 else "NOT FOUND"
            if r.returncode == 0:
                anc = "yes" if git("merge-base", "--is-ancestor", full, lib.COMMIT).returncode == 0 else "NO"
        if f:
            tot_f += int(f.group(1))
            tot_g += WORDS.get(f.group(3), 0)
        dr = "\"no Decision Register entry\"" if "no Decision Register entry" in t else "- (not stated)"
        out.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            u, d.group(1) if d else "-", rb.group(1) if rb else "- (no read-back clause in the TCR text)",
            ("%s %s, %s groups" % (f.group(1), f.group(2), f.group(3))) if f else "- (none stated)",
            o.group(1) if o else "-", dr, ("%s (%s)" % (c.group(1), c.group(2))) if c else "-", full, anc))
    out.append("END TABLE L13_COMMITS")
    out.append("TCR step-8 text: ISSUE findings given T1, summed over the units: %d; treatment groups, summed (words "
               "read as numbers): %d" % (tot_f, tot_g))
    out.append("equal to the AFR counts above (findings with T1 %d; groups %d): %s" % (
        len(t1), len(gs), "YES" if (tot_f, tot_g) == (len(t1), len(gs)) else "NO"))
    lib.write_raw("L13_decisions.txt", out)


if __name__ == "__main__":
    main()
