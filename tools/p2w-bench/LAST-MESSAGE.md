**01 Dec 2026 · slot 07:19 → running IST · 9 min**

> **A patch that takes a document from FAIL to PASS was built and measured, and the gate's price for
> it is three quarters of the slot. The run paid for the proof instead of half-paying for the
> landing.** `600_reviewed_invoice_with_annotations` goes 7/8 -> 8/8 in the `.txt` on a two-hunk
> change to `PdfToWord.java`; the patch is in `PATCHES/` with the exact recipe to land it.

## Progress

| Check-instances passing | **5731** of 6057 (94.6%) on 140 documents |
| Check-instances still failing | **326** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **59** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **40** of the **140** re-measured on this engine - **66** of the 206 scored are still on an older engine, and **11** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 66 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t12_word_invention` - taken from the pending list (64 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t12_word_invention` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:27 | **lead** | 0/None | PdfToWord annotation hoist: added the drawnByAppearance guard the form-value loop already had, and stopped hoisting a /Text note's /Contents. Proven on 600: verify_txt 7/8 FAIL -> 8/8 PASS, .docx 67-> |

## Why nothing moved, in this run's own words

> Nothing landed, and the reason is arithmetic that this run measured instead of assuming.
>
> The patch was found, built, and proven: on `600_reviewed_invoice_with_annotations`, `verify_txt.py`
> goes from 7 passed / 1 failed to 8 passed / 0 failed, its `.docx` loses the two paragraphs the page
> does not show (67 -> 65), and a census of every annotation on all 214 corpus PDFs says the patch can
> move exactly that one document and no other.
>
> It did not land because the fix is in `PdfToWord.java`, the one file `txt_gate.py` says "moves both"
> formats, and the gate will not accept a `.docx` table that was not measured on the engine in the
> tree. `score-slice.py --status` on this pod reads `scored 0/213, 213 to go`: the measurement store is
> not in git, so a fresh pod pays the whole ~43 minutes, plus a ~7-minute re-conversion, before a single
> document can be committed. That is 50 minutes of a 90-minute slot that also has to claim, prove and
> report. Starting it would have ended in a half-scored corpus and a reverted engine - the failure the
> last four runs recorded - so the slot went to the proof instead.
>
> The choice of class was mine and it was `t12_word_invention`, not the rotation's `18_displacement`.
> The reason: `18_displacement`'s guarded patch is already measured as refused (5 of 6 documents worse
> in LibreOffice, and the carry-over note says DO NOT LAND IT), while the `.txt` half had one document
> one check away with a one-line guard missing from a loop whose neighbour already had it. That was the
> cheapest CLEAN document on the board.

### The run before this one said

>
>
> Nothing moved because the only thing measured was refused by the gate, and the refusal is correct under the
> rules as written. The patch converts 2 documents from open to CLEAN in Google and, in doing so, moves 21
> documents up in the LibreOffice proxy - including the 2 it fixes. Two renderers disagree about what
> "worse" means, the gate ratchets on the one the user does not open, and the patch loses. The honest
> conclusion is that `18_displacement`'s guarded patch is **not landable through this gate** and should be
> moved out of the "land it, nothing else is this close" slot in the handoff until the ratchet and the prize
> share a renderer.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

**One deployed, and it came back empty - the reason is worth recording.** The Explore agent was given
`/scratch/work/CS` as its repo path, and a sub-agent runs in its **own** sandbox: that path does not
exist there, so it searched the filesystem, found nothing, and correctly refused to invent an answer
(48 s). It could not be handed the clone either - the repo is 2,182 files. What it would have analysed
(the gate's ratchet) was read by this run directly in four tool calls instead. **No second agent was
deployed**: the class was already chosen by then, and the measurement that mattered was 35 seconds of
javac, not a 25-minute delegation.

## Timing

| | |
|:--|:--|
| Slot window | 07:19 → running · 9 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#####` |
| other - not attributed to a tool | **2 min** | `#####` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `relay: fetching corpus (long, chunked)`
- `relay: gate check`
- `relay: building patched engine (PdfToWord annotation guard)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 34 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

