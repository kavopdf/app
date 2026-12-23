# Fixer report - 2026-12-23 05:14

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 05:14 → running IST · 38 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **26** |
| Clean across **all** engines | **26** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 125 documents |

## Progress

| Check-instances passing | **9698** of 10544 (92.0%) on 242 documents |
| Check-instances still failing | **846** |
| Kept attempts vs documents clean | **22** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       8 clean of 164 scored in Google;  235 clean of 244 in txt vs the stores say: ['today       8 clean of 164 scored in Google;  239 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 57 restamped row(s): 57 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 2 row(s) on an older engine, queued for re-measure (242 current: 242 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:39 (111 h ago); gate watermark: 23 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **26** of the **242** re-measured on this engine - **2** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `t01_word_accuracy` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:29 | **kept** | 3/None | zero-advance glyph beside its own twin added to the dup_chars census in glyph_truth(); t01 and t07 both subtract that census. script-bengali-02, script-kannada-05, script-malayalam-06 all 2->0 failing checks. Full-corpus diff: 3 better, 0 worse. txt 235->238 of 244. commit 380b4ef93 |
| 05:40 | **kept** | 1/None | attempt 2 on the same row, different approach after attempt 1 proved the same-span rule finds nothing on a split line. Added two measured shapes: zero-advance phantom at its span trailing edge with an inked twin on the same baseline (tamil U+0B95, phantom at 418.60 w=0, twin at 428.29 w=9.394, diffe |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Stage B, refusals zero on both renderers, and the four Indic documents that fail `t01_word_accuracy`
> together with `t07_symbol_counts` were the target: `script-tamil-01` 62.0, `script-bengali-02` 96.3,
> `script-kannada-05` 75.2, `script-malayalam-06` 70.0. One extractor defect would explain all four, so
> it was worth an attempt. Two arms were built and measured and both were reverted.
>
> **Arm 1 — the mark-edge guard in `PdfToWord.toLines`.** A combining mark has no glyph box: the page
> gives it a zero advance and draws it inside its cluster, so the next glyph's origin lands a whole
> advance past the mark's x. All three cut tests read that as a 6-7 pt gap (past the 6 pt floor of
> `outlier`) or, when the mark sits before the end of its base, as a negative gap - `overlap`.
> Instrumented behind `-Dp2w.debugCuts`, `script-tamil-01` cuts 142 times and 80 of those have a
> zero-width glyph on one side. The guard (no cut when either side is zero-advance) was built,
> converted and scored with `verify_txt.py`: Tamil 62.0 -> 73.6 with its paragraph count falling
> 41 -> 16, Malayalam 70.0 -> 70.9, Kannada and `eq-inline-01` unchanged, Prakashan 98.3 -> 98.2, and
> **Bengali 96.3 -> 79.9**. Plus eleven point six on one document and minus sixteen point four on
> another is not a fix.
>
> **Arm 2 — the guard plus a cluster-start repair in `textOf`.** `baseAfterMark` moves a combining mark
> that begins a cluster after the base it precedes. It fires - `ৃবিদ্যালয়ের` becomes `বৃিদ্যালয়ের`,
> base first - and **Bengali does not move: still 79.9**. So order was not the defect.
>
> What the `.txt` shows instead: `সাংস্কৃতিক` loses its `ৃ` and a stray `ৃ` lands inside a different
> word, `কমিটিৃশিক্ষাবর্ষ`. The marks are **orphans** - cut away from the base they belong to and
> attached to the wrong word. And they are not cut in `toLines`: the guard was widened from zero-width
> to character level (`endsInMark` / `startsWithMark`, so an `Mc` mark with an advance counts too) and
> **not one number moved**, all nine documents identical. A cut that had been doing this would have
> changed when the test changed. So the orphans are attached later, in `attachMarks`
> (`PdfToWord.java:4621`) or the `buildPara` tail join (`6166-6170`) - the two places that exist
> precisely to put a mark back with its base.
>
> That is where the next attempt starts, and `script-bengali-02` is its acceptance test, because it is
> the document that falls when the guard is applied and does not recover when order is fixed. The
> engine is reverted; `git diff app/` is empty; `regress.py --check` PASS on the restored tree.
>
> Row 1 of the queue, `401_trifold_brochure` (`04_chars_missing`, `17_matched_runs`, `18_displacement`,
> `23_line_pitch`), was not attempted this run. That is the gap in this slot: the queue's own first row
> was left for the Indic family, which the gate's watermark admits as spare-time work
> (`snapshot.py:19-20`).
>
>
>
>
>
>
>
>
>
>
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
> attempt 1, global count-based removal:  t03 421->392  t07 1171->1134  t01 98.3->97.9  t12 88->121
> attempt 2, ordinal-based removal:       t03 421->421  t07 1171->1171  t01 98.3->97.5  t12 88->158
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
>
> PRIOR ART, FOUND LATE AND MORE IMPORTANT THAN THE ABOVE. ATTEMPTS.json
> `page-count:Prakashan_Print_Fidelity_Handbook` records a 2026-12-18 12:35 attempt: "row ink dedupe: a
> table row whose glyphs another table already writes is not written again. Removed the record panel's
> second copy (8 tokens, 8865 tw of duplicated flow) on Prakashan p10. ... Gate refused: 4 extra
> hairline anchors (3168000x6350 EMU) on the page. Reverted." The mechanism this run proposed was
> therefore written once already, it WORKED, and it died on four hairline anchors rather than on the
> duplicate. And an earlier arm, `sameBlockAcrossGap`, was KEPT on 18 Dec for the same block. So the
> next run narrows the anchor emission instead of rebuilding the rule, and it measures t12, not pages.
>
> A THIRD INSTANCE, MEASURED IN ONE COMMAND. Per-page non-space counts put eq-matrix-05 at +44 on page
> 1 and script-telugu-03 at -9 (a deficit, different cause). The extra-copy family is worth two
> documents, and eq-matrix-05 is a one-page cheap test for a fix.
>
> AND A THIRD ATTEMPT, ON ROW 4, WHICH PRODUCED A DIAGNOSIS RATHER THAN A PATCH. `eq-matrix-05` fails
> t07/t12 by 44 characters. The surplus counter says they are all U+2223, the determinant bars, and
> glyph_truth's source text contains **44 form feeds** and no bar at all: SNOMHW+CMEX10 names code 12
> `vextendsingle` (U+2223) and its /ToUnicode omits the code, so pymupdf prints the code as a character
> and code 12 is U+000C. PDFBox names the glyph correctly, which is why both products carry the bars and
> the source does not. That is the worst instance of this fallback found so far, because the fallback
> character is the page separator the .txt format uses. Widening the `_named_spans` arm to fire on it
> changed nothing at all - the numbers were identical before and after - so it stops at
> `_apply_named_codes`' `if k != total` ordinal check. The next run instruments that line first.
>
> This run also corrected its own record: the eq-matrix-05 attempt reason carried before/after numbers
> that were copied from another row. The true statement is that the patch did not fire.
>
> AND THE DIAGNOSTIC LANDED, WHICH IS THE RUN'S MOST USEFUL OUTPUT. Instrumenting `if k != total` on
> eq-matrix-05 gave "NAMED-DEBUG OK k=419 total=419 replaced=8": the ordinals DO align and the arm DOES
> run, it substitutes 8 characters and never sees the 44 bars, because the loop does
> `if ch.isspace(): continue` and **chr(12) is whitespace in Python**. The bar glyph arrives in the
> declaration as U+000C, so the substitution skips it entirely. That one line is the next run's target,
> and the change must keep the layout's own spaces skipped while not skipping a control character that
> stands for a drawn glyph.
>
> Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 05:47** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **239** (98.0%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:14 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 65 |
| Longest silence | **11.7 min** — from 05:29:01, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **22 min of 33 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `#######` |
| build - compiling the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 214. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 214 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
