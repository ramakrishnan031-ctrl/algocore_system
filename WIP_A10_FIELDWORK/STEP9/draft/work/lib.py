# Read-only helpers: load committed files at 0899107 via git show (no writes to the repository).
import subprocess, re
REPO = "/home/claude/algocore_system"
COMMIT = "0899107697e614d3838b1e6ec6f341b0ef15ebbb"
TOPIC = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/"
REG = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
PATHS = {
 "AUDIT": TOPIC + "A10_AUDIT_2026-12-09.md",
 "STUDY": TOPIC + "A10_STUDY_2026-12-09.md",
 "IS": TOPIC + "evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md",
 "P1": TOPIC + "evidence/A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md",
 "P2": TOPIC + "evidence/A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md",
 "P3": TOPIC + "evidence/A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md",
 "P5": TOPIC + "evidence/A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md",
 "PRIOR": TOPIC + "evidence/A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md",
 "INV": TOPIC + "evidence/A10_SOURCE_FILE_INVENTORY_2026-12-09.md",
 "AFR": REG + "AUDIT_FINDINGS_REGISTER_2026-11-06.md",
 "OIR": REG + "OPEN_ISSUES_REGISTER_2026-11-05.md",
 "TCR": REG + "TOPIC_COMPLETION_REGISTER_2026-11-04.md",
 "DR": REG + "DECISION_REGISTER_2026-11-04.md",
}
def show(path, commit=COMMIT):
    return subprocess.run(["git","-C",REPO,"show",f"{commit}:{path}"],capture_output=True,check=True).stdout.decode("utf-8")
def load(key, commit=COMMIT):
    return show(PATHS[key], commit)
def lines(key, commit=COMMIT):
    return load(key, commit).split("\n")

FIELD_RE = re.compile(r"^- \*\*([^*]+?):\*\* ?(.*)$")
def audit_records(L=None):
    """Return dict id -> {line, title, fields{name:(line,text)}} for '##### XX-nn — title' blocks."""
    if L is None: L = lines("AUDIT")
    recs = {}; cur=None
    for i,l in enumerate(L, start=1):
        m = re.match(r"^##### ((?:AE|AS|AL|AX)-\d+) — (.*)$", l)
        if m:
            cur = {"id":m.group(1),"line":i,"title":m.group(2),"fields":{}}
            recs[m.group(1)] = cur; continue
        if l.startswith("#") and not l.startswith("#####"):
            cur=None; continue
        if cur is not None:
            f = FIELD_RE.match(l)
            if f:
                name=f.group(1)
                base=re.sub(r" \(.*\)$","",name)
                if base not in cur["fields"]:
                    cur["fields"][base] = (i, f.group(2))
    return recs

def section_range(L, heading_prefix):
    s=None
    for i,l in enumerate(L, start=1):
        if s is None and l.startswith(heading_prefix):
            s=i; lvl=len(l)-len(l.lstrip("#")); continue
        if s is not None and l.startswith("#"):
            lv=len(l)-len(l.lstrip("#"))
            if lv<=lvl: return (s,i-1)
    return (s,len(L))

def table_rows(L, start, end):
    rows=[]
    for i in range(start-1,end):
        l=L[i]
        if l.startswith("|") and not re.match(r"^\|[-: |]+\|$", l):
            cells=[c.strip() for c in split_row(l)]
            rows.append((i+1,cells))
    return rows

def split_row(l):
    # split a markdown table row on | not inside backticks
    out=[];cur="";tick=False
    s=l.strip()
    if s.startswith("|"): s=s[1:]
    if s.endswith("|"): s=s[:-1]
    prev=""
    for ch in s:
        if ch=="|" and prev=="\\":
            cur+=ch; prev=ch; continue
        if ch=="|":
            out.append(cur);cur=""
        else: cur+=ch
        prev=ch
    out.append(cur)
    return out
