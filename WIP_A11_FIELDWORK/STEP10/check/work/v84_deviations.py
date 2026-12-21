#!/usr/bin/env python3
"""V84 (part F): the drafting helper's recorded deviations and corrections, against DWIP's history.

Own code. Read-only git in DWIP at the pinned commit and its ancestors (log with hash, time and subject only; ls-tree;
show <commit>:<path>). Output: check/raw/V84_deviations.txt.
A. PROGRESS_LOG.md lines 1 to 58: for each line, the first save that holds it; its written time against the window
   between that save and the save before it (a line stamped after the save that first holds it was stamped ahead of
   the clock; a line stamped before the save before it was written later than its stamp);
B. the record's sections at each save: which sections lose their "STATUS: IN PROGRESS" line in which save (D2: the
   save of sections 7 and 8), against each save's message;
C. D1: the files that change between the save before and the save after the stall (23:13 and 23:18);
D. the self-check: the record's lines that change between the save before the self-check (section 25, 00:19) and the
   final save, by save; whether any number, ID or status word changes; l99_selfcheck.py and START_LOG.md over the
   last saves; the first saved L99 output;
E. the reruns logged in PROGRESS_LOG: raw/L02_records.txt, L03_kd_severity.txt and L07_oir.txt before and after; the
   first saved L12_handoffs.txt (27 headings of 13.1);
G. commit IDs and SHA-256 values written with another length than 8, 40 or 64 in draft/raw/ and draft/work/ (the
   drafting helper's files outside the three that R09 lists): a token counts when it resolves as a commit in REPO
   (read-only rev-parse), is the legacy baseline's 7-character form, or begins a SHA-256 value of the pin lists.
"""
import datetime
import difflib
import hashlib
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DWIP_COMMIT = "3b75837bdf5e507e2ea2b518ceb8dbdc03a3f6f5"
SUB = "WIP_A11_FIELDWORK/STEP10"
REC = SUB + "/draft/A11_RECONCILED_TOPIC_RECORD_2026-12-20.md"
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
OUT = []


def out(s=""):
    OUT.append(lib.safe(s))


def git(*args, ok_fail=False):
    r = subprocess.run(["git", "-C", lib.DWIP] + list(args), capture_output=True)
    if r.returncode != 0:
        if ok_fail:
            return None
        raise RuntimeError("git %s failed" % args[0])
    return r.stdout


def show(commit, path):
    b = git("show", "%s:%s" % (commit, path), ok_fail=True)
    if b is None:
        return None
    L = b.decode("utf-8").split("\n")
    return L[:-1] if L and L[-1] == "" else L  # a file that ends with a newline: no empty last line


def tree(commit):
    res = {}
    for rec in git("ls-tree", "-r", "-z", commit, "--", SUB).split(b"\0"):
        if rec:
            meta, path = rec.split(b"\t", 1)
            res[path.decode("utf-8")[len(SUB) + 1:]] = meta.decode().split()[2]
    return res


def hm(t):
    return t.strftime("%H:%M:%S")


def minutes(s):
    return int(s[:2]) * 60 + int(s[3:5])


def main():
    out("V84 RECORDED DEVIATIONS AGAINST DWIP'S HISTORY - part F (step10-checker, own script)")
    log = git("log", "--format=%H%x09%cI%x09%s", DWIP_COMMIT, "--", SUB).decode().strip().split("\n")
    saves = []
    for x in log:
        h, t, s = x.split("\t", 2)
        m = re.match(r"^WIP A11 step 10: (.*) \(temporary branch; never merged into main\)$", s)
        saves.append((h, datetime.datetime.fromisoformat(t).astimezone(IST), m.group(1) if m else s))
    saves.reverse()
    out("saves: %d, from %s to %s" % (len(saves), saves[0][0][:8], saves[-1][0][:8]))
    out("")
    # A ----------------------------------------------------------------------------------------------------------
    P = {h: show(h, SUB + "/PROGRESS_LOG.md") or [] for h, _, _ in saves}
    final = P[DWIP_COMMIT]
    out("A PROGRESS_LOG lines (n | stamped | first save holding it: time, message | window | note)")
    flagged = []
    for n in range(2, 59):
        line = final[n - 1]
        st = re.match(r"^(\d\d-[A-Za-z]{3}-\d{4}) ([0-9]{2}[:][0-9]{2}) IST", line)
        first = next((k for k, (h, _, _) in enumerate(saves) if len(P[h]) >= n and P[h][n - 1] == line), None)
        if first is None or not st:
            out("A\t%d\tno save holds it, or no time" % n)
            continue
        t_save = saves[first][1]
        t_prev = saves[first - 1][1] if first > 0 else None
        stamp = minutes(st.group(2))
        note = ""
        if stamp > t_save.hour * 60 + t_save.minute and not (t_save.hour == 0 and stamp > 1200):
            note = "STAMPED AFTER THE SAVE THAT FIRST HOLDS IT"
        elif t_prev is not None and (stamp < t_prev.hour * 60 + t_prev.minute) and not (stamp < 60 and
                                                                                        t_prev.hour == 23):
            note = "STAMPED BEFORE THE SAVE BEFORE IT (written later than stamped)"
        if note:
            flagged.append(n)
        tail = re.search(r"\((?:the line|line written|logged|run at)[^)]*\)\s*$", line)
        out("A\t%d\t%s\t%s %s\t(%s, %s]\t%s%s" % (
            n, st.group(2), hm(t_save), saves[first][2], hm(t_prev) if t_prev else "-", hm(t_save), note,
            ("; the line says " + tail.group(0)) if tail else ""))
    out("A lines flagged: %s" % flagged)
    out("")
    # B ----------------------------------------------------------------------------------------------------------
    def sections_open(lines):
        res, cur = set(), None
        for x in lines or []:
            m = re.match(r"^## (\d+)\. ", x)
            if m:
                cur = int(m.group(1))
            elif re.match(r"^# |^## [A-Z]", x):
                cur = None
            if x.strip() == "STATUS: IN PROGRESS":
                res.add(cur if cur is not None else "header or part")
        return res
    prev = None
    out("B save | message | record lines | sections with a STATUS: IN PROGRESS line | sections finished in this save")
    for h, t, msg in saves:
        R = show(h, REC)
        op = sections_open(R)
        fin = sorted(x for x in (prev or set()) - op if isinstance(x, int)) if prev is not None else []
        other = sorted(str(x) for x in (prev or set()) - op if not isinstance(x, int)) if prev is not None else []
        out("B\t%s\t%s\t%s\t%s\t%s\t%s" % (hm(t), h[:8], msg, len(R or []),
                                          sorted(op, key=lambda x: (isinstance(x, str), x if isinstance(x, int) else 0)),
                                          fin + other))
        prev = op
    out("")
    # C ----------------------------------------------------------------------------------------------------------
    t1, t2 = tree(saves[0][0]), tree(saves[1][0])
    ch = sorted([p for p in t2 if p not in t1 or t1[p] != t2[p]] + [p for p in t1 if p not in t2])
    out("C files that differ between %s (%s) and %s (%s): %d" % (saves[0][0][:8], hm(saves[0][1]), saves[1][0][:8],
                                                                 hm(saves[1][1]), len(ch)))
    for p in ch:
        out("C\t%s\t%s" % ("added" if p not in t1 else ("removed" if p not in t2 else "changed"), p))
    out("")
    # D ----------------------------------------------------------------------------------------------------------
    idx = {h: k for k, (h, _, _) in enumerate(saves)}
    s25 = [h for h, _, m in saves if m == "step10-drafter section 25"][0]
    chain = saves[idx[s25]:]
    NUM = re.compile(r"(?<![A-Za-z0-9])\d+(?:\.\d+)?(?![A-Za-z0-9])")
    IDS = re.compile(r"\b(?:[A-Z]{1,3}-\d+[a-z]?|A\d\d-\d\d|A\d\d-U-\d\d|D-U-\d\d|C-b?\d+|IC-\d{3}|RS-\d\d|IS-\d{3}|"
                     r"P\d-[SM]\d{2,3}|B\d\d(?:-TG\d+)?|D-\d\d|S9-[PX]\d\d|N\d)\b")
    STAT = re.compile(r"\b(?:OPEN|AGREED|MATCH|ISSUE|UNKNOWN|CONFIRMED|EXTENDED|NARROWED|CORRECTED|PASS|DRAFT|"
                      r"IN PROGRESS|DONE|retired|approved)\b")
    for (h1, t1_, m1), (h2, t2_, m2) in zip(chain, chain[1:]):
        A1, A2 = show(h1, REC), show(h2, REC)
        out("D record %s (%s) -> %s (%s): %d -> %d lines" % (h1[:8], m1, h2[:8], m2, len(A1), len(A2)))
        sm = difflib.SequenceMatcher(None, A1, A2, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            before = "\n".join(A1[i1:i2])
            after = "\n".join(A2[j1:j2])
            nb, na = sorted(NUM.findall(before)), sorted(NUM.findall(after))
            ib, ia = sorted(set(IDS.findall(before))), sorted(set(IDS.findall(after)))
            sb, sa = sorted(STAT.findall(before)), sorted(STAT.findall(after))
            out("D-\t%s lines %d-%d -> %d-%d\tnumbers equal: %s; IDs equal: %s; status words equal: %s" % (
                tag, i1 + 1, i2, j1 + 1, j2, nb == na, ib == ia, sb == sa))
            if nb != na:
                out("D-\t  numbers only before: %s; only after: %s" % (
                    sorted(set(nb) - set(na)), sorted(set(na) - set(nb))))
            if ib != ia:
                out("D-\t  IDs only before: %s; only after: %s" % (sorted(set(ib) - set(ia)), sorted(set(ia) - set(ib))))
            if sb != sa:
                out("D-\t  status words before: %s; after: %s" % (sb, sa))
            for k in range(i1, min(i2, i1 + 3)):
                out("D-\t  before %d: %s" % (k + 1, lib.excerpt(A1[k], 0, 200)))
            for k in range(j1, min(j2, j1 + 3)):
                out("D-\t  after  %d: %s" % (k + 1, lib.excerpt(A2[k], 0, 200)))
    for nmf in ("draft/work/l99_selfcheck.py", "draft/START_LOG.md", "draft/raw/L99_selfcheck.txt"):
        out("D %s over the last saves:" % nmf)
        prevf = None
        for h, t, msg in chain:
            F = show(h, SUB + "/" + nmf)
            if F is None:
                out("D\t%s %s: absent" % (hm(t), h[:8]))
                prevf = None
                continue
            if prevf is None:
                out("D\t%s %s (%s): %d lines" % (hm(t), h[:8], msg, len(F)))
            else:
                sm = difflib.SequenceMatcher(None, prevf, F, autojunk=False)
                ops = [(tg, i1, i2, j1, j2) for tg, i1, i2, j1, j2 in sm.get_opcodes() if tg != "equal"]
                add = sum(j2 - j1 for tg, i1, i2, j1, j2 in ops)
                rem = sum(i2 - i1 for tg, i1, i2, j1, j2 in ops)
                out("D\t%s %s (%s): %d lines; changed blocks %d (lines taken out %d, put in %d)" % (
                    hm(t), h[:8], msg, len(F), len(ops), rem, add))
                if nmf.endswith("START_LOG.md"):
                    for tg, i1, i2, j1, j2 in ops:
                        for k in range(j1, j2):
                            out("D\t  put in %d: %s" % (k + 1, lib.excerpt(F[k], 0, 160)))
            prevf = F
        if nmf.endswith("L99_selfcheck.txt"):
            first = next((show(h, SUB + "/" + nmf) for h, _, _ in chain if show(h, SUB + "/" + nmf)), None)
            if first:
                r4 = [x for x in first if x.startswith("R4")]
                out("D first saved L99_selfcheck.txt, its R4 lines: %s" % [lib.excerpt(x, 0, 150) for x in r4])
    out("")
    # E ----------------------------------------------------------------------------------------------------------
    for nmf, msg_a, msg_b in (("draft/raw/L02_records.txt", "step10-drafter scripts L02 to L04",
                               "step10-drafter section 9"),
                              ("draft/raw/L03_kd_severity.txt", "step10-drafter scripts L02 to L04",
                               "step10-drafter section 10"),
                              ("draft/raw/L07_oir.txt", "step10-drafter sections 7 and 8",
                               "step10-drafter section 14")):
        ha = [h for h, _, m in saves if m == msg_a][0]
        hb = [h for h, _, m in saves if m == msg_b][0]
        Fa, Fb = show(ha, SUB + "/" + nmf), show(hb, SUB + "/" + nmf)
        sm = difflib.SequenceMatcher(None, Fa, Fb, autojunk=False)
        ops = [(tg, i1, i2, j1, j2) for tg, i1, i2, j1, j2 in sm.get_opcodes() if tg != "equal"]
        out("E %s: %s (%d lines) -> %s (%d lines); change blocks %s" % (
            nmf, ha[:8], len(Fa), hb[:8], len(Fb), [(tg, i1 + 1, i2, j1 + 1, j2) for tg, i1, i2, j1, j2 in ops]))
        for tg, i1, i2, j1, j2 in ops:
            for k in range(i1, min(i2, i1 + 4)):
                out("E\t  taken out %d: %s" % (k + 1, lib.excerpt(Fa[k], 0, 160)))
            for k in range(j1, min(j2, j1 + 3)):
                out("E\t  put in %d: %s" % (k + 1, lib.excerpt(Fb[k], 0, 160)))
    h12 = next(h for h, _, _ in saves if show(h, SUB + "/draft/raw/L12_handoffs.txt"))
    F12 = show(h12, SUB + "/draft/raw/L12_handoffs.txt")
    blk, cur = {}, None
    for x in F12:
        m = re.match(r"^BEGIN TABLE (\S+)$", x)
        if m:
            cur = m.group(1)
            blk[cur] = []
            continue
        if x.startswith("END TABLE"):
            cur = None
            continue
        if cur:
            blk[cur].append(x)
    rows = [x for x in blk.get("L12_13_1", []) if x.startswith("|")][2:]
    out("E first save holding raw/L12_handoffs.txt: %s; its table L12_13_1 has %d data rows" % (h12[:8], len(rows)))
    out("")
    # G: hexadecimal tokens of another length than 8, 40 or 64 in the drafting helper's other files -------------------
    known = set()
    for pf in (os.path.join(lib.ROOT, "inputs", "COMMITTED_PINS.tsv"), os.path.join(lib.ROOT, "inputs",
               "PROVENANCE_PINS.tsv"), os.path.join(lib.ROOT, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv")):
        with open(pf, encoding="utf-8") as f:
            known |= set(re.findall(r"\b[0-9a-f]{64}\b", f.read()))
    commit_cache = {}

    def is_commit(tok):
        if tok not in commit_cache:
            r = subprocess.run(["git", "-C", lib.REPO, "rev-parse", "--verify", "--quiet", tok + "^{commit}"],
                               capture_output=True)
            commit_cache[tok] = r.returncode == 0
        return commit_cache[tok]
    tally = {}
    examples = {}
    for sub in ("raw", "work"):
        d = os.path.join(lib.DRAFT, sub)
        for fn in sorted(os.listdir(d)):
            p = os.path.join(d, fn)
            if not os.path.isfile(p):
                continue
            with open(p, encoding="utf-8") as f:
                for i, x in enumerate(f.read().split("\n"), 1):
                    for m in re.finditer(r"(?<![0-9A-Za-z])[0-9a-f]{7,63}(?![0-9A-Za-z])", x):
                        tok = m.group(0)
                        if len(tok) in (8, 40) or not re.search(r"[a-f]", tok) and not is_commit(tok):
                            continue
                        if any(k.startswith(tok) for k in known):
                            kind = "SHA-256 prefix"
                        elif tok == "970aabf3c78d777d9d34549e021f7c8e756c7bdb"[:len(tok)] or is_commit(tok):
                            kind = "commit ID"
                        else:
                            continue
                        key = ("draft/%s/%s" % (sub, fn), kind, len(tok))
                        tally[key] = tally.get(key, 0) + 1
                        examples.setdefault(key, (i, tok))
    out("G hexadecimal commit IDs and SHA-256 values of another length than 8, 40 or 64 in draft/raw/ and draft/work/ "
        "(outside R09's three files): file | kind | length | places | first place (line, token)")
    for key in sorted(tally):
        out("G\t%s\t%s\t%d\t%d\tline %d: %s" % (key[0], key[1], key[2], tally[key], examples[key][0],
                                               examples[key][1]))
    out("G totals: %s" % {k: sum(v for kk, v in tally.items() if (kk[1], kk[2]) == k) for k in
                          sorted(set((kk[1], kk[2]) for kk in tally))})
    l99 = os.path.join(lib.DRAFT, "raw", "L99_selfcheck.txt")
    ok = bad = 0
    with open(l99, encoding="utf-8") as f:
        for x in f.read().split("\n"):
            m = re.match(r"^R10 \S+ -> raw/(\S+): before ([0-9a-f]{16}); run 1 ([0-9a-f]{16}) \(exit \d+\); run 2 "
                         r"([0-9a-f]{16})", x)
            if m:
                full = hashlib.sha256(open(os.path.join(lib.DRAFT, "raw", m.group(1)), "rb").read()).hexdigest()
                if all(full.startswith(t) for t in m.groups()[1:]):
                    ok += 1
                else:
                    bad += 1
    out("G draft/raw/L99_selfcheck.txt, R10 lines: each 16-character token is the start of its raw file's SHA-256: "
        "%d lines yes, %d no" % (ok, bad))
    out("")
    # H: the save in which each entry of START_LOG's deviation list first appears ------------------------------------
    SL = {h: show(h, SUB + "/draft/START_LOG.md") or [] for h, _, _ in saves}
    heading = [x for x in SL[DWIP_COMMIT] if x.startswith("## Deviations")]
    out("H START_LOG heading: %s" % (heading[0] if heading else None))
    for tag in ("- D1,", "- D2,", "- D3,", "- D4,", "- D5,", "- Reading noted"):
        first = next(((h, t) for h, t, _ in saves if any(x.startswith(tag) for x in SL[h])), None)
        out("H\t%s\tfirst in the save of %s (%s)" % (tag, hm(first[1]) if first else None,
                                                    first[0][:8] if first else None))
    h = lib.write_raw("V84_deviations.txt", OUT)
    print("V84: written; SHA-256 %s" % h)


if __name__ == "__main__":
    main()
