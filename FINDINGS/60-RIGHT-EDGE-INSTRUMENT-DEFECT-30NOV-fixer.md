# `60_text_column_right_edge` — root cause

**30 Nov 2026.** Repo `kavopdf/app` @ `git clone --depth 1`, HEAD as cloned. Engine fingerprint
`f4ce54f257d15f1c` on every one of the 206 scored Google records in `benchmarks/gverify/`, so every
store number below is a single-engine measurement.

Nothing was committed, pushed or deleted; no tracked file was modified; no network call was made beyond
the clone. Google was not called: every number here is either read out of the stored Google records or
measured locally with PyMuPDF.

---

## 0. The answer, in three lines

1. **For 36 of the 48 failing documents (10 of the 13 that are one check away from clean): Google cannot
   do it.** The engine names `DejaVuSerif`/`DejaVuSans`; Google has neither, substitutes a face 13 %
   narrower, and drops embedded fonts and `w:spacing` on import. Every positional lever is refuted by
   prior measurement in this repo. **The measurement that proves it is mine: those same 10 documents pass
   this same check in LibreOffice.**
2. **The instrument is also defective, independently and provably.** It reads a column's right edge as the
   *head* of any line whose last run sits ≥ 2 pt away, and charges `width(last word) + gap` of
   underrun — or the same of overrun, on the source side — on a page whose edge has not moved. **Proved
   synthetically: `rs = 380.00`, `rg = 350.56`, FAIL, on a render whose ink ends at 380.00.**
3. **Not an engine defect, and I did not write an engine patch.** The engine construct is real and I name
   it (§4), but five prior measurements in this repo refute every engine-side lever that could place the
   edge, so an engine patch would repeat refuted work.

The instrument fix ships as `60-right-edge.patch`. It flips both false positives to PASS, moves nothing
else I could measure, and leaves the true positives failing.

---

## 1. What the check measures

`verify_google.py:2636-2976`, inside `extra_checks2(src, gd)`.

It compares **two PDFs**: `src` = the original corpus PDF, `gd` = the PDF Google Drive exports after the
engine's `.docx` is imported as a Google Doc. Per page, per **column**:

* **A column** is a cluster of ink runs whose **left** edges agree within 10 pt, holding at least
  `max(3, 5 %)` of the page's mid-band runs (`COL_MIN_LINES = 3`, `COL_MIN_SHARE = 0.05`). Header and
  footer bands (`BAND = 0.06` of page height) are dropped unless a mid-page column continues into them.
* **The column's right edge** is `max(x1)` over that column's runs — the **widest line's right edge**,
  `edge()` at :2802. Its **slack** is the median width of the column's own first words, capped at 40 pt
  (`SLACK_CAP`), i.e. "one word of this column".
* The render's runs are filed under the **source** column of the line they are the same line as, matched
  on normalised text (`render_columns`, :2863) — not bucketed by left edge, because the two sides are
  bucketed independently and a 1 pt move across the 10 pt boundary used to compare one column against
  another.
* **Failure**: a page fails on **overrun** if the render's edge is more than `RIGHT_OVERRUN = 6.0` pt past
  the source's, and on **underrun** if it is more than `RIGHT_UNDERRUN = 8.0` pt short of it — each plus
  the one-word slack. A page-level safety net also fires when ≥ 2 render runs sit more than
  `3 × RIGHT_OVERRUN` past the source's widest ink on the page.
* The result is `(over, under, ok)` with `ok = over == 0 and under == 0`. Any one page failing fails the
  document.

So the check asserts: **for every body column on every page, the render's furthest ink on that column must
land within one word (plus 8 pt) of where the source's furthest ink landed.** It is the only check that
looks at a line's right end; `43_within_10pt_x` compares left edges only and `27_text_off_page` fires only
beyond the paper.

---

## 2. The corpus, from the store (measured)

`benchmarks/gverify/*.json`, 214 records, **206** with `status: ok`, all on engine `f4ce54f257d15f1c`:

| | documents |
|:--|--:|
| fail `60_text_column_right_edge` | **48** (23.3 % of 206) |
| … and nothing else | **5** |
| … exactly with `18_displacement` | **8** |
| … exactly with `47_margins` | **3** |
| **the three shapes above, together** | **16** |

The 5 solo are `302_radiology_report`, `313_power_of_attorney`, `316_contract_with_schedules`,
`321_auditors_report`, `370_offer_letter`. The 8 with `18` are `301_lab_report_panel`,
`335_msds_safety_data_sheet`, `340_bill_of_lading`, `343_air_waybill`, `363_warranty_card`,
`balance-sheet-two-columns-of-figures`, `boq-tender-bill-of-quantities`,
`question-paper-marks-right-margin`. The 3 with `47` are `317_rti_response`, `365_recipe_card`,
`table-of-contents-dot-leaders`.

### 2.1 The measurement that decides it: Google vs LibreOffice, same check, same engine

`benchmarks/gverify-lo/*.json` holds a LibreOffice render of the same `.docx` scored by the same check
catalogue. Cross-tabulated against the Google rows:

| | documents |
|:--|--:|
| fail `60` in **Google only** | **36** |
| fail `60` in **both** Google and LibreOffice | **12** |
| fail `60` in **LibreOffice only** | 3 |
| pass in both | 155 |

And restricted to the 16 prize documents:

| document | Google | LibreOffice | fails `60` in LO? |
|:--|--:|--:|:--|
| `302_radiology_report` | 1 fail | 0 | no |
| `313_power_of_attorney` | 1 | 0 | no |
| `316_contract_with_schedules` | 1 | 0 | no |
| `321_auditors_report` | 1 | 0 | no |
| `370_offer_letter` | 1 | 0 | no |
| `301_lab_report_panel` | 2 | 0 | no |
| `335_msds_safety_data_sheet` | 2 | 0 | no |
| `340_bill_of_lading` | 2 | 0 | no |
| `343_air_waybill` | 2 | 0 | no |
| `363_warranty_card` | 2 | 1 | no |
| `317_rti_response` | 2 | 0 | no |
| **`balance-sheet-two-columns-of-figures`** | 2 | 2 | **yes** |
| **`boq-tender-bill-of-quantities`** | 2 | 2 | **yes** |
| **`question-paper-marks-right-margin`** | 2 | 1 | **yes** |
| `365_recipe_card` | 2 | 2 | **yes** |
| `table-of-contents-dot-leaders` | 2 | 2 | **yes** |

**11 of the 16 render correctly in LibreOffice and only fail in Google.** The 5 that fail in both are
`365_recipe_card`, `table-of-contents-dot-leaders`, and — exactly — the three documents
`tools/p2w-bench/FINDINGS/60-RIGHT-EDGE-SPLITS-10-RENDERER-3-METRIC-EXACT-30NOV-relay.md` independently
identified from the `.docx` font tables as the ones whose faces are **metric-exact** (source
`LiberationSans`/`LiberationSerif`, `.docx` names `Arial`/`Times New Roman`, both of which Google has).
Two measurements taken from different data — that run's font table, my LibreOffice cross-tab — name the
same three documents. That agreement is why I trust the split.

### 2.2 Why the Google-only 36 are a renderer limit, not an engine defect

Every one of the levers that could place a left-aligned body line's right edge has already been measured
and refuted **in Google**, in this repo:

| lever | measured outcome | where |
|:--|:--|:--|
| `w:tab w:val="right"` at the column edge + `<w:tab/>` before the last word | Google emits a `U+200B` span and wraps the last word; the edge **shortens**, `17_matched_runs` 33→18, `26_text_overlap` 0→24 | `FINDINGS/18-RULED-PERROW-MEASURED-GOOGLE-AND-60-RIGHTTAB-REFUTED-29NOV-relay.md` |
| `w:jc="distribute"` + per-line right indent | Google rewrites `distribute` → `both` on import; `both` leaves a one-line paragraph at its natural width | `tools/p2w-bench/FINDINGS/60-P-ASSUMPTION-REFUTED-GOOGLE-NORMALISES-DISTRIBUTE-2310-relay.md` |
| embedded `odttf` faces + `w:embedTrueTypeFonts` | package imports without error, export is **identical to the untouched document** to 0.01 pt | `tools/p2w-bench/FINDINGS/60-RIGHT-EDGE-SPLITS-…-30NOV-relay.md` §2 |
| `<w:spacing>` character tracking | same: export identical to the untouched document | same |
| rename `DejaVu*` → a face Google has | moves the edge, but a width-changing rename is forbidden by `53_embedded_faces` | `FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md` |
| account-level font upload | would work; there is no API for it and it is not a repository change | 30NOV finding §4 |

The arithmetic behind it, from the same 30NOV measurement: the string
`The cerebral parenchyma shows normal grey-white differentiation. No area of restricted diffusion. The ventricular`
measures **495.04 pt** in the source PDF's `DejaVuSerif` at 8.5 pt, and 423.31 pt in Arial metrics, 388.71 pt
in Times metrics, 429.33 pt in Georgia — **no face Google has is within 13 % of it**, so the widest
available substitute still lands 66 pt short and the check charges an underrun on a document that was
rendered as well as Google can render it.

The engine construct is real and worth naming (§4), but the renderer will not honour any correction of it.

### 2.3 The 5 that fail in both renderers

The defect is upstream of the renderer for these. I could not settle which of **engine** or **instrument**
it is, because the corpus PDFs, the engine's `.docx` and the exported renders are not in the repository
(only 125 PDFs ship, none of them corpus documents), so I have nothing to measure them on. See §5.

---

## 3. The instrument defect — proved, and it is the second finding

### 3.1 The mechanism

`page_lines_t` (:2757) splits every MuPDF line at any internal gap of `GUTTER = 2.0` pt and returns one
box per run. `render_columns` (:2863) then files a render run under a source column **only** if

* its text matches a source line's text within 10 pt of left edge, or
* its left edge is within 10 pt of a **column's** left edge.

A run that is the **tail** of a line — the last word of a line whose last gap is a tab, a dot leader, a
right-pinned figure, or any space stretched past 2 pt — satisfies neither. It is **dropped**, and the
column's right edge is read as the **head's** right edge. The charge is then
`width(last word) + gap`, which is not a measurement of the column at all. The same happens on the source
side, which is why the artefact appears with both signs.

### 3.2 The proof: a render whose ink is in exactly the right place, failed

Both PDFs below carry **the same ten lines, the same words, the same left edge (57.00 pt) and the same
right edge (380.00 pt)**. They differ only in that the render sets each line's last word behind a
tab-sized gap instead of letting the source's word spacing carry it there — which is what a renderer does
for a tab, a dot leader or a right-aligned figure, and what the engine's own right-tab patch produced.
Built with hand-written content streams (`Tw` word spacing / `TJ` kerns), scored by the real
`extra_checks2` from `verify_google.py`, no Google:

| pair | source | render | `rs` | `rg` | verdict |
|:--|:--|:--|--:|--:|:--|
| **C1** control | justified to 380 | identical copy | 380.00 | 380.00 | PASS |
| **C2** control | ragged (natural) | identical copy | 332.07 | 332.07 | PASS |
| **P1** | justified to 380 | last word pinned at 380 behind a gap | **380.00** | **350.56** | **FAIL** `under=1` |
| **P2** mirror | last word pinned at 380 | justified to 380 | **295.69** | 380.00 | **FAIL** `over=1` |
| **T1** true positive | justified to 380 | genuinely 40 pt narrower (340) | 380.00 | 340.00 | FAIL `under=1` |
| **T3** true positive | ragged (332.07) | same words at 10.5 pt, so every line ends further right | 332.07 | 361.03 | FAIL `over=1` |

In **P2** the mirror image of P1 is charged: both sides' ink ends at 380.00, the source's edge is read as
295.69 (the pinned lines' heads), and the check reports 84.31 pt of overrun.

**P1 is the single measurement that proves the instrument defect.** The render's ink right edge is
380.00 pt, the source's is 380.00 pt, the difference is 0.00 pt, and the check reports 29.44 pt of
underrun (slack 16.89 pt, tolerance 8 + 16.89 = 24.89 pt). **P2 charges the same 0.00 pt difference as an
overrun.** A page that has not moved cannot be both too narrow and too wide; it is being read as its
lines' heads.

### 3.3 The artefact grows without bound

Holding both edges at 380.00 pt and stretching only the gap before the render's last word
(the head is re-tracked so the line still ends at 380.00):

| gap before the last word (pt) | `rs` | `rg` | verdict |
|--:|--:|--:|:--|
| 3.0 | 380.00 | 357.99 | PASS (22.01 pt charged, inside the 24.89 pt tolerance) |
| 4.0 | 380.00 | 356.99 | PASS |
| 5.0 | 380.00 | 355.99 | PASS |
| 6.0 | 380.00 | 354.99 | **FAIL** `under=1` |
| 8.0 | 380.00 | 352.99 | FAIL |
| 12.0 | 380.00 | 348.99 | FAIL |
| 20.0 | 380.00 | 340.99 | FAIL |
| 30.0 | 380.00 | 330.99 | FAIL |

The column never moves; the verdict does. (Below a 3 pt gap the head itself starts splitting into
per-word runs and a second artefact — extra left-edge clusters — takes over; I did not chase it, and it is
why this table starts at 3.0.)

### 3.4 The same artefact at its most extreme

A render whose word spacing is wide enough that **every** word becomes its own run collapses completely:
the same ten lines, justified to **420.00** pt (genuinely 40 pt wider than the source's 380.00), are read
as `rg = 111.91` — the right edge of the column's first words. It fails, but it reports **both** an
underrun and an overrun on that one column (`(1, 1, False)`): the check has no idea what the column's edge
is. This is not a hypothetical
spacing: a face 13 % narrower than the source's, justified to the same measure, must put 13 % more slack
into the same number of spaces, and that is the direction in which the gaps grow.

### 3.5 Two false negatives, for completeness

| case | construction | verdict |
|:--|:--|:--|
| **FN1** | source body column ends at 340; the render adds a figure **40 pt past the column** on every line, behind a tab-sized gap, on a page whose masthead is already 500 pt wide (so the page-level `far` net cannot fire) | **PASS** — the tail runs are dropped, and `far` is measured against the masthead |
| **FN2** | a two-line page; the render's column is **160 pt wider** than the source's | **PASS** — fewer than `COL_MIN_LINES` lines at one left edge, so no column forms and the page is never judged |

FN1 is the same mechanism as P1 with the opposite sign. FN2 is a documented limitation (a two-line page
cannot tell raggedness from a column edge) that is nevertheless silent about 160 pt.

---

## 4. The engine construct (named, not patched)

`DocxWriter.flowFromBox` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:4445`) starts with
`int rightTw = 0;` and only ever sets a non-zero right indent for **centred** (align 1) and
**right-aligned** (align 2) lines (:4466, :4472, :4478). A **left-aligned or justified** body line
(`p.align == 0`) is emitted with `w:ind w:right="0"` (:4678) inside `w:pgMar w:right="0"` (:2454), so its
text area is the whole 595 pt paper while the source's column ended at ~539 pt. The engine also never
writes `w:jc="both"` — `grep '"both"'` over `DocxWriter.java` returns nothing — so a source line the page
drew flush to the column edge is emitted as a ragged left-aligned paragraph, and no line in the render
reproduces that edge.

That is a genuine defect in the writer, and it is why the edge is unplaced. But §2.2 is the whole reason I
did not patch it: **the two constructs that would express the correction (`w:tabs` right stop, and
`w:jc="both"`/`distribute`) have both been measured in Google and both are discarded there.** An engine
patch would move LibreOffice and leave Google exactly where it is — which is the one thing the charter
forbids (a change that only improves LibreOffice is not a fix).

---

## 5. The decision

| population | documents | where the defect lives | evidence |
|:--|--:|:--|:--|
| fails `60` in Google only | **36** of 48 (10 of the 13 prize) | **Google cannot do it** | pass the same check in LibreOffice (§2.1); no face Google has is within 13 % of the source's (§2.2); embed, `w:spacing`, right tab and `distribute` all refuted in Google |
| fails `60` in both renderers | **12** of 48 (5 of the 16 prize) | **not settled** — instrument is a proven candidate, engine construct is real | §3.2 proves the instrument charges phantom edges; §4 proves the engine never constrains the right edge; nothing in the repo can separate them |
| the instrument itself | all 48 verdicts | **instrument defect, proved** | §3.2, §3.3, §3.4 |

**So: the check is not measuring what it says it measures on the 36 Google-only documents — it is
measuring the renderer's font set — and it is not measuring the column at all on any document whose lines
end in a gap-separated run.** For the 36, the honest verdict is "Google cannot do it", and the check is
reporting a real narrowing that no engine change can remove; loosening the tolerance would make 10
documents pass without making them look more like their originals, which is exactly what the charter
forbids. For the rest, the instrument is wrong and should be fixed.

---

## 6. What the fix changes — `60-right-edge.patch`

One function and one call site, in `tools/p2w-bench/verify_google.py`:

* **`_witness_merge(ls, keys)`** re-joins runs the extractor split inside one line — forward, on the same
  baseline (within 1.5 pt), at most 6 runs — **only while the joined text is a line the other document
  draws as one run.** Merging is anchored on **text**, not geometry.
  That is what keeps it away from the case `GUTTER` was introduced for: Google's export puts a whole
  table row in one line object while the source draws each cell as its own line
  (`341_shipping_manifest`, +66.36 pt of phantom overrun). The concatenation of a row's cells is not a
  line the source has, so a table row is never re-joined.
* **`_witness_page(src_page, gd_page)`** builds both sides' merged run lists, each witnessed by the other.
* **`columns(page, lines=None)`** takes the merged list, so the columns, the edge comparison and the
  `far` net all read one run list instead of three.

### Measured before / after

| case | before | after |
|:--|:--|:--|
| C1 identical justified | PASS | PASS |
| C2 identical ragged | PASS | PASS |
| **P1 false positive (under)** | **FAIL** `(0,1,False)` | **PASS** `(0,0,True)` |
| **P2 false positive (over)** | **FAIL** `(1,0,False)` | **PASS** `(0,0,True)` |
| T1 render 40 pt narrower | FAIL `(0,1,False)` | FAIL `(0,1,False)` |
| T3 render genuinely wider (10.5 pt) | FAIL `(1,0,False)` | FAIL `(1,0,False)` |
| T2 render 40 pt wider, word spacing wide enough to split per word | FAIL `(1,1,False)` | FAIL `(1,1,False)` |
| FN1 figure past the column behind a gap | PASS | PASS (not addressed) |
| FN2 two-line page, 160 pt wider | PASS | PASS (not addressed) |

Regression, run locally:

* `tools/p2w-bench/test_checks.py` against the patched module: **44/44 cases behave as claimed**, the same
  as against the unpatched module. (The suite has no case that names check 60 — `grep -c 60` finds 14
  occurrences, none of them the check id — so it tests that I broke nothing else, not that the fix works.)
* **116 real PDFs from the repository, self-paired: 0 verdicts changed.** (9 more PDFs are deliberately
  corrupt fixtures that PyMuPDF cannot open; both versions raise the same error.) This is a weak test —
  identical documents give the merge nothing to join — and it is stated as weak.
* `git apply --check` on the clean tree: applies.

**What the fix does not do**: it does not make any document look more like its original. It removes a
charge that does not correspond to ink. Whether it moves any of the 48 is unmeasured (§7).

---

## 7. What I did NOT get to

* **The effect of the patch on the 48 real failures is unmeasured.** The corpus PDFs, the engine's `.docx`
  and the exported Google PDFs are not in the repository, so I could not re-score a single real document
  with the patch. The synthetic effect is exact and the real-document effect is **unknown**. This is the
  one number a landing run must take: `gverify.py --collect` on the 5 both-renderer prize documents
  before and after.
* **The mechanism of the 5 both-renderer documents is a hypothesis, not a finding.** Their names all point
  at a right-hand item set at the column edge — a figure column, an amount column, a marks column, dot
  leaders, a recipe card's quantity column — which is exactly the P1/P2 shape. I did not see one page of
  any of them. The discriminating measurement is one exported PDF of
  `balance-sheet-two-columns-of-figures` diffed against its source **line by line on normalised text**
  (as `FINDINGS/60-302-RIGHT-EDGE-IS-A-FONT-METRIC-NOT-A-TAB-29NOV-fixer.md` did for `302`): if the same
  words sit on the same lines and the right edge differs only behind a gap, it is the instrument; if the
  lines hold different words, it is the engine's wrap and the instrument is innocent.
* **The gate was not run.** `regress.py --check` needs a full-corpus re-measure of the engine in the tree;
  the patch does not touch the engine, so it should be inert to it, but that is a claim I did not measure.
* **No Google call was made**, by constraint. Every Google number in this file is quoted from a stored
  record or a prior `FINDINGS/` measurement, and is attributed as such.

---

## 8. Reproducing this

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
pip install pymupdf

# the store census (§2)
python3 - <<'EOF'
import json, glob
recs = {json.load(open(p))['name']: json.load(open(p)) for p in glob.glob('benchmarks/gverify/*.json')}
ok = [d for d in recs.values() if d.get('status') == 'ok']
print(len(ok), sum('60_text_column_right_edge' in (d.get('failed') or []) for d in ok))
EOF

# the instrument proof (§3): build the pairs, score them with the real check
#   /scratch/work/{rawpdf,audit60,run60}.py  — hand-written content streams with Tw/TJ,
#   scored by verify_google.extra_checks2(src, gd)["60_text_column_right_edge"]
```

Artifacts of this run, in `/scratch/work/`: `rawpdf.py` (PDF builder with word spacing),
`audit60.py` (every pair and the sweep), `run60.py` (scores one pair), `vg_dbg.py` (an instrumented
copy of the check that prints `rs/slack/rg`), `fix/verify_google.py` (the patched file), `mkpatch.py`
(the diff generator), `pairs/` (the built PDFs).
