# 80_gstin_pan_cin_ifsc_table — diagnosis of `regression:80_gstin_pan_cin_ifsc_table`

**Date.** 2026-12-20
**Row.** `pending.py` id `regression:80_gstin_pan_cin_ifsc_table`, `share5 2.01 -> 5.41 (+3.40)`,
"this document was better on 15 Nov - a commit since then made it worse".
**Clone read.** `kavopdf/app` at `89b13b3b9e2c4695ed9291d4bd9bb87fe722365c` (2026-12-20T16:01:46, "beacon state"), full history (`git fetch --unshallow`, 13,419 commits).
**Nothing was converted, no engine was run, nothing was pushed or modified.**

---

## Verdict

**(a) Real damage to the document's own output.**

Not (b): the document's own `word/document.xml` **did change** in both intervals that wrote this
row's score, so it cannot be an instrument/table row.
Not (c): the rise is decided by two independent committed facts — a byte manifest that brackets the
change, and a committed whole-corpus counterfactual that restores the document to its exact 15 Nov
baseline.

**And the 20 Dec provenance finding is wrong about this row.** It files `80_gstin_pan_cin_ifsc_table`
as `INSTRUMENT (table)` ("the row first crossed on a table-only commit"). The commit it points at,
`560986db8`, changed only `RANKING.csv` + `CENSUS.*`, but its own message says it **re-measured on a
new engine** (`33863086` / `a05b20eb`), and the manifest shows this document's bytes were already
different by then. "Touched no engine code" is not "the document's bytes did not change"; for this
row the second is false. See §6.

---

## 1. What the row actually is

`pending.py` builds regression rows from one comparison and nothing else — `share5` (a LibreOffice
pixel measurement) in `benchmarks/RANKING.csv` against `benchmarks/RANKING-BASELINE.csv`, with no
floor:

```
REGRESSION_MIN = 0.0
    b, c = _f(base[name].get("share5")), _f(cur[name].get("share5"))
    if c - b > REGRESSION_MIN:      # strictly greater: unchanged is not a regression
```

Run in this clone, the row prints exactly as the brief quotes it:

```
5. [regression] 80_gstin_pan_cin_ifsc_table
   id: regression:80_gstin_pan_cin_ifsc_table
   attempts: 2 of 5
   share5 2.01 -> 5.41 (+3.40). Restore it to baseline, or prove the rise is the baseline's error.
   this document was better on 15 Nov - a commit since then made it worse
```

*Ordinal note:* in this clone the row is item **5**, not 2. The list's order depends on
`ATTEMPTS.json` state (one `open` row and two regression rows precede it here), so the ordinal is not
stable between runs. The identity is not in doubt: the `id` and the `what` string match the brief
character for character.

---

## 2. The evidence for (a)

### 2.1 The byte manifest: the document's output changed, twice, inside the intervals that wrote the score

`benchmarks/DOCX-HASHES.json` (written by `corpus-changed.py`, sha256 of `word/document.xml`), every
committed snapshot, this document only:

| commit | committed at (UTC) | manifest `at` | hash of `word/document.xml` |
|---|---|---|---|
| `b8431cfd1c` | 2026-11-24T16:44:26 | 2026-11-24T16:40:16 | `d31559146b3f…` |
| `85b8735ffb` | 2026-11-25T02:06:41 | 2026-11-25T01:58:34 | `ba34bb6aa3f3…` |
| `55767c56e8` | 2026-11-25T03:37:12 | 2026-11-25T03:37:02 | `33670415d9d1…` |
| `0ecc1d0920` | 2026-11-29T04:32:26 | 2026-11-29T04:25:21 | `451480340836…` |
| `ac625193c7` | 2026-12-16T05:10:03 | 2026-12-16T05:08:26 | `14f2a3b99c28…` |
| `25fe506b09` | 2026-12-18T06:24:30 | 2026-12-18T06:22:17 | `14f2a3b99c28…` |
| `a22c9afe32` | 2026-12-18T18:45:53 | 2026-12-18T18:45:24 | `14f2a3b99c28…` |
| `f8e22bf28e` | 2026-12-19T02:38:17 | 2026-12-19T02:33:58 | `14f2a3b99c28…` |
| `25277d3400` | 2026-12-19T07:10:03 | 2026-12-19T07:09:56 | `14f2a3b99c28…` |
| `1c09c4ea8f` | 2026-12-19T08:03:28 | 2026-12-19T08:00:01 | `14f2a3b99c28…` |
| `581b0cb300` | 2026-12-19T18:21:33 | 2026-12-19T17:38:14 | `14f2a3b99c28…` |
| `2cdad2d064` | 2026-12-20T07:43:35 | 2026-12-20T07:33:57 | `14f2a3b99c28…` |
| `6179d975b2` | 2026-12-20T08:22:02 | 2026-12-20T08:05:08 | `14f2a3b99c28…` |

Two changes, both inside the manifest's hole (29 Nov → 16 Dec) or just before it:

* `33670415d9d1` (25 Nov 03:37) → `451480340836` (29 Nov 04:25): the document's output changed in the
  window that contains the 27 Nov engine commits and the crossing (§2.2).
* `451480340836` (29 Nov) → `14f2a3b99c28` (16 Dec 05:08): the document's output changed again, in the
  window that contains the commit that wrote the current 5.41 (§2.2).

Full hash: `14f2a3b99c28c8cbd017819e4c90195647bbbcfd88c10fff9f05d253752d8c2d`.

### 2.2 The score's own history, revision by revision

`benchmarks/RANKING.csv` has 104 committed revisions; this document's row, every time it moved:

| commit | committed at (UTC) | share5 | share1 | share10 | signature | what the commit was |
|---|---|---|---|---|---|---|
| `af0f0de1d1` | 2026-11-15T18:19:21 | **2.01** | 14.89 | 1.36 | displacement | "benchmarks: instrument corrected, text axis added, pipeline documented" — the 15 Nov baseline (the next revision, `326c531032`, re-signs it `mixed`, which is what `RANKING-BASELINE.csv` carries: `mixed, content-partly-lost, 14.89, 7.45, 4.31, 2.01, 1.36`) |
| `560986db89` | 2026-11-27T20:44:10 | **6.45** | 35.06 | 1.45 | displacement | "corpus: re-measure all 213 documents on engine 33863086 (a05b20eb)" |
| `cc0e28669a` | 2026-12-08T13:18:20 | **5.41** | 22.71 | 1.45 | displacement | "engine: a cell fills its row only when the shortfall is Google's…" (`MAX_FILL_TW` introduced) |
| `a461ea39ec` | 2026-12-11T09:26:28 | **9.2** | 32.31 | 1.36 | displacement | "engine: a table page pays its own Google growth out of its own cell gaps" |
| `5093a3f7c1` | 2026-12-12T05:53:19 | **5.41** | 36.39 | 1.45 | displacement | "page-count: a page that carries right-to-left text pays its Google excess…" |
| `50b05f4639` | 2026-12-20T04:39:54 | 5.41 | 36.39 | 1.45 | displacement | unchanged to HEAD |

So the rise is not one step. It crossed on **27 Nov** (+4.44), was reduced on 8 Dec, worsened on
11 Dec, and has held at 5.41 since 12 Dec. Every one of those five writes is an **engine** commit
except the first, which is the first complete measurement on an engine that had already landed.

**The engine behind the crossing, named by the crossing commit itself.** `560986db8` touched only
`RANKING.csv`, `CENSUS.csv`, `CENSUS.md` — and its message says why:

> "The gate has refused every commit since 33863086 landed, because RANKING.csv was measured on
> d28ca751 and the tree is a05b20eb: 'an unmeasured change is not a pass'."

`338630864` (2026-11-27T11:57:28) is *"engine: a single-line cell is written at its row's height,
because Google lays the cell"*, and it is an ancestor of the crossing commit
(`git merge-base --is-ancestor 8fb4f503 560986db89` → true; `8fb4f503` is the earlier 27 Nov rung,
*"pitch-bound rows declared 10 twips under"*). This is the same commit the repo blames elsewhere —
`cc0e28669`'s message: *"Blame bisected to engine 338630864 ('a single-line cell is written at its
row's height, because Google lays the cell'), which raises w:before to rowHeight - box…"*. `pending.py`
records the same bisect: *"Exactly one engine commit raised share5 on the documents at the top of this
list - 8fb4f503 (27 Nov)"*.

A commit that rewrites how a **single-line table cell** is written changes the bytes of a document
that is a 20-row, 5-table, 80-cell table (`benchmarks/DISP-TABLE.csv`, `benchmarks/CENSUS.csv`). That
is exactly what the manifest shows happened in that window.

### 2.3 The counterfactual, measured on the whole corpus and committed

`tools/p2w-bench/ATTEMPTS.json`, key `regression:80_gstin_pan_cin_ifsc_table`, verbatim:

> "attempt 1 of 5 (cell fill retired): MAX_FILL_TW 48 -> 0. WHOLE CORPUS, 244 converted / 243 scored:
> 29 documents moved, 23 BETTER / 6 WORSE. **This document 5.41 -> 2.01, its exact 15 Nov baseline, so
> the row's own defect IS the fill.** REFUSED by regress.py --check on itr-computation-with-slab-table
> 17.08 -> 31.23 (also 600_reviewed_invoice 49.97 -> 52.77, salary-slip-corporate 2.38 -> 4.04,
> marksheet-subject-left-marks-right 16.80 -> 18.42, payslip-label-left-amount-right 4.44 -> 5.59,
> gst-invoice-3line-items 1.12 -> 1.42). Patch kept on branch fixer/fill-retired-08dec."

That is a committed measurement on the whole corpus, on the engine in the tree, that removes a
construct from this document's own output and lands the score on 2.01 to the hundredth — the exact
baseline. A table re-write cannot do that; only the document's own bytes can.

The same record shows why the obvious fix was not kept: it makes six other documents worse and
`regress.py --check` refuses it (OWNERSHIP §4d: "A change that makes any document worse on any check,
on either renderer, is reverted in the run that made it"). The second attempt recorded on this row
(`last_attempt` 2026-12-20T11:11Z, `attempts: 2`) is marked `reverted` with the reason
"ATTEMPT 1 - REFUTED AS THE SAME LEVER…" — the reason string is truncated in the committed file at
"Built the shipped bytes with", so what attempt 2 actually measured is **not stated** in the record.

### 2.4 What the damage looks like in Google

The Google verdict has **61 committed revisions**; read from git, not from the store:

| committed at (UTC) | commit | passed | failed |
|---|---|---|---|
| 2026-11-19T20:21:56 | `c268351aa` | 35/42 | 04, 17, 18, **32**, 44, 45, 59 |
| 2026-11-23T22:17:11 | `2e2ae7aca` | **36/42** | 04, 17, 18, 44, 45, 59 |
| 2026-11-26T05:33:50 | `fcde40cbf` | **36/42** | 04, 17, 18, 44, 45, 59 |
| 2026-11-27T05:21:07 | `8823b213f` | 36/42 | 04, 17, 18, 44, 45, 59 |
| 2026-11-27T15:14:10 | `26ee0add9` | **35/42** | 04, 17, 18, **23**, 44, 45, 59 |
| 2026-11-29T04:25:26 | `5b3967c19` | 36/42 | 04, 17, 18, 44, 45, 59 |
| 2026-12-01T04:04:43 → 2026-12-07T03:34:20 | `7e998865f` … `4ed14b2e5` | 35/42 | 04, 17, 18, **23**, 44, 45, 59 |
| 2026-12-07T16:28 → 2026-12-11T07:56 | 15 commits (`73b1a63be` … `052410a82`) | `page_count_refused` | — (the .docx rendered 2 Google pages; `c33ccedc2` inside this stretch scored 34/42, failing `01_page_count` too) |
| 2026-12-11T09:26:28 → 2026-12-20T06:59:07 | `a461ea39e` … `7bab65e76` | 35/42 | 04, 17, 18, **23**, 44, 45, 59 |

Three facts, each a number:

1. **The document has never been better than 36/42 on Google in the whole committed store.**
   Six of today's seven failures were already failing on 19 Nov, before the crossing.
2. **The only check it has lost since the pre-rung verdict is `23_line_pitch`** (36/42 on 26 Nov,
   `fcde40cbf`, engine `a4d8fca469bba636` → 35/42 on 27 Nov, `26ee0add9`, engine `a05b20eb05fe0fc8`).
   That is why the row is still a `regression` row rather than a `regression-proxy` one: `pending.py`
   demotes a row that "has lost no Google check since the rung".
3. `23_line_pitch` **flaps**: it passes again on 29 Nov (`5b3967c19`, engine `f4ce54f257d15f1c`) and
   has failed continuously since 1 Dec. A marginal check, not a step change.

The current record, verbatim from `benchmarks/gverify/80_gstin_pan_cin_ifsc_table.json`:

```
"passed": 35, "total": 42, "engine": "a252139c6eb989ca",
"docxml": "14f2a3b99c28c8cbd017819e4c90195647bbbcfd88c10fff9f05d253752d8c2d",
"restamped_from": "76ea28c21e01ef34",
"restamp_proof": "grestamp.py: every zip entry of this document's .docx is identical between
                  76ea28c21e01ef34 and a252139c6eb989ca, so the render this verdict was taken on is
                  the render the tree makes"
```

Its `docxml` equals the manifest's value at `at` 2026-12-20T08:05:08 (§2.1), so the 35/42 is a verdict
on the bytes the tree emits now. `gverify._record_current` cannot confirm this in a fresh clone — it
returns `False` here only because `_docxml_sha()` has no built `out/*.docx` to hash (`None`) — so the
byte proof is the record's own `restamp_proof` plus the manifest, not a re-derivation.

The LibreOffice row **is** current on the tree engine: `gverify._engine_now()` in this clone returns
`52aee07e3fb0f26f`, which is the LO record's `engine`, and `_record_current` returns `True` for it
(the record carries no `docxml`, so engine equality is the test). It reads **41/42, failing only
`18_displacement`**.

---

## 3. The seven failing checks: what each measures, and the number it reported

Definitions are in `tools/p2w-bench/verify_google.py`, not `gverify.py`: `gverify.collect()` shells out
to `verify_google.py` and stores only `passed`/`total`/`failed` plus the `18_displacement` detail
(`gverify.py:788`). **The Google-side number for six of these seven is therefore not in the committed
record at all** — the record's `"checks": "410325-1797582387"` is a fingerprint of the *check code*
(a size-mtime stamp, per `_checks_now`'s own docstring), not a set of values. Where a number is not in
the record I say so, and give the committed number for the same document from the LibreOffice store
(`benchmarks/gverify-lo/80_gstin_pan_cin_ifsc_table.json`, current on the tree engine) instead.

| # | check | what it measures (verify_google.py) | Google number, committed record | LibreOffice number (same .docx) |
|---|---|---|---|---|
| 1 | `04_chars_missing` | Character **multiset** deficit: source-PDF characters minus Google-export characters, zero tolerance — `checks["04_chars_missing"] = (0, sum(chars_missing.values()), not chars_missing)` (line 5287). A word boundary is the extractor's, a character is the document's. | **not stored** — only the verdict (failed) | `0 → 0`, **pass** |
| 2 | `17_matched_runs` | Source text runs vs runs matched in the render; passes at ≥ ceil(90 %) — `(len(s_runs), matched, matched >= -(-len(s_runs)*9//10))` (line 6302). | **not stored** (the `runs_matched: 60` in the record is `18_displacement`'s population, not this check's) | `73 → 68`, **pass** (93.2 %) |
| 3 | `18_displacement` | Per-page displacement of upright runs in reading space, tolerance `clamp(0.35·size, 1.5, 4.5)` pt; a page fails when `n_out > max(2, ceil(0.05·n))`, or every run is out, or one run is > 2× its tolerance out (the absorbed `19_worst_dy` tail clause) — `(0, len(bad_pages), not bad_pages, {...})` (line 6452). | **`bad_pages [0]` → render 1** (page 1 fails); `n_out 57` of `runs 60`, `budget 3`, `worst_pt 260.6`, `worst_over_tolerance 106.37`, `every_run_out false`, `med_dy +31.3`, `med_dx −0.9`, `runs_matched 60`; worst runs: `CIN +260.6`, `PAN +259.8`, `Address +259.8`, `GSTIN +165.15`, `IFSC +165.15` pt | `0 → 1` bad page; `n_out 5`, `budget 4`, `worst_pt 3.81`, `worst_over_tolerance 1.21`; the five out runs are the row numbers `1.`–`5.` at 3.31–3.81 pt |
| 4 | `23_line_pitch` | Median consecutive **baseline gap** down one column, paired by text between source and render; passes when the median per-pair difference is ≤ 1.0 pt, and reports `unmeasured` + pass below 5 pairs — `(s_p, g_p, _p23_ok)` (line 6620). | **not stored** — only the verdict (failed) | `14.0 → 15.5`, **pass** (the verdict is the median of per-pair differences, not the difference of the two medians, so a 1.5 pt gap between the reported pair can still pass) |
| 5 | `44_header_footer` | Repeating header/footer **band** lines (y < 0.10 H or > 0.90 H): how many made a claim, how many were honoured; a line must still be on its page and in the band, or within 2× `18_displacement`'s per-run tolerance — `(len(claim), len(claim)-len(unmet), not lost and not dropped)` (line 4368). | **not stored** — only the verdict (failed) | `4 → 4`, **pass** |
| 6 | `45_char_accuracy` | NFKC-canonicalised **glyph multiset** overlap over `max(len(src), len(render))`, ≥ 97 %; the sequence ratio is printed but never decides — `(100, ratio, ratio >= 97)` (line 4460). | **not stored** — only the verdict (failed) | `100 → 100`, **pass** |
| 7 | `59_shape_anchor` | Text-vs-outline relation: for runs inside the same rectangle on both sides, the offset of the ink from the box centre, tolerance 3.0 pt, width tolerance 1.5 pt, budget 5 % of judged runs per page; reports `(anchored+lost+moved+unjudged, anchored)` — so the pair includes runs it could not judge and is **not** a failure count — `(…, not anchor_bad_pages)` (line 2714). | **not stored** — only the verdict (failed) | `65 → 55`, **pass** |

One committed number that is *not* the check's own but names the same fault, from
`benchmarks/DISP-TABLE.csv` (census committed 2026-11-25T02:32, `8592a492a`):

```
document,google_fail_18,google_worst_dy_pt,google_med_dy_pt,google_bad_pages,src_pages,docx_table_rows,declared_row_pt,spacer_paragraphs,unspent_spacer,libreoffice_worst_dy_pt,lo_per_row_growth_pt,google_per_row_growth_pt,attribution
80_gstin_pan_cin_ifsc_table,True,237.1,-34.6,1,1,20,14.0,5,5,2.55,0.13,11.86,table-row
```

**20 rows × 11.86 pt of Google-only growth = 237.2 pt**, against a `google_worst_dy_pt` of 237.1 and a
LibreOffice growth of 0.13 pt/row. That is the mechanism in one line: this document is a 20-row table
declared at 14.0 pt per row, and Google grows every row by about one 1.18 em line box while
LibreOffice grows it by nothing. (Caveat: this census is dated 25 Nov, i.e. before the 27 Nov cell
commits; the 18 Dec record's `worst_dy` is 260.6, so the growth has moved since. The per-row figure
for the engine in the tree is not in the committed record.)

---

## 4. The smallest general engine change that would plausibly clear the most of these checks

The engine already contains the arm this needs, and it is one conjunct short of reaching this
document. `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:10417`:

```java
if (ctx.autoPage && rowParts <= 1 && cellSz > 0f && cellBoxTw > 0
        && vspan <= 1 && !cell.isEmpty()) {
    int googleBoxTw = (int) Math.max(1L,
            Math.round(GOOGLE_LINE_EM * cellSz * TWIPS_PER_PT));
    if (googleBoxTw > cellBoxTw && googleBoxTw <= rowLineTw
            && cellBeforeTw + googleBoxTw > rowHeightTw) {
        int shift = Math.round(LINE_BASE * (googleBoxTw - cellBoxTw));
        int roomTw = Math.max(0, rowHeightTw - googleBoxTw);
        cellBeforeTw = Math.max(0, Math.min(cellBeforeTw - shift, roomTw));
        cellBoxTw = googleBoxTw;
    }
}
```

**The change: delete `ctx.autoPage &&`.** Keep the other three bounds (`rowParts <= 1`,
`googleBoxTw <= rowLineTw`, `before + googleBoxTw > rowHeightTw`). It is general — no document is
named, no class is special-cased — and it is one conjunct.

Why this one and not the fill:

* The engine writes every single-line cell's box as a hairline (0.069 em) under `lineRule="exact"`.
  Google does not honour `exact`; it lays `w:before` **plus its own 1.18 em box** (`GOOGLE_LINE_EM`).
  The arm declares the box *as Google's box* and takes the difference out of `w:before`, so
  `before + LINE_BASE·box` — the LibreOffice baseline — does not move, and `spacingTw()` charges the
  table by `w:trHeight`, so the engine's own page height does not move either. Nothing new is
  emitted: the same `w:spacing` carries a larger `w:line` and a smaller `w:before`.
* The arithmetic is consistent with this document's measurement: 1.18 em of 9–10 pt type is 10.6–11.8
  pt, and the census measures 11.86 pt of growth per row against a 0.069 em hairline.
* Its one scope that does not belong is `ctx.autoPage` — "only a page the writer already re-lays
  because its own height plus the excess Google lays crosses the sheet". This document **does not
  cross the sheet** (1 source page, 1 Google page, no refusal), so the arm cannot reach it, and the
  20 rows grow anyway. That is the defect the scope leaves open: growth is a property of Google's cell
  box, not of whether the page overruns.
* **The obvious alternative is already refuted by measurement.** Retiring the fill (`MAX_FILL_TW 48 →
  0`) does clear this row — back to exactly 2.01 — and is refused by `regress.py --check` on six
  documents (§2.3). Re-proposing it would spend an attempt on a lever the record already closed.

Expected reach, stated as an expectation and not a result: the growth is the single cause of
`18_displacement` (57 of 60 runs out, worst 260.6 pt down the table), of `23_line_pitch` (14.0 pt
source pitch against a Google pitch inflated by a row's worth of growth), and it plausibly drives
`17_matched_runs` (pieces no longer where they are looked for), `44_header_footer` (band lines pushed
out of the 0.10/0.90 band), `59_shape_anchor` (runs moved inside their own boxes) and `04`/`45` (the
last rows pushed past the sheet's ink area, so the export loses characters). That is up to six of the
seven; **which of them actually move is what the measurement below decides, not this paragraph.**

### The measurement that would prove it

Nothing below is in the committed data; this is the run that would put it there.

1. **Which documents change bytes.** Convert the full corpus (244) with `pod-prep.sh`, then
   `python3 tools/p2w-bench/corpus-changed.py --record` and read the changed list. The blast radius is
   *bounded* by committed data: the only per-row-growth census in the repo
   (`benchmarks/DISP-TABLE.csv`, 213 documents) measures **87 documents with a positive Google
   per-row growth, 75 of them attributed `table-row`**, so no document outside that set can be
   reached by this arm. The 15 largest are `64_newspaper_uneven_columns_ad_boxes` (28.75 pt/row),
   `374_org_chart` (18.30), `56_table_indented_from_margin` (15.96), `one-page-rotated-180-degrees`
   (15.52), **`80_gstin_pan_cin_ifsc_table` (11.86)**, `600_reviewed_invoice_with_annotations`
   (11.45), `academic-paper-ieee-2col-abstract` (10.08), `360_restaurant_menu` (9.16),
   `table-across-page-break-repeated-header` (8.98), `77_arabic_rtl_document` (7.26),
   `very-long-single-column-table` (6.63), `landscape-page-inside-portrait-document` (6.06),
   `purchase-order` (5.11), `form16-part-b` (5.00), `marksheet-university-consolidated` (5.00). The
   count is a bound, not an answer, and the census predates the 27 Nov cell commits.
2. **The regression leg, which must come first.** Full-corpus LibreOffice: 244 converted / 243 scored
   (`rank.py`), then `python3 tools/p2w-bench/regress.py --check` must print PASS and
   `regress.py --stamp --only docx`. Any document worse on any check, on either renderer, reverts the
   change in the same run (OWNERSHIP §4d). Known risk, from the arm's own 15 Dec measurement: four
   documents deepened pixel debt by 0.01–0.53 pt where the clamp to the row's pitch binds
   (`314_tender_rfp_boq`, `403_crossword_puzzle`, `gst-invoice-3line-items`,
   `payslip-label-left-amount-right`). A widened arm may cost more small movements than that.
3. **Google renders.** One Drive round trip (upload the `.docx`, export the PDF) per document whose
   bytes changed — `gverify.collect()` per document. So the number of Google renders equals the length
   of the changed list: **at most 87 by the census above**, and ~106 if it behaves like the closest
   committed analogue, `21aa6c2e2` (15 Dec), which *"MEASURED 15 Dec, full corpus, both renderers…
   0 NEW refusals over all 106 changed documents (105 measured through Drive today, 1 re-measured
   after an upload retry); the other 138 .docx are byte-identical"*. At the ~4 Drive calls/document
   the OWNERSHIP note uses, 87 documents is ~350 calls; 106 is ~450.
4. **This document, before and after, in numbers that can fail.** The falsifier is measured on its own
   export: `18_displacement`'s `worst_dy` (260.6 pt) and `n_out` (57 of 60) must fall, `23_line_pitch`
   must pass at a ~14.0 pt pitch, and the 35/42 must rise. If the per-row growth on this document does
   not fall after the change, the mechanism in §4 is wrong and the arm is not the lever — that is the
   measurement that refutes it, and it costs one Drive round trip.

---

## 5. Limits — what is not in the committed record

* **No manifest snapshot isolates 27 Nov or 12 Dec.** The hashes bracket the change (25 Nov 03:37 →
  29 Nov 04:25; 29 Nov → 16 Dec 05:08), so *that* the bytes changed is proved and *when exactly* is
  not.
* **No pre-15-Nov byte record exists at all**, so "did this document's bytes change since 15 Nov" is
  not answerable for any row; what is answerable, and what §2 uses, is the interval that wrote the
  score.
* **The Google-side number for six of the seven checks is not stored.** Only `18_displacement` carries
  its detail. Any claim about *how far* `23_line_pitch`, `17`, `44`, `45`, `59` or `04` missed on
  Google would be invented; the LibreOffice numbers in §3 are the committed numbers for the same
  document, not Google's.
* **Attempt 2 on this row is unreadable**: its `reason` is truncated mid-sentence in `ATTEMPTS.json`
  ("…Built the shipped bytes with"), so what was tried at 2026-12-20T11:11Z is not stated.
* **`DISP-TABLE.csv` is dated 25 Nov** and carries no engine stamp, so its 11.86 pt/row is the
  pre-27-Nov figure; the current engine's per-row growth for this document is not recorded.
* **`RANKING.csv` has 104 committed revisions, the first (`7d784d1586`, 15 Nov 15:57) predating the
  `share5` column** — the five movements in §2.2 are all of them, but a movement written into a
  side-table (`RANKING-25NOV.csv`, `RANKING-ARMC-02DEC.csv`, …) and never carried into `RANKING.csv`
  would not appear here.

---

## 6. Corrections to `FINDINGS/PENDING-REGRESSION-PROVENANCE-…-20DEC-agent.md`

That finding files this row as **`INSTRUMENT (table)`** — "the row first crossed on a commit that
touched no engine code at all". Two of its steps do not hold for this document:

1. **The byte test is not "not recorded".** The finding's table (§6, row 59) reads
  `not recorded | INSTRUMENT (table)` for this document. The manifest does bracket the interval, and
  the hashes at the two ends **differ** (`33670415d9d1` at 25 Nov vs `451480340836` at 29 Nov;
   `451480340836` at 29 Nov vs `14f2a3b99c28` at 16 Dec). "Two different snapshots bracket the
   interval" is the finding's own condition for a decidable row — and here it decides *against*
   instrument.
2. **A table-only commit is not a document-neutral commit when it re-measures a new engine.**
  `560986db8` changed only `RANKING.csv`/`CENSUS.*`, but it published the first complete measurement
  on engine `a05b20eb`, i.e. on documents whose bytes were new. The finding's §4 also lists this
  document among the 11 with "no pre-rung verdict to compare with"; the store holds one —
  `git show 2e2ae7aca:benchmarks/gverify/80_gstin_pan_cin_ifsc_table.json` is **36/42**, failing
  `04, 17, 18, 44, 45, 59`, and `fcde40cbf` (26 Nov) reads the same. The document has lost exactly one
  Google check, `23_line_pitch`, and that is why the row is still work rather than a proxy row.

What the finding gets right and this diagnosis relies on: the 15 Nov baseline was never accompanied by
a committed byte record, and the 29 Nov → 16 Dec hole is 17 days wide.

---

## 7. One line

This is not a table row about a document that never moved: the engine's own table-cell constructs
(`338630864` on 27 Nov, the `MAX_FILL_TW` fill on 8 Dec, the cell-gap and RTL arms on 11–12 Dec) moved
this document's `word/document.xml` twice inside the intervals that wrote 2.01 → 6.45 → 5.41, a
committed whole-corpus counterfactual returns it to exactly 2.01, and the only Google check it has
lost since the rung is `23_line_pitch` (36/42 → 35/42) — a 20-row table whose rows Google grows
11.86 pt each against LibreOffice's 0.13.
