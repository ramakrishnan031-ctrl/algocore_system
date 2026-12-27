#!/bin/bash
# commit_and_push_study.sh REPO REVIEWED_DIFF EXPECTED_DIFF_SHA256 EXPECTED_BASE EXPECTED_TREE MESSAGE_FILE OUTDIR
# (the A15 STUDY commit's script with the ten files of the A19 STUDY commit and the labels changed)
# Commits the reviewed exact diff of the A19 STUDY commit (the STUDY and its eight evidence files, new; Topic Completion
# Register 195th version) unchanged and pushes it to main, on Rama's approval on a decision card
# and ChatGPT's PASS of the exact diff. Same procedure: fetch; apply --check; apply;
# git add of exactly the ten files; staged diff byte-identical to the reviewed diff; write-tree = the reviewed tree;
# validator on the staged state; commit with TZ=Asia/Kolkata, author and committer identity read from the base commit,
# message file verbatim; push; ls-remote.
#
# Fail closed: the first failed step stops the run. A failure before the commit unstages and reverse-applies only if
# the registers' staged diff against HEAD is still exactly the reviewed diff. A failure after the commit leaves the
# commit in place and says so.
# Writes OUTDIR/FETCH_LOG.txt, STAGED_DIFF.txt, COMMIT_TIME_VALIDATOR_OUTPUT.txt, COMMIT_LOG.txt, COMMITTED_DIFF.txt,
# COMMITTED_MESSAGE_RAW.txt and PUSH_LOG.txt.
set -u
set -o pipefail
if [ $# -ne 7 ]; then
    echo "usage: commit_and_push_study.sh REPO REVIEWED_DIFF EXPECTED_DIFF_SHA256 EXPECTED_BASE EXPECTED_TREE MESSAGE_FILE OUTDIR"
    exit 2
fi
REPO=$(realpath "$1") && DIFF=$(realpath "$2") && MSG=$(realpath "$6") && OUT=$(realpath "$7") \
    || { echo "SETUP FAIL: path"; exit 2; }
DSHA=$3; BASE=$4; TREE=$5
G="git -C $REPO"
REG=doc/00_PROJECT_CONTROL/04_PROJECT_REGISTERS
TOP=doc/02_PHASE1_LEGACY_STUDY_AND_AUDIT/TOPIC_WISE_DOCUMENTATION/A19_TESTING_TEST_INFRASTRUCTURE_AND_VALIDATION
NEWFILES="$TOP/A19_STUDY_2026-12-27.md $TOP/evidence/A19_CRASH_TEST_TOOLS_AND_SCENARIOS_2026-12-27.md $TOP/evidence/A19_INHERITED_ITEMS_2026-12-27.md $TOP/evidence/A19_INVENTORY_PROGRAM_2026-12-27.txt $TOP/evidence/A19_MANIFEST_TWELVE_AREAS_2026-12-27.md $TOP/evidence/A19_RUNNER_SETUP_SCRIPTS_AND_INTEGRATION_TESTS_2026-12-27.md $TOP/evidence/A19_SOURCE_INVENTORY_AND_COVERAGE_LEDGER_2026-12-27.md $TOP/evidence/A19_TEST_FUNCTIONS_BY_FILE_2026-12-27.md $TOP/evidence/A19_UNIT_TESTS_READ_AND_COMPARISON_WITH_FINDINGS_2026-12-27.md"
FILES="$REG/TOPIC_COMPLETION_REGISTER_2026-11-04.md $NEWFILES"
NF=10
SORTED=$(echo $FILES | tr ' ' '\n' | LC_ALL=C sort)
[ "$(echo "$SORTED" | wc -l)" = $NF ] || { echo "SETUP FAIL: file list"; exit 2; }
EXPSTATUS=$(echo "$SORTED" | while read -r p; do case " $NEWFILES " in *" $p "*) echo "A  $p" ;; *) echo "M  $p" ;; esac; done)
APPLIED=0
COMMITTED=0
FINISHED=0

cleanup() {
    rc=$?
    trap - EXIT INT TERM
    [ "$FINISHED" = 1 ] && exit $rc
    [ "$rc" = 0 ] && rc=1
    if [ "$COMMITTED" = 1 ]; then
        echo "STOPPED AFTER THE COMMIT: local commit $($G rev-parse HEAD) left in place (not reset)"
        echo "RESULT: FAIL (exit $rc)"; exit $rc
    fi
    if [ "$APPLIED" = 1 ]; then
        if $G add -- $FILES && $G diff --cached --no-color --no-ext-diff --full-index HEAD -- $FILES | cmp -s - "$DIFF"; then
            $G reset -q -- $FILES && $G apply -R "$DIFF" \
                && echo "CLEANUP OK: the ten files unstaged and restored to HEAD (reverse apply; the nine new files removed)" \
                || { echo "CLEANUP FAIL: reset or reverse apply failed"; rc=3; }
        else
            echo "CLEANUP FAIL: the ten files' diff against HEAD is not exactly the reviewed diff; left untouched"; rc=3
        fi
    fi
    echo "RESULT: FAIL (stopped before completion, exit $rc)"; exit $rc
}
trap cleanup EXIT
trap 'echo "INTERRUPTED"; exit 130' INT
trap 'echo "TERMINATED"; exit 143' TERM

pass() { echo "$1 PASS: $2"; }
stop() { echo "$1 FAIL: $2"; exit 1; }

S=$(sha256sum "$DIFF" | cut -c1-64) || stop K0 "cannot hash the reviewed diff"
[ "$S" = "$DSHA" ] || stop K0 "reviewed diff sha256 = $S, expected $DSHA"; pass K0 "reviewed diff sha256 = $S"
$G fetch origin main > "$OUT/FETCH_LOG.txt" 2>&1 || stop K1 "fetch of origin main failed (see FETCH_LOG.txt)"
R=$($G rev-parse FETCH_HEAD) && H=$($G rev-parse HEAD) || stop K1 "rev-parse failed"
[ "$R" = "$BASE" ] && [ "$H" = "$BASE" ] || stop K1 "origin main = $R, HEAD = $H, expected $BASE"
S=$($G status --porcelain --untracked-files=all) || stop K1 "status failed"
[ -z "$S" ] || stop K1 "working tree or index not clean: $S"
pass K1 "origin main = HEAD = $BASE; working tree and index clean"

$G apply --check "$DIFF" || stop K2 "git apply --check failed"
$G apply "$DIFF" || stop K2 "git apply failed (nothing applied)"
APPLIED=1
$G add -- $FILES || stop K2 "git add failed"
pass K2 "git apply --check, git apply, git add of exactly the $NF files"

$G diff --cached --no-color --no-ext-diff --full-index > "$OUT/STAGED_DIFF.txt" || stop K3 "diff --cached failed"
cmp -s "$OUT/STAGED_DIFF.txt" "$DIFF" || stop K3 "staged diff differs from the reviewed diff"
NAMES=$($G diff --cached --name-only) || stop K3 "diff --cached --name-only failed"
[ "$NAMES" = "$SORTED" ] || stop K3 "staged files are not exactly the $NF files: $NAMES"
U=$($G diff --name-only) || stop K3 "diff --name-only failed"
[ -z "$U" ] || stop K3 "unstaged changes present: $U"
S=$($G status --porcelain --untracked-files=all) || stop K3 "status failed"
[ "$S" = "$EXPSTATUS" ] || stop K3 "status is not exactly the $NF staged files (1 M, 9 A): $S"
pass K3 "staged diff byte-identical to the reviewed diff ($(sha256sum "$OUT/STAGED_DIFF.txt" | cut -c1-16)); exactly $NF files staged (1 modified, 9 added); nothing unstaged or untracked"
T=$($G write-tree) || stop K4 "write-tree failed"
[ "$T" = "$TREE" ] || stop K4 "write-tree = $T, expected $TREE"; pass K4 "write-tree = $T"

python3 -I -B "$REPO/doc/00_PROJECT_CONTROL/02_REVISION_AND_VALIDATION_HISTORY/validate_algocore_workspace_2026-11-04.py" "$REPO" > "$OUT/COMMIT_TIME_VALIDATOR_OUTPUT.txt" 2>&1
VRC=$?
[ "$VRC" = 0 ] || stop K5 "validator process exit status $VRC (non-zero)"
grep -q 'CHECKS RUN: 95' "$OUT/COMMIT_TIME_VALIDATOR_OUTPUT.txt" && grep -q 'RESULT: PASS (0 failed)' "$OUT/COMMIT_TIME_VALIDATOR_OUTPUT.txt" \
    || stop K5 "validator: $(tail -1 "$OUT/COMMIT_TIME_VALIDATOR_OUTPUT.txt")"
S=$($G status --porcelain --untracked-files=all) || stop K5 "status failed"
[ "$S" = "$EXPSTATUS" ] || stop K5 "status changed during the validator run: $S"
pass K5 "validator on the staged state: exit 0, 95 checks, PASS (0 failed); status unchanged"

AN=$($G log -1 --format=%an "$BASE") && AE=$($G log -1 --format=%ae "$BASE") \
    && CN=$($G log -1 --format=%cn "$BASE") && CE=$($G log -1 --format=%ce "$BASE") || stop K6 "cannot read the base commit's identity"
TZ=Asia/Kolkata GIT_AUTHOR_NAME="$AN" GIT_AUTHOR_EMAIL="$AE" GIT_COMMITTER_NAME="$CN" GIT_COMMITTER_EMAIL="$CE" \
    $G commit -q --cleanup=verbatim -F "$MSG" > "$OUT/COMMIT_LOG.txt" 2>&1 || stop K6 "git commit failed (see COMMIT_LOG.txt)"
COMMITTED=1
NEW=$($G rev-parse HEAD) || stop K6 "rev-parse HEAD failed"
pass K6 "committed $NEW ($($G log -1 --format='%ad' --date=iso "$NEW"))"

P=$($G rev-parse "$NEW^") && T=$($G rev-parse "$NEW^{tree}") || stop K7 "rev-parse failed"
[ "$P" = "$BASE" ] || stop K7 "parent = $P, expected $BASE"
[ "$T" = "$TREE" ] || stop K7 "tree = $T, expected $TREE"
$G diff --no-color --no-ext-diff --full-index "$BASE" "$NEW" > "$OUT/COMMITTED_DIFF.txt" || stop K7 "diff failed"
cmp -s "$OUT/COMMITTED_DIFF.txt" "$DIFF" || stop K7 "committed diff differs from the reviewed diff"
$G cat-file commit "$NEW" | sed '1,/^$/d' > "$OUT/COMMITTED_MESSAGE_RAW.txt" || stop K7 "cat-file failed"
cmp -s "$OUT/COMMITTED_MESSAGE_RAW.txt" "$MSG" || stop K7 "raw commit message differs from the message file"
I1=$($G log -1 --format='%an|%ae|%cn|%ce' "$BASE") && I2=$($G log -1 --format='%an|%ae|%cn|%ce' "$NEW") || stop K7 "log failed"
[ "$I1" = "$I2" ] || stop K7 "author or committer identity differs from the base commit's"
pass K7 "parent $P; tree $T; committed diff = reviewed diff; raw message = message file; identity = base commit's"

n=0; delay=2
: > "$OUT/PUSH_LOG.txt"
until { echo "attempt $((n+1)):"; $G push -u origin main; } >> "$OUT/PUSH_LOG.txt" 2>&1; do
    n=$((n+1)); [ $n -gt 4 ] && stop K8 "push failed after 4 retries (see PUSH_LOG.txt)"
    echo "   push attempt $n failed; retrying in ${delay}s"; sleep $delay; delay=$((delay*2))
done
pass K8 "git push -u origin main ($((n+1)) attempt(s))"
R=$($G ls-remote origin main | cut -f1) || stop K9 "ls-remote failed"
[ "$R" = "$NEW" ] || stop K9 "origin main = $R, expected $NEW"
S=$($G status --porcelain --untracked-files=all) || stop K9 "status failed"
[ -z "$S" ] || stop K9 "not clean after the push: $S"
pass K9 "git ls-remote origin main = $R; working clone clean"
FINISHED=1
echo "RESULT: PASS"
exit 0
