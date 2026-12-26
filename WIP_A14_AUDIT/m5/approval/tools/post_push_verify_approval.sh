#!/bin/bash
# post_push_verify_approval.sh REPO NEW_COMMIT BASE TREE REVIEWED_DIFF MESSAGE_FILE BUILT_DIR OUTDIR
# (the A20 approval commit's script with A14's fifteen files)
# Post-push verification of the A14 approval commit from a FRESH clone of origin (checks F0-F6): F1 HEAD, tree, parent;
# F2 diff against the base = the reviewed diff; F3 exactly the fifteen files changed, each equal to its built file, every
# other file of the tree unchanged; F4 raw message and identity; F5 validator on the fresh clone; F6 fresh clone clean,
# working clone at the new commit and clean. Copies the fifteen files out of the fresh clone as *_AT_<short>.md.
# Fail closed. The fresh clone is removed at the end.
set -u
set -o pipefail
if [ $# -ne 8 ]; then
    echo "usage: post_push_verify_approval.sh REPO NEW_COMMIT BASE TREE REVIEWED_DIFF MESSAGE_FILE BUILT_DIR OUTDIR"
    exit 2
fi
REPO=$(realpath "$1") && DIFF=$(realpath "$5") && MSG=$(realpath "$6") && BUILT=$(realpath "$7") && OUT=$(realpath "$8") \
    || { echo "SETUP FAIL: path"; exit 2; }
NEW=$2; BASE=$3; TREE=$4
SHORT=${NEW:0:8}
G="git -C $REPO --no-optional-locks"
REG=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
TOP=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A14_ALERTS_AND_NOTIFICATIONS
NEWFILES="$TOP/${A14_RECORD:?name of the record file}"
FILES="$REG/AUDIT_FINDINGS_REGISTER_2026-11-06.md $REG/DECISION_REGISTER_2026-11-04.md $REG/OPEN_ISSUES_REGISTER_2026-11-05.md
$REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES $TOP/A14_STUDY_2026-12-24.md $TOP/A14_AUDIT_2026-12-25.md
$TOP/evidence/A14_AUDIT_INTENT_SOURCES_2026-12-25.md $TOP/evidence/A14_SEND_PATH_AND_SETTINGS_2026-12-24.md
$TOP/evidence/A14_CRITICAL_FILES_WATCHER_AND_SERVICE_2026-12-24.md $TOP/evidence/A14_CRON_ALERTS_AND_MIS_SQUARE_OFF_NOTICES_2026-12-24.md
$TOP/evidence/A14_ALERT_CALL_SITES_IN_OTHER_TOPICS_2026-12-24.md $TOP/evidence/A14_STORED_TRACES_READERS_HISTORY_AND_LEGACY_TEXTS_2026-12-24.md
$TOP/evidence/A14_SOURCE_FILE_INVENTORY_2026-12-24.md $TOP/evidence/A14_PRIOR_TOPIC_HANDOFFS_2026-12-24.md"
NF=15
SORTED=$(echo $FILES | tr ' ' '\n' | LC_ALL=C sort)
COPYOUT=$(for p in $FILES; do echo "${p##*/}"; done)
TMPD=$(mktemp -d /tmp/a14apprfresh.XXXXXX) || { echo "SETUP FAIL: mktemp"; exit 2; }
FC="$TMPD/algocore_system"
F="git -C $FC --no-optional-locks"
FINISHED=0
cleanup() {
    rc=$?
    trap - EXIT INT TERM
    rm -rf "$TMPD"
    if [ "$FINISHED" != 1 ]; then echo "RESULT: FAIL (stopped, exit $rc)"; [ "$rc" = 0 ] && rc=1; fi
    exit $rc
}
trap cleanup EXIT
trap 'echo "INTERRUPTED"; exit 130' INT
trap 'echo "TERMINATED"; exit 143' TERM
pass() { echo "$1 PASS: $2"; }
stop() { echo "$1 FAIL: $2"; exit 1; }

URL=$($G remote get-url origin) || stop F0 "cannot read the origin URL"
git clone -q "$URL" "$FC" > "$OUT/FRESH_CLONE_LOG.txt" 2>&1 || stop F0 "fresh clone failed (see FRESH_CLONE_LOG.txt)"
pass F0 "fresh clone of origin made in a new temporary folder (branch $($F rev-parse --abbrev-ref HEAD))"

H=$($F rev-parse HEAD) && T=$($F rev-parse HEAD^{tree}) && P=$($F rev-parse HEAD^) && O=$($F rev-parse origin/main) \
    || stop F1 "rev-parse failed"
[ "$H" = "$NEW" ] && [ "$O" = "$NEW" ] || stop F1 "HEAD = $H, origin/main = $O, expected $NEW"
[ "$T" = "$TREE" ] || stop F1 "tree = $T, expected $TREE"
[ "$P" = "$BASE" ] || stop F1 "parent = $P, expected $BASE"
pass F1 "HEAD = origin/main = $H; tree $T; parent $P"
$F log -3 --format='   %h %ad %s' --date=iso | cat

$F diff --no-color --no-ext-diff --full-index "$BASE" HEAD > "$OUT/FRESH_CLONE_DIFF.txt" || stop F2 "diff failed"
cmp -s "$OUT/FRESH_CLONE_DIFF.txt" "$DIFF" || stop F2 "fresh-clone diff differs from the reviewed diff"
$F diff --numstat "$BASE" HEAD | sed 's/^/   F2 numstat: /'
pass F2 "git diff $BASE HEAD: sha256 $(sha256sum "$OUT/FRESH_CLONE_DIFF.txt" | cut -c1-16), byte-identical to the reviewed diff"

N=$($F diff --name-only "$BASE" HEAD) || stop F3 "name-only failed"
[ "$N" = "$SORTED" ] || stop F3 "files changed are not exactly the $NF files: $N"
for p in $SORTED; do
    f=${p##*/}
    a=$(sha256sum "$FC/$p" | cut -c1-64) && b=$(sha256sum "$BUILT/$f" | cut -c1-64) || stop F3 "hash failed: $f"
    [ "$a" = "$b" ] || stop F3 "$f in the fresh clone ($a) differs from the built file ($b)"
    echo "   F3 file: $f  $a  $(wc -l < "$FC/$p") lines  = built file"
    case " $(echo $COPYOUT) " in *" $f "*) cp "$FC/$p" "$OUT/${f%.md}_AT_$SHORT.md" || stop F3 "copy failed: $f" ;; esac
done
X=$($F diff --name-only "$BASE" HEAD -- . ':(exclude)'"$REG" ':(exclude)'"$TOP" | wc -l) || stop F3 "name-only (others) failed"
[ "$X" = 0 ] || stop F3 "files outside the register and topic folders changed"
for p in $($F ls-tree --name-only HEAD "$REG/"); do
    f=${p##*/}
    x=$($F rev-parse "HEAD:$p") && y=$($F rev-parse "$BASE:$p") || stop F3 "rev-parse failed: $p"
    case " $(echo $SORTED) " in *" $p "*) continue ;; esac
    [ "$x" = "$y" ] || stop F3 "$f changed"
    echo "   F3 unchanged register: $f  $(sha256sum "$FC/$p" | cut -c1-64)"
    case " $(echo $COPYOUT) " in *" $f "*) cp "$FC/$p" "$OUT/${f%.md}_AT_$SHORT.md" || stop F3 "copy failed: $f" ;; esac
done
pass F3 "exactly the $NF files changed, each equal to its built file; every other file unchanged"

$F cat-file commit HEAD | sed '1,/^$/d' > "$OUT/FRESH_CLONE_MESSAGE_RAW.txt" || stop F4 "cat-file failed"
cmp -s "$OUT/FRESH_CLONE_MESSAGE_RAW.txt" "$MSG" || stop F4 "raw commit message differs from the message file"
I1=$($F log -1 --format='%an|%ae|%cn|%ce' "$BASE") && I2=$($F log -1 --format='%an|%ae|%cn|%ce' HEAD) || stop F4 "log failed"
[ "$I1" = "$I2" ] || stop F4 "author or committer identity differs from the base commit's"
L=$(tail -n 1 "$OUT/FRESH_CLONE_MESSAGE_RAW.txt")
case "$L" in "Co-Authored-By: Claude Opus 5.6 <"*) ;; *) stop F4 "last message line is not the Co-Authored-By line" ;; esac
C=$(grep -c -i -e 'claude.ai/code' -e 'Claude-Session' -e 'session_' "$OUT/FRESH_CLONE_MESSAGE_RAW.txt")
[ "$C" = "0" ] || stop F4 "a session link or session reference is in the message"
SG=$($F cat-file commit HEAD | grep -c '^gpgsig ') ; SB=$($F cat-file commit "$BASE" | grep -c '^gpgsig ')
pass F4 "raw message = message file; ends with the Co-Authored-By line; no session link; author and committer identity = base commit's; signature header present: new $SG, base $SB"

python3 -I -B "$FC/doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py" "$FC" > "$OUT/FRESH_CLONE_VALIDATOR_OUTPUT_$SHORT.txt" 2>&1
VRC=$?
[ "$VRC" = 0 ] || stop F5 "validator process exit status $VRC (non-zero)"
grep -q 'CHECKS RUN: 95' "$OUT/FRESH_CLONE_VALIDATOR_OUTPUT_$SHORT.txt" && grep -q 'RESULT: PASS (0 failed)' "$OUT/FRESH_CLONE_VALIDATOR_OUTPUT_$SHORT.txt" \
    || stop F5 "validator: $(tail -1 "$OUT/FRESH_CLONE_VALIDATOR_OUTPUT_$SHORT.txt")"
sed "s#$FC#<REPO>#g" "$OUT/FRESH_CLONE_VALIDATOR_OUTPUT_$SHORT.txt" > "$TMPD/v_fresh.txt"
sed "s#$REPO#<REPO>#g" "$OUT/../commit_time/COMMIT_TIME_VALIDATOR_OUTPUT.txt" > "$TMPD/v_commit.txt" 2>&1
if cmp -s "$TMPD/v_fresh.txt" "$TMPD/v_commit.txt"; then VC="identical to the commit-time output except the repository path"; else VC="differs from the commit-time output beyond the repository path"; fi
pass F5 "validator on the fresh clone: exit 0, 95 checks, PASS (0 failed); $VC"

S=$($F status --porcelain --untracked-files=all --ignored) || stop F6 "status failed (fresh clone)"
[ -z "$S" ] || stop F6 "fresh clone not clean after the validator run: $S"
W=$($G rev-parse HEAD) && WO=$($G rev-parse origin/main) || stop F6 "rev-parse failed (working clone)"
[ "$W" = "$NEW" ] && [ "$WO" = "$NEW" ] || stop F6 "working clone HEAD = $W, origin/main = $WO"
S=$($G status --porcelain --untracked-files=all) || stop F6 "status failed (working clone)"
[ -z "$S" ] || stop F6 "working clone not clean: $S"
pass F6 "fresh clone clean (no untracked or ignored files after the validator run); working clone HEAD = origin/main = $SHORT, clean"
FINISHED=1
echo "RESULT: PASS"
exit 0
