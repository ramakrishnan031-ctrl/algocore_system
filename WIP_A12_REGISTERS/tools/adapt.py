import re
A="/home/user/a12_work/audit/commit/tools/"; O="/home/user/a12_work/registers/commit/tools/"
def sub(s, prs):
    for a,b in prs:
        assert a in s, a
        s=s.replace(a,b)
    return s
s=open(A+"commit_and_push_audit.sh",encoding="utf-8").read()
s=sub(s,[("# commit_and_push_audit.sh","# commit_and_push_registers.sh"),("commit_and_push_audit.sh","commit_and_push_registers.sh"),
("# (the STUDY commit's script with the four files of the A12 AUDIT commit and the labels changed)","# (the A12 AUDIT commit's script with the two registers of the step-8 commit and the labels changed)"),
("# Commits the reviewed exact diff of the A12 AUDIT commit (the AUDIT and its intent-sources file, new; Topic Completion\n# Register 151st version; Decision Register D-63) unchanged","# Commits the reviewed exact diff of the A12 step-8 register commit (Audit Findings Register 79th version; Open Issues\n# Register 88th version) unchanged"),
("exactly the four files","exactly the two files"),
('FILES="$REG/DECISION_REGISTER_2026-11-04.md $REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES"','FILES="$REG/AUDIT_FINDINGS_REGISTER_2026-11-06.md $REG/OPEN_ISSUES_REGISTER_2026-11-05.md"'),
('NEWFILES="$TOP/A12_AUDIT_2026-12-21.md $TOP/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"','NEWFILES=""'),
("NF=4","NF=2"),("the four files unstaged and restored to HEAD (reverse apply; the two new files removed)","the two files unstaged and restored to HEAD (reverse apply)"),
("the four files' diff","the two files' diff"),("(2 M, 2 A)","(2 M)"),("(2 modified, 2 added)","(2 modified)")])
assert "four" not in s, [l for l in s.split("\n") if "four" in l]
open(O+"commit_and_push_registers.sh","w",encoding="utf-8").write(s)
s=open(A+"post_push_verify_audit.sh",encoding="utf-8").read()
s=sub(s,[("post_push_verify_audit.sh","post_push_verify_registers.sh"),
("# (the STUDY commit's script with the four files of the A12 AUDIT commit and the labels changed)","# (the A12 AUDIT commit's script with the two registers of the step-8 commit and the labels changed)"),
("the A12 AUDIT commit from","the A12 step-8 register commit from"),("exactly the four files changed","exactly the two files changed"),
('FILES="$REG/DECISION_REGISTER_2026-11-04.md $REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES"','FILES="$REG/AUDIT_FINDINGS_REGISTER_2026-11-06.md $REG/OPEN_ISSUES_REGISTER_2026-11-05.md"'),
('NEWFILES="$TOP/A12_AUDIT_2026-12-21.md $TOP/evidence/A12_AUDIT_INTENT_SOURCES_2026-12-21.md"\n',''),
("NF=4","NF=2"),("a12auditfresh","a12regfresh"),
('''-- . ':(exclude)'"$REG" ':(exclude)'"$TOP" |''','''-- . ':(exclude)'"$REG" |'''),("files outside the register folder and the A12 topic folder changed","files outside the register folder changed")])
open(O+"post_push_verify_registers.sh","w",encoding="utf-8").write(s)
