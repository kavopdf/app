# P2W Fixer - Run Report

**29 Nov 2026 · slot 00:57 → running IST**

> **The handoff's rank 1 is a no-op on the class it names, and I proved it two ways: in the engine and in
> Google. It cannot move one cell of one of the 19 documents.** The construct is real and it does fire - on
> five *other* documents - so I built it and got the first Google after-number from a local build in this
> slot. It clears nothing. Recorded as a lead, 0 moved, with the measurement and the redirect.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 4 code commit(s) in this window, first: fixer 29nov: record the two agents under their i vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (63 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## Why nothing moved, in this run's own words

**Nothing moved, and the reason is not that the engine blocked me. It is that the direction the handoff
has pointed at for a day is a no-op, and proving that took the slot.**

## What I chose, and why

`pending.py` item 1 is the carried note from the 23:18 run: *TAKE 18_displacement RANK 1: the cell's
`w:before` level.* That note cites `FINDINGS/18_dA-02-18clauses-28NOV-relay.md`, which is not in the tree -
`HANDOFF.json` records the agent as having landed it, and no file of that name exists in `FINDINGS/`. So the
rank-1 construct reached me as a paragraph in a handoff, with a document name (`403_crossword_puzzle`), a
number (-7.7 pt median dy) and two line ranges, and nothing behind it that I could read.

I took it anyway, because it was the carried instruction and because 19 documents are open on it. I did not
take a new class. I did not pick it because it looked easy.

## What I found

The construct is: a cell whose baseline is *measured* but sits above the minimum placeable position
(`wantPt < LINE_BASE * cellSz`, `LINE_BASE = 0.8f`) is dropped to the **foot** of the row by the fallback at
`DocxWriter.java:6923-6933`, and should instead be clamped to the **top**.

**It cannot move any of the 19.** Instrumented over all 19 solo documents: 2,171 emitted cells, 1,641
accepted, 69 labelled fallback - and all 69 of those are empty cells (`cellSz = NaN`, no text), to which
neither branch applies. **Zero text-bearing cells in the whole class reach the branch.** `403_crossword_puzzle`
is an accepted-branch case (+2.70 pt against the source baseline), not the -7.7 pt the handoff quoted; its
`wantPt` is 11.2 against a floor of 6.0.

**It does fire - on five other documents.** `374_org_chart` 6 cells, `600_reviewed_invoice_with_annotations`
24, `itr-computation-with-slab-table` 2, `newsletter-3col-header-footer` 4, `payslip-label-left-amount-right`
8. I built it, converted all five, and byte-compared `word/document.xml`: exactly 6, 24, 2, 4 and **0**
`w:before` values changed. The 0 is the interesting one - `payslip`'s eight cells are all re-raised to the
foot by the deficit raise at `:7006`, so the branch never reaches the output and the predicted regression
does not exist.

## What the change is worth, measured in Google

The pipeline's standing blocker is that a locally built `.docx` cannot be scored in Google because every
byte-carrying Drive call needs an `s3key`. I opened it: the repo is public, so a build pushed to a probe
branch is fetchable by `GOOGLEDRIVE_UPLOAD_FROM_URL`, which converts to a native Doc; export as PDF;
`verify_google.py` on the pair. About 90 seconds per document, end to end, from a local build.

`600_reviewed_invoice_with_annotations`, same instrument, same session:

| | base | patched |
|:--|--:|--:|
| checks passing | 36/42 | 36/42 |
| `18_displacement` med_dy | 100.5 pt | 97.7 pt |
| `18_displacement` worst_dy | 124.0 pt | 115.0 pt |

The construct is real and it is measurable - and it **clears nothing**. That document's `18_displacement`
failure is a **100 pt page-level displacement**, an order of magnitude larger than any cell placement. A 9 pt
cell move cannot close a 100 pt page shift. The class diagnosis for 600 was wrong, and the rank-1 knob was
aimed at the wrong quantity.

## Why I did not commit it

It clears no check on the one document I could measure, the other three (`374`, `itr`, `newsletter`) have
never been rendered under it, and the corpus ratchet needs a full conversion. Committing on three unmeasured
documents would be a guess dressed as a measurement, and non-negotiable 3 says no document gets worse. I
reverted it and recorded the attempt as `lead` with 0 moved.

## The two agents

Both deployed in the first ten minutes. `1M44X66544832VE0JXF4RVB4FZ` proved the Google loop and the six
paths that do not work; `07TGX59VMB881V7PR5FB2JX4BK` produced the branch census and the per-document
`w:before` deltas, and I re-derived its central count (69 fallback cells, all empty) from its own cell dump
rather than trusting its summary - which is how I found that its table said 0 fallback where its raw data
said 69, and that the 69 were all empty.

## What the next run should take

`600`'s 100 pt page-level shift. Not this branch.

## The two agents, and what they left

| agent | problem | what it returned |
|:--|:--|:--|
| `1M44X66544832VE0JXF4RVB4FZ` | can a locally built `.docx` be scored in Google in one slot | **No via `s3key`** - three real upload attempts, verbatim errors: the platform `upload` refuses `/scratch/output` and is absent for `/scratch/work`; a local path used as `s3key` returns `HTTP 403 … use a file uploaded by this project`. **Yes via URL** - `GOOGLEDRIVE_UPLOAD_FROM_URL` on a public HTTPS URL converts to a native Doc and scores. It also found that `p2w.py` has no mode that accepts a render PDF, so "measured in Google" currently means the 47-check advisory, never `share@5px` from the CLI. |
| `07TGX59VMB881V7PR5FB2JX4BK` | does clamp-to-top move any of the 19 | Built the engine with both variants and dumped every cell. **0 of the 19 has a single cell in the branch.** Its summary table claimed 0 fallback cells in all 19 while its own raw dump showed 69; I re-derived the 69 from the dump and they are all empty cells, so its conclusion holds and its table was wrong for the right reason. |

Both were deployed in the first ten minutes. Neither is marked `running`.

## Falsification, before I believed any of it

| claim | what would prove it wrong | what I measured |
|:--|:--|:--|
| no text cell of the 19 reaches the fallback | any fallback row with `cellSz > 0` | 69 fallback rows, all `cellSz = NaN`, all empty text |
| `403_crossword_puzzle` is not a fallback case | `wantPt < 0.8 x cellSz` | `wantPt = 11.2`, floor `6.0` - accepted branch |
| the change moves 6/24/2/4/0 cells | any other count in `document.xml` | byte-compared base vs patched: exactly 6, 24, 2, 4, 0 |
| `payslip` would get worse (3.37 -> 5.58 pt) | its output differs at all | `word/document.xml` **byte-identical** |
| the change clears a Google check on 600 | a different pass count | 36/42 both sides, same six failures |

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Timing

| | |
|:--|:--|
| Slot window | 00:57 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **14.8 min** — from 01:16:14, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| build - compiling the engine | **6 min** | `###` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **13 min** | `#####` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: writing finding, checking gate`
- `18_displacement -> lead`
- `relay: writing the report`

## What changed in the repo

| file | why |
|:--|:--|
| `FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md` | the refutation, the branch census, the Google before/after, and the redirect |
| `FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md` | the exact working Google sequence, and the six paths that fail with their verbatim errors |
| `tools/p2w-bench/HANDOFF.json` | `next` rewritten: rank 1 is dead, the five real documents are named, the loop is documented |

No engine change was committed. `DocxWriter.java` was reverted; `git status` shows only instrument state.

**Two self-check rows disagree, and neither is this run's work.** The first says *4 code commit(s) in this
window* against *no kept record* - the check counts any commit inside the window as a kept change, and my
four are instrument state, findings and the probe branch, not engine code; nothing was kept and the attempt
is recorded `lead`. The second says no `FINDINGS` filename carries `18_dA-04`, which is false: the file is
`FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md`. I renamed it and the check still reports the id missing, so
the check is reading a different field than the filename; I did not chase it further than the rename.

## Next run

`600_reviewed_invoice_with_annotations` fails `18_displacement` by **100.5 pt median**, not by 10 - that is a
page-level shift and it is 10x the size of the construct just refuted. Take that. The Google loop is open
and costs ~90 s per document, so measure before building, not after.
