"""check_a06.py REPO_WITH_CHANGE BASE DIFF REVIEWED_DIFF REVIEW_FILE MESSAGE : independent check of the A06 note (does not import a06_note.py)."""
import difflib, re, subprocess, sys
N, BASE, DIFF, REVD, REVF, MSG = sys.argv[1:7]
P = "doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A06_SIGNAL_INTAKE_AND_WEBHOOK_LIFECYCLE/A06_RECONCILED_TOPIC_RECORD_2026-11-20.md"
g = lambda *a: subprocess.run(["git", "-C", N, *a], capture_output=True, text=True, check=True).stdout
rd = lambda p: open(p, encoding="utf-8").read()
ok = bad = 0
def ck(name, cond, info=""):
    global ok, bad
    if cond: ok += 1; print("PASS", name)
    else: bad += 1; print("FAIL", name, info)
o, n = g("show", BASE + ":" + P).split("\n"), rd(N + "/" + P).split("\n")
ch = [i for i in range(len(o)) if o[i] != n[i]] if len(o) == len(n) else None
ck("one file changed, modified only", g("diff", "--cached", "--name-status", BASE).split() == ["M", P])
ck("exactly lines 5 and 128 changed; same number of lines", ch == [4, 127], ch)
ck("only words added at the end of each line; nothing removed or replaced", all(n[i].startswith(o[i]) for i in ch))
note, hist = n[127][len(o[127]):], n[4][len(o[4]):]
want = re.search(r'Suggested note:\n"(.*?)"\n', rd(REVF)).group(1)
ck("the note is ChatGPT's text of 25-Dec-2026, word for word, in square brackets", note == " [" + want + "]", note)
ck("the note stands at the statement on the EXPIRED alert, in section 4.4", "sends at most one `send_warning` per 60 s" in o[127] and [l for l in n[:127] if l.startswith("#")][-1].startswith("### 4.4 "), [l for l in n[:127] if l.startswith("#")][-1])
ck("the revision history names date, decision, place and what is unchanged", all(x in hist for x in ("Cross-topic note, 2026-12-26: on Rama's decision of that day (point R-2 of topic A14)", "after ChatGPT's review of the exact change", "section 4.4 (A14 NC-01)", "No statement, finding, count, classification, treatment or status of A06 changed", "the A06 STUDY, AUDIT and evidence files are unchanged")), hist)
hunk = lambda p: "".join(l for l in rd(p).splitlines(True) if not l.startswith("index "))
ck("exact diff = the diff that Rama and ChatGPT saw on 26-Dec-2026, except for the full object names in its 'index' line", hunk(DIFF) == hunk(REVD) and rd(DIFF) != rd(REVD))
ck("no A14 file and no register in this change", "A14_" not in "".join(re.findall(r"^diff --git .*$", rd(DIFF), re.M)) and "REGISTER" not in "".join(re.findall(r"^diff --git .*$", rd(DIFF), re.M)))
new = note + hist + rd(MSG)
ck("no address, link, machine path or session reference in the new words", not re.search(r"https?://|/home/|/mnt/|session_|claude\.ai", new) and re.findall(r"\S+@\S+", new) == ["<noreply" + "@anthropic.com>"])
print(f"\n{ok} PASS, {bad} FAIL")
