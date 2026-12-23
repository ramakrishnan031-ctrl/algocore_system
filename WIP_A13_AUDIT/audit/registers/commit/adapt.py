A="/home/user/a13_work/commit_audit/tools/"; O="/home/user/a13_work/commit_registers/tools/"
def sub(s, prs):
    for a,b in prs:
        assert a in s, a
        s=s.replace(a,b)
    return s
LIST='FILES="$REG/AUDIT_FINDINGS_REGISTER_2026-11-06.md $REG/OPEN_ISSUES_REGISTER_2026-11-05.md $REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md"'
s=open(A+"commit_and_push_audit.sh",encoding="utf-8").read()
s=sub(s,[("commit_and_push_audit.sh","commit_and_push_registers.sh"),
("# (the A13 STUDY commit's script with the three files of the A13 AUDIT commit and the labels changed)","# (the A13 AUDIT commit's script with the three registers of the step-8 commit and the labels changed)"),
("# Commits the reviewed exact diff of the A13 AUDIT commit (the AUDIT and its intent-sources file, new; Topic Completion\n# Register 157th version) unchanged","# Commits the reviewed exact diff of the A13 step-8 register commit (Audit Findings Register 81st, Open Issues Register\n# 90th and Topic Completion Register 158th version) unchanged"),
('FILES="$REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES"',LIST),
('NEWFILES="$TOP/A13_AUDIT_2026-12-22.md $TOP/evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md"','NEWFILES=""'),
("(reverse apply; the two new files removed)","(reverse apply)"),("(1 M, 2 A)","(3 M)"),("(1 modified, 2 added)","(3 modified)")])
open(O+"commit_and_push_registers.sh","w",encoding="utf-8").write(s)
s=open(A+"post_push_verify_audit.sh",encoding="utf-8").read()
s=sub(s,[("post_push_verify_audit.sh","post_push_verify_registers.sh"),
("# (the A13 STUDY commit's script with the three files of the A13 AUDIT commit and the labels changed)","# (the A13 AUDIT commit's script with the three registers of the step-8 commit and the labels changed)"),
("the A13 AUDIT commit from","the A13 step-8 register commit from"),
('FILES="$REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES"',LIST),
('NEWFILES="$TOP/A13_AUDIT_2026-12-22.md $TOP/evidence/A13_AUDIT_INTENT_SOURCES_2026-12-22.md"\n',''),
("a13auditfresh","a13regfresh"),
('''-- . ':(exclude)'"$REG" ':(exclude)'"$TOP" |''','''-- . ':(exclude)'"$REG" |'''),("files outside the register folder and the A13 topic folder changed","files outside the register folder changed")])
open(O+"post_push_verify_registers.sh","w",encoding="utf-8").write(s)
