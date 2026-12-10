#!/bin/bash
# Builds the exact approval diff (all 14 files, the new record included) from a temporary index; nothing staged in the real index.
# Usage: make_diff.sh <output-diff-path>
set -euo pipefail
OUT="$1"
REPO=/home/claude/algocore_system
cd "$REPO"
IDX=$(mktemp /tmp/a10idx.XXXXXX); rm -f "$IDX"
export GIT_INDEX_FILE="$IDX"
git read-tree HEAD
FILES=$( (git diff --name-only HEAD; git ls-files --others --exclude-standard) | sort -u)
git add -- $FILES
git diff --cached HEAD > "$OUT"
echo "FILES: $(echo "$FILES" | wc -l)"
git diff --cached --stat HEAD | tail -1
unset GIT_INDEX_FILE; rm -f "$IDX"
echo "DIFF SHA-256: $(sha256sum "$OUT" | cut -d' ' -f1)"
# apply check on a clean worktree at HEAD
WT=$(mktemp -d /tmp/a10wt.XXXXXX); rmdir "$WT"
git worktree add --detach "$WT" HEAD >/dev/null 2>&1
( cd "$WT" && git apply --check "$OUT" && echo "git apply --check: PASS (clean worktree at $(git rev-parse --short HEAD))" )
git worktree remove --force "$WT"
