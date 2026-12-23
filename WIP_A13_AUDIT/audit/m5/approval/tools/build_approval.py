"""Build the A13 approval files (all from main 0feddade and the reviewed record).
usage: build_approval.py OUT   (approval of 23-Dec-2026, 09:54 IST, with P1 (a) and P2 (a))"""
import hashlib, os, subprocess, sys
OUT = sys.argv[1]
HHMM, WORDS = "09:54", "Option A — Approve with (a) for both P1 and P2."
REPO = "/home/user/algocore_system/"
BASE = "0feddade8b6707a0acc054424549c3f8cc2d2589"
T = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A13_KILL_SWITCH_CIRCUIT_BREAKERS_FAILURE_AND_RECOVERY/")
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
REC = "A13_RECONCILED_TOPIC_RECORD_2026-12-23.md"
DRAFT = "/mnt/project-files/a13/m5/package_rev1/" + REC
DRAFT_SHA = "f01db6bda5ec0c952c109cadef36d81a23edfe966d5c22af80aa3c00b0b8d645"
sha = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()
git = lambda p: subprocess.run(["git", "-C", REPO, "show", BASE + ":" + p], check=True,
                               capture_output=True).stdout.decode("utf-8")
files = {}


def one(s, old, new):
    assert s.count(old) == 1, (s.count(old), old[:120])
    return s.replace(old, new)


def eol(s, lineno, start, add):
    """Append text to one line, which must begin with `start`."""
    L = s.split("\n")
    assert L[lineno - 1].startswith(start), (lineno, L[lineno - 1][:80])
    L[lineno - 1] = L[lineno - 1].rstrip() + add
    return "\n".join(L)


def setline(s, lineno, start, new):
    L = s.split("\n")
    assert L[lineno - 1].startswith(start), (lineno, L[lineno - 1][:80])
    L[lineno - 1] = new
    return "\n".join(L)


APP = "approved by Rama on 2026-12-23 with the A13 topic package (Decision Register, D-66)"
RH = "Approved by Rama on 2026-12-23 with the A13 topic package (Decision Register, D-66): status marked APPROVED; content unchanged."

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY, AUDIT = "A13_STUDY_2026-12-22.md", "A13_AUDIT_2026-12-22.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the STUDY of topic A13 (Document 04, section 4, step 4), "
            "Revision 2, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). Checked by "
            "the two independent helpers (D-65), corrected, and completed after ChatGPT's review of Revision 1; Revision 2 passed by "
            "ChatGPT's step-5 review (22-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + " The 14 corrections and additions to it are applied in the RECONCILED TOPIC RECORD "
        "(its section 6.2), not here (Rama's decision on that record's point P1, D-66).")
files[T + STUDY] = s

EV = ["A13_KILL_SWITCH_STATE_ENFORCEMENT_AND_FLATTEN_2026-12-22.md", "A13_TRIGGERS_CALLBACKS_AND_CIRCUIT_BREAKERS_2026-12-22.md",
      "A13_HALT_RESUME_RESTART_AND_RECOVERY_2026-12-22.md", "A13_SOURCE_FILE_INVENTORY_2026-12-22.md",
      "A13_PRIOR_TOPIC_HANDOFFS_2026-12-22.md"]
for f in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — evidence for the A13 STUDY, Revision 2, " + APP +
                ". Checked by the two independent helpers (D-65), each finding re-verified by Claude, and completed after ChatGPT's "
                "review of Revision 1; Revision 2 passed by ChatGPT's step-5 review (22-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH)
    files[p] = s

IS = "evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md"
s = git(T + IS)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the intent-sources evidence file of the A13 AUDIT "
            "(Document 04, section 4, step 6; D-65, M3), Revision 1, " + APP + ". Checked by an independent helper and corrected "
            "(AUDIT, section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + IS] = s

s = git(T + AUDIT)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the AUDIT of topic A13 (Document 04, section 4, step 6; "
            "D-65, M3), Revision 1, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. Checked by two "
            "independent helpers and corrected (section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + AUDIT] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
raw = open(DRAFT, encoding="utf-8").read()
assert sha(raw) == DRAFT_SHA
r = raw
r = setline(r, 3, "**Status:** DRAFT", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A13 (Document 04, section 4, "
            "steps 9 and 10; D-65, M5), the topic's authoritative document, " + APP + ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", " At the approval, 2026-12-23, after ChatGPT's package review of the same day (step 12) "
        "passed every file, with no required correction: Rama's approval and decisions on points P1 and P2 (D-66) recorded in "
        "section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6.2, 22.2 and 23); section 24 gives "
        "the hashes of the topic files as marked APPROVED beside those at `0feddade`; status marked APPROVED; no finding, result, "
        "classification, severity word, KNOWN DEFECT position, count, ID, owner, treatment or issue status changed.")
r = one(r, "(Revision 2, committed at `42ea5a15` as DRAFT; passed by ChatGPT's step-5 review of 22-Dec-2026)",
        "(Revision 2, committed at `42ea5a15` as DRAFT; passed by ChatGPT's step-5 review of 22-Dec-2026; marked APPROVED with this "
        "record)")
r = one(r, "(Revision 1, committed at `8ff645b0` as DRAFT; passed by ChatGPT's step-7 review of 23-Dec-2026)",
        "(Revision 1, committed at `8ff645b0` as DRAFT; passed by ChatGPT's step-7 review of 23-Dec-2026; marked APPROVED with this "
        "record)")
r = one(r, "D-28, D-61, D-64 and D-65;", "D-28, D-61 and D-64 to D-66 (D-66: the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-66).")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-66).")
r = one(r, "Each with the evidence and the options. None is decided here.",
        "Each with the evidence and the options as they were put to Rama. ChatGPT's package review of 23-Dec-2026 advised option (a) "
        "on both. Rama decided them on 23-Dec-2026 with the approval of the package (D-66); each decision is given at the end of its "
        "point.")
DEC = " *Rama's decision (23-Dec-2026, D-66):* option (a)"
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        ": the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "that work on the baseline could still fill.\n", "that work on the baseline could still fill." + DEC +
        ": A13 may close with A13-01 to A13-06 open and visible and the three records UNKNOWN / NOT ESTABLISHED. Closing resolves none "
        "of them and authorises no Phase 2 work.\n")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the six evidence files are marked APPROVED with Rama's approval "
        "of the package (D-66; Document 07, section 6.3).")
r = one(r, "The position on the date of this version, for the review and the decision. A13 is not closed.",
        "The position at Rama's approval of the package (23-Dec-2026; D-66). A13 is not closed: after ChatGPT has verified "
        "the approval commit, a separate closure commit (Topic Completion Register only) follows, and A13 is CLOSED, with its open items "
        "carried forward, when that commit too has been pushed and verified by ChatGPT.")
r = one(r, "| ChatGPT has reviewed every file of the package | not yet: step 12 |",
        "| ChatGPT has reviewed every file of the package | met: step 12, 23-Dec-2026, every file passed, no required correction |")
r = one(r, "| Rama has approved the final document | not yet: step 13 |",
        "| Rama has approved the final document | met: step 13, 23-Dec-2026 (D-66) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-65, "
        "D1) |", "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the closure commit, after "
        "ChatGPT's verification (D-61, clarification 5; D-65, D1) |")
r = one(r, "The closure as a whole: with Rama's decision on point P2 |",
        "The closure as a whole: agreed on 23-Dec-2026 with the approval (section 22.1, point P2; D-66) |")
r = one(r, "All in this topic's folder, as committed at `0feddade`; the hashes were computed by program from that commit. The "
        "registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        "The files this record was written from, as committed at `0feddade`; the hashes were computed by program from that commit. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: only their status and revision-history lines changed. The registers record "
        "the approval in the versions named in D-66.")
rows = [f"| `{f}` | `{sha(files[T + f])}` |" for f in [STUDY, AUDIT] + ["evidence/" + e for e in EV] + [IS]]
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("`A13_AUDIT_2026-12-22.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of 23-Dec-2026, Document 04, section 4, "
           "step 7, and committed at `8ff645b0`; not approved by Rama)")
SRC_NEW = ("`A13_AUDIT_2026-12-22.md` (APPROVED, approved by Rama on 2026-12-23 with the A13 topic package (Decision Register, D-66); "
           "Revision 1; passed by ChatGPT's step-7 review of 23-Dec-2026, Document 04, section 4, step 7, and committed at `8ff645b0`)")
ST_OLD = "(`A13_STUDY_2026-12-22.md`, DRAFT; committed at `42ea5a15`)"
ST_NEW = "(`A13_STUDY_2026-12-22.md`, APPROVED with the package; committed at `42ea5a15`)"
GATE = "for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's PASS of that diff"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `8ff645b0`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `8ff645b0`; the approval keeps every line in place.")
s = one(s, "**Entries:** 51, proposed: 48 ISSUE-category items and 3 ",
        "**Entries:** 51, approved by Rama on 2026-12-23 with the A13 topic package (D-66): 48 ISSUE-category items and 3 ")
s = eol(s, 5, "**Revision history:**", " Eighty-second version, 2026-12-23: A13's topic package approved by Rama on 23-Dec-2026 "
        "(D-66): the A13 source line records the AUDIT and the STUDY as APPROVED and the entries line the 51 A13 entries as approved; "
        "wording only; " + GATE + "; no entry, treatment, status, count or classification changed; the A01 to A12 sections unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = eol(s, 5, "**Revision history:**", " Ninety-first version, 2026-12-23: A13's topic package approved by Rama on 23-Dec-2026 "
        "(D-66): the A13 source line records the AUDIT and the STUDY as APPROVED; A13's 6 entries stay open as recorded; " + GATE +
        "; no answer, reading, issue status, treatment decision or count changed; every entry unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-66" not in s
s = eol(s, 5, "**Revision history:**", " Forty-eighth version, 2026-12-23: decision D-66 (the approval of the A13 topic package, with "
        "Rama's decisions on points P1 and P2 of the record's section 22.1), Rama's decision of 23-Dec-2026.")
D66 = f"""## D-66 — Approval of the A13 topic package

| Field | Entry |
|---|---|
| Decision ID | D-66 |
| Date | 2026-12-23 |
| Subject | The A13 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-65, M5) and the two points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1) |
| Exact decision | Rama approves the complete A13 topic package: the RECONCILED TOPIC RECORD (`{REC}`) as A13's authoritative topic document, with the STUDY (Revision 2), the AUDIT (Revision 1) and the six evidence files (the STUDY's five and the AUDIT's intent-sources file), and the A13 entries of the registers: the Audit Findings Register's 51 entries and A13 treatment decisions, the Open Issues Register's entries A13-01 to A13-06 and the Topic Completion Register's entry A13. On the two points: (P1) option (a): the STUDY's content stays as committed; the 14 corrections and additions to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): A13 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A13-01 to A13-06, each of which stays open, and the three UNKNOWN / NOT ESTABLISHED records (KE-19, BK-10 and RV-16), which stay without treatment. The STUDY, the AUDIT and the six evidence files are marked APPROVED with their content unchanged. This approval does not close A13. After ChatGPT has verified the pushed approval commit, a separate closure commit (Topic Completion Register only) follows; A13 is CLOSED when that closure change has been reviewed and approved as required, committed, pushed and verified by ChatGPT (Document 04, section 11; D-61, clarification 5; D-65, D1). Closing resolves no open item; no V2 requirement is created, the Phase 2 considerations (one for each of the eleven treatment groups and of the three questions) stay carried forward, not approved, and no Phase 2 work is authorised. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, owner, treatment, issue status or count changes. |
| Rationale | ChatGPT's step-12 review of 23-Dec-2026 passed every file of the package with no required correction and no blocking minor point, and advised option (a) on each of the two points; Claude had suggested the same. Every A13 issue has been raised with Rama and its treatment or OPEN status recorded. P1 keeps the history of the reviewed STUDY and follows A12's approval (D-64); under P2 no open item hides a gap in the evidence that work on the baseline could still fill. |
| Evidence | ChatGPT's step-12 review and Claude's review request of 23-Dec-2026 (not kept as files, D-17); the record as reviewed, SHA-256 {DRAFT_SHA}, before the approval marking; the STUDY, the AUDIT and the six evidence files as committed at `0feddade` (their hashes, before and after the marking, are in the record's section 24). |
| Rama approval | Rama's message in the Claude chat on 23-Dec-2026 ({HHMM} IST), after ChatGPT's PASS, in answer to Claude's decision card "Approve the A13 package, with ChatGPT's advice on both points?", whose first option was "Approve, with (a) for P1 and P2": "{WORDS}" That option stated that Claude commits and pushes the approval once ChatGPT passes the exact changes. |
| Affected documents | The A13 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the six evidence files); the Audit Findings Register (82nd version); the Open Issues Register (91st version); the Topic Completion Register (159th version). |
| Status | APPROVED. A13 is not closed by this decision or by the approval commit: first ChatGPT verifies the pushed approval commit; then the separate closure commit (Topic Completion Register only) is reviewed and approved as required, committed, pushed and verified by ChatGPT, and A13 is CLOSED. The next topic, A14, may start only after A13's closure is verified (D-23). |
"""
END = "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
assert s.endswith(END) and s.count(END) == 1
s = s[:-len(END)] + "\n" + D66 + END
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A13 "))
b = next(i for i, l in enumerate(L) if i > a and (l.startswith("## ") or l.startswith("**Related documents")))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    v = one(v, "IN PROGRESS, since 2026-12-22: opened on", "IN PROGRESS from 2026-12-22: opened on")
    v = one(v, "Next, M5 (D-65; steps 9 to 13), not started. This version of the entry was submitted for ChatGPT's review of its "
            "exact diff and for Rama's separate approval of its commit.",
            "ChatGPT verified the commit that records them (`0feddade`, PUSH VERIFIED, 23-Dec-2026). M5 (D-65; steps 9 to 13) "
            "followed on 23-Dec-2026: the study and the audit reconciled with the registers (step 9; 53 checks by program, all passed; "
            "one known difference in the names of owners, which changes nothing, is recorded in the record's section 9.3), the "
            "RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above. This version of the "
            "entry was submitted for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's "
            "PASS of that diff.")
    return ("APPROVED BY RAMA, on 2026-12-23 (Decision Register, D-66), after ChatGPT's review of every package file (step 12, "
            "23-Dec-2026: every file passed, no required correction), with Rama's decisions on the two points of the record's section "
            "22.1 (P1 and P2, option (a) each). A13 is not closed: after ChatGPT has verified the approval commit, a separate closure commit "
            "(this register only) follows, and A13 is CLOSED when that commit too has been pushed and verified by ChatGPT. UNDER REVIEW earlier on "
            "2026-12-23: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the AUDIT and their six "
            "committed evidence files) submitted for ChatGPT's review of every file (Document 04, section 4, steps 11 and 12), after "
            "the study and the audit had been reconciled (steps 9 and 10); as for A12, that submission had no commit of its own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A13_STUDY_2026-12-22.md`, DRAFT, in the topic folder",
      "`A13_STUDY_2026-12-22.md`, APPROVED by Rama on 2026-12-23 with the topic package (D-66); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 13), all DRAFT.",
      "(listed in the STUDY, section 13), all APPROVED with the package (D-66)."))
field("AUDIT", lambda v: one(one(one(one(v, "`A13_AUDIT_2026-12-22.md`, Revision 1, DRAFT, in the topic folder",
      "`A13_AUDIT_2026-12-22.md`, Revision 1, APPROVED by Rama on 2026-12-23 with the topic package (D-66), in the topic folder"),
      "IC-01 to IC-21), DRAFT.", "IC-01 to IC-21), APPROVED with it."),
      "Its section 8 holds the notes on the STUDY, whose files are unchanged.",
      "Its section 8 holds the notes on the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD applies them, with four "
      "further facts of the AUDIT's records (its section 6.2; D-66, P1)."),
      "in step 8 on 23-Dec-2026; the AUDIT is unchanged.", "in step 8 on 23-Dec-2026; the AUDIT's content is unchanged."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}`, APPROVED by Rama on 2026-12-23 (D-66), the authoritative A13 document; written by Claude in step 10 (D-65, M5) "
      "from the committed STUDY, AUDIT, evidence files and registers at `0feddade`, after the reconciliation checks of step 9; "
      "submitted with the topic package for ChatGPT's review (step 12), which passed it on 23-Dec-2026 with no required correction; "
      "Rama's approval and decisions recorded in it (D-66); committed with the approval. Its section 7 records the check of the "
      "five existing legacy technical records (Document 08, section 9), which stay unchanged. Its section 22.1 put two points to "
      "Rama, who chose option (a) at each on 23-Dec-2026 (D-66)."))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      "Approved by Rama on 2026-12-23 (Decision Register, D-66): the complete A13 topic package, after ChatGPT's review of every "
      "file (Document 07, section 6.3)."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", " Hundred-and-fifty-ninth version, 2026-12-23: A13 APPROVED BY RAMA on 23-Dec-2026 "
        "(Decision Register, D-66), after ChatGPT's review of every package file the same day passed the package, with Rama's "
        "decisions on points P1 and P2 of the record's section 22.1 (option (a) each); the Status field records also ChatGPT's "
        "verification of the register commit `0feddade`, the reconciliation (steps 9 and 10) and the package submission; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval; A13 is not closed: a separate closure "
        "commit follows ChatGPT's verification of the approval commit. This version was submitted for ChatGPT's review of its exact diff; Rama approved its commit in "
        "advance, subject to ChatGPT's PASS of that diff. No other entry or topic changed.")
files[TCR] = s

for p, s in files.items():
    q = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(q), exist_ok=True)
    open(q, "w", encoding="utf-8", newline="\n").write(s)
print(len(files), "files written")
for p in sorted(files):
    print(sha(files[p])[:8], files[p].count("\n"), os.path.basename(p))
