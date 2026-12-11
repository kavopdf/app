# P2W Fixer - Run Report

**12 Dec 2026 · slot 01:58 → running IST · 14 min**

## Stage A, and the two numbers that decide it

**Stage A.** Google refuses **23**, LibreOffice refuses **7**. While either is above zero the only
row a run may take is `[page-count]`, and that is the only row this run took.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| Refused - page count did not match | **23** | **7** |
| Pass every check offered | **13** | **66** |
| Measured on the engine in the tree | 244 | 244 |

Both halves carry engine `fd52b32025558764`, which is the tree. I re-verified the corpus against the
tree rather than trusting the stamp: a fresh conversion of three documents differs from `out/` only
by `corpus-convert._merge_carriers`, and after that merge all three are byte-identical to the cache.
The measurement basis is sound, so the 23 is a number about the bytes on disk.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Not scored - page count did not match | **23** |
| 1 check from clean | **32** documents |
| 2 checks from clean | 38 documents |
| 3 or more | 138 documents |

## Progress

| Check-instances passing | **8827** of 9618 (91.8%) on 221 documents |
| Check-instances still failing | **791** |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set |
| Document-moves this run | **0** — 1 attempt(s), 0 kept |
| Regressions | **134** (a rise over 0.05 on share5) |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |

## The txt

| | |
|:--|:--|
| Measured | **55 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

| | |
|:--|:--|
| Measured | **54 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

The `.txt` was stale on this pod at claim: the files were built on engine `19273a69` while the tree
is `d4a98ed8`. I rebuilt them (`corpus-slice.py --force`, 244 converted, the `.docx` verified
byte-identical before and after). The `.txt` gate still fails, on population rows - `t02` 532 → 527,
`t08` 264 → 261 - which are content rows, not engine rows, and they failed identically before the
rebuild. That is a `.txt` content defect and it is not touched by anything this run did.

## Timing

| | |
|:--|:--|
| Slot window | 01:58 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Longest silence | **10.4 min** — from 01:59:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 10 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `######################` |

| | |
|:--|:--|
| Slot window | 01:58 → running · 14 min |

The window understates the run: the sandbox was up at 20:25 UTC and this report is written past
22:00 UTC. That is the open finding `RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still
open, and I did not fix it in this slot.

## Patches in hand: none, and which one landed

**No engine patch.** Nothing to commit in `app/`. Two things did land, both committed and pushed as
`93de14bfd`:

* `tools/p2w-bench/gmeasure.py` - one `.docx` through Drive: upload, convert to a Google Doc, export
  the PDF, then print the page count, both documents' ink extents and the source/Google line diff.
* `FINDINGS/12DEC-FOUR-GOOGLE-LEVERS-DEAD-ON-TABLE-ROWS-AND-THE-ROW-PITCH-IS-THE-CAUSE-fixer.md`

`regress.py --check` passes on the full corpus: *"PASS - nothing got worse in both formats, and the
table matches this engine."*

## Rows closed, attempts, and on which row

**Rows closed: 0.** One attempt recorded, on `page-count:eq-matrix-05`, attempt 1 of 5.

The attempt is five exported Google renders of the shipped `.docx`, each with one change:

| arm | what it changes | Google pages | layout vs control |
|:--|:--|--:|:--|
| control | nothing | **2** | - |
| `nowrap` | `tcPr/noWrap` on all 92 cells | **2** | identical to 0.1 pt |
| `autofit` | `tblLayout` autofit, no `tcW`/`gridCol` | **2** | identical to 0.1 pt |
| `exactrows` | `trHeight hRule=exact` on all 11 rows | **2** | identical to 0.1 pt |
| `row400` | `trHeight` 131 → 400 tw `atLeast` | **2** | moved, still refused |
| `noanchors` | all 36 `wp:anchor` removed | **2** | - |

"Identical" is the load-bearing word: the exports match the control's per-page word counts and ink
extents, so Google is not reading those constructs at all. A page count stuck at 2 is ambiguous; a
layout that does not move by a point is not.

`trHeight hRule="exact"` had been *argued* against on 11 Dec (it would clip in Word). It is now
*measured*: Google ignores it, so it clips in Word and buys nothing in Google. Two different facts,
and only one of them is a reason not to try it.

## What the measurement says the defect is

The same 149 words occupy 428 pt in the source and 811 pt in Google, while LibreOffice on the same
`.docx` lands within 0.2 pt of the source. The source draws `a11 a12` as one line; Google lays `a`,
`11`, `a`, `12` as four lines at 13.4 pt pitch. Each of those is a table cell whose row is declared
`<w:trHeight w:val="131" w:hRule="atLeast"/>` - 6.55 pt - for 10.5 pt type. Google honours `atLeast`
and grows the row to its content; LibreOffice honours the cell's `lineRule="exact"` and keeps 6.55 pt.

That is also why the landed CELLGAP arm cannot clear this document: it pays the growth out of cell
gaps **inside** the row, and the row's declared height is a floor. `paid=3904` was paid where Google
cannot follow it.

## What remains

* **Stage A, 23 Google refusals and 7 LibreOffice refusals.** The next arm is the construction, not
  a constant: stop emitting one table row per sub-line fragment. That is a corpus-wide change and it
  needs a full LO re-score before it can be claimed, which is why it is not this run's patch.
* 249 rows on the pending list, 38 of them blocked on a Google measurement.
* `gverify.py --report` still prints that the page-count check carries no numbers on any of the
  scored documents: the record's `checks` field is a check-code fingerprint, so every reader that
  asks it for `01_page_count` gets nothing. The refusal count is right - `collect()` refuses on a
  page-count mismatch, so a scored document matched at scoring time - but a reader cannot confirm
  that from the store.
* The `.txt` gate fails on population rows, independent of this run.
* The slot window still understates a run's own duration.

## How long the run took

The slot window reads 14 min; the sandbox was up at 20:25 UTC and the run was still working past
22:00 UTC. The 14 min is the known reset defect, not this run's claim.
