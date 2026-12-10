import subprocess,re
REPO="/home/claude/algocore_system"; C="0899107"
T="doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A10_ORDER_CREATION_PLACEMENT_AND_ENTRY_PROTOCOLS/"
files=[("A10_STUDY_2026-12-09.md","the STUDY (Revision 3, DRAFT; passed by ChatGPT's step-5 review, 09-Dec-2026)"),
("A10_AUDIT_2026-12-09.md","the AUDIT (Revision 4, DRAFT; passed by ChatGPT's step-7 review, 09-Dec-2026)"),
("evidence/A10_ENTRY_HANDOFF_AND_ORDER_CONSTRUCTION_2026-12-09.md","P1: entry routes, construction, `place()` before submission (P1-S001 to P1-S131 and P1-M01 to P1-M07: 138; STUDY 13)"),
("evidence/A10_ENTRY_PROTOCOLS_AND_BROKER_SUBMISSION_2026-12-09.md","P2: protocols, engines, submission, failure handling, OrderManager writes (P2-S001 to P2-S144 and P2-M01 to P2-M07: 151; STUDY 13)"),
("evidence/A10_FILL_ACKNOWLEDGEMENT_AND_ENTRY_LIFECYCLE_2026-12-09.md","P3 and the carve-out addendum: fill map, handlers, B1, handoff, carve-out facts (P3-S001 to P3-S134, P3-M01 to P3-M06, P3A-S001 to P3A-S021 and P3A-M01: 162; STUDY 13)"),
("evidence/A10_BOUNDARY_MAP_CONFIGURATION_CONCURRENCY_AND_RECOVERY_2026-12-09.md","P5: A11/A12 pointers, configuration, concurrency, restart, leads, intent sources (P5-S001 to P5-S053, P5-S058 to P5-S092 and P5-M01 to P5-M07: 95; STUDY 13)"),
("evidence/A10_PRIOR_TOPIC_HANDOFFS_2026-12-09.md","the 140-item map; the eleven D-49 items; the 26 + 6 Open Issues Register entries (P5-S054 to P5-S057; STUDY 13)"),
("evidence/A10_SOURCE_FILE_INVENTORY_2026-12-09.md","the 87 legacy files cited, with line counts at the baseline (INV-S01 to INV-S04; STUDY 13)"),
("evidence/A10_AUDIT_INTENT_SOURCES_2026-12-09.md","the intent sources (IS-001 to IS-214), conflicts (IC-001 to IC-028) and records of Rama's decisions and answers and legacy attributions (RS-01 to RS-12) (AUDIT 3)")]
def git(*a): return subprocess.run(["git","-C",REPO]+list(a),capture_output=True,check=True).stdout
study13={}
s=git("show",f"{C}:{T}A10_STUDY_2026-12-09.md").decode()
for m in re.finditer(r"\| `(A10_[A-Z_]+_2026-12-09\.md)` \|.*\| ([0-9a-f]{64}) \|", s): study13[m.group(1)]=m.group(2)
rows=["| File | Content last changed (first committed) | SHA-256 (at `0899107`) | Lines | What it holds |","|---|---|---|---:|---|","| `A10_RECONCILED_TOPIC_RECORD_2026-12-10.md` | not committed (DRAFT) | — (this record) | — | this record |"]
for f,desc in files:
    b=git("show",f"{C}:{T}{f}")
    import hashlib
    h=hashlib.sha256(b).hexdigest()
    n=b.count(b"\n")
    last=git("log","-1","--format=%h",C,"--",T+f).decode().strip()
    first=git("log","--diff-filter=A","--format=%h",C,"--",T+f).decode().split()[-1]
    base=f.split("/")[-1]
    if base in study13: assert study13[base]==h,(base,)
    rows.append(f"| `{f}` | `{last}` (`{first}`) | `{h}` | {n:,} | {desc} |")
assert len(study13)==6
src=open("sec_D2.md").read()
open("sec_D2_built.md","w").write(src.replace("@@EVIDENCE_TABLE@@","\n".join(rows)))
print("\n".join(rows))
