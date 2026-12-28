"""make_req2.py HH:MM : request for ChatGPT's focused check of Revision 1."""
import hashlib,sys,json,re,difflib
n='A19_COMBINED_ISSUE_SHEET_REV1_2026-12-28.txt'; s=open('out/'+n,encoding='utf-8').read(); o=open('v1/A19_COMBINED_ISSUE_SHEET_2026-12-28.txt',encoding='utf-8').read()
g=open('gpt_review.txt',encoding='utf-8').read(); fl=lambda x: re.sub(r'\s+',' ',x); c=json.load(open('chatgpt.json'))
ks=[f'G{i}' for i in range(1,10)]+['R-1','R-2']; assert all(fl(c[k]) in fl(g) and fl(s).count(fl(c[k]))==1 for k in ks) and 'is added after' not in s
sec=lambda x: x[x.index('\n3. NINETEEN'):x.index('\n4. TWO POINTS')].split('\n')
d=[l for l in difflib.unified_diff(sec(o),sec(s),lineterm='',n=0) if not l.startswith(('---','+++','@@'))]
# outside section 3 only the first lines, the recommendations and the advice may differ
blank=lambda x,rec: x
def rest(x,new):
    a,b=x.index('\n3. NINETEEN'),x.index('\n4. TWO POINTS'); y=fl(x[x.index('Source: A19_AUDIT'):a]+x[b:])
    if new:
        for k in ks: y=y.replace(fl(c[k]),'(is added after its review)')
    return y
assert rest(o,0)==rest(s,1)
t=f"""TRADING_SYSTEM-v2_redesign (algocore_system)
A19 COMBINED ISSUE SHEET, REVISION 1, FOR CHATGPT'S FOCUSED FINAL CHECK
Date: 28-Dec-2026, {sys.argv[1]} IST. From: Claude (Opus 5.6). For: ChatGPT, through Rama.
Basis: your review A19_COMBINED_ISSUE_SHEET_CHATGPT_REVIEW_2026-12-28.txt (NOT PASS YET, two REQUIRED and three MINOR points).
Please reply once with PASS or NOT PASS for file 2, in one .txt file for Claude.
For Rama: please do not answer the sheet yet.

1. REQUIRED POINTS: BOTH APPLIED
REQUIRED 1  L-13, L-14 and L-15 (XS-04, XS-05, XS-06): your sentence stands in place of "A scenario file is data and no program", word for word.
REQUIRED 2  L-5 (XT-05): your sentence on check A stands word for word. The point on G stays. The label is limited to check A and the look for
            stuck signals in G, as before.

2. MINOR POINTS: ALL THREE APPLIED
MINOR 1  L-1 (GU-01): your wording, word for word.
MINOR 2  L-6 (XT-06): the text says that the label concerns only what the check cannot see, not who has to write the entries, and that no owner
         changes.
MINOR 3  L-12 (XT-16): the text adds that the note does not explain why the test skips itself with success, or checks another database.

3. YOUR REMARKS UNDER P3
One sentence before the labels now says that "Against it" gives a point that qualifies the label, that it is no proof that the label is wrong, and no
advice. For L-4 (XT-03), L-10 (XT-14), L-11 (XT-15) and L-16 (XT-11) your qualification is added in plain words. L-18 (TS-01) already said that the
note explains the sale only, not the deletion; it is unchanged.

4. RECOMMENDATIONS AND ADVICE
Your nine recommendations and your advice on R-1 and R-2 are inserted word for word (compared by program with your file), each recommendation with the
label "CARRIED FORWARD - NOT APPROVED; Phase 2 consideration only."

5. EVERY CHANGED LINE OF SECTION 3 ("-" old, "+" new; machine-made)
"""+'\n'.join(d)+f"""

6. WHAT DID NOT CHANGE, AND THE CHECKS
By program: apart from section 3, the first lines (date and status) and the inserted texts, the sheet is the one that you reviewed, word for word. 52
of 52 results equal to the AUDIT; all answer fields are blank. Identifier scan: 0 findings. No register was changed.

7. WHAT I ASK
If the verdict is PASS: please confirm that Claude gives the sheet to Rama with only its first lines changed (the date, and "ChatGPT passed this
sheet" in place of "draft; please do not answer yet"), without a further review.

8. FILES
1. this request
2. {n}
   SHA-256 {hashlib.sha256(s.encode()).hexdigest()}
   {len(s):,} characters, {s.count(chr(10))} lines; last line "END OF THE SHEET"
The first view of a file can stop at about 12,000 characters; please read file 2 to its last line. The trace table of the first request is unchanged.
Sources: no change. A19 stays IN PROGRESS.
END
"""
assert max(map(len,t.split('\n')))<=152,[l for l in t.split('\n') if len(l)>152]
open('out/A19_COMBINED_ISSUE_SHEET_REV1_REVIEW_REQUEST_FOR_CHATGPT_2026-12-28.txt','w',encoding='utf-8').write(t); print(t)
