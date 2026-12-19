"""Shared helpers for the A11 step-9 drafting helper's scripts (read-only).

All repository content is read by `git -C REPO show 35a0516:<path>` through subprocess.
Nothing here writes outside /home/user/a11_step9_fieldwork/draft/raw/.
"""
import hashlib
import os
import re
import subprocess

REPO = "/home/user/a11_step9_ro/algocore_system"
COMMIT = "35a0516"
COMMIT_FULL = "35a0516495c0ed0992ceed86247fefc7bac04f56"
FIELD = "/home/user/a11_step9_fieldwork"
INPUTS = FIELD + "/inputs"
RAW = FIELD + "/draft/raw"

A11DIR = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
          "A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/")
AUDIT = A11DIR + "A11_AUDIT_2026-12-16.md"
STUDY = A11DIR + "A11_STUDY_2026-12-12.md"
INTENT = A11DIR + "evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md"
REGDIR = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
AFR = REGDIR + "AUDIT_FINDINGS_REGISTER_2026-11-06.md"
OIR = REGDIR + "OPEN_ISSUES_REGISTER_2026-11-05.md"
TCR = REGDIR + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
DR = REGDIR + "DECISION_REGISTER_2026-11-04.md"
SI = REGDIR + "SOURCE_INVENTORY_2026-11-04.md"

_cache = {}


def git(*args):
    """Run a read-only git command in REPO and return stdout bytes."""
    r = subprocess.run(["git", "-C", REPO] + list(args), stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, check=False)
    if r.returncode != 0:
        raise RuntimeError("git %s failed: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace")))
    return r.stdout


def show_bytes(path, commit=COMMIT):
    key = (commit, path)
    if key not in _cache:
        _cache[key] = git("show", "%s:%s" % (commit, path))
    return _cache[key]


def show_lines(path, commit=COMMIT):
    """Lines of the file (no line endings); index 0 is line 1."""
    return show_bytes(path, commit).decode("utf-8").split("\n")


def exists(path, commit=COMMIT):
    r = subprocess.run(["git", "-C", REPO, "cat-file", "-e", "%s:%s" % (commit, path)],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    return r.returncode == 0


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


class Out:
    """Collects raw output lines and writes them to raw/<name> at close."""

    def __init__(self, name):
        self.name = name
        self.lines = []

    def w(self, *parts):
        self.lines.append(" ".join(str(p) for p in parts))

    def close(self):
        os.makedirs(RAW, exist_ok=True)
        p = os.path.join(RAW, self.name)
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")
        return p


def find_line(lines, pattern, start=0, end=None, regex=False):
    """1-based line number of the first match at or after 0-based index start."""
    end = len(lines) if end is None else end
    for i in range(start, end):
        if (re.search(pattern, lines[i]) if regex else pattern in lines[i]):
            return i + 1
    return None
