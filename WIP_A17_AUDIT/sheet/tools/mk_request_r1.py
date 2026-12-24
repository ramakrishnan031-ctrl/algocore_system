import hashlib,sys,os,textwrap
P='/home/user/a17/sheet/out_r1/'; TIME=sys.argv[1]; W=112
F=sorted(f for f in os.listdir(P) if 'ISSUE_SHEET_PART' in f)+[f for f in os.listdir(P) if 'TRACE' in f]; assert len(F)==4
o=[]; p=o.append
def w(t,i='',s=None): p(textwrap.fill(t,W,initial_indent=i,subsequent_indent=i if s is None else s,break_long_words=False,break_on_hyphens=False))
def H(t): p(''); p(t)
p('TRADING_SYSTEM-v2_redesign (algocore_system)'); p("A17 M4 (D-70): REVISION 1 OF THE COMBINED ISSUE SHEET, FOR CHATGPT'S FOCUSED FINAL REVIEW"); p(f'Date: 24-Dec-2026, {TIME} IST'); p('From: Claude (Opus 5.6), for ChatGPT (through Rama)')
w('Please reply once, in one .txt file for Claude, with every point marked REQUIRED or MINOR.')
w('For Rama: please wait with your answers until ChatGPT has passed these files.')
H('1. WHAT THIS IS')
w('Your review of 24-Dec-2026 asked for three REQUIRED corrections (R1 to R3) and three MINOR ones (M1 to M3) before Rama receives the sheet. All six were checked against the committed AUDIT (7b4de24b, SHA-256 38ffeeff...) and are made. Your eleven recommendations and five suggestions stand in the sheet word for word. Nothing has been asked of Rama, nothing is recorded in a register, and main is unchanged at 7b4de24b.')
H('2. YOUR SIX POINTS')
for a,b in [
 ('R1  DH-01 (part 2)','now: "The only guard is in a hook that, by the old texts, was left out by choice. The market-hours guard is in the same hook as the separate crontab-comparison check (A16 SD-07); the reading of that check remains OPEN under A16-06." The same fault stood once more, in part 1, section 5 ("which would refuse every push"); it is corrected with your sentence too.'),
 ('R2  DH-05 (part 2)','now, in your words: "A file Git does not hand over to the scanner is not checked; if the changed-file list cannot be made, the commit still passes with a line of text."'),
 ('R3  SE-06 (part 3)','now, in your words: "When Telegram is switched off, and the notifier is configured and the command is run from the project folder, the copy gate takes the notifier\'s success as delivery and writes no mail file." The effect line keeps "In the committed settings Telegram is switched on."'),
 ('M1  UN-04 (part 2)','now: "... also writes over the installed unit files (service files), those that were changed on the machine included, without a word on the difference."'),
 ('M2  DD-07 (part 3)','now your sentence; "(world time)" explains UTC to Rama, and "Nothing would name the time zone as the cause." follows as before.'),
 ('M3  SE-08 (part 3)','now your sentence, word for word.')]: w(a+': '+b,'  ','      ')
H("3. CLAUDE'S OWN SEARCH FOR THE SAME KINDS OF FAULT")
w("Every other finding line was read once more against its AUDIT record (actual behaviour, result, severity) for a dropped condition, a word that is too wide and an open matter given as settled. Six further lines are made more exact; none changes a finding:")
for a,b in [
 ('DH-04','"the comparison runs at every push" had lost its condition; now: "the comparison is skipped only when its files cannot be unpacked from the pushed commit, and otherwise runs at every push."'),
 ('DH-05','the case of the renamed file now says "with git\'s default setting", as the AUDIT does.'),
 ('DH-07','"the folder from which it is started" is now "the folder in which the script lies".'),
 ('SE-05','a WARNING that is not delivered is lost "except for a line in the machine\'s journal", and "a condition that lasts is reported again"; for INFO only the single hand-over is stated.'),
 ('SE-10','"each address" is now "each public address", and "it keeps an answer for 30 days" is added.'),
 ('SE-14','the third notice comes "when the file stays missing".')]: w(a+': '+b,'  - ','    ')
H('4. ONE POINT FOR THE REGISTER, FOR YOUR WORD NOW')
w('The titles of three AUDIT records are shorter than their text, in the way that R1 to R3 name: DH-01 ("a hook that is left out because of the second check in the same file"), DH-05 ("unreadable files pass"; the STUDY\'s HD-S043 records that the scanner skips a file whose content cannot be read) and SE-06 (without the two conditions). The AUDIT is committed and stays as it is. The Audit Findings Register quotes each title as committed. Claude proposes: for these three records the register gives the "actual behaviour" cell in full, not shortened, so that the conditions stand beside the title; and the precision goes into the RECONCILED TOPIC RECORD later, with the AUDIT unchanged. The trace table shows the titles as committed.')
H('5. CHECKS')
w("- Claude's consistency check of the revised files, written apart from the build script: 15 of 15 PASS: 45 records, 41 ISSUE once each, groups of 6, 2, 2, 3, 4, 5, 2, 4, 5, 4 and 4, 4 UNKNOWN / NOT ESTABLISHED outside the groups, the AUDIT's result at each finding, the trace table equal to the parts, your 11 recommendations and 5 suggestions and the AUDIT's 5 questions word for word, 5 contested readings with blank answer fields, none of the corrected wordings left.",'','  ')
w('- Project validator on main 7b4de24b: 95 checks, PASS, 0 failed. It checks the repository; the sheet is working material and is not in it (D-17).','','  ')
w('- The wording of KD-1 to KD-5 and of the five questions is unchanged since your PASS on P4.','','  ')
H('6. WHAT I ASK OF YOU')
w('F1  Are R1 to R3 and M1 to M3 corrected as you asked, and are the six lines of section 3 right?','','    ')
w('F2  Is the proposal of section 4 right for the register?','','    ')
w('F3  If you have no REQUIRED point: please confirm that Rama may answer exactly these three parts (the hashes below). They hold no word that has to change after your PASS, so no new version is needed.','','    ')
H('7. FILES (SHA-256)'); p(' 1. this request')
for n,f in enumerate(F,2): p(f' {n}. {f}'); p('    '+hashlib.sha256(open(P+f,'rb').read()).hexdigest())
H('8. SOURCES AND NEXT')
w("No change to ChatGPT's Sources now. After your PASS: Rama's answers, one read-back, then the one register commit (your P6). No RECONCILED TOPIC RECORD, no Phase 2 work and no legacy repair is begun.")
p(''); p('END'); t='\n'.join(o)+'\n'; assert max(map(len,t.split('\n')))<=W
open(P+'A17_COMBINED_ISSUE_SHEET_REV1_REVIEW_REQUEST_FOR_CHATGPT_2026-12-24.txt','w',encoding='utf-8').write(t); print(t)
