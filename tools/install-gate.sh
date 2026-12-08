#!/usr/bin/env bash
# Install the commit gate into this clone. Run once per clone; it is not committed because git
# does not track .git/hooks.
#
# WHY A HOOK AND NOT A DOCUMENT. The rule is: no commit lands, for the .docx or the .txt, unless
# the whole corpus has been measured with the engine as it stands and no document got worse. A rule
# that lives in a markdown file is a rule that gets skipped under time pressure - the 18-19 Nov runs
# kept every one of those rules and still published a report claiming 34 committed files when the
# commit had 20. This puts the rule where the commit actually happens.
#
# The hook runs tools/p2w-bench/regress.py --check and refuses on a non-zero exit. It takes about a
# second: it compares two CSVs and one engine fingerprint, it does not re-measure. Re-measuring is
# the expensive part and is the author's job BEFORE asking to commit.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
HOOK="$ROOT/.git/hooks/pre-commit"

if [ ! -d "$ROOT/.git" ]; then
  echo "not a git clone: $ROOT" >&2
  exit 1
fi

# INSTALL THE HOOKS FIRST, PREPARE THE POD SECOND.
#
# This used to run pod-prep.sh before writing the hook. pod-prep converts the whole corpus and
# exceeds 300 s on a cold pod, so install-gate.sh was killed before it ever reached the hook - the
# gate was never installed, and that is how b8447c4 landed a t13 regression nobody saw.
# Writing a hook takes milliseconds and needs no corpus. It goes first, always.
POSTHOOK="$ROOT/.git/hooks/post-commit"
cat > "$POSTHOOK" <<'EOP'
#!/usr/bin/env bash
# THE GATE THAT CANNOT BE SKIPPED. Installed by tools/install-gate.sh.
# `git commit --no-verify` silences pre-commit; it does NOT silence post-commit. That is why the
# check lives here as well as there.
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0
exec bash "$ROOT/tools/p2w-bench/postcommit-gate.sh"
EOP
chmod +x "$POSTHOOK"
echo "installed $POSTHOOK"

# A PUSH IS NOT A COMMIT, AND NOTHING WAS CHECKING ONE.
#
# The gate lives on pre-commit and post-commit. Measured 08 Dec: two engine changes reached main with
# neither hook seeing them - they were committed and pushed from a shell where the hooks were not
# installed, and there was no pre-push hook to catch it either. `--no-verify` is not even needed to
# walk past a hook that does not exist.
#
# The refusal this closes, in the fixer's own words: "regress.py --check refused every commit,
# including the slot claim - which is why --claim-fixer failed twice before any work could start."
# A run could not work because the tree it cloned carried an unmeasured engine. A pre-push hook
# refuses that where it is created, not where it is inherited.
PREPUSH="$ROOT/.git/hooks/pre-push"
cat > "$PREPUSH" <<'EOP'
#!/usr/bin/env bash
# THE GATE ON THE WAY OUT. Installed by tools/install-gate.sh.
#
# pre-commit and post-commit judge a COMMIT in this clone. Neither runs when a commit made elsewhere
# - or made here with the hooks uninstalled - is pushed, so main could carry an engine no corpus was
# measured on and every later run would clone it and be unable to claim.
#
# Escape hatch, deliberate: P2W_SKIP_PUSH_GATE=1. A pod with no JDK and no corpus cannot run the
# gate at all, and a hook that blocks every push there would be deleted by the first person who hit
# it. It prints a line, so a skipped gate is visible and never silent.
ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || exit 0
[ -f "$ROOT/tools/p2w-bench/regress.py" ] || exit 0
if [ "${P2W_SKIP_PUSH_GATE:-0}" = "1" ]; then
  echo "pre-push: GATE SKIPPED by P2W_SKIP_PUSH_GATE=1 - this push is unmeasured" >&2
  exit 0
fi
cd "$ROOT" || exit 0
if ! python3 tools/p2w-bench/regress.py --check >/tmp/pre-push-gate.log 2>&1; then
  echo "" >&2
  echo "pre-push: REFUSED - regress.py --check did not pass. The last lines:" >&2
  tail -12 /tmp/pre-push-gate.log >&2
  echo "" >&2
  echo "  An unmeasured engine must not reach main: every run that clones it cannot claim the slot." >&2
  echo "  Fix it, or push with P2W_SKIP_PUSH_GATE=1 and say why in the commit." >&2
  exit 1
fi
exit 0
EOP
chmod +x "$PREPUSH"
echo "installed $PREPUSH"

# THE COMMIT GATE IS INSTALLED WITH THE OTHER TWO, NOT AFTER THE SLOW PART.
#
# It used to be written AFTER pod-prep.sh, and pod-prep converts the whole corpus and exceeds
# 300 s on a cold pod - so the script was killed before it ever reached this block and the
# primary hook was never installed. Measured 08 Dec: this clone had post-commit and pre-push
# and no pre-commit at all, which is the same hole as having no gate. Writing a hook takes
# milliseconds and needs no corpus; it goes first, always - the comment above already said so,
# and only two of the three hooks obeyed it.

cat > "$HOOK" <<'EOS'
#!/usr/bin/env bash
# THE COMMIT GATE. Installed by tools/install-gate.sh.
#
# No commit may land, for the .docx or the .txt, without a full-corpus regression check.
# There is no override flag. If this fails, the change is not ready.
set -uo pipefail
ROOT="$(git rev-parse --show-toplevel)"
exec python3 "$ROOT/tools/p2w-bench/regress.py" --check
EOS

chmod +x "$HOOK"
echo "installed $HOOK"

# The gate cannot run on a pod with no corpus, no JDK and no compiled engine - three prerequisites,
# three scripts, one order. pod-prep.sh is that order, and it is idempotent.
bash "$HERE/p2w-bench/pod-prep.sh" || echo "pod-prep did not finish - the hooks are installed anyway"

echo
echo "testing it against the current tree:"
"$HOOK"
