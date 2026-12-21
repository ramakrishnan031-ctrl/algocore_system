#!/usr/bin/env python3
"""V00 pin checks (step10-checker). Read-only.

Checks, writing the full result to check/raw/V00_pins.txt:
  A. REPO and DWIP heads, and the SHA-256 of the tools, briefs and input lists, against the values in the prompt.
  B. every line of inputs/COMMITTED_PINS.tsv: SHA-256 and bytes of `git show 10a51ac6:<path>`; last commit of the path.
  C. every line of inputs/PROVENANCE_PINS.tsv: SHA-256 and bytes of inputs/<copied path>.
  D. every line of inputs/checker/DRAFTER_OUTPUT_PINS.tsv: each draft/ file (no file missing, none extra), and the
     first 58 lines of PROGRESS_LOG.md.
No timestamps in the output. Exit code 0 only if every check passes.
"""
import hashlib
import os
import subprocess
import sys

ROOT = "/home/user/a11_step10_fieldwork"
REPO = "/home/user/a11_step10_ro/algocore_system"
DWIP = "/home/user/a11_step10_ro/wip_drafter"
COMMIT = "10a51ac6"
OUT = os.path.join(ROOT, "check", "raw", "V00_pins.txt")

EXPECTED_HEADS = [
    (REPO, "10a51ac602cec8a4e7c77c12e1e47b9972aa4bd1"),
    (DWIP, "3b75837bdf5e507e2ea2b518ceb8dbdc03a3f6f5"),
]
EXPECTED_FILES = [
    ("bed2bcf48167834e9288b6adc92ebbe4cf5858abe07a1e624e59b5ca64a40d21", "tools/backup_wip_step10.sh"),
    ("67acaae52a5dedaa91516bb10cbc1a8815671b05d115bb22262d97afb95b96d5", "tools/scan_identifiers.py"),
    ("0330b369ba0ca54c54fb2d98bdc92e81dac780fb8d7bea0de67e67bca2c55cdc", "briefs/BRIEF_STEP10_COMMON.md"),
    ("61eea79e6fe7427d8d1f1c5b0c2d12f83fedeb280886feecf8d72903cbb2c167", "briefs/BRIEF_STEP10_CHECKER.md"),
    ("5d9a4570f14a2f0ca7af087a1e6fa1dbd7daebbe4feb70cdc02d7eff5862b5f4", "briefs/BRIEF_STEP10_DRAFTER.md"),
    ("18617babd50782e3daa58a9e227073c7ba741fcd3f046aa686e7ff7222e92c5d", "inputs/COMMITTED_PINS.tsv"),
    ("faf3db4f1d2beb151eeed6883a2a0926735b52121eaeb2091ead20ed074db944", "inputs/PROVENANCE_PINS.tsv"),
    ("7786fb2df67e4b63c7883072ec63a65c9653b4b7be65656c85c555ba75d95e87", "inputs/checker/DRAFTER_OUTPUT_PINS.tsv"),
    ("2ecdc4c236b544820be56db0aba4b2170bed9a054fc0d15febc735838e3ce94b",
     "inputs/checker/DRAFTER_HANDBACK_2026-12-21.txt"),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo] + list(args), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout


def read(path):
    with open(path, "rb") as f:
        return f.read()


def tsv_rows(path):
    rows = []
    for n, line in enumerate(read(path).decode("utf-8").split("\n"), 1):
        if not line or line.startswith("#"):
            continue
        rows.append((n, line.split("\t")))
    return rows


def main():
    out = []
    fails = 0

    out.append("V00 PIN CHECKS (step10-checker)")
    out.append("")
    out.append("A. HEADS AND FILE HASHES AGAINST THE PROMPT")
    for repo, exp in EXPECTED_HEADS:
        got = git(repo, "rev-parse", "HEAD").decode().strip()
        ok = got == exp
        fails += 0 if ok else 1
        out.append("%s\thead\t%s\texpected %s\t%s" % ("PASS" if ok else "FAIL", got, exp, repo))
    for exp, rel in EXPECTED_FILES:
        got = sha(read(os.path.join(ROOT, rel)))
        ok = got == exp
        fails += 0 if ok else 1
        out.append("%s\tsha256\t%s\texpected %s\t%s" % ("PASS" if ok else "FAIL", got, exp, rel))
    out.append("")

    out.append("B. inputs/COMMITTED_PINS.tsv (sha256 and bytes of git show %s:<path>; last commit of the path)" % COMMIT)
    rows = tsv_rows(os.path.join(ROOT, "inputs", "COMMITTED_PINS.tsv"))
    nb = 0
    for n, cols in rows:
        if cols[0] == "path":
            continue
        path, exp_sha, exp_bytes, exp_last = cols[0], cols[1], cols[2], cols[3]
        data = git(REPO, "show", "%s:%s" % (COMMIT, path))
        got_sha, got_bytes = sha(data), str(len(data))
        last = git(REPO, "log", "-1", "--format=%H", COMMIT, "--", path).decode().strip()
        ok_sha = got_sha == exp_sha
        ok_bytes = got_bytes == exp_bytes
        ok_last = last.startswith(exp_last)
        ok = ok_sha and ok_bytes and ok_last
        fails += 0 if ok else 1
        nb += 1
        out.append("%s\tline %d\tsha256 %s (%s)\tbytes %s (%s)\tlast %s (%s)\t%s" % (
            "PASS" if ok else "FAIL", n, got_sha, "=" if ok_sha else "DIFFERS from " + exp_sha,
            got_bytes, "=" if ok_bytes else "DIFFERS from " + exp_bytes,
            last[:8], "=" if ok_last else "DIFFERS from " + exp_last, path))
    out.append("entries checked: %d" % nb)
    out.append("")

    out.append("C. inputs/PROVENANCE_PINS.tsv (sha256 and bytes of inputs/<copied path>)")
    nc = 0
    for n, cols in tsv_rows(os.path.join(ROOT, "inputs", "PROVENANCE_PINS.tsv")):
        rel, exp_sha, exp_bytes = cols[0], cols[1], cols[2]
        data = read(os.path.join(ROOT, "inputs", rel))
        got_sha, got_bytes = sha(data), str(len(data))
        ok = got_sha == exp_sha and got_bytes == exp_bytes
        fails += 0 if ok else 1
        nc += 1
        out.append("%s\tline %d\tsha256 %s\tbytes %s\tinputs/%s" % ("PASS" if ok else "FAIL", n, got_sha, got_bytes, rel))
    out.append("entries checked: %d" % nc)
    out.append("")

    out.append("D. inputs/checker/DRAFTER_OUTPUT_PINS.tsv (draft/ files; PROGRESS_LOG.md lines 1 to 58)")
    listed = {}
    nd = 0
    for n, cols in tsv_rows(os.path.join(ROOT, "inputs", "checker", "DRAFTER_OUTPUT_PINS.tsv")):
        kind, exp_sha, exp_bytes, rel = cols[0], cols[1], cols[2], cols[3]
        nd += 1
        if kind == "file":
            listed[rel] = n
            p = os.path.join(ROOT, rel)
            if not os.path.isfile(p) or os.path.islink(p):
                fails += 1
                out.append("FAIL\tline %d\tMISSING or not a regular file\t%s" % (n, rel))
                continue
            data = read(p)
        elif kind == "lines1-58":
            lines = read(os.path.join(ROOT, rel)).split(b"\n")
            data = b"\n".join(lines[:58]) + b"\n"
        else:
            fails += 1
            out.append("FAIL\tline %d\tunknown kind %s\t%s" % (n, kind, rel))
            continue
        got_sha, got_bytes = sha(data), str(len(data))
        ok = got_sha == exp_sha and got_bytes == exp_bytes
        fails += 0 if ok else 1
        out.append("%s\tline %d\t%s\tsha256 %s\tbytes %s\t%s" % ("PASS" if ok else "FAIL", n, kind, got_sha, got_bytes, rel))
    out.append("entries checked: %d (files listed: %d)" % (nd, len(listed)))
    present = []
    special = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "draft")):
        dirnames.sort()
        for d in dirnames:
            if os.path.islink(os.path.join(dirpath, d)):
                special.append(os.path.relpath(os.path.join(dirpath, d), ROOT))
        for f in sorted(filenames):
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, ROOT)
            if os.path.islink(p) or not os.path.isfile(p):
                special.append(rel)
            present.append(rel)
    extra = sorted(set(present) - set(listed))
    missing = sorted(set(listed) - set(present))
    out.append("files present under draft/: %d" % len(present))
    out.append("files listed but missing: %d%s" % (len(missing), "" if not missing else " " + ", ".join(missing)))
    out.append("files present but not listed (extra): %d%s" % (len(extra), "" if not extra else " " + ", ".join(extra)))
    out.append("links or special files under draft/: %d%s" % (len(special), "" if not special else " " + ", ".join(special)))
    fails += len(extra) + len(missing) + len(special)
    out.append("")
    out.append("RESULT: %s (failures: %d)" % ("ALL PASS" if fails == 0 else "FAIL", fails))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
