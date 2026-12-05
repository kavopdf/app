#!/usr/bin/env bash
# The gate that cannot be skipped.
#
# WHY THIS EXISTS. install-gate.sh writes a PRE-commit hook. `git commit --no-verify` skips
# pre-commit hooks, and every commit in this pipeline's history was made with --no-verify. So the
# gate that was built to stop a regression never ran once, and b8447c4 landed a real t13 regression
# on price-list-2col-dense-right-aligned that nobody saw until a fixer report mentioned it.
#
# `--no-verify` skips pre-commit and commit-msg. It does NOT skip post-commit. That is the whole
# reason this file exists: the check moves to the only hook the flag cannot silence.
#
# WHAT IT DOES. After a commit lands, compare the ranking tables against their baselines. If a
# document got worse, undo the commit (soft, so the work is still in the tree and can be fixed
# rather than lost) and write the reason to GATE-REVERTED.txt.
#
# It is fast: regress.py --check compares CSVs and an engine fingerprint, it does not re-measure.
set -uo pipefail
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0
cd "$ROOT" || exit 0

# A revert of a revert, or a merge, is not ours to judge.
case "$(git log -1 --format=%s 2>/dev/null)" in
  "Revert "*|"Merge "*) exit 0 ;;
esac

OUT="$(python3 tools/p2w-bench/regress.py --check 2>&1)"
RC=$?
if [ $RC -eq 0 ]; then exit 0; fi

{
  echo "POST-COMMIT GATE: this commit was undone because a document got worse."
  echo "commit: $(git log -1 --format='%h %s' 2>/dev/null)"
  echo "date:   $(date -u +%Y-%m-%dT%H:%MZ)"
  echo
  echo "$OUT"
  echo
  echo "The change is still in your working tree (soft reset). Fix it, then commit again."
} > GATE-REVERTED.txt

git reset --soft HEAD~1
git add GATE-REVERTED.txt 2>/dev/null || true
echo "POST-COMMIT GATE: commit undone, see GATE-REVERTED.txt" >&2
exit 1
