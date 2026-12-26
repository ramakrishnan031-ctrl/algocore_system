"""post_push_report.py approval|a06|closure CFG AUTHORITY_FILE COMMIT_LOG POST_LOG PACKAGE_DIR : report for ChatGPT's PUSH VERIFIED.
AUTHORITY_FILE: plain text of paragraph 1 (who approved, when, in which words), written by hand from the thread."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
KIND, CFG, AUTH, CL, PL, PKG = sys.argv[1:7]; C = runpy.run_path(CFG); REPO = C.get("REPO", "/home/user/algocore_system"); DAY, HM = now()
com, post = rd(CL).rstrip("\n"), rd(PL).rstrip("\n"); NF = {"approval": 15, "a06": 1, "closure": 1}[KIND]; TITLE = {"approval": "A14 APPROVAL", "a06": "A06 CROSS-TOPIC NOTE", "closure": "A14 CLOSURE"}[KIND]
assert "\nRESULT: PASS" in "\n" + com and "\nRESULT: PASS" in "\n" + post and not re.search(r"\bFAIL(ED)?\b", com + post)
assert all(f"K{i} PASS" in com for i in range(10)) and all(f"F{i} PASS" in post for i in range(7)), "steps"
g = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=True).stdout.strip()
REV = sys.argv[7] if len(sys.argv) > 7 else "HEAD"; NEW = g("rev-parse", REV); assert NEW in com and NEW in post; N8 = NEW[:8]; TREE = g("rev-parse", REV + "^{tree}"); PAR = g("rev-parse", REV + "^"); assert TREE == rd(PKG + "/tree.txt").split()[1]
fl = re.findall(r"F3 file: (\S+)  ([0-9a-f]{64})", post); assert len(fl) == NF, len(fl)
for n, h in fl: assert sha(PKG + "/built/" + n.split("/")[-1]) == h, n
D = [f for f in os.listdir(PKG) if f.endswith(".diff")]; assert len(D) == 1; M = PKG + "/MESSAGE.txt"
st = g("diff", "--name-status", REV + "^", REV).split("\n"); nm, na = sum(x[0] == "M" for x in st), sum(x[0] == "A" for x in st); assert nm + na == NF == len(st)
state = {
 "approval": 'A14 is APPROVED BY RAMA, not closed (Topic Completion Register: "Closure date | Not closed."). The 42 findings keep\n   "T1 AGREED - CARRIED FORWARD TO PHASE 2" (the treatment only). A14-01 to A14-04 stay open; DV-10, WT-14, OW-10, JN-10 and TE-10\n   stay UNKNOWN / NOT ESTABLISHED. The eleven source conflicts stay unresolved, without separate register entries (D-75, R-1). No A06 file\n   is changed by this commit. A15 is not opened; no Phase 2 work is authorised.',
 "a06": "A06's approved record carries the clarification on A14's NC-01 (D-75, R-2). Only words were added; no finding, count,\n   classification, treatment or status of A06 changed, and A06 stays CLOSED. A14 stays APPROVED BY RAMA, not closed. A15 is not opened;\n   no Phase 2 work is authorised.",
 "closure": "The Topic Completion Register records A14 as CLOSED by this commit; the closure is complete with your PUSH VERIFIED. A14-01 to\n   A14-04 stay OPEN; DV-10, WT-14, OW-10, JN-10 and TE-10 stay UNKNOWN / NOT ESTABLISHED; the Phase 2 considerations are carried\n   forward, not approved. The eleven source conflicts stay unresolved. No Phase 2 work is authorised. A15 is not opened."}[KIND]
after = {
 "approval": "READING NOTE: Rama authorised the separate A06 note after this commit was verified. It is the next commit on main (2ca17e13, 11:45:58 IST),\nwith a post-push report of its own. Please check the present commit at its own hash, not at the head of main.\nAfter PUSH VERIFIED for both commits, Claude submits the separate closure change (Topic Completion Register only, 184th version) for your exact-diff\nreview. It is not committed before your PASS and Rama's approval.\n\nSOURCES: no change to ChatGPT's Sources at this step.",
 "a06": "This is a verdict of its own, beside the one on A14's approval commit.\n\nSOURCES: no change to ChatGPT's Sources at this step. A06's record is part of the combined file of approved records, which Claude\nrefreshes after A14's closure.",
 "closure": "After it, Claude sends Rama the refresh of your Sources. Nothing in your Sources changes before that. A15 then waits for your opening\ndirection and Rama's instruction."}[KIND]
files = "\n".join(f"{h}  {n.split('/')[-1]}" for n, h in fl)
t = f"""{TITLE} COMMIT {N8}: POST-PUSH REPORT FOR PUSH VERIFIED
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: {rd(AUTH).strip()}
2. Commit  {NEW}
   Tree    {TREE} (the reviewed tree)
   Parent  {PAR}
   Date    {g('show', '-s', '--format=%ad', REV)}
   Files   {NF}: {nm} modified, {na} added. The diff applied is the file you passed
           (sha256 {sha(PKG + '/' + D[0])});
           the staged diff (K3), the committed diff (K7) and the fresh-clone diff (F2) are each byte-identical to it.
   Message: the reviewed message, word for word (sha256 {sha(M)}),
           ending with the Co-Authored-By line only; no session link.
   Author and committer: Rama's GitHub noreply identity.
3. The files at {N8}, from a fresh clone of GitHub (F3; each equal to the file built for your review):
{files}
   Every other file is unchanged.
4. Validator on the staged state (K5) and on the fresh clone (F5): 95 checks, PASS, 0 failed.
5. State: {state}

ANSWER ASKED FOR
PUSH VERIFIED or not, for {NEW}.
{after}

APPENDIX A. COMMIT AND PUSH OUTPUT (verbatim; local paths replaced by <path>)
{LINE}
{com}

APPENDIX B. POST-PUSH VERIFICATION OUTPUT FROM THE FRESH CLONE (verbatim; local paths replaced by <path>)
{LINE}
{post}

APPENDIX C. RAW COMMIT MESSAGE AND IDENTITY (from the pushed commit)
{LINE}
Author:    {g('show', '-s', '--format=%an <%ae>', REV)}
Committer: {g('show', '-s', '--format=%cn <%ce>', REV)}

{g('show', '-s', '--format=%B', REV)}
{LINE}
END
"""
t = re.sub(r"/(?:home|tmp|mnt)/[^\s:]*", "<path>", t)
write(OUTROOT + f"{KIND}_report/{TITLE.replace(' ', '_').replace('-', '_')}_COMMIT_POST_PUSH_REPORT_{C['ISO']}.txt", t)
