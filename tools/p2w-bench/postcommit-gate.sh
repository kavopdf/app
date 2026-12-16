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

# A BEACON OR A CLAIM CARRIES STATE, NOT A DOCUMENT - AND THIS GATE UNDID EVERY ONE OF THEM.
#
# regress.py --check refuses whenever the ENGINE in the tree has moved, which is right for a commit
# that lands engine code and wrong for a commit that lands `ROUND.json` and a beat. But the fixer's
# own heartbeat commits exactly that, so the moment a run starts measuring an engine change - which
# is the 43-minute window it must survive - every beat it writes is undone by this hook, the beacon
# push then has nothing new to send, and the claim stops moving on origin. The next slot reads a
# claim that has not beaten for 45 minutes, reaps a live run, and two runs work one tree. That is
# the shape the ledger calls "43 percent of claims die without releasing", measured on this hook.
#
# So the gate is skipped ONLY when both are true, and the second test is the one that matters:
#   1. the commit says what it is (subject begins "beacon:" or "claim:"), and
#   2. EVERY path it changed is under tools/p2w-bench/ - state, tables, ledgers, findings - so it
#      cannot carry an engine, a writer, a benchmark input or a document.
# A commit with one file outside that directory is judged exactly as it was before.
case "$(git log -1 --format=%s 2>/dev/null)" in
  "beacon:"*|"claim:"*)
    _outside="$(git diff-tree --no-commit-id --name-only -r HEAD | grep -v '^tools/p2w-bench/' | head -1)"
    if [ -z "$_outside" ]; then
      echo "POST-COMMIT GATE: state-only commit (beacon/claim) - nothing to measure" >&2
      exit 0
    fi
    ;;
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
