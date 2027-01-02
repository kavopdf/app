# STAMPFAMILY-01 — the 9 Google-failing documents that do NOT fail `18_displacement`: one construct, and a docx-visible predicate that admits 52 of 244

**2 Jan 2027, agent run. Read-only research finding. No engine file touched, no build, no corpus
conversion, no Google upload, nothing committed. One file created (this one).**

Everything below is a measurement taken in this sandbox today against the committed tree of
`kavopdf/app`. Where a number is a prediction rather than a verdict, it says so.

Stores read: `benchmarks/gverify/*.json` (244 files, 49 clean), `tools/engine-verify/--help/*.docx`
(244 committed `.docx`, one per corpus document), the corpus PDFs (fetched to `/scratch/work/corpus`
from the four `corpus-v1` release zips plus `benchmarks/corpus-extra` and `benchmarks/realworld` —
244 PDFs, outside the repo, nothing written into it), `tools/p2w-bench/verify_google.py`,
`tools/p2w-bench/ATTEMPTS.json`.

---

## 0. The correction that comes first: the premise of the question is not what the store says

The question names a *shared* failure set — `04_chars_missing`, `13_text_colours`,
`17_matched_runs`, `45_char_accuracy`, `59_shape_anchor`. **Two of the nine fail none of those
five.** `12_stamp_across_page_break` fails `05_chars_extra` + `27_text_off_page`;
`21_form_labels_x60_values_x300_txtpos` fails `43_within_10pt_x` + `47_margins`. They are in the
nine only because they do not fail `18_displacement`; they are not in the stamp-text family at all,
and no single mechanism can be behind them.

**The family is 7 documents, not 9.** The two others are separate defects that happen to sit
outside the `18_displacement` wall.

---

## 1. The 9 documents and their failing check lists

Read verbatim from `benchmarks/gverify/<name>.json` (key `failed`; `passed`/`total` shown for scale).

| # | document | passed/total | failing checks |
|---|---|---|---|
| 1 | `05_round_company_seal_curved_text` | 37/42 | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor` |
| 2 | `09_stamp_font_not_embedded` | 39/42 | `04_chars_missing`, `13_text_colours`, `59_shape_anchor` |
| 3 | `11_stamp_with_signature_image` | 38/42 | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy` |
| 4 | `12_stamp_across_page_break` | 40/42 | `05_chars_extra`, `27_text_off_page` |
| 5 | `15_stamp_on_scanned_page` | 34/42 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| 6 | `21_form_labels_x60_values_x300_txtpos` | 40/42 | `43_within_10pt_x`, `47_margins` |
| 7 | `400_comic_page_speech_bubbles` | 36/42 | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor` |
| 8 | `43_red_stamp_over_black_text` | 39/42 | `04_chars_missing`, `13_text_colours`, `17_matched_runs` |
| 9 | `60_page_border` | 39/42 | `04_chars_missing`, `17_matched_runs`, `45_char_accuracy` |

Store totals recomputed today over all 244 files: **49 clean**, 186 fail `18_displacement`,
**9 fail at least one check and not `18_displacement`** — the nine above, exactly.
Failure counts: `18_displacement` 186, `59_shape_anchor` 73, `04_chars_missing` 61,
`17_matched_runs` 50, `45_char_accuracy` 45, `13_text_colours` 32.

---

## 2. The single mechanism, and the arithmetic for each document

**Mechanism (one construct): the text is written inside an anchored WordprocessingShape text box —
`<wps:wsp><wps:txbx><w:txbxContent>` inside `<wp:anchor behindDoc="1">` — in `word/document.xml`.
Google's importer does not export the text of that construct, so the characters are absent from the
render and every one of the five checks reads that absence.**

- `04_chars_missing` is a zero-tolerance character-multiset test, source minus render
  (`verify_google.py:5425-5427`, unit defined at `:362-378`). The characters are in the `.docx`
  and not in the render.
- `45_char_accuracy` reads the same missing characters (`:4596-4600`).
- `13_text_colours` is a **second charge for the same loss** — its loss clause (a source colour with
  no render colour) and its mass clause (a colour's share of the document's characters moving more
  than 10 points) both fire when the box's characters are dropped (`:5730-5820`).
- `17_matched_runs` is a run-pairing test and its own comment names this document:
  "05 pairs 20 of 83 runs and fails 17" (`:5646`).
- `59_shape_anchor` counts anchored runs that did not stay in the same box (`:2765`).

### 2.1 Per-document arithmetic (all MEASURED today)

`box chars` = characters inside `w:txbxContent` in `word/document.xml`; `src chars` = the source
PDF's characters under the check's own `norm_text`; `deficit` = `|Counter(norm(src)) −
Counter(norm(docx flow text))|` — i.e. exactly what a render that drops the box would lack. Box and
flow are read over **all** `word/*.xml` parts (document, headers, footers, footnotes, endnotes);
reading `word/document.xml` alone overstates the deficit by the header/footer text (measured: it
invented 72 phantom missing characters on `21_form_labels_x60_values_x300_txtpos`, which passes 04).
`box-only colour` = a `w:color` present inside a `w:txbxContent` and nowhere in the flow text.

| document | `w:txbxContent` count | box chars | src chars | deficit | box-only colour | box chars in a *rotated* `a:xfrm` |
|---|---:|---:|---:|---:|---|---:|
| `05_round_company_seal_curved_text` | 63 | 88 | 1004 | **86** | `#0D268C` | 60 of 88 |
| `09_stamp_font_not_embedded` | 1 | 17 | 1004 | **16** | `#BF0D0D` | 17 of 17 |
| `11_stamp_with_signature_image` | 1 | 44 | 929 | **41** | `#0D268C` | 44 of 44 |
| `15_stamp_on_scanned_page` | 1 | 20 | 17 | **17** | `#BF0D0D` | 17 of 17 |
| `400_comic_page_speech_bubbles` | 25 | 275 | 274 | **246** | none (mass clause) | 0 of 275 |
| `43_red_stamp_over_black_text` | 1 | 32 | 1196 | **28** | `#D91414` | 32 of 32 |
| `60_page_border` | 47 | 53 | 622 | **53** | none (`#73081A` also in flow) | 45 of 53 |
| `12_stamp_across_page_break` | 0 | 0 | 2376 | 0 | — | — |
| `21_form_labels_x60_values_x300_txtpos` | 0 | 0 | 1016 | 0 | — | — |

Two shapes of the same construct, both already described in the 30 Dec colour census and both
re-measured here from the committed `.docx`:

- **box-only colour lost** — 05, 09, 11, 15, 43: the stamp ink exists only inside the box, so
  `13`'s loss clause fires on 16-86 characters.
- **box text mass removed** — 400 (275 of the document's 308 characters are inside boxes, 89 %),
  60 (53 of 622, 8.5 %; its colour `#73081A` is in the flow too, which is why 60 fails `04`/`17`/`45`
  and **not** `13`).

`15_stamp_on_scanned_page` is the extreme: the source is 17 characters, all red, and all 17 are the
box — so the whole document's text is the construct.

### 2.2 The two documents that are not this mechanism

- `12_stamp_across_page_break`: **zero** `w:txbxContent`, zero deficit. It fails `05_chars_extra`
  and `27_text_off_page` — extra characters in the render and text past the paper. Nothing in this
  finding touches it.
- `21_form_labels_x60_values_x300_txtpos`: **zero** `w:txbxContent`, zero deficit; it fails
  `43_within_10pt_x` + `47_margins` — a left-edge/margin mechanism, and it passes `04` and `45`, so
  its text is all present in the render.

### 2.3 Evidence files read, and what each was checked against

| claim | source | verified? |
|---|---|---|
| the nine failing lists, 49 clean of 244 | `benchmarks/gverify/*.json` | **yes**, recomputed from the store today |
| box characters, box-only colours, rotated-box split | `tools/engine-verify/--help/<name>.docx` (`word/document.xml`) | **yes**, measured |
| deficit = characters a render that drops the box lacks | `tools/p2w-bench/verify_google.py:362-378` (`norm_text`) + `:5339-5360` (source text via `runs()`), corpus PDFs | **yes**, computed with the check's own functions |
| 13 never fails alone; 32 of 32 fail 04 | `FINDINGS/13_tA-01-30DEC-13-TEXT-COLOURS-CAUSE-CENSUS-agent.md` §2 | **yes** — re-read from the store: 32 fail `13`, 32 of them fail `04` |
| 26 of the 32 carry a box-only colour; 6 fail on mass alone | same file §3 | **partly** — I re-measured the box-only colour for the 7 in scope only, not for all 32 |
| "42 of 54 `04`-failures carry a `<wps:txbx>`" | `FINDINGS/04_chars_missing-census-144928-e7c1.md` §0 | **NO — stale.** It is a 29 Nov census over a 206-document store on engine `f4ce54f257d15f1c`. On today's 244/61 store the number is **52 of 61** |
| the flow-box arm was tried and reverted | `tools/p2w-bench/ATTEMPTS.json` `defect-group:colour`, attempts 1, 2, 3, 6 | **yes**, read from the file |
| "the coloured stamp text goes out through `anchorAt`/`frameOf`, not `anchorBox`" (attempt 1's reason) | `ATTEMPTS.json` | **yes as a quote**, and **independently supported** by the rotated-box column above: `anchorBox` calls `anchor(..., rotDeg = 0f)` (`DocxWriter.java:6382-6419`), so a box carrying a non-zero `a:xfrm@rot` cannot have been written by `anchorBox` — and 09, 11, 15, 43 have *all* their box text in rotated shapes, 05 60 of 88, 60 45 of 53 |

---

## 3. A docx-visible predicate, and its admission count

### The predicate

> **P: `word/document.xml` contains at least one `w:txbxContent` element that carries at least one
> non-empty `w:t`.** (Equivalently, in the emitted `.docx`: the document has ≥ 1 character of text
> inside an anchored WordprocessingShape text box.)

It is a structural condition on the emitted `document.xml`. It names no document id, no engine
flag, and no measurement outside the file.

### Admission over all 244 committed `.docx` (MEASURED)

| quantity | count |
|---|---|
| documents admitted by P | **52 of 244** |
| of those, clean in Google | **0** |
| of those, failing ≥ 1 Google check | **52 (100 %)** |
| total box characters admitted | 40,598 |
| the nine, admitted | **7 of 9** (misses `12_stamp_across_page_break`, `21_form_labels_x60_values_x300_txtpos`) |
| coverage of `04_chars_missing` failures | **52 of 61 (85 %)** |
| coverage of `13_text_colours` failures | **32 of 32 (100 %)** |
| coverage of `45_char_accuracy` failures | 38 of 45 (84 %) |
| coverage of `17_matched_runs` failures | 33 of 50 (66 %) |
| coverage of `59_shape_anchor` failures | 28 of 73 (38 %) |

So P is **exact on the positive side and empty on the negative side**: 52 admissions, 52 failures,
0 clean documents. It is the sharpest docx-visible predicate I could build over this store.

Weaker variants, for the record: "box chars ≥ 10" admits 50 (0 clean); "box chars > 0 and box share
≥ 10 % of the document's characters" admits 25 (0 clean, but catches only 2 of the 9); "the flow
text is short of the source's characters" (`deficit > 0`, needs the PDF, not docx-visible) admits
62, all failing, 0 clean.

### The negative, stated plainly

**No docx-visible predicate separates the nine.** The best single predicate admits 7 of 9; the
smallest conjunction of two structural thresholds I found that admits all 9 (`anchor ≥ 2 AND
tbl ≤ 0`) admits **67** documents, i.e. worse than P in every respect and meaningless as a
mechanism. This is not a search failure, it is the structure of the set: two of the nine
(`12_stamp_across_page_break`, `21_form_labels`) are not in the family and have no box at all, so
any predicate that admits them must admit a large slice of the corpus. **The nine are not one
family; the seven are.**

### Why P is actionable, and the honest caveat on the lever

The construct P names is the one `DocxWriter` writes at two sites: `anchorBox()`
(`DocxWriter.java:6382`) and `anchorAt()` (`:9931-10100`), both emitting
`<wp:docPr name="KavoPDF text N"/>` — the two are **not** distinguishable by name in the emitted XML
(measured: the corpus carries 1,432 `KavoPDF text N` docPrs). The known arm that addresses the
construct, `-Dp2w.flowBox` (route `anchorBox()` to `flowFromBox()`), is recorded in
`ATTEMPTS.json` `defect-group:colour` as tried four times (attempts 1, 2, 3, 6) and reverted every
time, and attempt 1's own measurement says it moved only **5 of 244** `word/document.xml`. The
rotated-box column above shows why: for 5 of the 7, the box text is in rotated shapes that
`anchorBox` (which passes `rotDeg = 0f`) cannot have written. **A lever that only reroutes
`anchorBox` cannot reach this family; the box text here is `anchorAt`'s.** Any future arm must be
aimed at `anchorAt`/the rotated stamp path, and must be measured in Google — the four reverts were
on LibreOffice regressions and on five Google page-count refusals (`322`, `330`, `400`, magazine,
Prakashan, attempt 3).

---

## 4. What I did NOT verify, and what would overturn this

1. **The committed `.docx` is not the measured build on 151 of 244 documents.** I computed the
   sha256 of `word/document.xml` for all 244 committed `.docx` and compared it to the `docxml`
   field of the matching `benchmarks/gverify/*.json`: **93 match, 151 do not.** Every structural
   count in §2 and §3 is therefore a read of the tree, not of the exact bytes the Google verdicts
   describe. All 7 of the in-scope documents are among those checked; the verdict `docxml` hash
   for 05 is `957d9844449cd5213ffeaeb402b63b75c39e07e2a421b75e5062ca83daed20fd`. **What would
   overturn it:** a build whose `document.xml` for these seven carries no `w:txbxContent` — then P
   would be an artefact of a stale tree. Cheap test: recompute the 52/52/0 contingency on the
   built corpus's `.docx` instead of the committed ones.
2. **I have not seen a Google render.** `04`, `13`, `17`, `45`, `59` store verdicts, not magnitudes
   (`verify_google.py` writes no `DETAIL` for them). The "deficit" column is a prediction from the
   `.docx` and the source PDF, in the check's own `norm_text` unit. It is not a measured Google
   deficit. **What would overturn it:** a Google render of e.g. `09_stamp_font_not_embedded` that
   *does* contain the 16 stamp characters — then `13` and `59` would have another cause and the
   whole reading fails. Cost: one render, no engine change.
3. **I did not verify the 32-document colour census for documents outside the seven** (box-only
   colour, mass-only split). I only re-measured the seven.
4. **I did not verify that clearing the construct clears all five checks.** The one documented
   instance of the arm being measured in Google (attempt 1, `20_numbered_list_separate_column_txtpos`)
   went 36/42 → 42/42 clean and gained `04, 17, 18, 23, 44, 45`; the same arm made LibreOffice
   `admit-card` worse by one check (`59_shape_anchor`) and made five documents page-count refused in
   Google (attempt 3). So "box text into the flow clears these checks" is supported on one document
   and contradicted on six others. **What would overturn the recommendation:** a measurement showing
   that routing an `anchorAt` box to flow text costs a page or a check anywhere in the corpus.
5. **`13_text_colours` mass clause arithmetic was not recomputed per document.** The claim that
   `400_comic_page_speech_bubbles` fails `13` on mass alone rests on the 26 Dec record (quoted in
   the 30 Dec census) plus my own measurement that it has no box-only colour and 89 % of its
   characters in boxes. I did not recompute the per-colour share deltas.
6. **Page count was not checked.** None of the seven is a page-count refusal today, but attempt 3
   shows this construct's lever can create refusals; I did not model which documents have page
   slack.

---

## 5. One-line answer

The seven stamp documents fail because their text is written into an anchored `wps:wsp` text box
(`w:txbxContent`) that Google's importer does not export — one construct, 16 to 246 characters per
document; the other two of the nine are unrelated defects. The docx-visible predicate
**"`word/document.xml` has a `w:txbxContent` with ≥ 1 character"** admits **52 of 244 documents,
all 52 failing and 0 clean**, covers 100 % of the `13_text_colours` failures and 85 % of the
`04_chars_missing` failures, and **no docx-visible predicate separates the nine**.
