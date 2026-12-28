# classpick suggested a class skip.py had already closed - the derived dead set had no caller

**28 Dec 2026, fixer slot 13:57 IST. Stage C open (google refused 0, libreoffice refused 0,
snapshot CLEAR). Engine unchanged. Commit `626a67f76`.**

## What the gate said, and what the ledger said

`python3 tools/p2w-bench/classpick.py` on the tree as it stood:

    suggest : t15_page_width
    because : staying on t15_page_width (21 documents, .txt): nothing recorded on it since
              2026-12-28 13:08 yet | next run: the .docx half

and, on the .docx half a moment later:

    suggest : 04_chars_missing
    because : staying on 04_chars_missing (61 documents, .docx): 1 attempt(s) since
              2026-12-28 13:10 moved 9 document(s)

`python3 tools/p2w-bench/skip.py --status`:

    SKIPPED  04_chars_missing   reached 3 attempts without closing (skip.py limit)
    SKIPPED  TXT_PAGE_WIDTH     Three attempts, three refutations, one cause. (1) Wrapping an
                                over-wide paragraph line at the page fixes 17 of 22 t15 failures
                                but splits rows ...

Both suggestions were classes skip.py had closed. The gate was pointing the run at work that
is not work.

## The mechanism, three separate defects in one function

1. **The ledger key is not the ranking's key.** `DEFECT-CLASSES-TXT.md` names the check
   `t15_page_width`; `ATTEMPTS.json` holds its three attempts under `TXT_PAGE_WIDTH`.
   `attempts_for("t15_page_width")` returned a zero-length history, so `_pick`'s
   `if n == 0: return cur, "nothing recorded on it since ... yet"` branch returned the same
   class on every call - for ever. The record's own history is the t15 work (its reasons name
   t15 by name), so this is a rename, not a guess: `TXT_CHECK_LEDGER`.
2. **`exhausted()` had no caller.** `classpick.py:261` derives, from ATTEMPTS.json itself, every
   class whose attempts are spent - and nothing in the file called it. `decide()` read
   `rot.get("exhausted")`, which is the two hand-written entries in ROTATION.json. `grep -n
   "exhausted()" classpick.py` returned the definition and nothing else.
3. **skip.py's own verdict was in neither.** skip.py records `state: "skipped"` in
   ATTEMPTS.json when a row reaches its limit - 92 rows on this tree, including both classes
   above. `skipped_classes()` now reads that live, and `_pick` leaves a dead current class
   instead of staying on it.

## Measured, before and after (same tree, ROTATION.json restored between the two calls)

| | before | after |
|:--|:--|:--|
| classpick suggestion, .docx | `04_chars_missing` (SKIPPED) | `51_field_values` |
| classpick suggestion, .txt | `t15_page_width` (SKIPPED) | `t12_word_invention` |
| dead set size | 2 (ROTATION.json `exhausted`) | 93 (2 + skip.py's 92 skipped rows) |
| .txt classes left open | t15, t16, t01 (all skipped) | t12_word_invention 2, t18_structure 2, t08_line_order 1 |
| docx classes left open | 33 | 33 (18_displacement still skipped, as it was) |

`regress.py --check` PASS (no engine change, no document moved). `selfcheck.py --save` exit 0,
221 tools parse clean, 0 raise. The 13 test files: 11 pass, 2 fail (`test_claim_needs_a_beat.py`,
`test_txt_checks.py`) - **both fail identically at HEAD**, verified by stashing the change.

## What this does NOT fix

The dead set is now honest, and it says something the pipeline should hear: **no document can
become clean in Google while 18_displacement is skipped.** All 53 documents that are one check
from clean fail 18_displacement and nothing else (measured from `benchmarks/gverify/*.json`
this run). 18_displacement holds 43 attempts, state skipped, "reached 10 attempts without
closing" - overturnable only by "one measured attempt that moves a document under this class
on the current engine". That is the next run's decision, not this one's.

## Second finding, recorded not fixed - the claim test is blind

`tools/p2w-bench/test_claim_needs_a_beat.py` fails 4 of 7 cases at HEAD, and it does so for a
reason that makes the test unable to judge anything: its stub is

    mod.sh = lambda *a, **k: ""

while `round.py:874` `sh()` returns `(returncode, stdout+stderr)`. `_phantom_claim`
(`round.py:790`) then does `if r[0] != 0:` on the empty string, raises IndexError, and the
harness's own `except Exception` turns that into `rc = 0` - "free" - for every case. The
harness prints `(claim() raised after the verdict: IndexError: string index out of range)` on
all seven. So the test's verdict line, "a dead claim can still hold the slot", is not being
tested at all.

One-line stub fix tried this run and reverted: with `mod.sh = lambda *a, **k: (0, "")` the
verdict is reached and the test then fails on `claim()`'s post-verdict path instead
(`_remote_json` is stubbed `{}`, so the "the claim is LOCAL ONLY (origin says ...)" branch
returns 1 in the harness). That is a second harness staleness, not a product bug, and it
needs its own read. The test file was left at HEAD rather than left red on a half-fixed
harness. Next run: fix both stubs together and read the verdict the test was written to give.
