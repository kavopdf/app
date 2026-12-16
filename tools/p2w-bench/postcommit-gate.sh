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
# BLOCKERS.md named this on 04 Dec 23:19 ("the pre-commit hook refuses EVERY commit, including a
# state commit ... the hook is not scoped to the files a commit touches") and prescribed the fix
# ("skip when scope.py says the change is neither docx, txt nor engine"). This is that scope, done
# with the file list instead of scope.py, and it is deliberately NARROWER than "anything under
# tools/p2w-bench/": that directory also holds this gate, regress.py, scope.py, the .txt table
# --check compares, DEBT-JUSTIFIED.json, DEBT-SNAPSHOT.json and every conversion and measurement
# tool. A commit that could touch those and be skipped is a gate that can be moved out of its own
# way. So the exemption is the EXACT SEVEN FILES round.py's beacon writes (round.py:_push_beacon)
# and nothing else - not a directory, not a prefix.
STATE_ONLY="tools/p2w-bench/ROUND.json tools/p2w-bench/RUN.json tools/p2w-bench/TIMELINE.jsonl tools/p2w-bench/TRACE.md tools/p2w-bench/HANDOFF.json tools/p2w-bench/HANDOFF.md tools/p2w-bench/RUN-LOG.md"
case "$(git log -1 --format=%s 2>/dev/null)" in
  "beacon:"*|"claim:"*)
    _paths="$(git diff-tree --no-commit-id --name-only -r HEAD)"
    _outside=""
    for _p in $_paths; do
      case " $STATE_ONLY " in
        *" $_p "*) ;;
        *) _outside="$_p"; break ;;
      esac
    done
    if [ -z "$_outside" ] && [ -n "$_paths" ]; then
      echo "POST-COMMIT GATE: state-only commit (beacon/claim, $(echo "$_paths" | wc -l) file(s) from round.py's own list) - nothing to measure" >&2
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
