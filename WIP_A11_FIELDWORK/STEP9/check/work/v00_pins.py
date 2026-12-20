#!/usr/bin/env python3
"""step9-checker, pin check (d) of the prompt, with a scripted cross-check of pin checks (a) to (c).

Reads only: REPO (git show / git log / git rev-parse at 35a0516), DWIP (git rev-parse), inputs/, tools/, briefs/,
draft/ and PROGRESS_LOG.md. Writes only check/raw/V00_pins.txt (and prints the same text).
Deterministic: no timestamps; lists in the order of the pin files; directory walks sorted.
"""
import hashlib
import os
import stat
import subprocess
import sys

F = "/home/user/a11_step9_fieldwork"
REPO = "/home/user/a11_step9_ro/algocore_system"
DWIP = "/home/user/a11_step9_ro/wip_drafter"
COMMIT = "35a0516"
OUT = os.path.join(F, "check", "raw", "V00_pins.txt")

EXPECT_HEAD = {
    REPO: "35a0516495c0ed0992ceed86247fefc7bac04f56",
    DWIP: "5e0d9262f7a4ddace35dc4b15785561f46bf2e26",
}
EXPECT_FILES = [
    ("550f806d310039217ea93298074b09c5f6797af4a1aa24cba4ed3ab6312df9e4", "tools/backup_wip_step9.sh"),
    ("67acaae52a5dedaa91516bb10cbc1a8815671b05d115bb22262d97afb95b96d5", "tools/scan_identifiers.py"),
    ("c9d44ccb6b8640a0c5ded99102ec3e27d74278fb0ec4be1870cc3fd6a7373192", "briefs/BRIEF_STEP9_COMMON.md"),
    ("c863037fe24cf1d13ef63b308d030def67409de7b39ab7a74c8fb2148e545adc", "briefs/BRIEF_STEP9_CHECKER.md"),
    ("1026abb8f4091aa958e59aee8aba9ce0ca27359dc97e02f1c9351fd511a15ddf", "briefs/BRIEF_STEP9_DRAFTER.md"),
    ("681084a4cdd11708d221298809ca152708d6c2d24de44e3d9414ed617d6ddbde", "inputs/COMMITTED_PINS.tsv"),
    ("3539234aa7d47b29d97022f94a1d5eca340800b26dacc8fa20fbc3f6e824f38d", "inputs/PROVENANCE_PINS.tsv"),
    ("2a81c60a7d5131db9ae666b1184e8843fcf8e681d3411f79222e9c066690d936", "inputs/checker/DRAFTER_OUTPUT_PINS.tsv"),
    ("fdc5034d4429aec86153f97e5c1b1613c1e8e7126ac5537ad672f524de7c6762",
     "inputs/checker/DRAFTER_HANDBACK_2026-12-20.txt"),
]

out = []
fails = []


def emit(s=""):
    out.append(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo] + list(args), capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout


def read_file(path):
    with open(path, "rb") as fh:
        return fh.read()


def data_lines(path):
    rows = []
    for ln in read_file(path).decode("utf-8").split("\n"):
        if ln == "" or ln.startswith("#"):
            continue
        rows.append(ln.split("\t"))
    return rows


# ---------------------------------------------------------------- cross-check of (a) to (c)
emit("V00 PIN CHECKS (step9-checker) - scripted; prompt items (a) to (c) cross-checked, item (d) in full")
emit("")
emit("== (a) heads (git rev-parse HEAD) ==")
for repo in (REPO, DWIP):
    got = git(repo, "rev-parse", "HEAD").decode().strip()
    ok = got == EXPECT_HEAD[repo]
    emit("%s  %s  expected %s  %s" % ("MATCH" if ok else "DIFFERS", repo, EXPECT_HEAD[repo], got))
    if not ok:
        fails.append("(a) " + repo)
emit("")
emit("== (b), (c) sha256 of tools, briefs and input lists ==")
for exp, rel in EXPECT_FILES:
    got = sha(read_file(os.path.join(F, rel)))
    ok = got == exp
    emit("%s  %s  %s" % ("MATCH" if ok else "DIFFERS", got, rel))
    if not ok:
        fails.append("(b/c) " + rel)

# ---------------------------------------------------------------- (d1) COMMITTED_PINS.tsv
emit("")
emit("== (d1) inputs/COMMITTED_PINS.tsv: sha256 and bytes of git show %s:<path>; last commit by git log -1 ==" % COMMIT)
rows = data_lines(os.path.join(F, "inputs", "COMMITTED_PINS.tsv"))
n_ok = 0
for path, exp_sha, exp_bytes, exp_last in rows:
    blob = git(REPO, "show", "%s:%s" % (COMMIT, path))
    got_sha = sha(blob)
    got_bytes = str(len(blob))
    got_last = git(REPO, "log", "-1", "--format=%H", COMMIT, "--", path).decode().strip()
    ok_sha = got_sha == exp_sha
    ok_bytes = got_bytes == exp_bytes
    ok_last = got_last.startswith(exp_last)
    ok = ok_sha and ok_bytes and ok_last
    n_ok += ok
    emit("%s  sha256 %s  bytes %s %s  last %s %s  %s" % (
        "MATCH" if ok else "DIFFERS", "=" if ok_sha else "!= " + got_sha, got_bytes, "=" if ok_bytes else "!= " + exp_bytes,
        exp_last, "=" if ok_last else "!= " + got_last[:8], path))
    if not ok:
        fails.append("(d1) " + path)
emit("committed pins: %d lines, %d match" % (len(rows), n_ok))

# ---------------------------------------------------------------- (d2) PROVENANCE_PINS.tsv
emit("")
emit("== (d2) inputs/PROVENANCE_PINS.tsv: sha256 and bytes of inputs/<copied path> ==")
rows = data_lines(os.path.join(F, "inputs", "PROVENANCE_PINS.tsv"))
n_ok = 0
listed = set()
for rel, exp_sha, exp_bytes, _src in rows:
    listed.add(rel)
    p = os.path.join(F, "inputs", rel)
    if not os.path.isfile(p) or os.path.islink(p):
        emit("MISSING  %s" % rel)
        fails.append("(d2) missing " + rel)
        continue
    b = read_file(p)
    ok = sha(b) == exp_sha and str(len(b)) == exp_bytes
    n_ok += ok
    emit("%s  bytes %s  %s" % ("MATCH" if ok else "DIFFERS", len(b), rel))
    if not ok:
        fails.append("(d2) " + rel)
emit("provenance pins: %d lines, %d match" % (len(rows), n_ok))
present = []
for root, dirs, files in os.walk(os.path.join(F, "inputs", "provenance")):
    dirs.sort()
    for fn in sorted(files):
        present.append(os.path.relpath(os.path.join(root, fn), os.path.join(F, "inputs")))
unlisted = sorted(set(present) - listed)
emit("files under inputs/provenance/: %d; not listed in PROVENANCE_PINS.tsv: %d%s" % (
    len(present), len(unlisted), "" if not unlisted else " -> " + "; ".join(unlisted)))

# ---------------------------------------------------------------- (d3) DRAFTER_OUTPUT_PINS.tsv
emit("")
emit("== (d3) inputs/checker/DRAFTER_OUTPUT_PINS.tsv: every draft/ file (none missing, none extra) and "
     "PROGRESS_LOG.md lines 1 to 55 ==")
rows = data_lines(os.path.join(F, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv"))
n_ok = 0
listed = set()
for kind, exp_sha, exp_bytes, rel in rows:
    p = os.path.join(F, rel)
    if kind == "file":
        listed.add(rel)
        st = os.lstat(p) if os.path.lexists(p) else None
        if st is None or not stat.S_ISREG(st.st_mode):
            emit("MISSING OR NOT A REGULAR FILE  %s" % rel)
            fails.append("(d3) " + rel)
            continue
        b = read_file(p)
        ok = sha(b) == exp_sha and str(len(b)) == exp_bytes
        n_ok += ok
        emit("%s  bytes %s  links %d  %s" % ("MATCH" if ok else "DIFFERS", len(b), st.st_nlink, rel))
        if not ok:
            fails.append("(d3) " + rel)
    elif kind == "lines1-55":
        b = read_file(p)
        idx = -1
        for _ in range(55):
            idx = b.index(b"\n", idx + 1)
        head = b[:idx + 1]
        total_lines = b.count(b"\n") + (0 if b.endswith(b"\n") or not b else 1)
        ok = sha(head) == exp_sha and str(len(head)) == exp_bytes
        n_ok += ok
        emit("%s  first 55 lines: bytes %d  (file now %d bytes, %d lines)  %s" % (
            "MATCH" if ok else "DIFFERS", len(head), len(b), total_lines, rel))
        if not ok:
            fails.append("(d3) " + rel + " lines 1-55")
    else:
        emit("UNKNOWN KIND %s  %s" % (kind, rel))
        fails.append("(d3) kind " + kind)
emit("drafter output pins: %d lines, %d match" % (len(rows), n_ok))
present = []
special = []
for root, dirs, files in os.walk(os.path.join(F, "draft")):
    dirs.sort()
    for d in dirs:
        if os.path.islink(os.path.join(root, d)):
            special.append(os.path.relpath(os.path.join(root, d), F))
    for fn in sorted(files):
        full = os.path.join(root, fn)
        st = os.lstat(full)
        if not stat.S_ISREG(st.st_mode):
            special.append(os.path.relpath(full, F))
        present.append(os.path.relpath(full, F))
extra = sorted(set(present) - listed)
missing = sorted(listed - set(present))
emit("files under draft/: %d; listed: %d; extra (not listed): %d%s; missing: %d%s; links/special: %d%s" % (
    len(present), len(listed), len(extra), "" if not extra else " -> " + "; ".join(extra), len(missing),
    "" if not missing else " -> " + "; ".join(missing), len(special), "" if not special else " -> " + "; ".join(special)))
if extra or missing or special:
    fails.append("(d3) draft/ file set")

emit("")
emit("RESULT: %s" % ("ALL PIN CHECKS MATCH" if not fails else "PIN CHECK FAILURES: " + " | ".join(fails)))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
print("\n".join(out))
sys.exit(0 if not fails else 1)
