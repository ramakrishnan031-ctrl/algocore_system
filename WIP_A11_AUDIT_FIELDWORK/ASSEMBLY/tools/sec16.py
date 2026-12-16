"""Build AUDIT section 16 (evidence index) by script: frag/sec16.md.
Usage: python3 -I -B sec16.py
The STUDY and its nine evidence files are read at algocore_system 5537631 and their SHA-256 checked against the pins in
tools/pins.txt (stops on a difference); the intent-sources file, the operations file and the ledger are hashed as they
stand; the working inputs are listed with their pinned SHA-256 (checked against the files; stops on a difference).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C  # noqa: E402

ALGO = "/home/user/algocore_system"
TOPIC = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A11_POSITION_MANAGEMENT_PROTECTION_AND_TRADE_EXITS/"
STUDY_ROWS = [
    ("A11_STUDY_2026-12-12.md", "the A11 STUDY (DRAFT at algocore_system main 5537631; 1110 statements)",
     "the factual baseline of every record (the STUDY classifies nothing): sections 3 to 14 (the parts' leads), "
     "15 (the inherited items; section 4), 16 (intent sources as the parts recorded them), 17 (the 18 UNKNOWN items; "
     "section 2.3), 18 (the 197 points; section 2.2), 19 (scope questions; sections 2.9 and 12), 20 (this index)"),
    ("evidence/A11_HANDOFF_RECEIPT_AND_FIRST_PROTECTION_2026-12-12.md", "EV-P1 (P1; STUDY section 3)",
     "part AU1 (section 5)"),
    ("evidence/A11_PROTECTION_FAILURE_RETRIES_AND_EMERGENCY_EXIT_2026-12-12.md", "EV-P2 (P2; STUDY section 4)",
     "part AU2 (section 6)"),
    ("evidence/A11_SMART_TARGET_BREAKEVEN_AND_SL_BREACH_2026-12-12.md", "EV-P3 (P3; STUDY section 5)",
     "part AU3 (section 7)"),
    ("evidence/A11_STRUCTURE_EXITS_EXIT_FILLS_AND_POSITION_CLOSE_2026-12-12.md", "EV-P4 (P4; STUDY section 6)",
     "part AU4 (section 8)"),
    ("evidence/A11_CNC_GTT_PROTECTION_2026-12-12.md", "EV-P5 (P5; STUDY section 7)", "part AU5 (section 9)"),
    ("evidence/A11_SLIPPAGE_AND_SHADOW_RECORDS_2026-12-12.md", "EV-P6 (P6; STUDY section 8)", "part AU6 (section 10)"),
    ("evidence/A11_LIFECYCLE_CONCURRENCY_RESTART_AND_BOUNDARY_MAP_2026-12-12.md",
     "EV-P7 (P7; STUDY sections 9 to 14 and 17 to 19)",
     "part AU7 (section 11); the cross-part tables; the OPEN FOR RAMA items (section 12)"),
    ("evidence/A11_SOURCE_FILE_INVENTORY_2026-12-12.md", "the source-file inventory",
     "the legacy files cited, the FH rows and coverage matrices A (140 functions) and B (38 FH rows): sections 2.6, "
     "2.7 and each part's section n.2.4 and n.2.5"),
    ("evidence/A11_PRIOR_TOPIC_HANDOFFS_2026-12-12.md", "the prior-topic handoffs",
     "the inherited items and records and the register entries: sections 2.4, 2.5, 4 and each part's section n.2.3"),
]
WORK = [
    ("inputs/A11_AUDIT_INVESTIGATION_DIRECTION_FOR_CLAUDE_2026-12-13.txt", "ChatGPT's investigation direction"),
    ("inputs/A11_AUDIT_PLAN_CHECKPOINT_REV1_FOR_CHATGPT_2026-12-13.txt", "the AUDIT plan, Revision 1"),
    ("inputs/A11_AUDIT_ALLOCATION_MANIFEST_REV2_2026-12-13.txt", "the allocation manifest REV2 (694 item lines, one coverage key each)"),
    ("inputs/assembly/A11_AUDIT_CONSOLIDATED_RESOLUTION_AU1_TO_AU7_REV1_2026-12-16.txt",
     "Claude's consolidated resolution of the checks, REV1 (the RESOLUTION)"),
    ("inputs/assembly/A11_AUDIT_RESOLUTION_ANNEX_A_VERDICT_INDEX_2026-12-15.tsv", "its ANNEX A (verdict index)"),
    ("inputs/assembly/A11_AUDIT_COVERAGE_KEYS_2026-12-16.txt", "the coverage keys (694; section 2)"),
]


def pins():
    out = {}
    with open(os.path.join(C.TOOLS, "pins.txt"), encoding="utf-8") as f:
        for ln in f:
            k, p, h = ln.split()
            out[(k, p)] = h
    return out


def main():
    pn = pins()
    rows = ["## 16. Evidence index", "",
            "Made by script (ASSEMBLY/tools/sec16.py). Each SHA-256 of the project files was computed from the file at "
            "algocore_system main 5537631 and checked against its pin; each SHA-256 of the assembly's own files is "
            "the file as it stands at the end of the Round 9 assembly, to be recomputed at commit.", "",
            "### 16.1 The STUDY and its nine evidence files (this topic's folder at algocore_system 5537631)", "",
            "| File | Short name | Used for | SHA-256 |", "|---|---|---|---|"]
    for rel, short, use in STUDY_ROWS:
        exp = pn[("R", TOPIC + rel)]
        got = C.sha256_file(os.path.join(ALGO, TOPIC + rel))
        if got != exp:
            raise SystemExit("STOP: %s SHA-256 differs from its pin" % rel)
        rows.append("| %s | %s | %s | %s |" % (rel, short, use, got))
    isf = os.path.join(C.ASM, "evidence", "A11_AUDIT_INTENT_SOURCES_2026-12-16.md")
    rows += ["", "### 16.2 Made with this AUDIT", "",
             "| File | Content | SHA-256 at the end of the assembly |", "|---|---|---|",
             "| evidence/A11_AUDIT_INTENT_SOURCES_2026-12-16.md | every intent source (IS-001 to IS-504), conflict between "
             "sources (IC-001 to IC-030) and record of Rama's intent (RS-01 to RS-15) cited in this AUDIT; the coverage "
             "of the Document 04 section 5.1 families; the mapping of every local intent-source ID to its IS number "
             "(section 3) | %s |" % C.sha256_file(isf)]
    rows += ["", "### 16.3 Baselines", "",
             "| Repository | Commit | Use |", "|---|---|---|",
             "| trading-system-prod-snapshot (legacy; DEAD / REFERENCE ONLY), branch main | "
             "970aabf3c78d777d9d34549e021f7c8e756c7bdb (D-21) | every code fact of every record, re-proved by each part "
             "at its own file:line and checked by its checker; read-only clone, static reading only, every git grep "
             "with the four D-07 exclusions; its HEAD, clean status and write protection checked at the assembler's "
             "start, at every resume and at the end |",
             "| algocore_system, branch main | 5537631d1fcfc732617cc02c9da02064518fbf51 (the D-54 state) | the STUDY "
             "and its evidence files, the Decision Register, the Open Issues Register and Audit Findings Register (read "
             "only), Documents 04, 06 and 08, the approved A01 to A10 AUDITs and RECONCILED TOPIC RECORDS, the Master "
             "System Investigation Index and the five existing legacy technical records; read only; HEAD and clean "
             "status checked at the assembler's start, at every resume and at the end |"]
    rows += ["", "### 16.4 Working material (not committed; D-17)", "",
             "The seven writers' drafts and the seven checks (their SHA-256 are in each part section's opening "
             "paragraph), the helpers' instructions and logs, the allocation files of the seven parts and the "
             "assembly's working files are working material and are not committed (D-17). The assembly relied on the "
             "inputs below (each checked against its pin at the assembler's start and at every resume) and states what "
             "it did in two files of its own:", "",
             "| File | Content | SHA-256 |", "|---|---|---|"]
    for rel, what in WORK:
        exp = pn[("F", rel)]
        got = C.sha256_file(os.path.join(C.ROOT, rel))
        if got != exp:
            raise SystemExit("STOP: %s SHA-256 differs from its pin" % rel)
        rows.append("| %s | %s | %s |" % (os.path.basename(rel), what, got))
    ops = os.path.join(C.ASM, "ASSEMBLY_OPERATIONS.jsonl")
    led = os.path.join(C.ASM, "ASSEMBLY_LEDGER.tsv")
    with open(ops, encoding="utf-8") as f:
        nops = sum(1 for ln in f if ln.strip())
    with open(led, encoding="utf-8") as f:
        nled = sum(1 for ln in f if ln.strip()) - 1
    rows.append("| ASSEMBLY_OPERATIONS.jsonl | every change made to a draft's text: %d operations (section 14.5) | %s |"
                % (nops, C.sha256_file(ops)))
    rows.append("| ASSEMBLY_LEDGER.tsv | what was done with every ANNEX A row and every RESOLUTION item: %d rows "
                "(section 14.6) | %s |" % (nled, C.sha256_file(led)))
    rows += ["", "The code paths, functions and lines of each item are in its record (sections 5 to 11)."]
    with open(os.path.join(C.TOOLS, "frag", "sec16.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(rows) + "\n")
    print("frag/sec16.md written: %d STUDY files checked against their pins; %d working inputs; %d operations; "
          "%d ledger rows" % (len(STUDY_ROWS), len(WORK), nops, nled))


if __name__ == "__main__":
    main()
