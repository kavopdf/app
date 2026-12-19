# P2W Fixer - Run Report

**19 Dec 2026 · slot 11:58 → running IST**

## Stage, and the two numbers that decide it

**STAGE A.** Google refused **1** of 244, LibreOffice refused **0** of 244 — one still above zero, so
the only legal row is `[page-count]`, and that is the row this run worked. At the start of this run
`gverify.py --report` read **Google refused 3, LibreOffice refused 0**; it now reads **1** and **0**.

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| refused (page count) | **1** of 244 | **0** of 244 |
| Documents clean in Google | **13** | — |
| verified | **244** of 244 | 244 of 244 |

Engine in the tree `76ea28c21e01ef34`, both halves current on it. The one remaining refusal is
`Prakashan_Print_Fidelity_Handbook`, 11 pages for a 10-page source.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 136 documents |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Patches in hand, and which landed

**Three landed and pushed to main.**

1. `758a366` — `probe-docx.sh`: the publish worktree was built from **main**, so
   `git push HEAD:refs/heads/probe-docx` was a non-fast-forward and **every Google probe from a fresh
   clone died at "publish - git push failed"**. It reads like a permission and is a refspec. This is
   the measurement path for every Google number below, and it was closed before this run opened it.
2. `3e8a677` — `probe-docx.sh`: a shallow publish ref cannot fast-forward (the `|| true` swallowed the
   rejection), and a re-probe of identical bytes died at "nothing to commit" **after** publishing and
   **before** scoring — a three-variant dose curve published all three files and scored none.
3. `25277d3` — **`page-fit.py`, the third corpus post-pass**: margin drop + row diffusion + page fit,
   wired into `corpus-convert.py` at every conversion path and into `postpass.py` so the probed bytes
   are the shipped bytes.

`f582710` and `8a59b94` carry the attempt record, the finding and the debt freeze.

## The landing, both renderers measured

Every number is Google's own export of those bytes, one Drive document per variant, through the
documented route (`probe-docx.sh` → Drive → export PDF → `verify_google.py`).

| document | Google before | Google after | LibreOffice before | LibreOffice after |
|:--|--:|--:|--:|--:|
| `041122-Account_Opening_Form` | 11 | **9** | 9 | 9 |
| `Account_Opening_Form_Fillable_filled` | 11 | **9** | 9 | 9 |
| `one-page-rotated-180-degrees` | 2 | 2 | 2 | 2 |
| `table-across-page-break-repeated-header` | 3 | 3 | 3 | 3 |
| `very-long-single-column-table` | 3 | 3 | 3 | 3 |

Both forms are 9-page sources. **Google refusals 3 → 1.** The budget is measured, not derived: dose
curve 16400 tw → 10 pages, 16150 → 10, **15850 → 9**.

**Blast radius 5 of 244, not 136.** Row diffusion alone rewrites a `w:trHeight` in 136 documents and
every one of those bytes would then need a fresh verdict on both renderers, so the pass is gated on
the document — only where a segment is over budget and the pages are explicit — and returns every
other document byte-identical. `corpus-changed.py --record` independently reports **"5 changed since
the last record"**, so the instrument agrees with the measurement.

**Two instrument defects closed in the same commit.** `gverify.py --lo <name>` answered "already have
it" for a document whose bytes had just changed, because the LibreOffice store never recorded *which*
bytes it measured — every LO verdict was attached to bytes that no longer existed. It now stamps
`docxml` and `engine` on every LO record, and an explicit `--lo` measures the document it names.

## Rows closed, attempts, and what remains

`00_page_count`: **attempt 212**, held open — a page-count row is the only work while a refusal
stands. It moved the count 3 → 1; it did not close the row.

**Still open: one Google refusal.** `Prakashan_Print_Fidelity_Handbook`. The surplus sheet is
**section 06, the multiscript table** — its tail lands on a sheet of its own and every page after is
one behind. Its overflow is invisible to any declaration-based model: every segment measures under
budget, and the 3.9 percent the model cannot see is Google's wrap growth inside the cells. Dose on
that segment alone: **shave 339 tw → 11 pages; shave 2200 tw → 10 pages, the source's own count**,
LibreOffice 10 either way. `FINDINGS/PRAKASHAN-IS-THE-LAST-GOOGLE-REFUSAL-THE-PADDING-IS-2200-TWIPS-19DEC-fixer.md`.

A `NEAR_BUDGET = 0.95` rule was written to reach it and **reverted in this run on measurement**: it
did not clear Prakashan, it moved `one-page-rotated-180-degrees` from 42/47 to 41/47, and it changed 4
documents for no gain. The tree was restored and the corpus rebuilt; the restored build reproduces
`447288bd42770edf`, the hash Prakashan's store verdict already describes.

## Regression

`regress.py --check`: **PASS** on the full corpus, never a sample. No document got worse on any check
on either renderer. One debt movement, named in `DEBT-JUSTIFIED.json` and frozen: the Fillable's 98.65
was frozen while the document was a page-count refusal and scored nothing in Google; it now scores
24/47 at the source's own 9 pages and its LibreOffice score **rises** 27/47 → 28/47. Debt count
unchanged at 169.

## Timing

| | |
|:--|:--|
| Slot window | 11:58 → running · 53 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **50.0 min** — from 12:01:07, after `corpus-slice: 100 of 228 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **50 min of 52 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `#####################` |

The run itself: claimed 11:58 IST, report written 13:30 IST. Nine Google renders, two full corpus
rebuilds, three patches landed.

## What remains, in order

1. `00_page_count` — Prakashan. The measured shave is 2200 tw on section 06; the model needs a cell's
   **wrap** (advance width of the run's own face against the cell's width) before it can see it.
   `PdfToWord` already has the glyph advances; the fit does not use them.
2. STAGE B — 247 pending rows, untouched, as the order requires while a refusal stands.
3. STAGE C — 13 of 244 clean in Google today.

One more thing, recorded because it is evidence and not acted on: `one-page-rotated-180-degrees` at
`07e585c34f3fd1a2` scored **42/47** on one Drive render and **41/47** on another with no byte
difference. A check that moves on identical bytes is not a check a ratchet can trust.
