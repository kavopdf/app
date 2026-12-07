# REL-01 — `round.py --release-fixer` compares a 16-char fingerprint to a 7-char commit, so a measured .txt change can never satisfy it

Measured 07 Dec, on a .txt change that WAS measured on the whole corpus.

    tools/p2w-bench/txt/STATE-TXT.json   "engine": "27973b1ea511bf00"   (a sha256 fingerprint, restamp_txt.py:58)
    round.py:1012                        _now = git log -1 --format=%h -- app/src/main/java  -> "eeab1df6"

    round.py:1040   _kept = (STATE-TXT.engine == _now)   ->  never true for any .txt change

The comment directly above that line says this exact failure was found and fixed on 20 Nov — "restamp_txt.py
writes STATE-TXT.json with the engine commit hash from BEFORE the commit that contains the change, so it can
never equal the post-commit hash". The fix added the STATE-TXT read; it did not make the two values the same
*kind* of value, so the branch it added can never fire either.

Consequence: every run that changes `TxtWriter` and measures it properly is refused at release, and the
refusal message then offers `--force`, which is what this run used. The change is not unmeasured — the guard
cannot see that it is measured. The fix is to compare like with like: either stamp STATE-TXT.json with the
engine COMMIT as well as the fingerprint, or compare `engine_now()` (the fingerprint) against the state file
instead of the commit.
