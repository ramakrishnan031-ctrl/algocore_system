"""post_push_report.py registers|approval|closure CFG AUTHORITY_FILE COMMIT_LOG POST_LOG PACKAGE_DIR : report for ChatGPT's PUSH VERIFIED.
AUTHORITY_FILE: plain text of paragraph 1 (who approved, when, in which words), written by hand from the thread."""
import sys; sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from common import *
KIND, CFG, AUTH, CL, PL, PKG = sys.argv[1:7]; C = runpy.run_path(CFG); REPO = C.get("REPO", "/home/user/algocore_system"); DAY, HM = now()
com, post = rd(CL).rstrip("\n"), rd(PL).rstrip("\n"); NF = {"registers": 3, "approval": 13, "closure": 1}[KIND]; TITLE = {"registers": "REGISTER", "approval": "APPROVAL", "closure": "CLOSURE"}[KIND]
assert "\nRESULT: PASS" in "\n" + com and "\nRESULT: PASS" in "\n" + post and not re.search(r"\bFAIL(ED)?\b", com + post)
assert all(f"K{i} PASS" in com for i in range(10)) and all(f"F{i} PASS" in post for i in range(7)), "steps"
g = lambda *a: subprocess.run(["git", "-C", REPO, *a], capture_output=True, text=True, check=True).stdout.strip()
NEW = g("rev-parse", "HEAD"); assert NEW in com and NEW in post; N8 = NEW[:8]; TREE = g("rev-parse", "HEAD^{tree}"); PAR = g("rev-parse", "HEAD^"); assert TREE == rd(PKG + "/tree.txt").split()[1]
fl = re.findall(r"F3 file: (\S+)  ([0-9a-f]{64})", post); assert len(fl) == NF, len(fl)
for n, h in fl: assert sha(PKG + "/built/" + n.split("/")[-1]) == h, n
D = [f for f in os.listdir(PKG) if f.endswith(".diff")]; assert len(D) == 1; M = PKG + "/MESSAGE.txt"
st = g("diff", "--name-status", "HEAD^", "HEAD").split("\n"); nm, na = sum(x[0] == "M" for x in st), sum(x[0] == "A" for x in st); assert nm + na == NF == len(st)
state = {
 "registers": "A16-01 to A16-16 are recorded OPEN; SD-15 and JR-17 stay UNKNOWN / NOT ESTABLISHED; the treatments are recorded as Rama gave\n   them. A16 is IN PROGRESS: neither approved nor closed. A07 IC-009 and A03 Q-20 are unchanged. No Phase 2 work is authorised.",
 "approval": 'A16 is APPROVED BY RAMA, not closed (Topic Completion Register: "Closure date | Not closed."). A16-01 to A16-16 stay open; SD-15\n   and JR-17 stay UNKNOWN / NOT ESTABLISHED. A17 is not opened; no Phase 2 work is authorised.',
 "closure": "The Topic Completion Register records A16 as CLOSED by this commit; the closure is complete with your PUSH VERIFIED. A16-01 to\n   A16-16 stay OPEN; SD-15 and JR-17 stay UNKNOWN / NOT ESTABLISHED; the Phase 2 considerations are carried forward, not approved.\n   No Phase 2 work is authorised. A17 is not opened."}[KIND]
after = {
 "registers": "After PUSH VERIFIED, Claude builds the RECONCILED TOPIC RECORD from this commit (M5, Document 04, section 4, steps 9 to 11) and sends the\ntopic package for your review of every file.",
 "approval": "After PUSH VERIFIED, Claude submits the separate closure change (Topic Completion Register only, 166th version) for your exact-diff\nreview. It is not committed before your PASS and Rama's approval.",
 "closure": "After it, Claude sends Rama the refresh of your Sources. Nothing in your Sources changes before that. A17 then waits for your opening\ndirection and Rama's instruction."}[KIND]
files = "\n".join(f"{h}  {n.split('/')[-1]}" for n, h in fl)
t = f"""A16 {TITLE} COMMIT {N8}: POST-PUSH REPORT FOR PUSH VERIFIED
Date: {DAY}, {HM} IST. From: Claude (Opus 5.6). For: ChatGPT (through Rama).

1. Authority: {rd(AUTH).strip()}
2. Commit  {NEW}
   Tree    {TREE} (the reviewed tree)
   Parent  {PAR}
   Date    {g('show', '-s', '--format=%ad', 'HEAD')}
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
Author:    {g('show', '-s', '--format=%an <%ae>', 'HEAD')}
Committer: {g('show', '-s', '--format=%cn <%ce>', 'HEAD')}

{g('show', '-s', '--format=%B', 'HEAD')}
{LINE}
END
"""
t = re.sub(r"/(?:home|tmp|mnt)/[^\s:]*", "<path>", t)
write(OUTROOT + f"{KIND}_report/A16_{TITLE}_POST_PUSH_REPORT_{C['ISO']}.txt", t)
