EDITS = [
    ("# post_push_verify_opening.sh REPO NEW_COMMIT BASE TREE REVIEWED_DIFF MESSAGE_FILE BUILT_DIR OUTDIR\n# (post_push_verify_closure.sh of the A11 closure commit with the two files of the A12 opening and the labels changed)\n# Post-push verification of the A12 opening commit from a FRESH clone of origin (checks F0-F6): F1 HEAD, tree, parent;\n# F2 diff against the base = the reviewed diff; F3 exactly the two files changed,",
     "# post_push_verify_study.sh REPO NEW_COMMIT BASE TREE REVIEWED_DIFF MESSAGE_FILE BUILT_DIR OUTDIR\n# (post_push_verify_opening.sh of the A12 opening commit with the eight files of the A12 STUDY commit and the labels changed)\n# Post-push verification of the A12 STUDY commit from a FRESH clone of origin (checks F0-F6): F1 HEAD, tree, parent;\n# F2 diff against the base = the reviewed diff; F3 exactly the eight files changed,"),
    ("# Fail closed. The fresh clone is removed at the end.\n# removed at the end.\n",
     "# Fail closed. The fresh clone is removed at the end.\n"),
    ("    echo \"usage: post_push_verify_opening.sh REPO",
     "    echo \"usage: post_push_verify_study.sh REPO"),
    ("SHORT=${NEW:0:7}", "SHORT=${NEW:0:8}"),
    ("FILES=\"$REG/DECISION_REGISTER_2026-11-04.md $REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md\"\nNF=2",
     "NEWFILES=\"$TOP/A12_STUDY_2026-12-21.md $TOP/evidence/A12_EOD_SCRIPTS_RECONCILIATION_REPORTS_AND_NEXT_SESSION_2026-12-21.md $TOP/evidence/A12_PRIOR_TOPIC_HANDOFFS_2026-12-21.md $TOP/evidence/A12_RECONCILER_CHECKS_AND_CLOSURE_CLASSIFICATION_2026-12-21.md $TOP/evidence/A12_SESSION_CLOSE_EOD_AND_MIS_SQUAREOFF_2026-12-21.md $TOP/evidence/A12_SOURCE_FILE_INVENTORY_2026-12-21.md\"\nFILES=\"$REG/DECISION_REGISTER_2026-11-04.md $REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES\"\nNF=8"),
    ("TMPD=$(mktemp -d /tmp/a12openfresh.XXXXXX)", "TMPD=$(mktemp -d /tmp/a12studyfresh.XXXXXX)"),
    ("X=$($F diff --name-only \"$BASE\" HEAD -- . ':(exclude)'\"$REG\" | wc -l) || stop F3 \"name-only (others) failed\"\n[ \"$X\" = 0 ] || stop F3 \"files outside the register folder changed\"",
     "X=$($F diff --name-only \"$BASE\" HEAD -- . ':(exclude)'\"$REG\" ':(exclude)'\"$TOP\" | wc -l) || stop F3 \"name-only (others) failed\"\n[ \"$X\" = 0 ] || stop F3 \"files outside the register folder and the A12 topic folder changed\""),
]
