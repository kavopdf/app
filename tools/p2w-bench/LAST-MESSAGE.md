# P2W Fixer - Run Report

**23 Dec 2026 · slot 01:19 → running IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **8** |
| Clean across **all** engines | **26** of 244 - the tree-engine number above plus 18 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Clean, but the .docx is NOT BUILT on this pod | **18** - the comparison could not be made, which is not a zero: run `corpus-convert.py --ensure` |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **30** documents - one class fix finishes each outright |
| 2 checks from clean | 37 documents |
| 3 or more | 86 documents |

## Progress

| Check-instances passing | **6435** of 7059 (91.2%) on 161 documents |
| Check-instances still failing | **624** |
| Kept attempts vs documents clean | **21** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - gverify engines: 3 engines over the 83 row(s) that are not this tree's document: a252139c6eb989ca=69, 52aee07e3fb0f26f=8, bd92cc904b0c3beb=6 vs those rows are a sum across builds; 161 row(s) are the tree's document (0 by the byte proof, the rest on the engine stamp because the document is not built on this pod); subagents: 3 deployed vs no FINDINGS filename carries tabl-01, duplExplore-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 57 restamped row(s): 0 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows; 57 are on another engine with no build here to compare against, so the byte proof cannot run on this pod and they are counted stale on the engine rule |
| Queued for re-measure | gverify-lo: 9 row(s) on an older engine, queued for re-measure (235 current: 0 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:39 (107 h ago); gate watermark: 23 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **8** of the **161** re-measured on this engine - **83** of the 244 scored are still on an older engine, and **18** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 83 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Row 1 of the pending list, `txt:Prakashan_Print_Fidelity_Handbook`, was worked twice and neither
> attempt landed, and the reason is not that the writer is hard: it is that the row's four failures
> are not writer failures.
>
> MEASURED FIRST. `verify_txt.py` at HEAD: t01 98.3 (source 100), t03 421 vs 390, t07 1171 vs 1120,
> t12 23240 vs 88. Then per-page non-space character counts put the whole of t12's surplus on page 10
> (src 1865, txt 1961, +96), and the PDF draws those cells once (`DATE OF ISSUE` is one span at
> [306.1, 162.0, 358.2, 170.7] by get_text, rawdict and get_texttrace; 0 widgets, 0 annotations, the
> one Form XObject is an image). The produced .docx has the same text twice, in `tables[9]` (8x2,
> correct) and `tables[10]` (6 rows, the same right-hand column as label-over-value cells plus the
> seal caption). So page 10's duplicate is a MODEL defect and it is in the primary product, not in
> `TxtWriter`.
>
> The other cause, t03/t07/t01, is the 31 missing Latin-Extended/IPA/Greek characters that sit inside
> the correct Urdu and Arabic paragraphs of page 8: `QXPZAC+Noto-Nastaliq-Urdu` maps `<00e8> <>`,
> `<03cd> <>`, `<0118> <>`, and PyMuPDF prints the CODE as a character when the CMap will not name it,
> so the text layer reads `όʂض طوط` for a line that prints clean Urdu. PDFBox emits nothing for an
> empty destination, so the .txt is the more faithful of the two sides. `_unnameable_codes()` already
> handles the U+FFFD spelling of that statement and explicitly skips the empty one.
>
> BOTH ATTEMPTS WERE MEASUREMENT FIXES, NOT WRITER FIXES, AND BOTH MADE TWO CHECKS WORSE.
>
>   attempt 1, global count-based removal:  t03 421->392  t07 1171->1134  t01 98.3->97.9  t12 88->121
>   attempt 2, ordinal-based removal:       t03 421->421  t07 1171->1171  t01 98.3->97.5  t12 88->158
>
> Both improve t03 and t07 and both make t01 and t12 worse, so both were reverted with
> `git checkout --` and the tree is at HEAD with no .txt changed. Attempt 1 fails because code 0x0022
> maps to nothing and the same page prints real quotation marks from another face, so a count-based
> removal takes the real characters; attempt 2 fails because the ordinals do not align - for this face
> the declaration and the glyph trace disagree about the span boundaries themselves (declaration
> `όʂض` is 3 characters, the trace span is 6), so the substitution lands on legitimate characters.
>
> WHAT THIS RUN LEAVES: the row is not closed, and the reason it cannot be closed from the writer is
> now measured rather than guessed. The next attempt is in `PdfToWord` - find the builder that emits
> table B, which is provably not the row-table detector (`buildRowTable` cannot return a one-column
> table: `if (columns.size() < 2 || columns.size() > 24) return null;`; `keyValuePanels` returns `t`
> below 4 columns; `i = Math.max(j, i + 1)` makes overlapping runs impossible) - and hoist the
> detector's own `claimed` glyph set, which its input filter never consults, to per-page state.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 01:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `tabl-01` |  | - | - | not recorded |
| `duplExplore-01` |  | - | - | not recorded |
| `tablExplore-01` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:19 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **7.8 min** — from 01:21:44, after `claimed, gathering work` |
| Silences over 2 min | 2 |
| Time with no tool call | **12 min of 14 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 157. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 157 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## Patches in hand, rows closed, attempts

**Patches in hand: none landed.** Two attempts on pending row 1, both reverted with
`git checkout --`; the tree is at HEAD and no `.txt` changed.

| row | attempts | outcome | measured |
|:--|:--|:--|:--|
| `txt:Prakashan_Print_Fidelity_Handbook` | 2 of 3 | reverted | t01 98.3 -> 97.9 -> 97.5 · t03 421 -> 392 -> 421 · t07 1171 -> 1134 -> 1171 · t12 88 -> 121 -> 158 |

**Rows closed: 0.** Both attempts are recorded with `attempt.py` and a number, not an impression.
Neither refusal count moved, because both already read zero - the work is the pending list.

## What the row actually is

Row 1's four failures are not writer failures, and that is measured, not argued:

* **Page 10 emits one record block as TWO tables, in the .docx as well as the .txt.** The PDF draws
  `DATE OF ISSUE` once (one span at bbox `[306.1, 162.0, 358.2, 170.7]`, by `get_text`, `rawdict` and
  `get_texttrace`; 0 widgets, 0 annotations, the single Form XObject is an image). The .docx carries
  it in `tables[9]` (8x2, correct) **and** `tables[10]` (6 rows, the same right-hand column as
  label-over-value cells, plus the seal caption). Page 10 is the whole of t12's surplus: 1865 source
  non-space characters against 1961 in the .txt.
* **The 31 missing symbols are a face whose `/ToUnicode` answers the empty string** - inside the
  correct Urdu and Arabic paragraphs of page 8, not in a specimen table. `QXPZAC+Noto-Nastaliq-Urdu`
  maps `<00e8> <>`, `<03cd> <>`, `<0118> <>`; PyMuPDF then prints the CODE as a character, so the
  text layer reads `όʂض طوط` for a line that prints clean Urdu. PDFBox emits nothing for an empty
  destination, so the .txt is the more faithful side. `_unnameable_codes()` handles the U+FFFD
  spelling of that statement and explicitly skips the empty one.

Both attempts were source-side measurement fixes and both made two checks worse, which is why
neither landed. Attempt 1 (count-based removal) takes real characters because code 0x0022 maps to
nothing while the page prints real quotation marks from another face. Attempt 2 (ordinal-based) does
not align, because for this face the declaration and the glyph trace disagree about the span
boundaries themselves (declaration `όʂض` is 3 characters, the trace span is 6).

Full write-up with the reproduction commands:
`FINDINGS/22DEC-PAGE-10-EMITS-ONE-RECORD-BLOCK-AS-TWO-TABLES-22DEC-fixer.md`.

## Next run, in order

1. `PdfToWord`, not `TxtWriter`: find the builder that emits table B. It is provably not the
   row-table detector - `buildRowTable` returns null below 2 columns, `keyValuePanels` returns `t`
   below 4, and `i = Math.max(j, i + 1)` forbids overlapping runs. The one hole in the detector is
   that its input filter consults `ruled` but never the `claimed` glyphs it records at the emission
   point, and `claimed` is local to `rowTables` - hoist it to per-page state.
2. Then the empty-`/ToUnicode` measurement defect, as a corpus-wide before/after. Do not land a
   count-based or naive-ordinal removal; both are measured above and both make t01 and t12 worse.
3. `eq-matrix-05` and `script-telugu-03` also fail t12 - check them against the same two causes
   before assuming a third.

## The pipeline itself

`selfcheck.py` early: 216 tools, 187 start, 23 raise. Most of the 23 are one-off probes that need
positional arguments and report `FileNotFoundError: '--help'`; none blocks Stage B, so none was
taken and the run spent its time on the row instead. Revert leg after the work:
`selfcheck.py --save` exits 0 - **no tool that was fine is now broken.**

## Sub-agents: two deployed, and what each was for

1. **Table split root cause** - to find the `PdfToWord` code that turns one visual table into two.
   **It found nothing**: it ran with no repository in its sandbox and said so instead of inventing
   line numbers. Deploying it without passing files was this run's own mistake and is recorded.
2. **Duplicate table path** - given the 712-line table-detector excerpt, to name the builder that
   emits table B. **It proved table B cannot come from the row-table detector** (`buildRowTable`
   returns null below 2 columns; `keyValuePanels` returns `t` below 4; `i = Math.max(j, i + 1)`
   forbids overlapping runs) and named the one hole - the `claimed` set the input filter never
   consults. That turned "the model duplicates a table somewhere" into a specific next read.
