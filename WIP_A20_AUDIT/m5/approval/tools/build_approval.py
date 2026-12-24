"""Build the A20 approval files (from the verified register commit and the record that ChatGPT reviewed).
usage: build_approval.py CFG OUT   (option (a) on P1 and P2; another choice needs a change of the texts below)"""
import hashlib, os, runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); OUT = sys.argv[2]
REPO, BASE, REC, DRAFT, DAY, ISO = (C[k] for k in ("REPO", "BASE", "REC", "DRAFT", "DAY", "ISO"))
N8, REVDAY, M5DAY = BASE[:8], C["REVDAY"], C["M5DAY"]
T = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A20_PRE_FLIGHT_ORCHESTRATION_AND_READINESS_CHECKS/")
G = "doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/"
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


APP = f"approved by Rama on {ISO} with the A20 topic package (Decision Register, D-73)"
RH = f"Approved by Rama on {ISO} with the A20 topic package (Decision Register, D-73): status marked APPROVED; content unchanged."
NOTFINAL = "no underlying finding, interpretation or proposed future-system treatment"
NOHELP = "Checked by Claude against its sources in a separate pass; no independent helper checked it (D-72, D3)"

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY, AUDIT = "A20_STUDY_2026-12-24.md", "A20_AUDIT_2026-12-24.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the STUDY of topic A20 (Document 04, section 4, step 4), Revision 1, " + APP +
            "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). " + NOHELP +
            "; passed, as Revision 1, by ChatGPT's step-5 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + " The 32 corrections and additions to it are applied in the RECONCILED TOPIC RECORD "
        "(its section 6.2), not here (Rama's decision on that record's point P1, D-73).")
files[T + STUDY] = s

EV = ["A20_FRAMEWORK_PHASES_AND_RESULTS_2026-12-24.md", "A20_READINESS_CHECKS_2026-12-24.md",
      "A20_DECLARED_TIMES_READERS_AND_PREDECESSOR_2026-12-24.md", "A20_SOURCE_FILE_INVENTORY_2026-12-24.md",
      "A20_PRIOR_TOPIC_HANDOFFS_2026-12-24.md"]
for f in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT — evidence for the A20 STUDY.", "**Status:** APPROVED — evidence for the A20 STUDY, " + APP +
                ". " + NOHELP + "; passed, with the STUDY's Revision 1, by ChatGPT's step-5 review (24-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH)
    files[p] = s

IS = "evidence/A20_AUDIT_INTENT_SOURCES_2026-12-24.md"
s = git(T + IS)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the intent-sources evidence file of the A20 AUDIT "
            "(Document 04, section 4, step 6; D-72, M3), Revision 1, " + APP + ". Checked by Claude against the sources, with the AUDIT, in "
            "three separate passes; no independent helper checked it (D-72, D3; AUDIT, section 15.1)" +
            "; passed, with the AUDIT's Revision 1, by ChatGPT's step-7 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + IS] = s

s = git(T + AUDIT)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the AUDIT of topic A20 (Document 04, section 4, step 6; "
            "D-72, M3), Revision 1, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. Checked by "
            "Claude against the code and its sources in three separate passes; no independent helper checked it (D-72, D3; section 15.1); "
            "passed, as Revision 1, by ChatGPT's step-7 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + AUDIT] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
r = open(DRAFT, encoding="utf-8").read()
assert sha(r) == C["DRAFT_SHA"]
r = setline(r, 3, "**Status:** DRAFT, Revision 1", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A20 (Document 04, "
            "section 4, steps 9 and 10; D-72, M5), Revision 1, the topic's authoritative document, " + APP +
            ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", f" At the approval, {DAY}, after ChatGPT's focused package review of {REVDAY} (step 12) "
        "had passed Revision 1 and with it every file, with no required point left: Rama's approval and decisions on points P1 and P2 "
        "(D-73) recorded in section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6.2, 16, 22.2 and "
        "23); the one minor wording that the review suggested, in the second condition of section 23.2, applied on Rama's decision; "
        f"section 24 gives the hashes of the topic files as marked APPROVED beside those at `{N8}`; status marked APPROVED; no "
        "finding, result, classification, severity word, KNOWN DEFECT position, count, ID, owner, treatment or issue status changed.")
r = one(r, "(committed at `10ee3054` as DRAFT; its Revision 1 passed ChatGPT's step-5 review of 24-Dec-2026)",
        "(committed at `10ee3054` as DRAFT; its Revision 1 passed ChatGPT's step-5 review of 24-Dec-2026; marked APPROVED with this record)")
r = one(r, "(Revision 1, committed at `2a64280b` as DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026)",
        "(Revision 1, committed at `2a64280b` as DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026; marked APPROVED with this "
        "record)")
r = one(r, "D-61, D-67 and D-72;", "D-61, D-67, D-72 and D-73 (the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-73).")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-73).")
r = one(r, "It is to be recorded in the Decision Register with the entry on the package.",
        "It is recorded in the Decision Register with the approval of the package (D-73).")
r = one(r, "Each with the evidence and the options. None is decided here.",
        f"Each with the evidence and the options as they were put to Rama. ChatGPT's package reviews of {REVDAY} advised option (a) "
        f"on both, on P2 after Revision 1. Rama decided them on {DAY} with the approval of the package (D-73); each decision is given at "
        "the end of its point.")
DEC = f" *Rama's decision ({DAY}, D-73):* option (a)"
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        ": the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.\n",
        "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill." + DEC +
        ": A20 may close with A20-01 to A20-04 open and visible, the three records UNKNOWN / NOT ESTABLISHED and the five conflicts "
        "unresolved with their findings. Closing resolves none of them and authorises no Phase 2 work.\n")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the six evidence files are marked APPROVED with Rama's approval "
        "of the package (D-73; Document 07, section 6.3).")
r = one(r, "The position on the date of this version, for the review and the decision. A20 is not approved and not closed.",
        f"The position at Rama's approval of the package ({DAY}; D-73). A20 is not closed: after ChatGPT has verified "
        "the approval commit, a separate closure commit (Topic Completion Register only) follows, and A20 is CLOSED, with its open items "
        "carried forward, when that commit too has been pushed and verified by ChatGPT.")
r = one(r, "| the review of 24-Dec-2026 covered all nine files and passed the other eight; this record did not pass, on one point, which "
        "Revision 1 corrects. Not yet: the focused review of Revision 1 (step 12) |",
        f"| met: step 12, {REVDAY}: the first review passed the eight other files and asked for one correction in this record "
        "(REQUIRED-01); the focused review passed Revision 1 and with it the complete package, with no required point left and one "
        "minor wording, which is applied (section 23.2) |")
r = one(r, "| Rama has approved the final document | not yet: step 13 |",
        f"| Rama has approved the final document | met: step 13, {DAY} (D-73) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the separate closure commit (D-61, clarification 5; D-72, D2) |",
        "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the separate closure commit, after "
        "ChatGPT's verification (D-61, clarification 5; D-72, D2) |")
r = one(r, "The closure as a whole: with Rama's decision on point P2 |",
        f"The closure as a whole: agreed on {DAY} with the approval (section 22.1, point P2; D-73) |")
# the one MINOR wording of ChatGPT's focused review, on Rama's decision
r = one(r, "The condition asks for no entries for the five conflicts without a question, because they are not separate issues on which "
        "something is to be asked, decided or done. They are historical texts that disagree, and each is attached to one finding: IC-02 to "
        "TR-02, IC-03 to TR-03, IC-06 to CH-07, IC-08 to FX-01 and IC-09 to LG-03.",
        "No separate entry is required for the five conflicts without a question of their own, because they are not treated as separate "
        "issues on which something is to be asked, decided or done. They are historical texts that disagree. Each remains recorded with its "
        "linked finding: IC-02 with TR-02, IC-03 with TR-03, IC-06 with CH-07, IC-08 with FX-01 and IC-09 with LG-03.")
r = one(r, "ChatGPT's review of 24-Dec-2026 passed the STUDY, the AUDIT and the six evidence files. Claude's assessment: met.",
        f"ChatGPT's package reviews of {REVDAY} passed every file, with no required point left. Claude's assessment: met.")
r = one(r, f"All in this topic's folder, as committed at `{N8}`; the hashes were computed by program from these files. The registers "
        "are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        f"The files this record was written from, as committed at `{N8}`; the hashes were computed by program from these files. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: only their status and revision-history lines changed. The registers record "
        "the approval in the versions named in D-73.")
rows = [f"| `{f}` | `{sha(files[T + f])}` |" for f in [STUDY, AUDIT] + ["evidence/" + e for e in EV] + [IS]]
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("`A20_AUDIT_2026-12-24.md` (DRAFT, Revision 1; passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, "
           "step 7, and committed at `2a64280b`; not approved by Rama)")
SRC_NEW = (f"`A20_AUDIT_2026-12-24.md` (Revision 1, APPROVED, approved by Rama on {ISO} with the A20 topic package (Decision Register, "
           "D-73); passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, step 7, and committed at `2a64280b`)")
ST_OLD = "(`A20_STUDY_2026-12-24.md`, DRAFT; committed at `10ee3054`)"
ST_NEW = "(`A20_STUDY_2026-12-24.md`, APPROVED with the package; committed at `10ee3054`)"
GATE = "for ChatGPT's review of its exact diff and Rama's separate approval of its commit"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `2a64280b`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `2a64280b`; the approval keeps these lines in place.")
s = one(s, "**Entries:** 22, proposed: 19 ISSUE-category items and 3 ",
        f"**Entries:** 22, approved by Rama on {ISO} with the A20 topic package (D-73) as the register's record of the AUDIT (an "
        "approval that finally accepts no underlying finding or interpretation; see \"A20 treatment decisions\"): 19 ISSUE-category items and 3 ")
s = eol(s, 5, "**Revision history:**", f" Eighty-eighth version, {ISO}: A20's topic package approved by Rama on {DAY} "
        "(D-73): the A20 source line records the AUDIT and the STUDY as APPROVED and the entries line the 22 A20 entries as approved, "
        "as the record of the AUDIT; the 19 entries keep the status \"T1 AGREED — CARRIED FORWARD TO PHASE 2\"; " + GATE +
        "; no entry, treatment, status, count or classification changed; the sections of A01 to A13, A16 and A17 unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = eol(s, 5, "**Revision history:**", f" Ninety-seventh version, {ISO}: A20's topic package approved by Rama on {DAY} "
        "(D-73): the A20 source line records the AUDIT and the STUDY as APPROVED; A20's 4 entries stay open as recorded; no entry is made "
        "for the five conflicts of the sources without a question, by Rama's direction (D-73); " + GATE +
        "; no answer, reading, issue status, treatment decision or count changed; every entry unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-73" not in s and "Fifty-fourth version" in s and "Fifty-fifth" not in s
s = eol(s, 5, "**Revision history:**", f" Fifty-fifth version, {ISO}: decision D-73 (the approval of the A20 topic package, with "
        "Rama's decisions on points P1 and P2 of the record's section 22.1 and Rama's direction on the five conflicts between sources "
        f"without a question), Rama's decisions of {DAY}.")
D73 = f"""## D-73 — Approval of the A20 topic package, with the direction on its five source conflicts

| Field | Entry |
|---|---|
| Decision ID | D-73 |
| Date | {ISO} |
| Subject | The A20 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-72, M5), the two points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1), and the position of A20's five conflicts between sources without a question under Document 05, sections 11.2 and 11.3 (D-24) |
| Exact decision | Rama approves the complete A20 topic package: the RECONCILED TOPIC RECORD (`{REC}`, Revision 1, with the one minor wording that ChatGPT's focused review suggested for its section 23.2) as A20's authoritative topic document, with the STUDY (Revision 1), the AUDIT (Revision 1) and the six evidence files (the STUDY's five and the AUDIT's intent-sources file), and the A20 entries of the registers: the Audit Findings Register's 22 entries and A20 treatment decisions, the Open Issues Register's entries A20-01 to A20-04 and the Topic Completion Register's entry A20. On the two points: (P1) option (a): the STUDY's content stays as committed; the 32 corrections and additions to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): A20 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A20-01 to A20-04, each of which stays open, and the three UNKNOWN / NOT ESTABLISHED records (NT-03, CH-10 and FX-04), which stay without treatment. On the five conflicts between legacy sources without a question of their own (IC-02, IC-03, IC-06, IC-08 and IC-09): no separate entries in the Open Issues Register. For Document 05, sections 11.2 and 11.3, they are not separate unresolved issues of A20: each belongs to a finding that was raised with Rama and whose T1 treatment is agreed (TR-02, TR-03, CH-07, FX-01 and LG-03), and has no question or treatment of its own. They stay unresolved and visible in the AUDIT, the RECONCILED TOPIC RECORD (section 13) and the registers; no side is chosen. This direction changes no rule of Document 05. The STUDY, the AUDIT and the six evidence files are marked APPROVED with the content that ChatGPT reviewed in the package. The approval accepts the package as A20's record of Phase 1; it does not change what T1 means for A20: the 19 findings keep the status "T1 AGREED — CARRIED FORWARD TO PHASE 2", and {NOTFINAL} is finally accepted or approved by it. This approval does not close A20. After ChatGPT has verified the pushed approval commit, a separate closure commit (Topic Completion Register only) follows; A20 is CLOSED when that closure change has been reviewed and approved as required, committed, pushed and verified by ChatGPT (Document 04, section 11; D-61, clarification 5; D-72, D2). Closing resolves no open item; no V2 requirement is created, the Phase 2 considerations stay carried forward, not approved, and no Phase 2 work is authorised. D-07 stays in force. Every earlier topic's entry keeps its owner and status. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, owner, treatment, issue status or count changes. |
| Rationale | ChatGPT's first step-12 review of {REVDAY} passed eight of the nine files and asked for one correction in the RECONCILED TOPIC RECORD (REQUIRED-01: the record called the second closing condition of Document 05, section 11.2 met without explaining why the five conflicts need no entries, and Rama's direction on that reading was needed). Rama gave the direction, and Revision 1 explains it. ChatGPT's focused review of the same day passed Revision 1 and with it the complete package, with no required point and one minor wording, and advised option (a) on both points; Claude had suggested the same. Every A20 issue has been raised with Rama and its treatment or OPEN status recorded. P1 keeps the history of the reviewed STUDY and follows the approvals of A12, A13, A16 and A17 (D-64, D-66, D-69 and D-71); under P2 no open item hides a gap in the evidence that work on the baseline could still fill. The direction on the conflicts agrees with those four closed topics, whose 73 conflicts without a question have no entries of their own, and with Rama's answer to A20's issue sheet. |
| Evidence | ChatGPT's two step-12 reviews and Claude's review requests (not kept as files, D-17); the record as reviewed (Revision 1), SHA-256 {C["DRAFT_SHA"]}, before the approval marking; the STUDY, the AUDIT and the six evidence files as committed at `{N8}` (the hashes, before and after the marking, are in the record's section 24). |
| Rama approval | The direction on the five conflicts: Rama's words in the Claude chat on {DAY} (18:42 IST), after Claude's decision card with both readings: "OPTION A — NO SEPARATE ENTRIES". The package and both points: Rama's typed answer in the Claude chat on {DAY} ({C["HHMM"]} IST), after ChatGPT's PASS, to Claude's decision card "{C["CARDQ"]}": "{C["WORDS"]}". The card's first option, "{C["OPT_L"]}", said: "{C["OPT"]}" So Rama has approved the package and both points; the commit and the push of the approval need Rama's further approval, after ChatGPT has passed the exact diff. |
| Affected documents | The A20 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the six evidence files); the Audit Findings Register (88th version); the Open Issues Register (97th version); the Topic Completion Register (177th version). |
| Status | APPROVED. A20 is not closed by this decision or by the approval commit: first ChatGPT verifies the pushed approval commit; then the separate closure commit (Topic Completion Register only) is reviewed and approved as required, committed, pushed and verified by ChatGPT, and A20 is CLOSED. The next topic, A18 (D-67), may start only after A20's closure is verified (D-23). |
"""
END = "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
assert s.endswith(END) and s.count(END) == 1
s = s[:-len(END)] + "\n" + D73 + END
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A20 "))
b = next((i for i, l in enumerate(L) if i > a and (l.startswith("## ") or l.startswith("**Related documents"))), len(L))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    assert v.startswith("IN PROGRESS, opened by Rama's decision D-72")
    v = one(v, "IN PROGRESS, opened by Rama's decision D-72", "IN PROGRESS from 2026-12-24: opened by Rama's decision D-72")
    v = one(v, "Next, M5 (D-72; steps 9 to 13), not started.",
            f"ChatGPT verified the commit that records them (`{N8}`, PUSH VERIFIED, {C['REGPV']}). M5 (D-72; steps 9 to 13) "
            f"followed on {M5DAY}: the study and the audit reconciled with the registers (step 9; 60 checks by program, all passed), the "
            "RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above.")
    assert v.endswith("This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.")
    return (f"APPROVED BY RAMA, on {ISO} (Decision Register, D-73), after ChatGPT's review of every package file (step 12, "
            f"{REVDAY}: the first review passed eight files and asked for one correction in the RECONCILED TOPIC RECORD; the focused review "
            "passed its Revision 1 and with it the complete package, with no required point left and one minor wording, which is applied), "
            "with Rama's decisions on the two points of the record's section 22.1 (P1 and P2, option (a) each) and Rama's direction on the "
            "five conflicts without a question (no separate register entries). A20 is not closed: after ChatGPT has verified the approval "
            "commit, a separate closure commit (this register only) follows, and A20 is CLOSED when that commit too has been pushed and "
            "verified by ChatGPT. UNDER REVIEW before the approval: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the "
            "STUDY, the AUDIT and their six committed evidence files) submitted for ChatGPT's review of every file (Document 04, section 4, "
            "steps 11 and 12), after the study and the audit had been reconciled (steps 9 and 10); as for A17, that submission had no "
            "commit of its own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A20_STUDY_2026-12-24.md`, DRAFT, in the topic folder",
      f"`A20_STUDY_2026-12-24.md` (Revision 1), APPROVED by Rama on {ISO} with the topic package (D-73); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 16), all DRAFT.",
      "(listed in the STUDY, section 16), all APPROVED with the package (D-73)."))
field("AUDIT", lambda v: one(one(one(one(v, "`A20_AUDIT_2026-12-24.md`, DRAFT, Revision 1, in the topic folder",
      f"`A20_AUDIT_2026-12-24.md` (Revision 1), APPROVED by Rama on {ISO} with the topic package (D-73), in the topic folder"),
      "IC-01 to IC-09), DRAFT.", "IC-01 to IC-09), APPROVED with it."),
      "Its section 10 holds the notes on the STUDY, whose files are unchanged.",
      "Its section 10 holds the notes on the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD applies them, with 13 "
      "further facts of the AUDIT (its section 6.2; D-73, P1)."),
      "; the AUDIT is unchanged.", "; the AUDIT was unchanged by it."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}` (Revision 1), APPROVED by Rama on {ISO} (D-73), the authoritative A20 document; written by Claude in step 10 (D-72, M5) "
      f"from the committed STUDY, AUDIT, evidence files and registers at `{N8}`, after the reconciliation checks of step 9; "
      "submitted with the topic package for ChatGPT's review (step 12), which did not pass its first version, on one point (REQUIRED-01, "
      f"the closing rule and the five conflicts without a question), and passed Revision 1 on {REVDAY} with no required point left; "
      "Rama's approval and decisions recorded in it, and the one minor wording of that review applied (D-73); committed with the approval. "
      "Its section 7 records the check of the five existing legacy technical records (Document 08, section 9), which stay unchanged. Its "
      f"section 22.1 put two points to Rama, who chose option (a) at each on {DAY} (D-73)."))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      f"Approved by Rama on {ISO} (Decision Register, D-73): the complete A20 topic package, after ChatGPT's review of every "
      f"file (Document 07, section 6.3). This approval finally accepts or approves {NOTFINAL}."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", f" Hundred-and-seventy-seventh version, {ISO}: A20 APPROVED BY RAMA on {DAY} "
        "(Decision Register, D-73), after ChatGPT's review of every package file had passed the package, with Rama's "
        "decisions on points P1 and P2 of the record's section 22.1 (option (a) each); the Status field records also ChatGPT's "
        f"verification of the register commit `{N8}`, the reconciliation (steps 9 and 10), the package submission and Rama's direction on the "
        "five conflicts without a question; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval; A20 is not closed: a separate closure "
        "commit follows ChatGPT's verification of the approval commit. This version was submitted for ChatGPT's review of its exact diff "
        "and for Rama's separate approval of its commit. No other entry or topic changed.")
files[TCR] = s

for p, s in files.items():
    q = os.path.join(OUT, p)
    os.makedirs(os.path.dirname(q), exist_ok=True)
    open(q, "w", encoding="utf-8", newline="\n").write(s)
print(len(files), "files written")
for p in sorted(files):
    print(sha(files[p])[:8], files[p].count("\n"), os.path.basename(p))
