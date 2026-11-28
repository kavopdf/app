# The single-check wins — ranked, and the one to work

**Engine measured: `a05b20eb05fe0fc8` (= repo HEAD, the build `pod-prep.sh` produces).**
All 214 corpus PDFs were converted with that build in this session
(`/scratch/work/p2w/out`, 214 `.docx`, 0 failed). No file in `app/` or `tools/` was modified,
nothing was committed, nothing was deleted.

Two kinds of number appear below and they are labelled every time:

* **STORE** — read from the committed verdicts in `benchmarks/gverify/*.json` and
  `benchmarks/gverify-lo/*.json`, and from `python3 tools/p2w-bench/classpick.py --leverage`.
* **MEASURED** — produced in this sandbox by me (LibreOffice proxy renders of the HEAD `.docx`,
  XML counts in the `.docx`, glyph/advance arithmetic on the source PDFs).

One limitation stated up front, because it bounds every Google claim: **this sandbox has no
cached Google renders.** `benchmarks/gverify/*.json` carries the verdicts (`failed`, `passed`,
`total`, `engine`) but not the exported PDFs, and `grender.py`/`gverify.py` need live Drive
calls to make one. So the Google-side evidence here is (a) the committed store verdicts on
engine `a05b20eb05fe0fc8`, and (b) committed Google round-trip findings in `FINDINGS/`, which I
attribute explicitly, and (c) my own controlled experiments run through LibreOffice, which is a
**proxy** and is labelled as one.

---

## 1. What the checks actually assert

Line numbers are `tools/p2w-bench/verify_google.py` at HEAD.

### 47_margins — `compare()`, lines 4368-4531

Constants (4368-4372):

```python
LM_TOL = 3.0        # the body's left edge may differ by this much, per page
DX_MED_TOL = 2.0    # a line is registered if a render line starts within this
DX_TAIL_SHARE = 0.05  # at most this share of a page's lines may be unregistered
DX_TAIL_MIN = 2       # ... but never fewer than this many
DX_WORST_TOL = 24.0   # ... and no single line may be further out than this
```

Clause (a), the page margin itself (4427-4429):

```python
    for (pi, s_ml, _sn), (_, g_ml, _gn) in zip(page_lefts(src), page_lefts(gd)):
        if s_ml is not None and g_ml is not None and abs(s_ml - g_ml) > LM_TOL:
            margin_bad.append((pi + 1, s_ml, g_ml))
```

Clause (b), the indent structure, judged on the matched run pairs (4479-4509):

```python
    for s_sp, g_sp in pairs:
        if abs(s_sp.get("angle", 0.0)) > 1.0 or abs(g_sp.get("angle", 0.0)) > 1.0:
            continue
        by_page[s_sp["page"]].append(g_sp.get("xink", g_sp["x"]) - s_sp.get("xink", s_sp["x"]))
    for pg, dd in sorted(by_page.items()):
        if len(dd) < DX_MIN_PAIRS:            # DX_MIN_PAIRS = 5
            continue
        out = [v for v in dd if abs(v) > DX_MED_TOL]
        budget = max(DX_TAIL_MIN, int(round(DX_TAIL_SHARE * len(dd))))
        ...
        if len(out) > budget or (len(out) >= 2 and max(abs(v) for v in dd) > DX_WORST_TOL):
            indent_bad.append((pg + 1, len(out), round(max(abs(v) for v in dd), 1)))
```

Verdict and the evidence it publishes (4514-4531):

```python
    c["47_margins"] = (round(worst_med, 1), int(worst_tail),
                       not margin_bad and not indent_bad)
    DETAIL["47_margins"] = {"worst_median_pt": ..., "margin_bad": [...], "indent_bad": [...]}
```

So 47 is **a left-edge check on matched runs**: a page fails if more than
`max(2, 5 %)` of its matched runs start more than 2 pt from where the source's run starts, or if
two runs are more than 24 pt out. It is the one check in this group that already publishes the
pages and distances behind a FAIL, which is why it is cheap to diagnose.

### 59_shape_anchor — `compare()`, lines 2417-2651

```python
    c["59_shape_anchor"] = (anchored + lost + moved + unjudged, anchored, not anchor_bad_pages)
```
with the per-page test just above it (2641-2642):

```python
        if n_judged and (n_out > max(2, -(-n_judged * ANCHOR_BUDGET // 100))
                         or n_out == n_judged or hard_out):
            anchor_bad_pages.append(si)
```

A run is "anchored" when it sits inside a drawn box on both sides; the page fails when the text
has moved inside the same box (or the box moved under static text, `_box_moved`), on more than
`ANCHOR_BUDGET` % of judged runs. This is a **shape/box geometry** question, not an edge one.

### 60_text_column_right_edge — `compare()`, lines 2660-2976

```python
    RIGHT_OVERRUN = 6.0          # 2713
    RIGHT_UNDERRUN = 8.0         # 2714
    ...
            if rg > rs + RIGHT_OVERRUN + slack:      # 2960
                over += 1
                break
            if rg < rs - RIGHT_UNDERRUN - slack:     # 2963
                under += 1
                break
        far = sum(1 for b in page_lines(gd[i]) if b[2] > s_max + 3 * RIGHT_OVERRUN)  # 2971
    c["60_text_column_right_edge"] = (over, under, over == 0 and under == 0)         # 2976
```

`rs`/`rg` are the column's **widest line** right edge on each side; `slack` is one measured word
(`edge()`, 2811-2857: median word width of the column, capped at 40). So 60 asserts the right
edge of every left-edge column is reproduced to within 6 pt (over) / 8 pt (under) plus one word.

### 26_text_overlap — `compare()`, line 6427

```python
    checks["26_text_overlap"] = (s_on_text, on_text,
                                 on_text <= max(s_on_text, 2, len(g_runs) // 50), _p26)
```
Ink-on-ink: the render may not put more overlapping runs on a page than the source already had.

### 32_stroke_lines — `compare()`, line 3183

```python
    c["32_stroke_lines"] = (len(s_rules), len(s_lost), not s_lost)
```
Every rule (stroke segment) the source draws must survive as a rule in the render.

---

## 2. The census — verified against the store

`benchmarks/RANKING.csv` (213 data rows) is the **visual/pixel** ranking: its columns are
`rank, document, signature, problem, share1..share10, median_pt, p90_pt, max_pt, text_recall,
chars_missing, worst_page, pages, colour_share, coloured_px, tone_share, order_share, font_share`.
**It carries no per-check verdicts**, so the single-check list can only come from the gverify
store. I computed it there:

```
scored (status ok)                    206      <- matches the brief
clean (failed == [])                   50      <- matches the brief
fail exactly one check                 31      <- matches the brief
   18_displacement                     19
   60_text_column_right_edge            5
   47_margins                           3
   59_shape_anchor                      2
   32_stroke_lines                      1
   26_text_overlap                      1
one check from clean, not 18           12      (5+3+2+1+1)  <- matches the brief
page_count_refused                      8      (00_page_count owns these, not scored)
```

**The brief's counts are reproduced exactly.** The 31 documents:

| check | documents |
|:--|:--|
| 18_displacement (19) | 10_stamp_as_image, 303_discharge_summary, 306_clinical_protocol_synopsis, 30_mixed_font_sizes_one_baseline_txtpos, 320_balance_sheet_statutory, 341_shipping_manifest, 35_four_typefaces_one_page, 403_crossword_puzzle, 70_magazine_drop_cap_photo_caption, 71_invoice_space_aligned_no_rules, 72_bank_statement_no_rules_right_amounts, 74_balance_sheet_indented_subitems, balance-sheet-two-columns-of-figures, bus-timetable-station-left-times-right, eway-bill, price-list-2col-dense-right-aligned, table-inside-two-column-page, table-with-no-header-row, two-tables-stacked-with-no-gap |
| 60_text_column_right_edge (5) | 302_radiology_report, 313_power_of_attorney, 316_contract_with_schedules, 321_auditors_report, 370_offer_letter |
| 47_margins (3) | 380_runbook_terminal_output, 392_statistical_console_output, table-of-contents-dot-leaders |
| 59_shape_anchor (2) | 48_form_coloured_border_coloured_values, 50_invoice_coloured_total_row |
| 32_stroke_lines (1) | 407_id_card_front_back |
| 26_text_overlap (1) | invoice-line-items-qty-rate-amount |

## 3. What each check is worth (STORE, `classpick.py --leverage`)

Leverage is `Σ 1/len(failed)` over the store — a check that is a document's only failure is worth
1.0 of that document, a check that is one of five is worth 0.2.

```
  check                          worth, in CLEAN documents
  18_displacement                47.1
  60_text_column_right_edge      21.1
  59_shape_anchor                15.6
  04_chars_missing               11.2
  47_margins                      8.9
  00_page_count                   8.0
  45_char_accuracy                6.6
  13_text_colours                 6.2
  26_text_overlap                 5.7
  17_matched_runs                 5.4
  ... (32_stroke_lines 1.4)
```

I also recomputed document counts per check from the store: 18 → 108 documents, 60 → 59,
04 → 54, 59 → 50, 45 → 33, 13 → 32, 17 → 29, 47 → 27, 26 → 19.

## 4. The ranking, with the wall that disqualifies the top two

| rank | check | docs alone | leverage | font-blocked? | cost of the fix | verdict |
|:--|:--|--:|--:|:--|:--|:--|
| — | 18_displacement | 19 | 47.1 | mixed | out of scope by instruction | excluded |
| 1 (nominal) | 60_text_column_right_edge | 5 | 21.1 | **YES — 5 of 5** | a face rename that costs check 53 on every one of them | **reject: net 0** |
| 2 | **47_margins** | **3** | 8.9 | no (2 of 3 are a mono-face artefact; 1 is geometry) | **one map entry + one table entry** | **take** |
| 3 | 59_shape_anchor | 2 | 15.6 | no (both source faces map to metric-identical faces already) | box/run geometry in `PdfToWord` | larger class, dearer |
| 4 | 26_text_overlap | 1 | 5.7 | no (Arial) | overlap predicate | small |
| 5 | 32_stroke_lines | 1 | 1.4 | YES (DejaVuSans) | rule survival | blocked, worth 1.4 |

### Why 60 is the trap, not the win

60 has the second-highest leverage and the second-most single-check documents, so it is the
obvious pick — and it is already measured to be unwinnable. All five of its documents are drawn
in a DejaVu family (MEASURED: `302` DejaVuSerif+Sans+Bold, `313` DejaVuSerif, `316` DejaVuSerif+Sans,
`321` DejaVuSerif, `370` DejaVuSerif+Sans), and Google Docs carries no DejaVu. The committed
Google round trip in `FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md`
(12 documents through Drive on engine `a05b20eb05fe0fc8`) shows what declaring a Google face
does: `313`, `302`, `316`, `321`, `370` all take **60 to PASS and 53 to FAIL**, and five documents
that were clean (`304_package_insert_small_print`, `315_gazette_notification`,
`362_price_list_dense`, `33_sans_nondefault_body`, `340_bill_of_lading`) stop being clean.
Net zero. `FINDINGS/60-JUSTIFY-PIN-REFUTED-IN-GOOGLE-28NOV-fixer.md` had already refuted the
other family of fixes (`w:jc`, `w:ind right`, trailing `<w:br/>`) in Google: the pin bought 3.05
pt of the 60.97 pt needed and cost `18_displacement`.

So the largest nominal single-check win is a renderer limitation, not an engine defect, and the
cheapest real win is one rank down.

---

## 5. Root cause of 47_margins — the mono face is declared, Google has none

### 5.1 The two documents and their faces (MEASURED, from the source PDF and the HEAD `.docx`)

| document | source faces (chars) | what the `.docx` declares | LO verdict (STORE) | Google verdict (STORE) |
|:--|:--|:--|:--|:--|
| 380_runbook_terminal_output | DejaVuSansMono 776, DejaVuSans 151, DejaVuSans-Bold 143 | `w:ascii="DejaVuSansMono"` ×39, `DejaVuSans` ×7 | **42/42 PASS** | **41/42 — 47 only** |
| 392_statistical_console_output | DejaVuSansMono 853, DejaVuSans 89, DejaVuSans-Bold 48 | `w:ascii="DejaVuSansMono"` ×57, `DejaVuSans` ×2 | **42/42 PASS** | **41/42 — 47 only** |

Both are terminal/console captures: their columns are held together by the **monospace grid**.
LibreOffice has DejaVu Sans Mono installed, so the proxy render is exact and both are clean.
Google has no DejaVu of any kind, so the declared face is substituted — and the substitution
is what 47 sees.

### 5.2 The controlled experiment (MEASURED, LibreOffice proxy, one variable changed)

I rewrote **only the font name** in `word/document.xml` (`DejaVuSansMono` → `Arial`, a
proportional face, and → `Courier New`, a metric-identical mono), re-rendered and re-scored with
`verify_google.py --detail`:

| `.docx` variant | 380 result | 380 `47` numbers | 392 result | 392 `47` numbers |
|:--|:--|:--|:--|:--|
| HEAD (`DejaVuSansMono`, face present) | **42/42 PASS** | — | **42/42 PASS** | — |
| `DejaVuSansMono` → `Arial` | 40/42 | **FAIL**, 3 run(s) unregistered, worst **4.4 pt** | 40/42 | **FAIL**, 2 run(s) unregistered, worst **43.3 pt** |
| `DejaVuSansMono` → `Courier New` | 41/42 | **PASS**, 0 unregistered | 41/42 | **PASS**, 0 unregistered |

(The one remaining failure in the Courier New row is `53_embedded_faces` — see 5.4.)

The `Arial` column reproduces the store's Google failure exactly: **47 is the failing check and
nothing else about the page has moved.** The measured reason: with a proportional substitute the
mono lines collapse — 380's log lines go from 328.98 → 249.66 pt, 320.55 → 251.63, 388.58 →
302.63 (MEASURED, span ink extents) — so the run-splitting and the text-matched pairing that 47
judges no longer land on the same run. On 392 one pair is 43.3 pt out, past `DX_WORST_TOL = 24`;
on 380 three runs are out, past the page's `budget = max(DX_TAIL_MIN, 5 % of the page's matched
runs) = 2` — the reported tail is 3, so the page's pair count is at most 59. That is the whole of
`if len(out) > budget or (... > DX_WORST_TOL)` at line 4508.

So the chain is: **`DocxWriter` declares `DejaVuSansMono` → Google has no such face → the
substitute is proportional → the monospace column grid is lost → 47's run pairs break.** The
engine is faithful to the source and the renderer is not — the same shape as the 60/DejaVu wall,
with one crucial difference: for the **mono** family a metric-identical face exists on Google and
is already in the engine's own map, `courier` → `Courier New` (`DocxWriter.BASE14`, line 7605).

### 5.3 Why this one is allowed where the DejaVu-serif rename was not

`SAME_FACE` (`verify_google.py:4566`) forgives a rename only when it is (1) a rename the engine
performs and (2) between **metric-identical** faces. It already carries the exact precedent:

```python
    "liberationmono": "couriernew",
```

DejaVu Sans Mono is 0.6020 em against Courier New's 0.6000 em — **0.33 %**
(`FINDINGS/FONT-MAP-REFUTED-...-28NOV-fixer.md`, §"What this closes, and what it opens", which
measured this itself and recorded it as "a lead, not a fix" precisely because the mono family
"never carries the widest line" and so cannot move check 60. It can move check **47**, which is
what nobody had tried.) That is rule 2 satisfied, unlike `dejavuserif → verdana` (a serif as a
sans, 1.5 % narrow), which is why that one was refused.

### 5.4 The third document, and why it is not part of this change

`table-of-contents-dot-leaders` also fails 47 alone, but its source is `LiberationSerif` and the
`.docx` already declares `Times New Roman` — a metric-identical rename that 53 accepts. Its 47
failure is a genuine geometry defect and a **different root cause**, which I diagnosed but would
not fold into this change: MEASURED on the HEAD render, the title span is drawn at **10.0 pt**
where the source drew it at **10.4 pt** (`halfPointsDown()` truncates 20.8 half-points to 20), so
the title ends at 289.42 instead of 297.91 and the literal `". . . . ."` leader that follows it
starts at **289.60 against the source's 302.90 — 13.3 pt (10.8 pt of ink) early**, which is the
check's reported `20 run(s) unregistered, worst 10.8 pt`. Fixing that means changing the size
rounding, which touches every document and is policed by `34a_span_size_match`. **Do not bundle
it.** It is a separate, dearer change.

---

## 6. The change to test

**File/method/line 1 — the engine:**
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, `static String faceName(String)`
at **line 7534**, via the `BASE14` map declared at **line 7600** (entries at 7603-7611) or a guard
just before its final `return`. Add a DejaVu-mono → `Courier New` route, normalised the way the
existing `stripped` path does it so that all the corpus spellings are caught
(`DejaVuSansMono`, `DejaVu-Sans-Mono`, `DejaVu Sans Mono`, `DejaVu Sans Mono Book`):

```java
// every DejaVu mono spelling the corpus uses -> the metric-identical face Google carries
String norm = f.toLowerCase(Locale.ROOT).replace(" ", "").replace("-", "").replace("_", "");
if (norm.startsWith("dejavusansmono")) return "Courier New";
```

**File/line 2 — the forgiveness the engine's rename needs, and only this one:**
`tools/p2w-bench/verify_google.py`, `SAME_FACE` at **line 4566**, beside
`"liberationmono": "couriernew"`:

```python
    "dejavusansmono": "couriernew",   # 0.6020 vs 0.6000 em, 0.33 % - rule 2 satisfied
```

**Falsifiable prediction (to be measured in Google, not in LibreOffice):**

> After those two changes, **`380_runbook_terminal_output` and `392_statistical_console_output`
> pass `47_margins` in Google and pass `53_embedded_faces`**, taking both to 42/42 and the clean
> count from **50 to 52**; and **every document that passes 47 today (179 of 206) still passes
> it**, in particular the one document in the corpus that is currently clean *and* declares a
> DejaVu mono face, `362_price_list_dense` (42/42), which must stay 42/42.

The regression surface is measurable and small: **15 documents** declare a DejaVu mono family in
the `.docx` at HEAD, 14 of them are scored, and exactly **one** is clean (`362_price_list_dense`)
— MEASURED by grepping `w:ascii="DejaVu…Mono"` in every `out/*.docx` and joining to the store.
The other 13 already fail between 1 and 6 checks each, so the change can only help them; `383_api_docs_page`
would lose one of its six failures.

**Kill criteria — the prediction is false if any of these happen:** `362_price_list_dense` drops
below 42/42; any document gains `53_embedded_faces` (which would mean the rename is not
metric-identical on the real corpus); `47_margins` does not clear on 380 and 392; or a document
gains `60_text_column_right_edge` (Courier New is 0.33 % narrower, so a right edge could move —
in the proxy this did not happen: the Courier New variant of both documents passed every check
except 53).

**Cost:** one map entry, one table entry, and the full-corpus `.docx` re-measure that any `.docx`
change owes (~54 minutes by the estimate in the committed finding). Four Drive calls per document
to confirm the two targets in Google.

---

## 7. If 47 is taken, what is next

* **59_shape_anchor** (2 documents, leverage 15.6) is the larger class and the one to open next:
  both of its single-check documents, `48_form_coloured_border_coloured_values` and
  `50_invoice_coloured_total_row`, are drawn in `Liberation Serif/Sans` and already declare
  `Times New Roman`/`Arial` (MEASURED), so neither is a font artefact — they are genuine
  box-geometry defects in `PdfToWord`/`DocxWriter`, which makes 59 the biggest *honest* target
  outside 18 (50 documents fail it).
* **60** should be recorded as a renderer limitation for its five DejaVu documents, per the
  committed finding, and not worked again.
* **32** (`407_id_card_front_back`) is drawn in `DejaVuSans` and is blocked by the same wall as 60.

---

## 8. Provenance notes

* Store verdicts: `benchmarks/gverify/*.json`, engine field `a05b20eb05fe0fc8` on 213 of 214,
  `a4d8fca469bb` on one. 206 scored, 8 `page_count_refused`. No number here comes from an older
  engine build except where I say so; the two committed `FINDINGS/` documents I quote were both
  measured on `a05b20eb05fe0fc8`, which is HEAD.
* `benchmarks/gverify-lo/*.json` is the LibreOffice store, same engine; I used it to establish
  that 380/392/313/316/321/370 pass 47 (or 60) under a renderer that has DejaVu, and I reproduced
  its 380/392 verdicts locally before changing anything.
* My own proxy renders are in `/scratch/work/probe/out/`; the font-swapped `.docx` are in
  `/scratch/work/probe/`. The only mutation I made to any file was to copies of the `.docx` under
  `/scratch/work/probe/` — `app/` and `tools/` are untouched.
* `classpick.py --leverage` refuses to *recommend* a class ("PENDING FIRST: 33 item(s)…") but
  still prints the table, which is what §3 quotes.
