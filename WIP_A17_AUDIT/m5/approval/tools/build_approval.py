"""Build the A17 approval files (from the verified register commit and the record that ChatGPT reviewed).
usage: build_approval.py CFG OUT   (option (a) on P1 and P2; another choice needs a change of the texts below)"""
import hashlib, os, runpy, subprocess, sys
C = runpy.run_path(sys.argv[1]); OUT = sys.argv[2]
REPO, BASE, REC, DRAFT, DAY, ISO = (C[k] for k in ("REPO", "BASE", "REC", "DRAFT", "DAY", "ISO"))
N8, REVDAY, M5DAY = BASE[:8], C["REVDAY"], C["M5DAY"]
T = ("doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/"
     "A17_DEPLOYMENT_ENVIRONMENT_SECURITY_CONTROLS_AND_DEPENDENCIES/")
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


APP = f"approved by Rama on {ISO} with the A17 topic package (Decision Register, D-71)"
RH = f"Approved by Rama on {ISO} with the A17 topic package (Decision Register, D-71): status marked APPROVED; content unchanged."
NOTFINAL = "no underlying finding, interpretation or proposed future-system treatment"

# ---------------------------------------------------------------- STUDY, evidence, AUDIT
STUDY, AUDIT = "A17_STUDY_2026-12-23.md", "A17_AUDIT_2026-12-24.md"
s = git(T + STUDY)
s = setline(s, 3, "**Status:** DRAFT", "**Status:** APPROVED — the STUDY of topic A17 (Document 04, section 4, step 4), " + APP +
            "; where it and the RECONCILED TOPIC RECORD differ, the record governs (its section 6.2). Checked by the three "
            "independent helpers (D-70) and corrected; passed by ChatGPT's step-5 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH + " The 23 corrections and additions to it are applied in the RECONCILED TOPIC RECORD "
        "(its section 6.2), not here (Rama's decision on that record's point P1, D-71).")
files[T + STUDY] = s

EV = ["A17_UNITS_INSTALLATION_AND_LOG_ROTATION_2026-12-23.md", "A17_HOOKS_DEPLOY_CHECKS_AND_ROUTES_2026-12-23.md",
      "A17_SECURITY_CONTROLS_2026-12-23.md", "A17_DEPENDENCIES_ENVIRONMENT_KEYS_AND_GUIDE_2026-12-23.md",
      "A17_SOURCE_FILE_INVENTORY_2026-12-23.md", "A17_PRIOR_TOPIC_HANDOFFS_2026-12-23.md"]
for f in EV:
    p = T + "evidence/" + f
    s = git(p)
    s = setline(s, 3, "**Status:** DRAFT — evidence for the A17 STUDY.", "**Status:** APPROVED — evidence for the A17 STUDY, " + APP +
                ". Checked by the three independent helpers (D-70), each finding re-checked by Claude at its source; passed by "
                "ChatGPT's step-5 review (24-Dec-2026).")
    s = eol(s, 5, "**Revision history:**", " " + RH)
    files[p] = s

IS = "evidence/A17_AUDIT_INTENT_SOURCES_2026-12-24.md"
s = git(T + IS)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the intent-sources evidence file of the A17 AUDIT "
            "(Document 04, section 4, step 6; D-70, M3), Revision 1, " + APP + ". Checked by the independent helpers and corrected "
            "(AUDIT, section 14.2); passed by ChatGPT's step-7 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + IS] = s

s = git(T + AUDIT)
s = setline(s, 3, "**Status:** DRAFT, not approved", "**Status:** APPROVED — the AUDIT of topic A17 (Document 04, section 4, step 6; "
            "D-70, M3), Revision 1, " + APP + "; where it and the RECONCILED TOPIC RECORD differ, the record governs. Checked by the "
            "independent helpers (D-70) and corrected (section 14.2); passed, as Revision 1, by ChatGPT's step-7 review (24-Dec-2026).")
s = eol(s, 5, "**Revision history:**", " " + RH)
files[T + AUDIT] = s

# ---------------------------------------------------------------- RECONCILED TOPIC RECORD
r = open(DRAFT, encoding="utf-8").read()
assert sha(r) == C["DRAFT_SHA"]
r = setline(r, 3, "**Status:** DRAFT, Revision 1", "**Status:** APPROVED — the RECONCILED TOPIC RECORD of topic A17 (Document 04, "
            "section 4, steps 9 and 10; D-70, M5), Revision 1, the topic's authoritative document, " + APP +
            ", after ChatGPT's review of every package file")
r = eol(r, 5, "**Revision history:**", f" At the approval, {DAY}, after ChatGPT's final package review of {REVDAY} (step 12) "
        "had passed Revision 1 and with it every file, with no correction left: Rama's approval and decisions on points P1 and P2 "
        "(D-71) recorded in section 22.1 and where they bear (the Sources and Related documents lines; sections 1.1, 6.2, 22.2 and "
        f"23); section 24 gives the hashes of the topic files as marked APPROVED beside those at `{N8}`; status marked APPROVED; no "
        "finding, result, classification, severity word, KNOWN DEFECT position, count, ID, owner, treatment or issue status changed.")
r = one(r, "(committed at `6984ced2` as DRAFT; passed by ChatGPT's step-5 review of 24-Dec-2026)",
        "(committed at `6984ced2` as DRAFT; passed by ChatGPT's step-5 review of 24-Dec-2026; marked APPROVED with this record)")
r = one(r, "(Revision 1, committed at `7b4de24b` as DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026)",
        "(Revision 1, committed at `7b4de24b` as DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026; marked APPROVED with this "
        "record)")
r = one(r, "D-61, D-67 and D-70;", "D-61, D-67, D-70 and D-71 (the approval of this package);")
r = one(r, "where a STUDY statement and this record differ, this record governs (section 22.1, point P1).",
        "where a STUDY statement and this record differ, this record governs (Rama's decision on point P1, section 22.1; D-71).")
r = one(r, "The committed STUDY is not changed (section 22.1, point P1).",
        "The STUDY's content is not changed (Rama's decision on point P1, section 22.1; D-71).")
r = one(r, "Each with the evidence and the options. None is decided here.",
        f"Each with the evidence and the options as they were put to Rama. ChatGPT's final package review of {REVDAY} advised option (a) "
        f"on both. Rama decided them on {DAY} with the approval of the package (D-71); each decision is given at the end of its "
        "point.")
DEC = f" *Rama's decision ({DAY}, D-71):* option (a)"
r = one(r, "and changes no finding. *Claude's suggestion:* (a).", "and changes no finding. *Claude's suggestion:* (a)." + DEC +
        ": the STUDY's content stays as committed, and this record governs where the two differ.")
r = one(r, "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill.\n",
        "*Claude's suggestion:* (a), because none of them hides a gap in the evidence that work on the baseline could still fill." + DEC +
        ": A17 may close with A17-01 to A17-10 open and visible and the four records UNKNOWN / NOT ESTABLISHED. Closing resolves none "
        "of them and authorises no Phase 2 work.\n")
r = one(r, "- **Status after this package:** the STUDY, the AUDIT and the evidence files are marked APPROVED only with Rama's "
        "approval of the package (Document 07, section 6.3).",
        "- **Status after this package:** the STUDY, the AUDIT and the seven evidence files are marked APPROVED with Rama's approval "
        "of the package (D-71; Document 07, section 6.3).")
r = one(r, "The position on the date of this version, for the review and the decision. A17 is not closed.",
        f"The position at Rama's approval of the package ({DAY}; D-71). A17 is not closed: after ChatGPT has verified "
        "the approval commit, a separate closure commit (Topic Completion Register only) follows, and A17 is CLOSED, with its open items "
        "carried forward, when that commit too has been pushed and verified by ChatGPT.")
r = one(r, "not yet complete: step 12. The first version was reviewed on 24-Dec-2026 and not passed on one point of this record (M5-01); "
        "the nine other files passed. Revision 1 corrects the point and goes back for the review |",
        f"met: step 12, {REVDAY}: the first review passed nine files and asked for one correction in this record (M5-01); the final "
        "review passed Revision 1 and with it every file of the package, with no correction left |")
r = one(r, "| Rama has approved the final document | not yet: step 13 |",
        f"| Rama has approved the final document | met: step 13, {DAY} (D-71) |")
r = one(r, "| The approved document is committed and ChatGPT has verified the commit | not yet |",
        "| The approved document is committed and ChatGPT has verified the commit | the approval commit adds this document; "
        "ChatGPT's verification follows the push |")
r = one(r, "| The topic status is updated | not yet: with the approval commit and the closure commit (D-61, clarification 5; D-70, D2) |",
        "| The topic status is updated | APPROVED BY RAMA with the approval commit; CLOSED with the closure commit, after "
        "ChatGPT's verification (D-61, clarification 5; D-70, D2) |")
r = one(r, "The closure as a whole: with Rama's decision on point P2 |",
        f"The closure as a whole: agreed on {DAY} with the approval (section 22.1, point P2; D-71) |")
r = one(r, "For ChatGPT's review of the package. Claude's assessment: met.",
        f"ChatGPT's final package review of {REVDAY} passed every file, with no correction left. Claude's assessment: met.")
r = one(r, f"All in this topic's folder, as committed at `{N8}`; the hashes were computed by program from these files. The registers "
        "are in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`.",
        f"The files this record was written from, as committed at `{N8}`; the hashes were computed by program from these files. "
        "The topic files are in this topic's folder, the registers in `doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS/`. The second "
        "table gives the topic files as marked APPROVED: only their status and revision-history lines changed. The registers record "
        "the approval in the versions named in D-71.")
rows = [f"| `{f}` | `{sha(files[T + f])}` |" for f in [STUDY, AUDIT] + ["evidence/" + e for e in EV] + [IS]]
r = one(r, "\n| Baseline | Commit |\n", "\n| Topic file, as marked APPROVED | SHA-256 |\n|---|---|\n" + "\n".join(rows) +
        "\n\n| Baseline | Commit |\n")
files[T + REC] = r

# ---------------------------------------------------------------- registers
AFR, OIR = G + "AUDIT_FINDINGS_REGISTER_2026-11-06.md", G + "OPEN_ISSUES_REGISTER_2026-11-05.md"
DR, TCR = G + "DECISION_REGISTER_2026-11-04.md", G + "TOPIC_COMPLETION_REGISTER_2026-11-04.md"
SRC_OLD = ("`A17_AUDIT_2026-12-24.md` (DRAFT; passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, "
           "step 7, and committed at `7b4de24b`; not approved by Rama)")
SRC_NEW = (f"`A17_AUDIT_2026-12-24.md` (Revision 1, APPROVED, approved by Rama on {ISO} with the A17 topic package (Decision Register, "
           "D-71); passed by ChatGPT's step-7 review of 24-Dec-2026, Document 04, section 4, step 7, and committed at `7b4de24b`)")
ST_OLD = "(`A17_STUDY_2026-12-23.md`, DRAFT; committed at `6984ced2`)"
ST_NEW = "(`A17_STUDY_2026-12-23.md`, APPROVED with the package; committed at `6984ced2`)"
GATE = "for ChatGPT's review of its exact diff and Rama's separate approval of its commit"
s = git(AFR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = one(s, "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `7b4de24b`.",
        "\"AUDIT line N\" in a cell is the line of that AUDIT, as committed at `7b4de24b`; the approval keeps these lines in place.")
s = one(s, "**Entries:** 45, proposed: 41 ISSUE-category items and 4 ",
        f"**Entries:** 45, approved by Rama on {ISO} with the A17 topic package (D-71) as the register's record of the AUDIT (an "
        "approval that finally accepts no underlying finding or interpretation; see \"A17 treatment decisions\"): 41 ISSUE-category items and 4 ")
s = eol(s, 5, "**Revision history:**", f" Eighty-sixth version, {ISO}: A17's topic package approved by Rama on {DAY} "
        "(D-71): the A17 source line records the AUDIT and the STUDY as APPROVED and the entries line the 45 A17 entries as approved, "
        "as the record of the AUDIT; the 41 entries keep the status \"T1 AGREED — CARRIED FORWARD TO PHASE 2\"; " + GATE +
        "; no entry, treatment, status, count or classification changed; the sections of A01 to A13 and A16 unchanged.")
files[AFR] = s

s = git(OIR)
s = one(one(s, SRC_OLD, SRC_NEW), ST_OLD, ST_NEW)
s = eol(s, 5, "**Revision history:**", f" Ninety-fifth version, {ISO}: A17's topic package approved by Rama on {DAY} "
        "(D-71): the A17 source line records the AUDIT and the STUDY as APPROVED; A17's 10 entries stay open as recorded; " + GATE +
        "; no answer, reading, issue status, treatment decision or count changed; every entry unchanged.")
files[OIR] = s

s = git(DR)
assert "## D-71" not in s and "Fifty-second version" in s and "Fifty-third" not in s
s = eol(s, 5, "**Revision history:**", f" Fifty-third version, {ISO}: decision D-71 (the approval of the A17 topic package, with "
        f"Rama's decisions on points P1 and P2 of the record's section 22.1), Rama's decision of {DAY}.")
D71 = f"""## D-71 — Approval of the A17 topic package

| Field | Entry |
|---|---|
| Decision ID | D-71 |
| Date | {ISO} |
| Subject | The A17 topic package (Document 04, section 4, step 13; Document 07, section 6.3; D-11; D-70, M5) and the two points that the RECONCILED TOPIC RECORD put to Rama (its section 22.1) |
| Exact decision | Rama approves the complete A17 topic package: the RECONCILED TOPIC RECORD (`{REC}`, Revision 1) as A17's authoritative topic document, with the STUDY, the AUDIT (Revision 1) and the seven evidence files (the STUDY's six and the AUDIT's intent-sources file), and the A17 entries of the registers: the Audit Findings Register's 45 entries and A17 treatment decisions, the Open Issues Register's entries A17-01 to A17-10 and the Topic Completion Register's entry A17. On the two points: (P1) option (a): the STUDY's content stays as committed; the 23 corrections and additions to it are applied in the RECONCILED TOPIC RECORD, which governs where the two differ. (P2) option (a): A17 may close with its unresolved items open and visible (Document 05, section 11.2; D-24): A17-01 to A17-10, each of which stays open, and the four UNKNOWN / NOT ESTABLISHED records (UN-10, DH-12, SE-13 and DD-10), which stay without treatment. The STUDY, the AUDIT and the seven evidence files are marked APPROVED with the content that ChatGPT reviewed in the package. The approval accepts the package as A17's record of Phase 1; it does not change what T1 means for A17: the 41 findings keep the status "T1 AGREED — CARRIED FORWARD TO PHASE 2", and {NOTFINAL} is finally accepted or approved by it. This approval does not close A17. After ChatGPT has verified the pushed approval commit, a separate closure commit (Topic Completion Register only) follows; A17 is CLOSED when that closure change has been reviewed and approved as required, committed, pushed and verified by ChatGPT (Document 04, section 11; D-61, clarification 5; D-70, D2). Closing resolves no open item; no V2 requirement is created, the Phase 2 considerations stay carried forward, not approved, and no Phase 2 work is authorised. D-07 stays in force. Every earlier topic's entry keeps its owner and status. No finding, result, classification, severity word, latent label, KNOWN DEFECT position, owner, treatment, issue status or count changes. |
| Rationale | ChatGPT's first step-12 review of {REVDAY} passed nine of the ten files and asked for one correction in the RECONCILED TOPIC RECORD (M5-01: a committed hook, installer or unit described as an established state of the machine); its final review of the same day passed Revision 1 and with it the complete package, with no required and no minor correction, and advised option (a) on both points; Claude had suggested the same. Every A17 issue has been raised with Rama and its treatment or OPEN status recorded. P1 keeps the history of the reviewed STUDY and follows the approvals of A12, A13 and A16 (D-64, D-66, D-69); under P2 no open item hides a gap in the evidence that work on the baseline could still fill. |
| Evidence | ChatGPT's two step-12 reviews and Claude's review requests (not kept as files, D-17); the record as reviewed (Revision 1), SHA-256 {C["DRAFT_SHA"]}, before the approval marking; the STUDY, the AUDIT and the seven evidence files as committed at `{N8}` (the hashes, before and after the marking, are in the record's section 24). |
| Rama approval | Rama's typed answer in the Claude chat on {DAY} ({C["HHMM"]} IST), after ChatGPT's PASS, to Claude's decision card "{C["CARDQ"]}": "{C["WORDS"]}". The card's second option was "{C["OPTB_L"]}": "{C["OPTB"]}" The approval it repeats is that of the first option, "{C["OPTA_L"]}": "STUDY stays as it is, the record governs; A17 closes with 10 questions OPEN, 4 UNKNOWN." So Rama has approved the package and both points; the commit and the push of the approval need Rama's further approval, after ChatGPT has passed the exact diff. |
| Affected documents | The A17 topic folder (the RECONCILED TOPIC RECORD, the STUDY, the AUDIT and the seven evidence files); the Audit Findings Register (86th version); the Open Issues Register (95th version); the Topic Completion Register (171st version). |
| Status | APPROVED. A17 is not closed by this decision or by the approval commit: first ChatGPT verifies the pushed approval commit; then the separate closure commit (Topic Completion Register only) is reviewed and approved as required, committed, pushed and verified by ChatGPT, and A17 is CLOSED. The next topic, A20 (D-67), may start only after A17's closure is verified (D-23). |
"""
END = "\n**Related documents:** 01, 02, 03, 04, 05, 06, 07, 08, 09 and 10.\n"
assert s.endswith(END) and s.count(END) == 1
s = s[:-len(END)] + "\n" + D71 + END
files[DR] = s

s = git(TCR)
L = s.split("\n")
a = next(i for i, l in enumerate(L) if l.startswith("## A17 "))
b = next((i for i, l in enumerate(L) if i > a and (l.startswith("## ") or l.startswith("**Related documents"))), len(L))


def field(name, fn):
    k = [i for i in range(a, b) if L[i].startswith(f"| {name} | ")]
    assert len(k) == 1, name
    v = L[k[0]][len(f"| {name} | "):-2]
    L[k[0]] = f"| {name} | {fn(v)} |"


def status(v):
    assert v.startswith("IN PROGRESS, opened by D-70 on")
    v = one(v, "IN PROGRESS, opened by D-70 on", "IN PROGRESS from 2026-12-23: opened by D-70 on")
    v = one(v, "Next, M5 (D-70; steps 9 to 13), not started.",
            f"ChatGPT verified the commit that records them (`{N8}`, PUSH VERIFIED, {C['REGPV']}). M5 (D-70; steps 9 to 13) "
            f"followed on {M5DAY}: the study and the audit reconciled with the registers (step 9; 55 checks by program, all passed), the "
            "RECONCILED TOPIC RECORD written (step 10), and the package reviewed and approved as stated above.")
    assert v.endswith("This version of the entry was submitted for ChatGPT's review of its exact diff and for Rama's separate approval of its commit.")
    return (f"APPROVED BY RAMA, on {ISO} (Decision Register, D-71), after ChatGPT's review of every package file (step 12, "
            f"{REVDAY}: the first review passed nine files and asked for one correction in the RECONCILED TOPIC RECORD; the final review "
            "passed its Revision 1 and with it the complete package, with no correction left), with Rama's decisions on the two points of "
            "the record's section 22.1 (P1 and P2, option (a) each). A17 is not closed: after ChatGPT has verified the approval commit, a "
            "separate closure commit (this register only) follows, and A17 is CLOSED when that commit too has been pushed and verified by "
            "ChatGPT. UNDER REVIEW before the approval: the topic package (the proposed RECONCILED TOPIC RECORD, DRAFT, with the STUDY, the "
            "AUDIT and their seven committed evidence files) submitted for ChatGPT's review of every file (Document 04, section 4, steps 11 "
            "and 12), after the study and the audit had been reconciled (steps 9 and 10); as for A16, that submission had no commit of its "
            "own. " + v)


field("Status", status)
field("STUDY", lambda v: one(one(v, "`A17_STUDY_2026-12-23.md`, DRAFT, in the topic folder",
      f"`A17_STUDY_2026-12-23.md`, APPROVED by Rama on {ISO} with the topic package (D-71); where it and the RECONCILED TOPIC "
      "RECORD differ, the record governs; in the topic folder"), "(listed in the STUDY, section 16), all DRAFT.",
      "(listed in the STUDY, section 16), all APPROVED with the package (D-71)."))
field("AUDIT", lambda v: one(one(one(one(v, "`A17_AUDIT_2026-12-24.md`, DRAFT, in the topic folder",
      f"`A17_AUDIT_2026-12-24.md` (Revision 1), APPROVED by Rama on {ISO} with the topic package (D-71), in the topic folder"),
      "IC-01 to IC-18), DRAFT.", "IC-01 to IC-18), APPROVED with it."),
      "Its section 9 holds the notes on the STUDY, whose files are unchanged.",
      "Its section 9 holds the notes on the STUDY, whose content is unchanged; the RECONCILED TOPIC RECORD applies them, with eight "
      "further facts of the AUDIT's records (its section 6.2; D-71, P1)."),
      "; the AUDIT is unchanged.", "; the AUDIT was unchanged by it."))
field("RECONCILED TOPIC RECORD", lambda v: one(v, "Not started (step 10).",
      f"`{REC}` (Revision 1), APPROVED by Rama on {ISO} (D-71), the authoritative A17 document; written by Claude in step 10 (D-70, M5) "
      f"from the committed STUDY, AUDIT, evidence files and registers at `{N8}`, after the reconciliation checks of step 9; "
      f"submitted with the topic package for ChatGPT's review (step 12), which did not pass its first version, on one point (M5-01), "
      f"and passed Revision 1 on {REVDAY} with no correction left; "
      "Rama's approval and decisions recorded in it (D-71); committed with the approval. Its section 7 records the check of the "
      "five existing legacy technical records (Document 08, section 9), which stay unchanged. Its section 22.1 put two points to "
      f"Rama, who chose option (a) at each on {DAY} (D-71)."))
field("Approval", lambda v: one(v, "None yet. Rama approves or rejects the topic document and package (Document 07, section 6.3).",
      f"Approved by Rama on {ISO} (Decision Register, D-71): the complete A17 topic package, after ChatGPT's review of every "
      f"file (Document 07, section 6.3). This approval finally accepts or approves {NOTFINAL}."))
field("Publication reference", lambda v: one(v, "with the STUDY, the AUDIT and their evidence.",
      f"with the STUDY, the AUDIT and their evidence. The approved topic document is `{REC}` in that folder; published with the "
      "approval commit, to be verified by ChatGPT (Document 07, section 6.3)."))
s = "\n".join(L)
s = eol(s, 5, "**Revision history:**", f" Hundred-and-seventy-first version, {ISO}: A17 APPROVED BY RAMA on {DAY} "
        "(Decision Register, D-71), after ChatGPT's review of every package file had passed the package, with Rama's "
        "decisions on points P1 and P2 of the record's section 22.1 (option (a) each); the Status field records also ChatGPT's "
        f"verification of the register commit `{N8}`, the reconciliation (steps 9 and 10) and the package submission; the STUDY, "
        "AUDIT, RECONCILED TOPIC RECORD, Approval and Publication reference fields record the approval; A17 is not closed: a separate closure "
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
