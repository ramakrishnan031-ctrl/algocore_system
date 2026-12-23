"""Shared helpers of the A16 M5 request and report generators."""
import hashlib, os, re, runpy, shutil, subprocess, sys
W = "/home/user/a16_work/m5/"; OUTROOT = os.environ.get("A16_OUT", "/mnt/project-files/a16/m5/")
TOP = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/"
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
LINE = "-" * 91
rd = lambda p: open(p, encoding="utf-8").read()
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
shb = lambda b: hashlib.sha256(b).hexdigest()
def show(repo, rev, p): return subprocess.run(["git", "-C", repo, "show", f"{rev}:{p}"], capture_output=True, check=True).stdout
def now():
    e = {"TZ": "Asia/Kolkata", "PATH": "/bin:/usr/bin", "LC_ALL": "C"}
    return subprocess.run(["date", "+%d-%b-%Y|%H:%M"], env=e, capture_output=True, text=True).stdout.strip().split("|")
def write(path, t, width=140):
    assert not re.search(r"/(?:home|tmp|mnt)/", t), re.search(r".{0,40}/(?:home|tmp|mnt)/.{0,40}", t).group(0)
    assert not re.search(r"\bTEST\b(?! VALUES)|\{[a-zA-Z_]+\}|\bNone\b(?! [a-z])", t) or os.environ.get("A16_TEST"), "test or template text left"
    os.makedirs(os.path.dirname(path), exist_ok=True); open(path, "w", encoding="utf-8", newline="\n").write(t)
    print(sha(path)[:8], t.count("\n"), "lines, longest", max(map(len, t.split("\n"))), path)
