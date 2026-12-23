"""Build the A16 approval files (from the verified register commit and the record that ChatGPT reviewed).
usage: build_approval.py CFG OUT   (options (a) on P1, P2 and P3; another choice needs a change of the texts below)"""
import hashlib, os, runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); OUT = sys.argv[2]
REPO, BASE, REC, DRAFT, DAY, ISO = (C[k] for k in ("REPO", "BASE", "REC", "DRAFT", "DAY", "ISO"))
N8, REVDAY, M5DAY = BASE[:8], C["REVDAY"], C["M5DAY"]
T = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A16_SCHEDULER_CRON_REGISTRY_AND_SCHEDULED_JOB_CONTROL/")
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


APP = f"approved by Rama on {ISO} with the A16 topic package (Decision Register, D-69)"
RH = f"Approved by Rama on {ISO} with the A16 topic package (Decision Register, D-69): status marked APPROVED; content unchanged."

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY, AUDIT = "A16_STUDY_2026-12-23.md", "A16_AUDIT_2026-12-23.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the STUDY of topic A16 (Document 04, section 4, step 4), "
            "Revision 1, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). Checked by "
            "the two independent helpers (D-67) and corrected; passed by ChatGPT's step-5 review (23-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + " The 17 corrections and additions to it are applied in the RECONCILED TOPIC RECORD "
        "(its section 6.2), not here (Rama's decision on that record's point P1, D-69).")
files[T + STUDY] = s

EV = ["A16_DECLARATIONS_GENERATION_AND_JOB_MAP_2026-12-23.md", "A16_GUARDS_OVERLAP_HEARTBEATS_AND_MARKERS_2026-12-23.md",
      "A16_OFFICER_DRIFT_CHECK_WATCHDOG_AND_READERS_2026-12-23.md", "A16_SOURCE_FILE_INVENTORY_2026-12-23.md",
      "A16_PRIOR_TOPIC_HANDOFFS_2026-12-23.md"]
for f in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — evidence for the A16 STUDY, Revision 1, " + APP +
                ". Checked by the two independent helpers (D-67), each finding re-verified by Claude; passed by ChatGPT's step-5 "
                "review (23-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH)
    files[p] = s

IS = "evidence/A16_AUDIT_INTENT_SOURCES_2026-12-23.md"
s = git(T + IS)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the intent-sources evidence file of the A16 AUDIT "
            "(Document 04, section 4, step 6; D-67, M3), " + APP + ". Checked by the independent helpers and corrected "
            "(AUDIT, section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + IS] = s

s = open(C["AUDIT_FILE"], encoding="utf-8").read(); assert sha(s) == C["AUDIT_SHA"]      # Revision 1, as ChatGPT passed it
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the AUDIT of topic A16 (Document 04, section 4, step 6; "
            "D-67, M3), Revision 1, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. Checked by three "
            "independent helpers (D-68) and corrected (section 13.2); passed by ChatGPT's step-7 review (23-Dec-2026), and Revision 1 by "
            f"ChatGPT's package review (step 12, {REVDAY}).")
s = eol(s, 5, "**Revision history:**", f" Approved by Rama on {ISO} with the A16 topic package (Decision Register, D-69): status marked APPROVED; "
        "content of Revision 1 unchanged; Revision 1 is committed with this approval.")
files[T + AUDIT] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
r = open(DRAFT, encoding="utf-8").read()
assert sha(r) == C["DRAFT_SHA"]
r = setline(r, 3, "**Status:** DRAFT", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A16 (Document 04, section 4, "
            "steps 9 and 10; D-67, M5), the topic's authoritative document, " + APP + ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", f" At the approval, {DAY}, after ChatGPT's final package review of {REVDAY} (step 12) "
        "had passed every file, with no correction left: Rama's approval and decisions on points P1, P2 and P3 (D-69) recorded in "
        "section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6.2, 22.2 and 23); section 24 gives "
        f"the hashes of the topic files as marked APPROVED beside those at `{N8}`; status marked APPROVED; no finding, result, "
        "classification, severity word, KNOWN DEFECT position, count, ID, owner, treatment or issue status changed.")
r = one(r, "(Revision 1, committed at `7696aa92` as DRAFT; passed by ChatGPT's step-5 review of 23-Dec-2026)",
        "(Revision 1, committed at `7696aa92` as DRAFT; passed by ChatGPT's step-5 review of 23-Dec-2026; marked APPROVED with this "
        "record)")
r = one(r, "read here in its Revision 1 of the same day, which is submitted and committed together with this record)",
        f"read here in its Revision 1 of the same day, passed by ChatGPT's package review of {REVDAY}; marked APPROVED and committed together with this record)")
r = one(r, "D-61, D-67 and D-68;", "D-61 and D-67 to D-69 (D-69: the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-69).")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-69).")
r = one(r, "Each with the evidence and the options. None is decided here.",
        f"Each with the evidence and the options as they were put to Rama. ChatGPT's final package review of {REVDAY} advised option (a) "
        f"on all three. Rama decided them on {DAY} with the approval of the package (D-69); each decision is given at the end of its "
        "point.")
DEC = f" *Rama's decision ({DAY}, D-69):* option (a)"
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        ": the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "the comparison with the approved samples, is closed (AUDIT 13.4).\n", "the comparison with the approved samples, is closed (AUDIT 13.4)." + DEC +
        ": A16 may close with A16-01 to A16-16 open and visible and the two records UNKNOWN / NOT ESTABLISHED. Closing resolves none "
        "of them and authorises no Phase 2 work.\n")
r = one(r, "is already judged in CW-04, CW-05, CW-18 and CW-20.\n", "is already judged in CW-04, CW-05, CW-18 and CW-20." + DEC +
        ": it stays an observation under CW-44; no finding is added, and no count changes.\n")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the six evidence files are marked APPROVED with Rama's approval "
        "of the package (D-69; Document 07, section 6.3).")
r = one(r, "The position on the date of this version, for the review and the decision. A16 is not closed.",
        f"The position at Rama's approval of the package ({DAY}; D-69). A16 is not closed: after ChatGPT has verified "
        "the approval commit, a separate closure commit (Topic Completion Register only) follows, and A16 is CLOSED, with its open items "
        "carried forward, when that commit too has been pushed and verified by ChatGPT.")
r = one(r, "| ChatGPT has reviewed every file of the package | not yet: its review of 23-Dec-2026 passed eight files and asked for one check, now made (AUDIT 13.4); the revised package is before it (step 12) |",
        f"| ChatGPT has reviewed every file of the package | met: step 12, {REVDAY}: the first review passed eight files and asked for one check (AUDIT 13.4); the final review passed every file of the revised package, with no correction |")
r = one(r, "| Rama has approved the final document | not yet: step 13 |",
        f"| Rama has approved the final document | met: step 13, {DAY} (D-69) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-67) |",
        "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the closure commit, after "
        "ChatGPT's verification (D-61, clarification 5; D-67) |")
r = one(r, "The closure as a whole: with Rama's decision on point P2 |",
        f"The closure as a whole: agreed on {DAY} with the approval (section 22.1, point P2; D-69) |")
r = one(r, f"All in this topic's folder, as committed at `{N8}`, except the AUDIT: it is Revision 1, as submitted with this record; the hashes were computed by program from these files. The "
        "registers are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        f"The files this record was written from, as committed at `{N8}`, except the AUDIT: it is Revision 1, as ChatGPT reviewed it with this record; the hashes were computed by program from these files. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: only their status and revision-history lines changed. The registers record "
        "the approval in the versions named in D-69.")
rows = [f"| `{f}` | `{sha(files[T + f])}` |" for f in [STUDY, AUDIT] + ["evidence/" + e for e in EV] + [IS]]
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("`A16_AUDIT_2026-12-23.md` (DRAFT; passed by ChatGPT's step-7 review of 23-Dec-2026, Document 04, section 4, "
           "step 7, and committed at `4e488a30`; not approved by Rama)")
SRC_NEW = (f"`A16_AUDIT_2026-12-23.md` (APPROVED, approved by Rama on {ISO} with the A16 topic package (Decision Register, D-69); "
           "passed by ChatGPT's step-7 review of 23-Dec-2026, Document 04, section 4, step 7, and committed at `4e488a30`; its Revision 1 passed by ChatGPT's package review of " + REVDAY + " and committed with the approval)")
ST_OLD = "(`A16_STUDY_2026-12-23.md`, DRAFT; committed at `7696aa92`)"
ST_NEW = "(`A16_STUDY_2026-12-23.md`, APPROVED with the package; committed at `7696aa92`)"
GATE = "for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's PASS of that diff"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `4e488a30`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `4e488a30`; Revision 1 and the approval keep these lines in place.")
s = one(s, "the layouts were approved from samples (IS-250). HISTORICAL. (AUDIT line 917)",
        "the layouts of the e-mails were approved from samples (IS-250); for the Telegram form the baseline holds none (section 13.1). HISTORICAL. (AUDIT line 917)")
s = one(s, "**Entries:** 54, proposed: 52 ISSUE-category items and 2 ",
        f"**Entries:** 54, approved by Rama on {ISO} with the A16 topic package (D-69): 52 ISSUE-category items and 2 ")
s = eol(s, 5, "**Revision history:**", f" Eighty-fourth version, {ISO}: A16's topic package approved by Rama on {DAY} "
        "(D-69): the A16 source line records the AUDIT and the STUDY as APPROVED and the entries line the 54 A16 entries as approved; "
        "in CW-07 the intended-behaviour cell follows the AUDIT's Revision 1, which says that the approved samples are of the e-mails only; wording only; " + GATE + "; no entry, treatment, status, count or classification changed; the A01 to A13 sections unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = eol(s, 5, "**Revision history:**", f" Ninety-third version, {ISO}: A16's topic package approved by Rama on {DAY} "
        "(D-69): the A16 source line records the AUDIT and the STUDY as APPROVED; A16's 16 entries stay open as recorded; " + GATE +
        "; no answer, reading, issue status, treatment decision or count changed; every entry unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-69" not in s and "Fiftieth version" in s and "Fifty-first" not in s
s = eol(s, 5, "**Revision history:**", f" Fifty-first version, {ISO}: decision D-69 (the approval of the A16 topic package, with "
        f"Rama's decisions on points P1, P2 and P3 of the record's section 22.1), Rama's decision of {DAY}.")
D69 = f"""## D-69 — Approval of the A16 topic package

| Field | Entry |
|---|---|
| Decision ID | D-69 |
| Date | {ISO} |
| Subject | The A16 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-67, M5) and the three points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1) |
| Exact decision | Rama approves the complete A16 topic package: the RECONCILED TOPIC RECORD (`{REC}`) as A16's authoritative topic document, with the STUDY (Revision 1), the AUDIT (Revision 1) and the six evidence files (the STUDY's five and the AUDIT's intent-sources file), and the A16 entries of the registers: the Audit Findings Register's 54 entries and A16 treatment decisions, the Open Issues Register's entries A16-01 to A16-16 and the Topic Completion Register's entry A16. On the three points: (P1) option (a): the STUDY's content stays as committed; the 17 corrections and additions to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): A16 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A16-01 to A16-16, each of which stays open, and the two UNKNOWN / NOT ESTABLISHED records (SD-15 and JR-17), which stay without treatment. (P3) option (a): what the officer's reports gained after their samples were approved stays an observation under CW-44 (AUDIT, section 13.4); it is no new finding. The STUDY, the AUDIT and the six evidence files are marked APPROVED with the content that ChatGPT reviewed in the package; Revision 1 of the AUDIT, which records the comparison of the officer's two e-mail reports with the approved samples, is committed with the approval. This approval does not close A16. After ChatGPT has verified the pushed approval commit, a separate closure commit (Topic Completion Register only) follows; A16 is CLOSED when that closure change has been reviewed and approved as required, committed, pushed and verified by ChatGPT (Document 04, section 11; D-61, clarification 5; D-67). Closing resolves no open item; no V2 requirement is created, the Phase 2 considerations stay carried forward, not approved, and no Phase 2 work is authorised. CW-20 closes A16's examination of the officer's side only; A07's open question IC-009, A07's results and every other earlier topic's entry keep their status. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, owner, treatment, issue status or count changes. |
| Rationale | ChatGPT's step-12 review of {REVDAY} {C["REVIEW"]}; Claude had suggested the same. Every A16 issue has been raised with Rama and its treatment or OPEN status recorded. P1 keeps the history of the reviewed STUDY and follows the approvals of A12 and A13 (D-64, D-66); under P2 no open item hides a gap in the evidence that work on the baseline could still fill; under P3 the approved parts of the reports stand, and what the additions tell the reader is already judged in CW-04, CW-05, CW-18 and CW-20. |
| Evidence | ChatGPT's two step-12 reviews and Claude's review requests (not kept as files, D-17); the record as reviewed, SHA-256 {C["DRAFT_SHA"]}, before the approval marking; the AUDIT, Revision 1, as reviewed, SHA-256 {C["AUDIT_SHA"]}, before the marking; the STUDY and the six evidence files as committed at `{N8}` (the hashes, before and after the marking, are in the record's section 24). |
| Rama approval | Rama's answer in the Claude chat on {DAY} ({C["HHMM"]} IST), after ChatGPT's PASS, on Claude's decision card "{C["CARDQ"]}": "{C["WORDS"]}". The text of that option was: "{C["OPT1"]}" So Rama has approved also the commit and the push of the approval, once ChatGPT passes the exact changes. |
| Affected documents | The A16 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the six evidence files); the Audit Findings Register (84th version); the Open Issues Register (93rd version); the Topic Completion Register (165th version). |
| Status | APPROVED. A16 is not closed by this decision or by the approval commit: first ChatGPT verifies the pushed approval commit; then the separate closure commit (Topic Completion Register only) is reviewed and approved as required, committed, pushed and verified by ChatGPT, and A16 is CLOSED. The next topic, A17 (D-67), may start only after A16's closure is verified (D-23). |
"""
END = "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
assert s.endswith(END) and s.count(END) == 1
s = s[:-len(END)] + "\n" + D69 + END
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A16 "))
b = next((i for i, l in enumerate(L) if i > a and (l.startswith("## ") or l.startswith("**Related documents"))), len(L))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    v = one(v, "IN PROGRESS, since 2026-12-23: opened on", "IN PROGRESS from 2026-12-23: opened on")
    v = one(v, "Next, M5 (D-67; steps 9 to 13), not started. This version of the entry was submitted for ChatGPT's review of its "
            "exact diff and for Rama's separate approval of its commit.",
            f"ChatGPT verified the commit that records them (`{N8}`, PUSH VERIFIED, {C['REGPV']}). M5 (D-67; steps 9 to 13) "
            f"followed on {M5DAY}: the study and the audit reconciled with the registers (step 9; 53 checks by program, all passed; "
            "the known differences in the names of owners, which change nothing, are recorded in the record's section 9.3), the "
            "RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above. This version of the "
            "entry was submitted for ChatGPT's review of its exact diff, its commit approved by Rama in advance, subject to ChatGPT's "
            "PASS of that diff.")
    return (f"APPROVED BY RAMA, on {ISO} (Decision Register, D-69), after ChatGPT's review of every package file (step 12, "
            f"{REVDAY}: the first review passed eight files and asked for one check, the comparison of the officer's two e-mail reports with the approved samples; the final review passed every file of the revised package, with no correction), with Rama's decisions on the three points of the record's section "
            "22.1 (P1, P2 and P3, option (a) each). A16 is not closed: after ChatGPT has verified the approval commit, a separate closure commit "
            "(this register only) follows, and A16 is CLOSED when that commit too has been pushed and verified by ChatGPT. UNDER REVIEW before "
            "the approval: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the AUDIT and their six "
            "committed evidence files) submitted for ChatGPT's review of every file (Document 04, section 4, steps 11 and 12), after "
            "the study and the audit had been reconciled (steps 9 and 10); as for A13, that submission had no commit of its own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A16_STUDY_2026-12-23.md`, DRAFT, in the topic folder",
      f"`A16_STUDY_2026-12-23.md`, APPROVED by Rama on {ISO} with the topic package (D-69); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 13), all DRAFT.",
      "(listed in the STUDY, section 13), all APPROVED with the package (D-69)."))
field("AUDIT", lambda v: one(one(one(one(v, "`A16_AUDIT_2026-12-23.md`, DRAFT, in the topic folder",
      f"`A16_AUDIT_2026-12-23.md`, APPROVED by Rama on {ISO} with the topic package (D-69), in the topic folder"),
      "IC-01 to IC-24), DRAFT.", "IC-01 to IC-24), APPROVED with it."),
      "Its section 8 holds the notes on the STUDY, whose files are unchanged.",
      "Its section 8 holds the notes on the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD applies them, with five "
      "further facts of the AUDIT's records (its section 6.2; D-69, P1)."),
      "; the AUDIT is unchanged.", f"; the AUDIT was unchanged by it. Revision 1 (23-Dec-2026; its sections 13.1, 13.2 and 13.4, CW-44 and one source of CW-07) records the comparison of the "
      f"officer's two e-mail reports with the approved samples, which ChatGPT's first package review had asked for: MATCH, no result or count changed; read by independent read-only helpers until no finding was open, passed by ChatGPT's final package review ({REVDAY}) and committed with the approval."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}`, APPROVED by Rama on {ISO} (D-69), the authoritative A16 document; written by Claude in step 10 (D-67, M5) "
      f"from the committed STUDY, AUDIT, evidence files and registers at `{N8}`, after the reconciliation checks of step 9; "
      f"submitted with the topic package for ChatGPT's review (step 12), which asked for one check and, after it, passed the revised record on {REVDAY} with no correction; "
      "Rama's approval and decisions recorded in it (D-69); committed with the approval. Its section 7 records the check of the "
      "five existing legacy technical records (Document 08, section 9), which stay unchanged. Its section 22.1 put three points to "
      f"Rama, who chose option (a) at each on {DAY} (D-69)."))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      f"Approved by Rama on {ISO} (Decision Register, D-69): the complete A16 topic package, after ChatGPT's review of every "
      "file (Document 07, section 6.3)."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", f" Hundred-and-sixty-fifth version, {ISO}: A16 APPROVED BY RAMA on {DAY} "
        "(Decision Register, D-69), after ChatGPT's review of every package file had passed the package, with Rama's "
        "decisions on points P1, P2 and P3 of the record's section 22.1 (option (a) each); the Status field records also ChatGPT's "
        f"verification of the register commit `{N8}`, the reconciliation (steps 9 and 10) and the package submission; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval; A16 is not closed: a separate closure "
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
