#!/usr/bin/env python3
"""V81 — part C: presence of the drafting helper's output on the temporary branch (step9-checker's own script).

Reads only: draft/ and PROGRESS_LOG.md in the field folder, briefs/, draft/START_LOG.md (brief SHA-256 lines),
inputs/checker/DRAFTER_OUTPUT_PINS.tsv and inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt (as data); DWIP at
5e0d9262 through read-only git (ls-tree, show, log, rev-parse). Writes raw/V81_branch.txt. Deterministic: no time
of the run is written; commit times are the commits' own, shown in IST (UTC+05:30).
A. draft/ here against WIP_A11_FIELDWORK/STEP9/draft/ at 5e0d9262, file by file (SHA-256), with entry types.
B. PROGRESS_LOG.md lines 1 to 55 against the branch copy (the hand-back says it lacks the last line).
C. The saves on the branch (git log 5e0d9262 -- WIP_A11_FIELDWORK/STEP9), oldest first: time, message, files changed
   under STEP9, and the PROGRESS_LOG.md lines (1 to 55) that name the commit or its backup label.
D. The briefs on the branch (STEP9/briefs/) at 5e0d9262 and through the saves, against briefs/ now and the SHA-256
   values the drafting helper's START_LOG.md records.
E. The hand-back's file list (line count, SHA-256) against the files here and on the branch.
No author names or addresses are read or written.
"""
import datetime
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib  # noqa: E402

DC = "5e0d9262f7a4ddace35dc4b15785561f46bf2e26"
STEP = "WIP_A11_FIELDWORK/STEP9/"
OUT = []


def w(s=""):
    OUT.append(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def dgit(*args):
    return lib.git(*args, repo=lib.DWIP)


def ist(ts):
    t = datetime.datetime(1970, 1, 1) + datetime.timedelta(seconds=int(ts) + 19800)
    return t.strftime("%d-%b-%Y %H:%M:%S")


def ls_tree(commit, prefix):
    """{path: (mode, type, blob)} for every entry under prefix (recursive)."""
    raw = dgit("ls-tree", "-r", "-z", "--full-tree", commit, "--", prefix)
    res = {}
    for ent in raw.split(b"\0"):
        if not ent:
            continue
        meta, path = ent.split(b"\t", 1)
        mode, typ, blob = meta.decode().split(" ")
        res[path.decode("utf-8")] = (mode, typ, blob)
    return res


def blob_bytes(commit, path):
    return dgit("show", "%s:%s" % (commit, path))


def local_files(root):
    res = {}
    for dp, dns, fns in os.walk(root):
        dns.sort()
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            rel = os.path.relpath(p, root)
            st = os.lstat(p)
            kind = "file"
            if os.path.islink(p):
                kind = "link"
            elif st.st_nlink > 1:
                kind = "file (hard links %d)" % st.st_nlink
            with open(p, "rb") as fh:
                res[rel] = (kind, fh.read())
        for dn in dns:
            if os.path.islink(os.path.join(dp, dn)):
                res[os.path.relpath(os.path.join(dp, dn), root)] = ("link to a folder", b"")
    return res


def nlines(b):
    return b.count(b"\n")


# ---------------------------------------------------------------------------------------------------------------
w("V81 — part C: the drafting helper's output on the temporary branch (step9-checker)")
w("DWIP at %s (git rev-parse HEAD: %s); branch folder %s" % (DC, dgit("rev-parse", "HEAD").decode().strip(), STEP))
w("")

# A ---------------------------------------------------------------------------------------------------------------
w("A. draft/ here against %sdraft/ at 5e0d9262, file by file (SHA-256)" % STEP)
here = local_files(lib.DRAFT)
tree_all = ls_tree(DC, STEP)
br = {p[len(STEP + "draft/"):]: v for p, v in tree_all.items() if p.startswith(STEP + "draft/")}
names = sorted(set(here) | set(br))
n_eq = n_diff = n_here = n_br = 0
rows = []
for n in names:
    if n not in br:
        n_here += 1
        rows.append("  %s | here %s | branch - | ONLY HERE (%s)" % (n, sha(here[n][1]), here[n][0]))
        continue
    mode, typ, blob = br[n]
    bb = blob_bytes(DC, STEP + "draft/" + n)
    if n not in here:
        n_br += 1
        rows.append("  %s | here - | branch %s | mode %s | ONLY ON THE BRANCH" % (n, sha(bb), mode))
        continue
    hb = here[n][1]
    if hb == bb and here[n][0] == "file":
        n_eq += 1
        rows.append("  %s | %s | %s | mode %s | EQUAL" % (n, sha(hb), sha(bb), mode))
    else:
        n_diff += 1
        rows.append("  %s | here %s (%s) | branch %s | mode %s | DIFFERENT" % (n, sha(hb), here[n][0], sha(bb), mode))
w("  files here: %d; on the branch: %d; EQUAL %d; DIFFERENT %d; ONLY HERE %d; ONLY ON THE BRANCH %d"
  % (len(here), len(br), n_eq, n_diff, n_here, n_br))
OUT.extend(rows)
odd = sorted("%s (mode %s, %s)" % (p, v[0], v[1]) for p, v in tree_all.items()
             if v[0] not in ("100644", "100755") or v[1] != "blob" or "/.git/" in "/" + p + "/"
             or p.rsplit("/", 1)[-1] == ".git")
w("  entries under %s that are not plain files (links, submodules, an entry named .git): %s"
  % (STEP, "; ".join(odd) if odd else "none"))
w("  entries under %s at 5e0d9262, by folder: %s" % (STEP, ", ".join(
    "%s %d" % (k, v) for k, v in sorted(
        {(p[len(STEP):].split("/")[0] if "/" in p[len(STEP):] else p[len(STEP):]):
         sum(1 for q in tree_all if (q[len(STEP):].split("/")[0] if "/" in q[len(STEP):] else q[len(STEP):]) ==
             (p[len(STEP):].split("/")[0] if "/" in p[len(STEP):] else p[len(STEP):])) for p in tree_all}.items()))))
pins = []
with open(os.path.join(lib.F, "inputs/checker/DRAFTER_OUTPUT_PINS.tsv"), encoding="utf-8") as fh:
    for ln in fh.read().split("\n"):
        if ln and not ln.startswith("#"):
            pins.append(ln.split("\t"))
pin_files = [p for p in pins if p[0] == "file" and p[3].startswith("draft/")]
ok = 0
bad = []
for kind, s, size, path in pin_files:
    rel = path[len("draft/"):]
    if rel in br and sha(blob_bytes(DC, STEP + path)) == s:
        ok += 1
    else:
        bad.append(path)
w("  inputs/checker/DRAFTER_OUTPUT_PINS.tsv: %d draft/ files pinned; pinned SHA-256 equal to the branch copy: %d;"
  " not equal or absent: %s" % (len(pin_files), ok, ", ".join(bad) if bad else "none"))
other_pins = [p for p in pins if not (p[0] == "file" and p[3].startswith("draft/"))]
for p in other_pins:
    w("  other pin line: %s" % " | ".join(p))
w("")

# B ---------------------------------------------------------------------------------------------------------------
w("B. PROGRESS_LOG.md lines 1 to 55 against %sPROGRESS_LOG.md at 5e0d9262" % STEP)
with open(os.path.join(lib.F, "PROGRESS_LOG.md"), "rb") as fh:
    pl = fh.read()
pl_lines = pl.split(b"\n")
first55 = b"".join(x + b"\n" for x in pl_lines[:55])
w("  here: lines 1 to 55 (the drafting helper's lines; the checking helper appends after them): SHA-256 %s"
  % sha(first55))
pinned55 = [p for p in other_pins if "PROGRESS_LOG" in p[-1]]
for p in pinned55:
    w("  pinned (%s): %s -> %s" % (p[-1], p[1], "MATCH" if p[1] == sha(first55) else "NO MATCH"))
bl = blob_bytes(DC, STEP + "PROGRESS_LOG.md")
bl_lines = bl.split(b"\n")
w("  branch copy: %d lines, SHA-256 %s" % (nlines(bl), sha(bl)))
k = nlines(bl)
w("  branch copy equal to lines 1 to %d here, byte for byte: %s" % (
    k, "YES" if bl == b"".join(x + b"\n" for x in pl_lines[:k]) else "NO"))
missing = [i + 1 for i in range(55) if i >= len(bl_lines) - 1 or bl_lines[i] != pl_lines[i]]
w("  lines among 1 to 55 here that the branch copy does not hold at the same place: %s"
  % (", ".join(str(x) for x in missing) if missing else "none"))
for i in missing:
    w("    line %d here: %s" % (i, pl_lines[i - 1].decode("utf-8")[:150]))
hb_txt = open(os.path.join(lib.F, "inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt"), encoding="utf-8").read()
m = re.search(r"The PROGRESS_LOG line that records this backup[^.]*\.", hb_txt)
w("  the hand-back says: %s" % (m.group(0) if m else "(sentence not found)"))
w("  confirmed: %s" % ("YES (the branch copy is lines 1 to 54; line 55 records the backup of 5e0d9262)"
                       if missing == [55] and k == 54 and b"@ 5e0d9262" in pl_lines[54] else "NO"))
w("")

# C ---------------------------------------------------------------------------------------------------------------
w("C. Saves on the branch: git log 5e0d9262 -- %s (oldest first), against PROGRESS_LOG.md lines 1 to 55" % STEP)
log = dgit("log", "--format=%H%x09%P%x09%at%x09%ct%x09%s", DC, "--", STEP).decode("utf-8")
commits = []
for ln in log.split("\n"):
    if ln.strip():
        h, par, at, ct, subj = ln.split("\t", 4)
        commits.append((h, par, at, ct, subj))
commits.reverse()
log55 = [x.decode("utf-8") for x in pl_lines[:55]]
id_lines = {}
for i, t in enumerate(log55, 1):
    for mm in re.finditer(r"@ ([0-9a-f]{8})\b", t):
        id_lines.setdefault(mm.group(1), []).append(i)
known = set()
w("  commits: %d" % len(commits))
for n, (h, par, at, ct, subj) in enumerate(commits, 1):
    known.add(h[:8])
    lab = re.match(r"WIP A11 step 9: (.*?) \(temporary branch; never merged into main\)$", subj)
    label = lab.group(1) if lab else subj
    ns = dgit("show", "--format=", "--name-status", "--no-renames", h, "--", STEP).decode("utf-8")
    cnt = {}
    flist = []
    for x in ns.split("\n"):
        if x.strip():
            st = x.split("\t")[0][0]
            cnt[st] = cnt.get(st, 0) + 1
            flist.append("%s %s" % (st, x.split("\t")[-1][len(STEP):]))
    by_id = id_lines.get(h[:8], [])
    base = re.sub(r" \((?:rerun after scan fix)\)$", "", label)
    by_label = [i for i, t in enumerate(log55, 1) if ('"%s"' % base) in t]
    hm = ist(ct)[12:17]
    same_min = [i for i, t in enumerate(log55, 1) if t.startswith(ist(ct)[:11] + " " + hm)]
    w("  %2d. %s | committed %s IST | authored %s IST | parents %d | \"%s\"" % (
        n, h[:8], ist(ct), ist(at), len(par.split()), label))
    w("      files under STEP9: %s | log lines naming its ID: %s | naming its label in quotes: %s | log lines"
      " of the same minute: %s" % (
          ", ".join("%s %d" % (k2, v) for k2, v in sorted(cnt.items())) or "none",
          ", ".join(map(str, by_id)) or "none", ", ".join(map(str, by_label)) or "none",
          ", ".join(map(str, same_min)) or "none"))
    w("      changed: %s" % "; ".join(sorted(flist)))
w("")
w("  log lines 1 to 55 recording a backup or naming a commit ID:")
for i, t in enumerate(log55, 1):
    ids = re.findall(r"@ ([0-9a-f]{8})\b", t)
    if ids or re.search(r"(?i)backup", t):
        out_w = []
        if "SAVED AND VERIFIED" in t:
            out_w.append("SAVED AND VERIFIED")
        if "FAILED" in t:
            out_w.append("FAILED")
        w("    line %d (%s): %s; IDs %s; among the commits: %s" % (
            i, t[:21], " and ".join(out_w) or "no outcome word", ", ".join(ids) or "none",
            ", ".join("%s %s" % (x, "yes" if x in known else "NO") for x in ids) or "-"))
w("  commits not named by ID in lines 1 to 55: %s" % (
    ", ".join("%s (\"%s\")" % (h[:8], re.sub(r"^WIP A11 step 9: | \(temporary branch; never merged into main\)$", "",
                                              s)) for h, _p, _a, _c, s in commits if h[:8] not in id_lines) or "none"))
w("  IDs named in lines 1 to 55 that are not among the commits: %s" % (
    ", ".join(sorted(x for x in id_lines if x not in known)) or "none"))
w("")

# D ---------------------------------------------------------------------------------------------------------------
w("D. Briefs on the branch (%sbriefs/) against briefs/ now and the drafting helper's START_LOG.md" % STEP)
bbr = {p[len(STEP + "briefs/"):]: v for p, v in tree_all.items() if p.startswith(STEP + "briefs/")}
now = {}
for fn in sorted(os.listdir(os.path.join(lib.F, "briefs"))):
    with open(os.path.join(lib.F, "briefs", fn), "rb") as fh:
        now[fn] = fh.read()
for fn in sorted(set(bbr) | set(now)):
    b1 = sha(blob_bytes(DC, STEP + "briefs/" + fn)) if fn in bbr else "-"
    b2 = sha(now[fn]) if fn in now else "-"
    w("  %s | branch at 5e0d9262 %s | briefs/ now %s | %s" % (
        fn, b1, b2, "EQUAL" if b1 == b2 else ("ONLY NOW" if b1 == "-" else ("ONLY ON THE BRANCH" if b2 == "-"
                                                                             else "DIFFERENT"))))
sl = open(os.path.join(lib.DRAFT, "START_LOG.md"), encoding="utf-8").read().split("\n")
for i, t in enumerate(sl, 1):
    mm = re.match(r"^([0-9a-f]{64})\s+\S*/briefs/(\S+)$", t)
    if mm:
        b1 = sha(blob_bytes(DC, STEP + "briefs/" + mm.group(2))) if mm.group(2) in bbr else "-"
        w("  draft/START_LOG.md line %d: %s %s; branch copy at 5e0d9262 %s" % (
            i, mm.group(2), mm.group(1)[:8], "EQUAL" if b1 == mm.group(1) else "not equal (%s)" % b1[:8]))
blog = dgit("log", "--format=%H%x09%ct", DC, "--", STEP + "briefs").decode("utf-8")
w("  commits that change %sbriefs/: %s" % (STEP, "; ".join(
    "%s %s IST" % (x.split("\t")[0][:8], ist(x.split("\t")[1])) for x in reversed(blog.split("\n")) if x.strip())))
first = commits[0][0]
fb = ls_tree(first, STEP + "briefs/")
w("  briefs at the first save %s: %s" % (first[:8], "; ".join(
    "%s %s" % (p[len(STEP + "briefs/"):], sha(blob_bytes(first, p))[:8]) for p in sorted(fb))))
w("")

# E ---------------------------------------------------------------------------------------------------------------
w("E. The hand-back's file list (line count, SHA-256) against the files here and on the branch")
cur = None
e_ok = 0
e_bad = []
for ln in hb_txt.split("\n"):
    if ln.startswith("Scripts in "):
        cur = "draft/work/"
    elif ln.startswith("Raw outputs in "):
        cur = "draft/raw/"
    elif ln.startswith("### Files"):
        cur = ""
    elif ln.startswith("### ") and cur is not None and not ln.startswith("### Files"):
        cur = None
    mm = re.match(r"^- `?(?:/home/user/a11_step9_fieldwork/)?([^`:]+)`?: (\d+)(?: lines)?, ([0-9a-f]{64})$", ln)
    if mm and cur is not None:
        rel = mm.group(1) if "/" in mm.group(1) or cur == "" else cur + mm.group(1)
        lp = os.path.join(lib.F, rel)
        hbts = open(lp, "rb").read() if os.path.isfile(lp) else None
        if rel == "PROGRESS_LOG.md":
            hbts = first55
        br_b = None
        if rel.startswith("draft/") and rel[len("draft/"):] in br:
            br_b = blob_bytes(DC, STEP + rel)
        elif rel == "PROGRESS_LOG.md":
            br_b = None
        st_here = (hbts is not None and nlines(hbts) == int(mm.group(2)) and sha(hbts) == mm.group(3))
        st_br = "n/a" if br_b is None else ("equal" if (nlines(br_b) == int(mm.group(2)) and sha(br_b) ==
                                                        mm.group(3)) else "NOT EQUAL")
        if st_here and st_br in ("equal", "n/a"):
            e_ok += 1
        else:
            e_bad.append(rel)
        w("  %s | stated %s lines, %s | here %s | branch %s" % (
            rel, mm.group(2), mm.group(3)[:8], "equal" if st_here else "NOT EQUAL", st_br))
w("  entries: %d equal; not equal: %s (PROGRESS_LOG.md is taken as its lines 1 to 55; the branch holds 54)"
  % (e_ok, ", ".join(e_bad) if e_bad else "none"))

lib.write_raw("V81_branch.txt", OUT)
print("V81: %d lines" % len(OUT))
