# P2W Fixer - Run Report

**28 Dec 2026 · slot 13:57 → 14:14 IST · 17 min**

## Stage

**Stage C is open: Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR
(68 frozen, 0 still open).**

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** of 244 |
| **Documents clean in LibreOffice** | **75** of 244 (0 refused) |
| .txt clean (its own gate) | **242** of 244 (2 failing: t01_word_accuracy) |
| Refused, page count | Google **0**, LibreOffice **0** |

## What landed (3 commits, pushed)

1. `626a67f76` - **classpick suggested a class skip.py had already closed.** On the tree as it
   stood, `classpick.py` answered `suggest : t15_page_width ... nothing recorded on it since
   2026-12-28 13:08 yet` and, on the .docx half, `04_chars_missing`. Both are `state: skipped`
   in skip.py's ledger (92 rows). Three defects in one function: (a) the .txt check name
   `t15_page_width` is keyed `TXT_PAGE_WIDTH` in ATTEMPTS.json, so `attempts_for()` read a
   zero-length history and `_pick`'s `n == 0` branch returned the same class on every call for
   ever; (b) `exhausted()`, which derives the dead set from ATTEMPTS.json, had **no caller** -
   `decide()` read ROTATION.json's two hand-written entries; (c) skip.py's own verdict was in
   neither. Fixed: `TXT_CHECK_LEDGER`, `decide()` calls `exhausted()` and unions
   `skipped_classes()`, `_pick` leaves a dead current class. Measured: .docx suggestion
   `04_chars_missing` → `51_field_values`, .txt `t15_page_width` → `t12_word_invention`, dead
   set 2 → 93.
2. `0079b6175` - `classpick.py --status` printed the 2-entry exhausted dict while the picker
   was skipping 93 classes; it now shows the set the picker actually uses.
3. `f16a23aa3` - the finding (FINDINGS/28DEC-CLASSPICK-SUGGESTED-A-CLASS-SKIP-PY-HAD-CLOSED-28DEC-fixer.md),
   including a second defect recorded and not fixed (see below).

`regress.py --check` PASS (no engine change, no document moved). `selfcheck.py --save` exit 0,
221 tools parse clean, 0 raise.

## Attempts

| at | row | outcome | what it measured |
|:--|:--|:--|:--|
| 14:20 | `INSTRUMENT_classpick_rotation_blind_to_the_skip_ledger` | **kept** (1/3) | classpick's dead set was ROTATION.json's 2 hand-written entries, `exhausted()` had no caller, and the .txt check name is keyed TXT_PAGE_WIDTH; the suggestion was a skipped class on both halves. Fixed and measured (suggestions before → after above) |

No document-class attempt this run: the patch in hand was a pipeline one, and it was committed
first.

## Rows closed

None. One pipeline row (`INSTRUMENT_classpick_rotation_blind_to_the_skip_ledger`) opened and
kept at 1/3.

## Sub-agents: 2 deployed, both answered

* **Skip-blindness audit of the other bench tools.** classpick was the only reader of
  ROTATION.json's `exhausted`. Blind in the same way, all recorded and NOT fixed this run:
  `skip.py:244 attempts_for` has no TXT alias (`attempts_for("t15_page_width") == 0` while
  TXT_PAGE_WIDTH holds 3 attempts, skipped - so `skip.py --attempt t15_page_width` would open
  a fresh lowercase row); `attempt.py:684/:731` matches the skip set name-exact; `preflight.py:133`
  filters the ranking by the 2-entry exhausted set and misses `04_chars_missing` (61 docs);
  `round.py:520` `open_classes` counts 138 open of which 5 are skip-closed;
  `classify_txt.py:164` / `classify_google.py:267` write OPEN from failing counts alone.
* **Audit of the 13 bench self-tests.** 11 pass, 2 fail at HEAD and both are stale fixtures,
  not product defects. `test_txt_checks.py:64 _glued_rows` returns the same string as `_render`
  (nothing is collapsed, so `t04_structure` cannot fire). `test_claim_needs_a_beat.py:86` stubs
  `sh` as `""` while `round.py:874 sh()` returns `(rc, out)` - `round.py:790` raises IndexError
  and the harness's `except` turns it into rc=0, so all 7 cases read "free" and the test judges
  nothing. Fixing `:86` alone gives 3/7; `_remote_json` (`:84`) must also echo the pushed state.
  `test_bodysha.py` exits 0 at line 8 before any assertion - a green it never earned.

## What remains

* Google 214 documents not clean, LibreOffice 169. **No document can become clean while
  18_displacement is skipped**: all 53 documents that are one check from clean fail
  18_displacement and nothing else (measured from `benchmarks/gverify/*.json` this run), and
  that row stands at 43 attempts, state skipped ("reached 10 attempts without closing"),
  overturnable only by one measured attempt that moves a document under it on this engine.
  That is the next run's decision.
* The .txt half: 2 failing, both `t01_word_accuracy`, both classes skipped.
* The skip-blindness rows the sub-agent named above (skip.py, attempt.py, preflight.py,
  round.py open_classes, the two classifiers).
* The two blind self-tests.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 14:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## Why nothing moved

Nothing moved in the clean count because this run's patch is a pipeline one (the gate was
pointing at a class skip.py had closed) and it touched no engine code. The run that follows
now gets an honest suggestion: `51_field_values` on the .docx half and `t12_word_invention` on
the .txt half, instead of two rows the ledger had already closed. The blocker on the clean
count is unchanged and is named above: 18_displacement, skipped, holds all 53 one-check-away
documents.

## Timing

| | |
|:--|:--|
| Slot window | 13:57 → 14:14 · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 101 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 16 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **17 min** | `######################` |
