# Is the row-integrity ruler trustworthy?

**Audit of `tools/p2w-bench/txt-rows.py` against the writer at `b8447c4`, corpus of 244 PDFs.**

Short answer: **no, not as written — but it is closer to right than the alternative, and the ~1,200 figure is roughly the right order of magnitude for the wrong reason.** Of the 1,208 rows the tool calls split, about **970 are real** writer failures and about **240 are the ruler**; the same ruler also **hides about 176 real splits** by counting their halves as two passes. Net: the true number of split rows is ≈**1,150**, not 1,208, and the true rate is ≈**87%**, not because the tool measures correctly but because its two errors nearly cancel.

The 87.3% vs 89.0% disagreement between the two subagents is **neither the ruler nor the writer build: it is the denominator.** 89.0% is what this same tool reports on the first 202 documents of the manifest.

---

## 0. What was run

| step | what |
|---|---|
| engine | `b8447c4` (the commit named in the brief), built with `tools/p2w-bench/build-engine.sh` (JDK 17 from `jdk-fetch.sh`) |
| corpus | `bash tools/p2w-bench/corpus-fetch.sh` → **244 PDFs, 0 missing** |
| output | `corpus-convert.py --force -j 6` → 244 `.txt` |
| reproduction | `txt-rows.py` → **8,320 / 9,528 rows (87.3%), 236 documents scored, 123 with every row intact** — exact match to the stated state |
| second build | `HEAD` (`f563bd6b`) rebuilt and the whole corpus converted again, to separate "ruler" from "writer" |

Everything below is measured on those two output sets. Word geometry was re-extracted with PyMuPDF (`words` for word segmentation, `rawdict` char origins for the true baseline) so that every ruler tested sees the *same words* and differs only in how it groups them.

---

## 1. The grouping rule: what it actually does, and how much it moves

`txt-rows.py` groups on `round(w[1] / 3.0)`. `w[1]` in PyMuPDF's `words` tuple is **`y0`, the top of the word's bounding box — not its baseline**, and the bucket is a fixed 3 pt grid.

Both halves of that are wrong, and the repository already knows it. `tools/p2w-bench/verify_txt.py:1093-1100` carries the measurement:

> THE BASELINE, BECAUSE THE BBOX TOP IS NOT A VERTICAL POSITION. Measured 26 Nov on 39_small_caps_letter_spacing: the page draws its title twice on ONE baseline — a 1 pt white invisible duplicate at y0 = 65.11 and the 15 pt letter-spaced one at y0 = 52.64.

`txt-rows.py`'s own docstring says "the words that share a baseline". The code does not use the baseline.

### 1.1 Bucket size 1, 2, 3, 4, 6 pt — all 244 documents, 236 scored, same `.txt`

| bucket | rows | intact | split | rate | docs with every row intact |
|---|---|---|---|---|---|
| 1 pt | 9,995 | 8,759 | 1,236 | 87.63% | **131** |
| 2 pt | 9,708 | 8,503 | 1,205 | 87.59% | 127 |
| **3 pt (current)** | **9,528** | **8,320** | **1,208** | **87.32%** | **123** |
| 4 pt | 9,441 | 8,222 | 1,219 | 87.09% | 116 |
| 6 pt | 9,147 | 7,835 | 1,312 | 85.66% | **113** |

The aggregate rate moves 2 points (85.7–87.6) — tolerable. Everything else moves much more:

- the **row population** moves 848 rows (9,147 → 9,995), i.e. the thing being counted is 9% different;
- the **all-intact verdict count** moves from 131 to 113 documents — **19 documents are clean at 1 pt and dirty at 6 pt, 4 the other way** (vs 3 pt: 9 clean-at-1/dirty-at-3, 2 the reverse);
- **74 of 236 documents change their split count** between 1 pt and 6 pt;
- the **ranking** of which documents are worst is only partly stable: Spearman ρ = 0.864 between 1 pt and 6 pt per-document rates (ρ = 0.945 for 1 pt vs 3 pt).

### 1.2 The same bucket size, only the grid origin moved

This is the cleanest test of "a metric that moves with an arbitrary constant". Bucket size stays 3 pt; only the origin of the grid shifts by 0–2.5 pt. (`round(y/3)` is identical to `floor((y+1.5)/3)`, so offset 1.5 reproduces the tool exactly — it does: 9,528 / 8,320 / 1,208.)

| grid origin | rows | intact | split | rate | all-intact docs |
|---|---|---|---|---|---|
| +0.0 | 9,547 | 8,322 | 1,225 | 87.17% | 122 |
| +0.5 | 9,537 | 8,337 | 1,200 | 87.42% | 122 |
| +1.0 | 9,539 | 8,323 | 1,216 | 87.25% | 123 |
| +1.5 (= current) | 9,528 | 8,320 | 1,208 | 87.32% | 123 |
| +2.0 | 9,546 | 8,343 | 1,203 | 87.40% | 118 |
| +2.5 | 9,569 | 8,355 | 1,214 | 87.31% | 119 |

- **114 of 236 documents change their (rows, intact) numbers** when the grid is translated by less than one bucket.
- **18 of 236 documents flip between "every row intact" and "not"** — with the bucket size, the corpus and the writer all held fixed.

A 1.7-point swing in the headline is available for free by adding a constant to the y coordinate. That is the definition of a ruler that is not measuring the page.

### 1.3 The same page, five rulers

Same `.txt`, same words, different definition of "row":

| ruler | rows | split | rate | all-intact docs |
|---|---|---|---|---|
| fitz line = row (the extractor's own line segmentation) | 22,389 | 490 | 97.81% | 200 |
| fitz lines merged on baseline (gap < 6 em) | 15,105 | 1,198 | 92.07% | 129 |
| **current: 3 pt bucket on bbox top** | **9,528** | **1,208** | **87.32%** | **123** |
| `_src_row_count` (the repo's own canonical rule: baseline, tol `max(0.5·size, 0.5)`) | 8,889 | 1,335 | 84.98% | 114 |
| baseline, tol `max(1.2, 0.25·size)`, size ratio ≤ 2.5 | 9,637 | 2,155 | 77.64% | 122 |
| baseline, fixed tol 1.2 / 2.0 / 2.5 / 3.0 pt (no gap rule) | 9,487–9,826 | 2,161–2,219 | ~77.2% | 105–113 |

**The same corpus and the same writer score anywhere from 77.6% to 97.8%, with the split count between 490 and 2,155 — a 4.4× range.** No one should optimise "the last 1,200 rows" against a number that moves like that.

Note the last three rows: any *baseline*-keyed ruler lands at ~77%, ~1,000 rows worse than the tool. That is not because the writer is worse than reported — it is because a baseline ruler welds (a) words of different sizes on one baseline and (b) the two columns of a two-column page, into "rows" that no correct `.txt` can contain. That over-merge is quantified in §4.

---

## 2. Hand inspection: is what the tool calls a row really a row?

Twelve documents, chosen across the range (worst-10, multi-column, complex script, RTL, forms, tables, and the two documents that motivated the check in the first place). For each: the PDF's words were dumped with coordinates, the `.txt` dumped with line numbers, and two pages rendered and looked at.

| # | document | tool says | hand verdict |
|---|---|---|---|
| 1 | `39_small_caps_letter_spacing` | 22 rows | **The page's title is ONE row and the tool counts THREE.** Buckets y0=54 ("T M C C I"), y0=57 ("H E Y S O R E…") and y0=66 ("THE MYSORE CHAMBER…") all carry `base = 66.00`. Two are 1 pt and 15 pt duplicates of the same drawn line. The tool invents a row out of a fragment and counts the real row a second time. Same on "N" / "O T I C E T O M E M B E R S" (y0 105/108, one baseline). |
| 2 | `21_form_labels_x60_values_x300_txtpos` | 10/29 | Rows are genuine (one baseline, one size) — but the tool's row **string** is not what the page says: the colon is painted *over* the label, so x-sorting gives "Member : Name Ananya Rangappa" where the page reads "Member Name : Ananya Rangappa". No correct `.txt` can contain the tool's string. |
| 3 | `77_arabic_rtl_document` | 5/22 | Same defect, harder: sorting RTL words by ascending x produces the **reverse of the reading order** ("مالند مزارع" vs the correct "مزارع مالند"). The `.txt` is right; the ruler's row string is unreachable. |
| 4 | `script-kannada-05` | 4/19 | The PDF's extracted words carry **doubled vowel signs** ("ವಿಳಾಾಸ") where the `.txt` correctly has "ವಿಳಾಸ". The row *is* on one line, byte-correct. Pure extraction/encoding artefact. |
| 5 | `legal-pleading-us-01` | 100/106 | Two-column pleading with a line-number gutter. Rows like "MARIA DELGADO, an individual, Case No. 24STCV01847" are **left column + right column welded**; both are separate lines on the page and separate lines in the `.txt`. Not rows. |
| 6 | `newspaper-2col-fullwidth-headline` | 22/41 | Confirmed visually (rendered p.1): two columns of prose. "…cleared the final Independent transport analysts" is two different sentences. 17 of its 19 splits are welds. |
| 7 | `041122-Account_Opening_Form` | 386/549 | Confirmed visually (rendered p.1): a 6 pt form. "Date [D D M M Y Y Y Y]" is genuinely one row of a form and the `.txt` puts "D D M M Y Y Y Y" and "Date" on different lines. **Real split.** Biggest single contributor in the corpus. |
| 8 | `table-of-contents-dot-leaders` | 10/31 | Real: the leader-dot row and its page number ("4") land on two `.txt` lines. |
| 9 | `eq-inline-01` | 9/24 | Mixed: the prose/formula rows really are broken across lines, but superscripts and subscripts also scramble x-order ("a v = u + at,"), so some rows are unreachable as written. |
| 10 | `balance-sheet-and-profit-loss` | 64/64 | **Fixed.** The docstring's motivating case (22/64 on 04 Dec) is now 64/64. |
| 11 | `bank-statement-5-pages` | 175/175 | **Fixed** (was 30/175). But 10 of those 175 passes are halves of rows that *are* split (§4). |
| 12 | `Account_Opening_Form_Fillable_filled` | 549 rows, worst in corpus | Same family as #7; the same real form defects, plus the same 30 hidden splits. |

**Conclusion on correctness of the ruler's own definition:** it is wrong in four independent ways, and all four are visible by eye on a single page — (i) keyed on the bbox top, so one baseline becomes several rows; (ii) a fixed bucket, so rows 2.9 pt apart merge and rows 3.1 pt apart do not, depending on where the grid happens to sit; (iii) the row string is x-sorted, which is not the reading order for RTL or for overlapping glyphs; (iv) no column model, so two columns of prose become one "row".

---

## 3. Is `r in blob` the right intactness test?

`score()` joins the `.txt` with `\n` and asks whether the row string is a **substring of the whole blob**. That cannot span lines (good), but it has two consequences that matter:

- **A merge is scored as a pass.** 927 rows the tool calls intact match *inside a longer line* — i.e. the writer put this row and another row on one line. That is a different defect (rows welded) and the tool rewards it.
- **A split is scored as two passes.** 176 rows are a single baseline at a single size whose two halves each match a *different* `.txt` line. The writer split the row; the ruler counted the halves as two intact rows. Verified example (`01_stamp_rotated_15deg_upright`): "Plot 44, Peenya Industrial Area, Phase I" and "GSTIN 29AABCS4821K1Z6 | CIN U27240KA2009" share one baseline, both pass, and the full row is nowhere in the `.txt`. Worst offenders: `Prakashan_Print_Fidelity_Handbook` 36, `041122-Account_Opening_Form` 30, `Account_Opening_Form_Fillable_filled` 30, `bank-statement-5-pages` 10.

Also: 1,352 of the 8,320 passes are rows of ≤2 words, where a substring match carries almost no evidence.

---

## 4. How much of the "1,208 split rows" is real?

Every one of the 1,208 was adjudicated individually, by mechanism:

| class | rows | evidence |
|---|---|---|
| **Ruler artefact — the 3 pt bucket welded two baselines, and every part is intact** | **87** | sub-rows under `max(1.2, 0.25·size)` all found in the `.txt` |
| **Ruler artefact — word boxes overlap, x-order scrambles the row** | **77** | e.g. form colons painted over labels (#2 above) |
| **Ruler artefact — two columns welded (halves far apart in the `.txt`)** | **31** | `newspaper-2col-fullwidth-headline` 17, `policy-2col-spanning-section-heading` 6 |
| **Ruler artefact — RTL: x-order is reverse reading order** | **25** | Arabic doc, #3 above |
| **Ruler artefact — Unicode spelling differs, row IS on one line** | **17** | Kannada/Telugu/EQ docs, #4 above |
| *artefact subtotal* | ***237 (19.6%)*** | |
| **Real — one baseline, one block, halves adjacent in the `.txt`** | **245** | classic row split |
| **Real — a half is not in the `.txt` at all** | **324** | row content lost or re-spelled; e.g. letter-spaced values collapsed |
| **Real — the bucket's row was ≥2 baselines, at least one part missing** | **382** | the row population here is larger than 1 row; ≥1 sub-row missing |
| **Real — single word missing** | **20** | |
| *real subtotal* | ***971 (80.4%)*** | |

**Net correction of the current ruler:**

```
reported            9,528 rows   8,320 intact   1,208 split   87.3%
less artefacts        237 rows         —           -237        89.5%   (rows that are not rows)
plus hidden splits    182 rows     -364 intact     +182        87.3%   (halves counted as passes)
                    ─────────     ─────────      ──────
corrected           9,109 rows   7,956 intact   1,153 split   87.3%
```

So: **of the ~1,200, about 970 are real and about 240 are the ruler — and the ruler is simultaneously hiding about 180 real ones.** The true count is ≈**1,150 split rows**. The two errors almost exactly cancel in the percentage, which is why 87.3% looked plausible all along; they do *not* cancel in the list of documents you would fix, which is what an optimiser would work from.

Independent cross-check: the repo's own `_src_row_count` (baseline, `max(0.5·size, 0.5)`) scores **84.98% / 1,335 split / 114 all-intact documents** — 127 more split rows and 17 fewer clean documents than the tool, and it agrees with the corrected figure above to within 2 points.

Where the rows actually are (top contributors, current ruler): `041122-Account_Opening_Form` 163, `Account_Opening_Form_Fillable_filled` 163, `Prakashan_Print_Fidelity_Handbook` ~60, then a long tail of two-column and legal layouts. **Two documents are ~27% of the entire national total.**

---

## 5. The 87.3% vs 89.0% (and 912 vs 1,046) disagreement

Three candidate explanations were tested.

**(a) A different writer build?** No. `b8447c4` scores 8,320/9,528; `HEAD` (`f563bd6b`, which carries the `placeRow` rewrite of `TxtWriter.appendTable`) scores **8,318/9,528 — 87.3%, two rows different**. A writer-build difference is worth 0.02 points here, not 1.7.

**(b) An unstable ruler?** It is unstable (§1), but deterministically so: the tool always runs the whole manifest, so a full run always prints 87.3%. To print 89.0% you have to change *what is in the denominator*.

**(c) The denominator — this is it.** The corpus has grown, and each wave of documents is harder than the average:

| manifest prefix scored | rows | split | rate |
|---|---|---|---|
| 200 docs | 7,533 | 837 | 88.89% |
| **202 docs** | 7,683 | 844 | **89.01%** ← "89.0%" |
| 208 docs | 7,947 | 853 | 89.27% |
| **210 docs** | 8,046 | **904** | 88.76% ← "912" |
| 213 docs | 8,152 | 941 | 88.46% |
| **232 docs** | 8,691 | **1,045** | 87.98% ← "1,046" |
| 236 docs | 8,833 | 1,071 | 87.88% |
| 244 docs (full) | 9,528 | 1,208 | 87.32% ← "87.3%" |

89.0% and 912 split rows both sit at ~202–210 documents; 1,046 sits at 232; 87.3% and 1,208 at 244. The two subagents were reading **different-length corpora (or different manifest prefixes), not different writers and not different rulers.** (`corpus-fetch.sh` still describes "the 213-document corpus"; the manifest now holds 244.)

Separately, if either of them worked from a *random* sample rather than a prefix, their number is noise: at N=30 documents the 5th–95th percentile of the headline is **79.1%–95.1%** and of the split count **54–300**. No conclusion can be drawn from a 30-document sample of this corpus.

---

## 6. The rule that should replace it

Two changes, both of which the repository has already made elsewhere:

1. **Key on the baseline, not the bbox top.** Use the char origin from `rawdict` (`max(span origin y)` per line, exactly as `_src_pages` already does at `verify_txt.py:1096-1100`).
2. **Make the tolerance relative to type size, and use one rule for both the writer and the metric.** `TxtWriter`/`_src_row_count` use `max(0.5·size, 0.5)`; `PdfToWord.sameRow` uses `max(1.2, 0.25·size)` plus a size-ratio cap of 2.5. Any of these is defensible; a fixed 3 pt grid is not, because it is the only one whose value depends on where the paper's origin happens to be.

Measured on all 236 documents, the baseline-keyed variants are **stable to 0.3 points** across tolerances 1.2 → 3.0 pt (77.1–77.4%) and across the size-ratio cap 1.5 → 4.0 (77.12–77.31%), where the bucket rule moves 2 points across 1 → 6 pt and 18 documents change verdict when the grid is merely translated. **A rule that does not move when its constant moves is the one to trust.**

Three things must also change in the *scoring*, without which any ruler will keep lying:

3. **Normalise before comparing.** NFC + strip combining marks, and compare RTL rows against the reversed token order. Otherwise every Devanagari/Tamil/Telugu/Kannada/Arabic document is scored against a string no writer can produce — that alone is 42 rows and 5 documents of pure noise, and it will grow.
4. **Do not weld columns.** A row must not span a detected gutter, or a two-column page reports its prose as broken rows (31 measured here, 497 candidates if you use a crude block test — the gutter test needs the page's own column detection, which `PdfToWord` has).
5. **Test per-line, not per-blob.** Require the row to be a whole `.txt` line (or to differ from one only by whitespace), so that a merged line stops scoring as a pass, and detect the "two halves both pass" case (176 found) by asking whether the row's parts sit on different lines.

Recommended headline, with the recommended ruler (baseline, `max(1.2, 0.25·size)`, size ratio ≤ 2.5, gutter-aware, Unicode-normalised): **≈77.6% of rows intact, 2,155 split** — but that number is dominated by the two-column and form documents and, unlike 87.3%, it does not pretend those are one row.

---

## 7. What to tell the optimiser

- The 1,208 is not 1,208. **~970 are real, ~240 are the ruler, and ~176 more are hidden.** Budget the next patch against ~1,150, not 1,208, and re-measure with a fixed ruler before and after.
- **Two documents (`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`) are ~27% of the total.** Neither is a table-row problem; both are 6 pt forms whose label and value boxes land on different lines.
- The **worst-10 list printed by the tool is mostly artefact**: 7 of its 10 entries are six complex-script/RTL documents failing on Unicode spelling or token order (kannada-05, arabic-rtl, telugu-03, devanagari-heavy-08, tamil-01, malayalam-06) plus one two-column document failing on a weld (54_two_column_body). Fixing the ruler changes *which* documents look worst, which is precisely why the ruler had to be audited first.

---

## 8. Reproducing this audit

- engine `b8447c4`, corpus 244 PDFs, `corpus-convert.py --force -j 6`, `txt-rows.py` → 8,320/9,528, 236 scored, 123 all-intact (matches the stated state exactly).
- engine `HEAD` (`f563bd6b`), same corpus → 8,318/9,528, 122 all-intact.
- `row-integrity-per-doc.csv` (delivered alongside) carries, per document, the row count and intact count at bucket sizes 1, 2, 3, 4 and 6 pt, so any of the tables above can be re-derived.

### Limits of this audit

- The "two columns welded" class (31 rows) is a *lower* bound: the test requires the two halves to be found far apart in the `.txt`, which fails when a document is short enough that the columns interleave within 3 lines. `legal-pleading-us-01`'s 6 current-rule splits are almost certainly all welds on inspection, but only some are provable by that test.
- "Real" here means "the row is a row and the `.txt` does not contain it as one line". It does not distinguish a row split in two from row text that was lost or re-spelled — that is the 324-row class, which deserves its own instrument.
- The corpus-wide numbers are for `b8447c4`; `HEAD` differs by 2 rows, so no conclusion here depends on the build.
