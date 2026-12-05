# Vacuous-Pass Census

**Question.** How many of the 236 Google-scored documents in this PDF-to-Word corpus carry a
PASS that was never earned - a check whose comparison had no input?

**Answer.**

> **X = 236 of 236** scored documents carry at least one vacuous pass.
> **Y = 8 of the 71 clean documents** are clean *only* because of vacuous passes - their entire
> text comparison was empty (32 of their 41 passing checks each).

Both numbers are measured, not inferred. The 236 is the literal answer to the question as put:
on 227 of those documents the vacuous pass is a benign empty sub-population (no link
annotations, no outline, no rotated runs), and on 9 it is the document's whole content
comparison. The 8 is the load-bearing number: those eight documents have no earned content
verdict at all.

---

## 1. Definition used

A check in `verify_google.py` returns a 3-tuple `(source_value, render_value, ok)`. The first
element is the **population** the verdict was taken over - the number of runs, characters,
rules, spans, links, fields, pages or entries the check held the render against.

A pass is counted as **vacuous** when all three hold:

1. the stored verdict for that document has the check at `ok = true`;
2. the population is 0 (the check compared nothing, or compared an empty set against an empty set);
3. the population is 0 *because the source has nothing of that kind* - not because the render
   lost it (a lost population is a FAIL, and those are already scored as failures).

Checks whose population is 0 but whose verdict is a FAIL are excluded - they are the
instrument working. So are three checks (`50_annotation_text`, `53_embedded_faces`,
`54_image_dpi`) that read the engine `.docx`, which is not in this snapshot (see the caveat).

Five special cases were handled by reading the code rather than the reported number:

| check | why the reported `source` cannot be used directly | population actually used |
|---|---|---|
| `04_chars_missing`, `05_chars_extra` | source is the literal `0` for every document | number of source characters (`len(s_chars)`) |
| `18_displacement` | source is the literal `0` for every document | matched source-render run pairs (`runs_matched`, stored in the verdict) |
| `34a/b/c_span_*`, `43_within_10pt_x`, `45_char_accuracy` | source is the literal percentage `100` | the span / run population; 0 when the render column is 0 against a 100 threshold |
| `42_justification_edges` | source is the count of *contradictions*, not a population | comparable line pairs; 0 when `je_need` collapses to `JE_FLOOR = 3` |
| `47_margins`, `61_blank_not_filled` | source is a distance / a literal `0` | source text-run count |

## 2. Method

1. **Read the instrument.** `tools/p2w-bench/verify_google.py` (7,064 lines) was read for every
   place a check can pass on an empty denominator. The instrument documents several of them
   itself: `23_line_pitch` sets `s_p, g_p = 0, 0; _p23_ok = True` under the comment "this check
   reports it measured nothing rather than inventing a pitch"; `32_stroke_lines` states "a
   document with no isolated rule passes and says so with a source of 0"; `51_field_values`
   sets `f_pass = True` for `f_state in ("none", "empty-form")`; `59_shape_anchor` records that
   "(0, 0, True) is indistinguishable from a page with no boxes at all - the silence of M1b read
   as a pass and as a clean 0/0"; `18_displacement` skips every page with no upright source run
   (`if not flat_src: continue`), which is exactly the image-only case.
2. **Read the store.** The per-document verdicts live in `benchmarks/gverify/<name>.json`. The
   path was confirmed from `gverify.py` (`_RES_REPO = .../benchmarks/gverify`, written by
   `_write(name, rec)`), not assumed. Each file holds `passed`, `total`, `failed`, and - for
   `18_displacement` only - its `detail` block, which carries `runs_matched`.
3. **Recovered the corpus.** 201 of the 236 sources are not in the repository; they are release
   assets, fetched exactly as `tools/p2w-bench/corpus-fetch.sh` does it
   (`gh release download corpus-v1 -p <zip>`) and unpacked to `/scratch/work/corpus`. All 236
   scored sources were then present, so every document could be measured, not sampled.
4. **Re-ran the instrument on each source.** For each of the 236 sources, `verify_google.compare(src, src)`
   was called (the same call `all_check_ids()` uses) and the full `checks` dict captured. Only the
   **source** column of each tuple was used, and the source column is computed from the source PDF
   alone - it does not depend on the renderer. The re-run reproduces the stored instrument exactly:
   42 checks for text documents and 41 for the image-only ones, matching the stored totals of the
   151 + 8 documents measured with those universes. (The 75 documents stored at `total: 47` were
   measured with the five table-geometry checks `62`-`66`, which need the `.docx`; see the caveat.)
5. **Applied the population rule per check** and counted.

Nothing in the repository was modified: the corpus was fetched to `/scratch/work`, the analysis
scripts were written to `/scratch/work`, and the clone at `/scratch/work/app` was read only.

### Files read

| path | what it gave |
|---|---|
| `tools/p2w-bench/verify_google.py` | every check tuple, its predicate, and the empty-denominator guards |
| `tools/p2w-bench/TOOLBOX.md` (§ `## verify_google.py`) | the `--json` contract, the exit codes, and the rule "the denominator is whatever `total` the script reports" |
| `tools/p2w-bench/gverify.py` | the store path (`benchmarks/gverify`) and the exact record written per document |
| `benchmarks/gverify/*.json` (244 files) | the 236 `status: ok` verdicts, their `passed`/`total`/`failed`, and `displacement.runs_matched` |
| `benchmarks/RANKING.csv` | the published per-document scores (`text_recall`, `chars_missing`) |
| `benchmarks/corpus-manifest.txt`, `tools/p2w-bench/corpus-fetch.sh` | where the 236 sources live and how to fetch them |
| `tools/p2w-bench/RESULTS.jsonl` | cross-check only: per-check `source`/`render` values from an earlier local-render round |

## 3. Measurements

### 3.1 The store

| quantity | value |
|---|---|
| verdict files in `benchmarks/gverify/` | 244 |
| scored documents (`status: ok`) | **236** |
| refused (`page_count_refused`) | 8 |
| clean documents (`passed == total`) | **71** |
| stored `total` values | 42 (151 docs), 47 (75), 41 (8), 44 (2) |

The 236 and the 71 in the brief are reproduced exactly from the store.

### 3.2 The counts asked for

| measure | count |
|---|---|
| documents with `runs_matched: 0` | **9** |
| documents with zero source text runs (no text layer at all) | **8** |
| documents with at least one check that passed with a zero/empty denominator | **236 of 236** |
| clean documents with at least one such vacuous pass | **71 of 71** |
| clean documents whose clean status depends on vacuous passes (whole text comparison empty) | **8** |
| clean documents where a *content* check (`04`, `05`, `17`, `18`, `31`, `42`, `45`) was vacuous | **8** |

Vacuous passes per document range from **12 to 32**. Distribution:

| vacuous passes | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| documents | 4 | 7 | 19 | 35 | 67 | 48 | 38 | 6 | 2 | 2 | 8 |

The median document carries 16 vacuous passes out of 41-42. The spike at 32 is the eight
image-only documents.

### 3.3 `runs_matched: 0` - the nine

| document | source runs | source chars | stored score | clean? | vacuous passes |
|---|---|---|---|---|---|
| `15_stamp_on_scanned_page` | 2 | 17 | 33/42 | no | 15 |
| `hand-note-mixed-03` | 0 | 0 | 41/41 | yes | 32 |
| `hand-note-plain-02` | 0 | 0 | 41/41 | yes | 32 |
| `hand-note-ruled-01` | 0 | 0 | 41/41 | yes | 32 |
| `hand-note-stamp-04` | 0 | 0 | 41/41 | yes | 32 |
| `scan-form-clean-05` | 0 | 0 | 41/41 | yes | 32 |
| `scan-form-shadow-06` | 0 | 0 | 41/41 | yes | 32 |
| `scan-receipt-07` | 0 | 0 | 41/41 | yes | 32 |
| `scan-tilted-08` | 0 | 0 | 41/41 | yes | 32 |

`15_stamp_on_scanned_page` is the ninth and the counter-example worth keeping: its two runs
are the rotated stamp, so no page has *upright* source text, `18_displacement` skips every page
and passes with `runs_matched: 0` - while `04`, `17`, `31`, `45` and four others fail it,
scoring 33/42. The zero-match condition was caught on that document by everything except `18`.

## 4. The eight clean documents

All eight are image-only: one raster image per page, no text layer, and Google's export of them
is a raster too, so **neither side of the comparison contains a single text run**. Their stored
verdicts are `41/41`, `clean` / `none` in `RANKING.csv`, with `text_recall = 100.0` and
`chars_missing = 0` - both of which are 0-of-0 results.

| document | stored | vacuous of 41 | checks that genuinely compared something |
|---|---|---|---|
| `hand-note-mixed-03` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `hand-note-plain-02` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `hand-note-ruled-01` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `hand-note-stamp-04` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `scan-form-clean-05` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `scan-form-shadow-06` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `scan-receipt-07` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |
| `scan-tilted-08` | 41/41 | **32** | `01_page_count`, `08_image_count`, `39_image_position`, `48_image_area`, `49_page_size`, `55_orientation_mix` |

Six checks are earned. **Thirty-two of the 41** were scored by comparisons that had no input
on either side. The clean verdict is the arithmetic of 32 empty comparisons plus 6 real ones.

## 5. The 32 vacuous checks (identical on all eight documents)

| check id | what the check compared | why the pass is vacuous | documents (of 236) |
|---|---|---|---|
| `04_chars_missing` | source character multiset vs the render's; verdict = no source character missing | the source carries 0 characters, so there is no multiset to subtract from - `chars_missing` is empty because `s_chars` is empty, not because the render reproduced the text | 8 |
| `05_chars_extra` | characters the render added, against the source's characters | 0 source characters, so nothing can be 'extra' relative to nothing; `chars_extra` is empty by construction | 8 |
| `10_font_sizes` | distinct font sizes in the source vs those the render kept | 0 distinct sizes in the source - no size could be lost | 8 |
| `13_text_colours` | distinct text colours in the source vs those the render kept | 0 coloured runs in the source - no colour could be lost | 8 |
| `14_filled_shapes` | filled-shape ink area, source vs render | 0 filled shapes on the source page - 0 pt² compared with 0 pt² | 122 |
| `17_matched_runs` | source runs matched to render runs, needing ceil(0.9 x n) matches | n = 0 source runs, so the predicate `matched >= ceil(0.9 x 0)` is `0 >= 0` - true before anything is compared | 8 |
| `18_displacement` | per-page dy/dx of matched source-render run pairs against a size-scaled tolerance | `runs_matched: 0`; every page is skipped by `if not flat_src: continue`, so `bad_pages` is empty and the check reports 0 of 0 pages displaced | 9 |
| `23_line_pitch` | median line pitch of paired source/render lines, tolerance 1.0 pt | fewer than five lines can be paired; the code sets `s_p, g_p = 0, 0` and `_p23_ok = True` while its own note says `unmeasured` - a pass awarded for measuring nothing | 19 |
| `25_invisible_text` | invisible runs in the render, capped by the source's own count | source has 0 invisible runs and the render has 0 - `0 <= 0` | 233 |
| `26_text_overlap` | render text boxes overlapping other text, capped by the source's count | no text on either side - 0 overlaps against a budget of 0 | 198 |
| `27_text_off_page` | runs lying off the page in the render, capped by the source's count | 0 source runs, 0 off-page - `0 <= 0` | 232 |
| `28_clipped_at_edge` | runs clipped at the page edge in the render, capped by the source's count | 0 source runs, 0 clipped - `0 <= 0` | 232 |
| `31_pages_lost_their_text` | source pages that carry text vs render pages that lost it | `text_pages = 0` - no source page has text, so no page can be shown to have lost it; the check's own denominator is the thing it counts | 8 |
| `32_stroke_lines` | isolated rules in the source vs rules the render lost | 0 isolated rules in the source; the code states the design plainly: 'a document with no isolated rule passes and says so with a source of 0' | 61 |
| `34a_span_size_match` | percentage of spans whose font size survived | 0 spans; the render column is written as 0 'if none', and 0 is never compared against the 100 threshold | 8 |
| `34b_span_colour_match` | percentage of spans whose colour survived | 0 spans - same empty denominator as 34a | 8 |
| `34c_span_weight_match` | percentage of spans whose weight survived | 0 spans - same empty denominator as 34a | 8 |
| `35_rotation` | rotated runs in the source vs those the render carried | 0 rotated runs; the code emits `(0, 0, True)` for exactly this state | 211 |
| `36_underline_rules` | underline rules in the source vs those the render drew | 0 source underline rules, and the predicate is `True` when the source count is 0 | 229 |
| `37_super_subscript` | superscript/subscript runs and their vertical placement | 0 script runs in the source - nothing to place | 230 |
| `38_list_markers` | list markers in the source vs those the render emitted | 0 source list markers; the predicate short-circuits to True on `s_m == 0` | 174 |
| `40_link_targets` | link annotations in the source vs those kept with their targets | 0 link annotations; the predicate short-circuits on `not s_k`. This is the single most widespread instance in the corpus: 235 of 236 documents | 235 |
| `42_justification_edges` | line pairs whose justification class (L/R/C) the render contradicts, against a floor of 3 | 0 comparable line pairs, so `je_need` collapses to JE_FLOOR = 3 and `0 < 3` passes - the floor meant to protect small documents becomes the whole test | 8 |
| `43_within_10pt_x` | percentage of matched runs within 10 pt horizontally | 0 matched runs; the render column is 0 against a 100 threshold and passes | 8 |
| `44_header_footer` | header/footer band strings claimed by the source vs met by the render | 0 band strings claimed - nothing to meet | 14 |
| `46_text_crossing_rule` | rules crossing text that the render added, judged against the source's crossings | 0 text/rule crossings on either side - `g_c == 0` is satisfied by the absence of text, not by fidelity | 223 |
| `47_margins` | worst page's median left-margin error and tail of unregistered runs | no text runs at all: worst median 0.0 pt, worst tail 0 - the summary of an empty population | 8 |
| `51_field_values` | form fields asked vs answers landing inside their field rectangle | 0 form fields; `f_state` is 'none' and the code sets `f_pass = True` for that state | 234 |
| `52_outline` | bookmark tree entries, levels and targets, source vs render | 0 outline entries on either side - an empty tree compares equal to an empty tree | 235 |
| `59_shape_anchor` | runs inside a source shape box, judged for staying in that box | 0 runs could be judged (no shapes, no text) - the check's own comment records this exact failure mode: 'the silence of M1b read as a pass and as a clean 0/0' | 85 |
| `60_text_column_right_edge` | pages whose text column over-runs or under-runs the source's | no text lines, so `over = under = 0` and the predicate `over == 0 and under == 0` is satisfied vacuously | 235 |
| `61_blank_not_filled` | content invented in regions the source shows blank | no source text and no source blank-cell grid to defend - `invented == 0` because nothing was asked | 8 |

The last column is the whole story of the corpus in one number. `40_link_targets`,
`52_outline` and `60_text_column_right_edge` passed comparing nothing on **235 of 236**
documents, because the corpus has almost no link annotations, no bookmark trees and no
multi-column text. `51_field_values` on 234, `25_invisible_text` on 233. That is why X is 236
and not 9: an empty denominator is not an edge case in this instrument, it is the normal case.
What is *not* normal - and what the 8 isolates - is an empty denominator on the checks that
carry the content verdict: `04`, `05`, `17`, `18`, `31`, `42`, `45`. Those are vacuous on
exactly eight documents, and those eight are all counted clean.

## 6. Reproduction

```
git clone https://github.com/kavopdf/app /scratch/work/app
for z in p2w-all-groups p2w-batch-1 pdf-to-word-test-corpus-v3 p2w-round2-additions; do
  gh release download corpus-v1 --repo kavopdf/app -p "$z.zip" -O /scratch/work/cache/$z.zip
done
# unpack to /scratch/work/corpus, then for each of the 236 names in benchmarks/gverify/*.json:
python3 -c "import verify_google as V; r=V.compare(src, src)"   # capture r["checks"]
```

The source column of every tuple is renderer-independent, so the census holds whatever Google
exported. `runs_matched` is read from the stored verdict, not from the re-run.

## 7. What I could NOT verify

**One line, honestly:** I could not verify the three `.docx`-dependent checks or the five
table-geometry checks, because the engine `.docx` files and the Google export PDFs are not in
this repository - so for 75 documents measured at `total: 47` the census covers 42 of their 47
checks, and for the eight image-only documents `50_annotation_text` and `53_embedded_faces` are
unmeasured here (both would very likely also be vacuous on a page with no annotations and no
embedded faces, which would make it 34 of 41, but I did not measure that and will not claim it).

---

### Summary

**236 of 236 scored documents carry at least one vacuous pass; 8 of the 71 clean documents are
clean only because of one.** The eight are `hand-note-mixed-03`, `hand-note-plain-02`,
`hand-note-ruled-01`, `hand-note-stamp-04`, `scan-form-clean-05`, `scan-form-shadow-06`,
`scan-receipt-07`, `scan-tilted-08` - image-only documents whose `41/41` is 32 empty comparisons
and 6 real ones, including the `41/41 passed` with `runs_matched: 0` that prompted this census.

