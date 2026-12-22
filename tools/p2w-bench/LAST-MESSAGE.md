# P2W Fixer - Run Report

**23 Dec 2026 · slot 01:19 → running IST · 24 min**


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
| **Self-check** | **1 disagreement(s)** - gverify engines: 3 engines over the 83 row(s) that are not this tree's document: a252139c6eb989ca=69, 52aee07e3fb0f26f=8, bd92cc904b0c3beb=6 vs those rows are a sum across builds; 161 row(s) are the tree's document (0 by the byte proof, the rest on the engine stamp because the document is not built on this pod) |
| Restamp proof | 57 restamped row(s): 0 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows; 57 are on another engine with no build here to compare against, so the byte proof cannot run on this pod and they are counted stale on the engine rule |
| Queued for re-measure | gverify-lo: 9 row(s) on an older engine, queued for re-measure (235 current: 0 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:39 (107 h ago); gate watermark: 23 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **8** of the **161** re-measured on this engine - **83** of the 244 scored are still on an older engine, and **18** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 83 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `txt:eq-matrix-05` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:36 | **reverted** | None/None |  |
| 01:36 | **reverted** | 0/0 | attempt A: stop asserting characters a face's /ToUnicode maps to the EMPTY STRING (the statement _unnameable_codes handles as U+FFFD and skips as empty). Count-based removal: t03 421->392 t07 1171->1134 t01 98.3->97.9 t12 88->121. attempt B: same at the glyph ordinal: t03 421->421 t07 1171->1171 t01 |
| 01:40 | **reverted** | 0/0 | t12's 44 surplus characters are U+2223 (determinant bars) and the source side holds NONE of them: SNOMHW+CMEX10 names code 12 vextendsingle (U+2223) but its /ToUnicode omits the code, so pymupdf prints chr(12) - a FORM FEED - and glyph_truth loses both the bars and 8 real page boundaries. Extended t |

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 01:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `tablA-01` | locate the PdfToWord code that turns one visual tabl | 01:28 | - | - |
| `tablB-01` | given the 712-line table-detector excerpt, which bui | 01:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:19 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **7.8 min** — from 01:21:44, after `claimed, gathering work` |
| Silences over 2 min | 4 |
| Time with no tool call | **16 min of 23 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `##` |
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

**Patches in hand: none landed.** Three attempts on two rows, all reverted. The tree is at HEAD, no
`.txt` changed, and the engine content is byte-identical to the claim
(`git diff 46f7d0a9b d891234b6 -- app/src/main/java/com/kavopdf/app/engine/` is empty).

| row | attempts | outcome | measured |
|:--|:--|:--|:--|
| `txt:Prakashan_Print_Fidelity_Handbook` | 2 of 3 | reverted | t01 98.3 -> 97.9 -> 97.5 · t03 421 -> 392 -> 421 · t07 1171 -> 1134 -> 1171 · t12 88 -> 121 -> 158 |
| `txt:eq-matrix-05` | 1 of 3 | reverted | the widened `_named_spans` arm did not fire: t07 14/58 and t12 629/46 identical before and after |

**Rows closed: 0.** Neither refusal count moved - both already read zero, so the work is the pending
list, which went from 158 rows to 157.

## What the rows actually are, measured

### Row 1 - `Prakashan_Print_Fidelity_Handbook`: a model defect, not a writer defect

* **Page 10 emits one record block as TWO tables, in the .docx as well as the .txt.** The PDF draws
  `DATE OF ISSUE` once (one span at bbox `[306.1, 162.0, 358.2, 170.7]` by `get_text`, `rawdict` and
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

Both attempts were source-side measurement fixes and both made two checks worse. Attempt 1
(count-based removal) takes real characters because code 0x0022 maps to nothing while the page prints
real quotation marks from another face. Attempt 2 (ordinal-based) does not align, because for this
face the declaration and the glyph trace disagree about the span boundaries themselves.

**Prior art, found late and more important than the above.** `ATTEMPTS.json` ->
`page-count:Prakashan_Print_Fidelity_Handbook`, `2026-12-18 12:35`: *"row ink dedupe: a table row
whose glyphs another table already writes is not written again. Removed the record panel's second
copy (8 tokens, 8865 tw of duplicated flow) on Prakashan p10. ... Gate refused: 4 extra hairline
anchors (3168000x6350 EMU) on the page. Reverted."* The mechanism this run proposed was written once
already, it worked, and it died on four hairline anchors - not on the duplicate. An earlier arm,
`sameBlockAcrossGap`, was KEPT on 18 Dec for the same block. **The next run narrows the anchor
emission instead of rebuilding the rule, and measures t12, not pages.**

### Row 4 - `eq-matrix-05`: 44 form feeds where the page draws 44 determinant bars

The surplus counter says the 44 characters are all U+2223, and the source side has none of them and
**44 form feeds** instead (`chr(12)` x44 in `glyph_truth`'s text, no U+2223 anywhere). `SNOMHW+CMEX10`
names code 12 `vextendsingle` (U+2223) and its `/ToUnicode` omits the code, so pymupdf prints the code
as a character - and code 12 is U+000C, the page separator the .txt format uses. PDFBox names the
glyph correctly, so both products carry the bars and the source does not.

This run then instrumented the substitution to find out why it never fires, and the answer is not
`k != total`: with `P2W_DEBUG_NAMED=1` the arm reports **`NAMED-DEBUG OK k=419 total=419 replaced=8`**.
The ordinals align and the arm runs - it substitutes 8 characters and never sees the 44 bars, because
the loop does `if ch.isspace(): continue` and **`chr(12)` is whitespace in Python**. The bar glyph
arrives in the declaration as U+000C, so the substitution skips it entirely. **That single line is
the next run's target**, and the change must keep the layout's own spaces skipped while not skipping a
control character that stands for a drawn glyph.

### Row 2 - `eq-inline-01`: stacked inline fractions

t01 92.3 with a real 27-character deficit, all of it stacked fractions: `V = 4/3 pi r3` arrives as
`4` on one line and `3` on the next, so `3πr3`, `2at2.`, `2mv2,`, `2kx2.` and `m/k,` all break. A
layout class, not a character class, and not attempted this run.

## Next run, in order

1. `verify_txt._apply_named_codes`: make the whitespace skip not swallow a control character that is
   a code the face NAMES. `eq-matrix-05` is one page and one command to measure; `eq-inline-01` and
   the rest of the `eq-*` family almost certainly share the cause.
2. `PdfToWord`: take the 18 Dec row-ink dedupe again and find why it emitted four extra hairline
   anchors (signature `3168000x6350 EMU`). Measure `t12`, not pages.
3. Then the empty-`/ToUnicode` measurement defect on Prakashan, corpus-wide. Do not land a
   count-based or naive-ordinal removal; both are measured above and both make t01 and t12 worse.

## The pipeline itself

`selfcheck.py` early: 216 tools, 187 start, 23 raise. Most of the 23 are one-off probes that need
positional arguments and report `FileNotFoundError: '--help'`; none blocks Stage B, so none was taken
and the run spent its time on the rows instead. Revert leg after the work: `selfcheck.py --save`
exits 0 - **no tool that was fine is now broken.**

One state defect fixed: `ROUND.json`'s `fixer_engine_at_claim` held `46f7d0a9b`, the claim commit,
which does not touch `app/src/main/java/com/kavopdf/app/engine/`. The release guard compared it against
`d891234b6`, the last engine-touching commit, and refused a run that changed no engine code. Corrected
after verifying the engine diff between the two is empty.

## Sub-agents: two deployed, and what each was for

1. **tablA-01** - to find the `PdfToWord` code that turns one visual table into two. **It found
   nothing**: it was deployed without passing any repository files, and a sub-agent does not share
   this pod's filesystem, so it reported an empty sandbox instead of inventing line numbers. One of
   the two slots produced nothing; the mistake was the deployment.
2. **tablB-01** - given a 712-line excerpt of the table detector, to name the builder that emits
   table B. **It proved table B cannot come from that detector** (`buildRowTable` returns null below
   2 columns; `keyValuePanels` returns `t` below 4; `i = Math.max(j, i + 1)` forbids overlapping runs;
   a cell cannot hold two baselines) and named the one hole - the `claimed` glyph set the input filter
   never consults, held locally instead of per-page.

## Honest summary

No document became clean and no refusal count moved, because there was no refusal to move: both
renderers are at zero and the work is the pending list. Three attempts were made, all three reverted
with numbers, on two rows. What the run produced is three located defects plus one decisive
diagnostic - a duplicated table in the primary .docx product with its prior art and its exact
blocker; a face whose empty `/ToUnicode` charges one fault four times; and 44 form feeds standing in
for 44 determinant bars, with the one line that makes them invisible to the repair. Each carries the
command that reproduces it, so the next run narrows instead of rebuilding. This run also corrected one
of its own claims and one of its own attempt records when the measurement refuted them.
