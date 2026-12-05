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

# The gate cannot run on a pod with no corpus, no JDK and no compiled engine - three prerequisites,
# three scripts, one order. pod-prep.sh is that order, and it is idempotent.
bash "$HERE/p2w-bench/pod-prep.sh" || echo "pod-prep did not finish - the hooks are installed anyway"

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
echo
echo "testing it against the current tree:"
"$HOOK"
