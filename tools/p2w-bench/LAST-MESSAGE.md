# P2W Fixer - Run Report

**29 Nov 2026 · slot 12:57 → running IST · 1h 03m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 2 code commit(s) in this window, first: FINDINGS: the row-snap patch moves bytes on 16 a vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 12:57 vs TIMELINE.jsonl records the claim at 12:17, so the window was reset and the duration is short |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `none` - taken from the pending list (65 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `none` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:59 | **lead** | 0/None | row-snap patch applied, engine built, 214/214 documents converted on the patched engine (0 failed), but corpus-changed.py --record said '0 changed' because its manifest had already rotated past a patc |
| 14:00 | **lead** | 0/None | gate third leg gets its producer (no check class, recorded as none): regress.py --check compares ENGINE-STAMP to the tree and nothing wrote benchmarks/RANKING.csv+STATE.json outside a full gate.py --b |
| 14:00 | **lead** | 0/None | the 127 U+FFFD in 041122-Account_Opening_Form and its fillable twin are written into the PDF's own /ToUnicode CMap (<0123>/<0124>/<0126> -> FFFD) and the embedded subset carries no cmap and no post ta |

## Why nothing moved, in this run's own words

**The gate had no third leg, and now it has one.** `regress.py --check` compares `ENGINE-STAMP.json`
against a live fingerprint of the engine tree, and refuses a commit when they differ - correctly, because
an unmeasured change is not a pass. But nothing in the pipeline wrote the two files that evidence is made
of, `benchmarks/RANKING.csv` and `STATE.json`, except a full `gate.py --budget 250` run that also owns a
54-minute scoring pass, a network ratchet and its own corpus rebuild. So *every* engine patch - including
the one this project has already proved in Google - was refused by a gate whose evidence had no producer.
`tools/p2w-bench/rank.py` is that producer: score from `p2w.rank()`, publish from `gate.publish_ranking()`,
ten named refusals, exit 3 and nothing written when it cannot score the corpus. `test_rank.py` reports 0
failures, each refusal fires, and `p2w.rank()` rebuilds the committed table byte for byte from its own rows.
Two defects fell out on the way: `STATE.json`'s `engine` field held git's stderr (the tool ran `git log`
with no cwd), so the evidence path the stamp depends on was dead for every run; and the stamp is forgeable
because `_newer_than_engine()` compares commit times and an uncommitted edit has none. Reported, not fixed -
that is a gate change, not a fixer's.

**The patch this run went for is real, and the measurement that blocked it is a tool defect.** The
unruled-row 15-twip snap (proved 41/42 → 42/42 on `16_right_aligned_amounts_txtpos` and
`22_invoice_four_columns_txtpos` by the 07:13 run) applied clean, built, and converted all **214 documents
with 0 failures**. Then `corpus-changed.py --record` said *"0 changed ... the engine did not move a single
document"* - while the same two documents hash differently on the two engines
(`5dedbd1f…`/`f58a9101…`, `7a0feaa7…`/`7af65a59…`). The reason is that `--record` diffs against the manifest
it last wrote and rotates it forward, so a manifest recorded on a patched build reports the next patched
build as unchanged - and the published table is measured on the unpatched engine. Follow that chain and
`record → score nothing → rank.py publishes the old numbers under the new engine id → --stamp` completes
without one document measured: the forgery the gate exists to prevent, reached through the tool built to
make measuring cheap. The engine is back at HEAD and the corpus rebuilt on it.

**One thing got better for everyone.** With the corpus complete for the first time, `regress.py --check`'s
`google-safe` leg now **runs** - "no construct Google ignores has spread" - instead of being skipped for
want of a `.docx` output directory. Every commit before this one passed without that leg.

**And one class was closed as unrepairable rather than left to be retried.** The 127 `U+FFFD` in the two
bank forms are not an extraction fault: the PDF's own `/ToUnicode` maps the ligature codes `<0123>`,
`<0124>`, `<0126>` to `FFFD`, and the embedded subset carries **no `cmap` and no `post` table**, so the
document holds no glyph→unicode fallback at all. Substituting by code number is fitted to one producer's
subset layout; deleting the character turns "office" into "oce". Only glyph-outline matching is left, and
that is a real option, written down, not a 20-minute one.

**What the next run does first.** Fix `--record` to diff against `RANKING.csv`'s engine id rather than its
own last write (a few lines), then: apply the patch, rebuild, convert (4 slices, ~14 min, measured this run
at 0 failures), `--record`, `P2W_CHANGED_ONLY=1 p2w.py --budget 250`, `rank.py`, `measure_gate.py`,
`--stamp`, commit. Two documents go clean in Google the moment it lands, and the 26 solo
`18_displacement` documents are one row-height mechanism - the census is in
`FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md`.

## The txt

| | |
|:--|:--|
| Measured | **3.4 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 12:57 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **8.1 min** — from 13:42:58, after `corpus-slice: 12 of 14 converted` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **12 min** | `########` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `attempt 2: apply 15twip row snap, build`
- `checking gate after engine revert`
- `finishing corpus on HEAD for the gate (1/3)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
