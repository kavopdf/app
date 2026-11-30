# `18_displacement` — technical brief

**30 Nov 2026 · read-only investigation.** Repository `kavopdf/app` @ `aeb01e056fded12bf18b532d3f5af1a7d71c8335`
(2026-11-30 06:46 UTC), cloned to `/scratch/work/CS`. Nothing under `app/` was modified, no build was run, no
`gverify`/Google Drive call was made, nothing was committed or pushed, nothing was deleted. The only write is
this file.

Two FINDINGS trees exist and both are cited below by full path:
`FINDINGS/` (repo root) and `tools/p2w-bench/FINDINGS/`. Same for the patch stores: `patches/` (repo root) and
`tools/p2w-bench/PATCHES/`.

---

## 0. The five answers

| # | question | answer |
|:--|:--|:--|
| 1 | what it compares | Google-rendered run origin y against source-PDF run origin y, per upright run, in reading space; tolerance `clamp(0.35·size, 1.5, 4.5)` pt, judged per page — `tools/p2w-bench/verify_google.py:6082`, `:6071-6072`, `:6101-6103` |
| 2 | measured mechanism | Google drops `w:before` on the first paragraph after a page break and delivers ~22 % of an exact `w:line` on an empty spacer; recorded law `shift = 0.961·gap − 0.58 pt, r = 0.975` over **332 continuation pages**, one-signed **upward** (our text renders *above* the source y) — `tools/p2w-bench/FINDINGS/DOCS-ROOT-CAUSES-24NOV.md:602-609`; **later refuted as a correctable law** (§2.4) |
| 3 | engine code | `DocxWriter.spacing(...)` `DocxWriter.java:155-160` writes every `w:before` + exact `w:line`; the empty spacer is `DocxWriter.table(...)` `:6186-6198` (`w:sz w:val="2"`) |
| 4 | existing patch | `tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` — measured in Google 30 Nov: 303 46/47→47/47, 342 46/47→47/47, 314 unchanged; **not landed** (129 documents need a restamp) |
| 5 | smallest change | declare a ruled row one rule-charge (15 tw = 0.75 pt) short of the page's pitch, only where no table follows on the page; **303_discharge_summary** and **342_packing_list** become CLEAN (measured) |

---

## 1. What `18_displacement` actually compares

The check lives in `tools/p2w-bench/verify_google.py`, in the block opened at **`:6009`**
(`# ---- 18: the displacement standard`). It is not a median and not a document-wide budget; it is a
**per-page budget over every matched upright run**.

**The population** (`:6068-6069`) is every source run whose baseline is upright — slanted/curved runs are
excluded because on them `dy` is not a displacement:

```python
flat = {(r["page"], r["ry"], r["text"]) for r in s_runs
        if abs(math.sin(math.radians(r["angle"]))) <= 0.02}
```

**The comparison** (`:6082-6083`):

```python
ds = [(g["roy"] - r["roy"], r["size"]) for r, g in pairs
      if r["page"] == pg and (r["page"], r["ry"], r["text"]) in flat]
```

`roy` is the run **origin** (the baseline's y), projected into reading space — defined at **`:299`**:
`"roy": round(rproj(ox, oy, fr)[1], 2)`, with `rproj` at `:184-188`. So

> **dy = Google baseline y − source-PDF baseline y**, in points, on the page's reading axis.

Because the reading frame's y grows *down* the sheet, **positive dy = the built line sits lower than the
source drew it; negative dy = it sits higher.** The file records this itself at `:6112-6121` ("18 MEASURES THE
BASELINE, NOT THE INK TOP … Until 27 Nov it used `ry`, the bbox top, and dy was baseline difference PLUS
ascent difference"), and `FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md:260` states it as
"`dy = render baseline − source baseline`; positive = built line sits lower".

**The tolerance, in points** (`:6071-6072`):

```python
def _tol(size):
    return min(max(0.35 * size, 1.5), 4.5)
```

i.e. **0.35 em clamped to [1.5, 4.5] pt** — 2.80 pt at 8 pt type, 3.50 at 10, 3.67 at 10.5, 4.20 at 12
(`FINDINGS/18-displacement-DOMINANT-SUBCAUSE-27NOV-agent.md:52-55`).

**The verdict** (`:6096`, `:6101-6103`, `TAIL_FACTOR = 2.0` at `:6077`):

```python
n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
if (n_out > max(2, -(-len(ds) * 5 // 100)) or n_out == len(ds)
        or worst_here > TAIL_FACTOR):
    bad_pages.append(pg)
```

Three ways a page is displaced: more than 5 % of its runs out (with a 2-run grace), *every* run out (the page
moved as a block), or one run more than twice its own tolerance out (the tail clause that absorbed the
retired `19_worst_dy`). Result emitted at `:6126-6129` as
`checks["18_displacement"] = (0, len(bad_pages), not bad_pages, {med_dy, worst_dy, med_dx, bad_pages, runs_matched})`.

Consequence that matters for everything below: **a rigid page shift is exactly what the budget clause
punishes**, and a displacement smaller than the tolerance is invisible.

**Current state at HEAD**, computed from the committed store `benchmarks/gverify/*.json` (206 scored rows,
all engine `f4ce54f257d15f1c`): **111 documents fail `18_displacement`; 26 fail it alone.** 25 of the 26
solos have `bad_pages: [0]` (single page); only `landscape-page-inside-portrait-document` has `bad_pages: [1]`.

---

## 2. The measured mechanism

### 2.1 The recorded law

`tools/p2w-bench/FINDINGS/DOCS-ROOT-CAUSES-24NOV.md:602-609` is the origin of the claim quoted in the brief,
and it is the only file that records the sample size and the control:

> "Fitting `dy = a + b·y` gives a residual sd of **0.37 pt** on the **332 continuation pages** — **a constant
> translation, not scatter and not a ramp.**
> **On the 332 continuation pages: `shift = 0.961 x gap - 0.58 pt`, r = 0.975, median ratio 0.96.** The
> cleanest control is inside one file: `412_page_labels_roman` writes `w:before="1227"` (61.4 pt) on the first
> paragraph of every page. **Page 0 reads +2.3 pt - honoured. Pages 1 to 4 read -58.8 pt - dropped.** Same
> value, same file; the only difference is that the paragraph follows a page break. `416_many_tiny_pages`:
> 89.5 pt becomes -85.6 pt on 299 of 300 pages."

The same file, `:616-618`, gives the second construct:

> "**Google delivers 5-10 pt of whatever exact line height the empty spacer requests, regardless of what was
> asked** - measured across five documents asking 15.2 to 23.9 pt."

and `:620-625` the coverage: **B** (spacer exact line not honoured) **81 documents, 71 exclusive**; **A**
(`w:before` dropped after a page break) **16 documents, 6 exclusive**; A+B 10; **union of A and B = 87 of the
102** documents then failing.

### 2.2 Direction, stated plainly

`dy = g.roy − r.roy`, and negative dy means the Google line sits **higher** on the sheet than the source drew
it. The law is written with a minus sign in the file that uses it predictively
(`FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md:155`):

```python
dy_predicted = −(0.961 × G − 0.58)      # G = the gap Google does not draw
```

So: **our output is displaced UP — toward the top of the page — by (0.961·G − 0.58) pt, relative to the
source PDF's own baseline on that page.** The engine asks for the gap in `w:before`; Google does not draw it;
everything under it therefore lands above where the PDF has it. On page 0 of the same file the sign flips
(`+2.3 pt`, honoured), which is the control that proves the page break, not the value, is the trigger.

On the spacer leg the same direction holds: "a gap carried in `w:line` is a gap Google never draws: everything
below it sits high by **0.784·G**, one-signed and cumulative"
(`FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md:244`), because Google charges a declared
`L/20` pt as `2.5873 × max(L/240, 0.06)` = **21.6 % of the ask** (same file, `:242-243`).

### 2.3 Every finding file that states this

Stated as the law (verbatim `0.961 × gap − 0.58`, with r = 0.975):

| file | line | what it adds |
|:--|--:|:--|
| `tools/p2w-bench/FINDINGS/DOCS-ROOT-CAUSES-24NOV.md` | **609** | the origin; engine `b7699196`; n = **332 continuation pages**; residual sd 0.37 pt; the page-0/page-1-4 control |
| `FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md` | **239** | restates it as mechanism §3 item 3, plus item 4 (5-10 pt of an exact line height, five documents asking 15.2-23.9 pt) and item 5 (0.784·G) |
| `FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md` | **15, 140, 154-155** | gives the sign (`dy_predicted = −(…)`) and then kills it for that population: **all 19 have zero page breaks**, so the leg that produced the 0.961 cannot fire on any of them |
| `tools/p2w-bench/FIXER-BRIEF.md` | **210-212** | the brief's own wording: "Google drops `w:before` on the first paragraph after a page break, and delivers only 5-10 pt of an exact line height asked of an empty spacer. Measured on real Google renders: `shift = 0.961 x gap - 0.58 pt`, r = 0.975." |
| `tools/p2w-bench/FINDINGS/18_dA-05-AGENT-18-DISPLACEMENT-ENGINE-FIX-26NOV.md` | **465** | page-top leg restated (`55.83/55.15 = 101.2 %`; page-top `shift = 0.961 × gap − 0.58`) |

Stated as the claim being refuted:

| file | line | verdict recorded |
|:--|--:|:--|
| `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md` | **5-20** | **REFUTED** at engine `a05b20eb05fe0fc8`: exact-line spacer is `position = 346.12 + 0.2288·gap`, r = 1.0000, max residual 0.002 pt, n = 3 gap values × 27 matched runs; page-break leg drops −59.03 pt at *all three* values, slope 0.000 → binary, not invertible |
| `FINDINGS/18dA18_displacement-01-THE-GAP-LAW-IS-A-LOSS-FIT-28NOV-relay.md` | **28, 36, 96-97, 135-136** | **REFUTED** on live renders: `w:before` delivered **1.003**, exact `w:line` **0.223**, `w:before` after a break **0.000**; "Documents that become CLEAN: **0**" |
| `tools/p2w-bench/ATTEMPTS.json` | **989** | recorded attempt outcome: "spacer-gap model (shift=0.961*gap-0.58) refuted at a05b20eb05fe0fc8: measured 0.2288, r=1.0000 … the inverse correction moves the probe 0.29 pt and it still fails" |
| `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-CENSUS-26-SOLO-ROW-HEIGHT-29NOV-agent.md` | **258** | the model "was refuted on 28 Nov" |

### 2.4 What survives the refutations

The *constructs* are real and measured; the *law* is a fit of a loss and cannot be inverted. What is true
today, all measured:

1. `w:before` on an ordinary (non-page-first) paragraph is honoured **1.003 : 1**.
2. `w:before` on the **first paragraph after a page break** is delivered **0.000**, at every value tried
   (30.0 / 61.35 / 64.45 pt) — a step, not a slope.
3. An exact `w:line` on an empty spacer is delivered **0.223** (0.2288 in an independent fit), i.e. the
   "5-10 pt" of `DOCS-ROOT-CAUSES` is 21.6 % of the ask, not a constant.
4. `0.961` is not the delivery ratio of any construct the engine writes — it is the *residual* of the
   page-break leg fitted across pages of different gap.
5. The `19`-document residual population has **zero page breaks**, so construct A cannot be its cause at all
   (`18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md:139`).
6. A second, independent mechanism sits under all of this: the **per-line drift**. On `403_crossword_puzzle`,
   `dy = −8.44 − 0.02703·y`, rms residual 2.93 pt — −0.64 pt at the top of the page, −12.24 pt at the bottom
   (`tools/p2w-bench/FINDINGS/18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md:48-53`).
   Carrying the whole gap in `w:before` moved that document from −7.7 to +3.1 pt and it **still failed**.

---

## 3. Which engine code emits the construct

All paths below are `app/src/main/java/com/kavopdf/app/engine/`.

### 3.1 `w:before` + `w:line … lineRule="exact"` — one function

| class | method | file:line | what it does |
|:--|:--|:--|:--|
| `DocxWriter` | `spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst)` | **`DocxWriter.java:155-160`** (signature `:155`, exact branch `:157-159`) | the single emitter of `<w:spacing … w:before="N" … w:line="N" w:lineRule="exact"/>` |

```java
// DocxWriter.java:157-159
return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
        + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
        + "\" w:lineRule=\"exact\"/>";
```

Callers (each body paragraph is one call):

| caller | file:line |
|:--|:--|
| `DocxWriter.flowFromBox(...)` | called at **`:4676`** (method at `:4444`) |
| `DocxWriter.flowRow(...)` — a row of fields | called at **`:3825`** (method at `:3597`) |
| `DocxWriter.table(...)` — cell paragraphs | called at **`:7077`** and `:7367` (`cellParaXml`) |

### 3.2 The page-first `w:before` (construct A)

The gap for the first line of a page is computed in the `ctx.newPage` branch and passed as `beforeTw`:

| class | method | file:line | what it does |
|:--|:--|:--|:--|
| `DocxWriter` | `flowRow` | **`:3640-3647`** | `float topGap = first.y - LINE_BASE * linePt; beforeTw = min(firstGapCapTw(ctx), round(topGap*20))` |
| `DocxWriter` | `flowFromBox` | **`:4518-4531`** (`topGap` at `:4528`) | the same, for a single line — the comment at `:4519-4527` is the engine's own statement of why ("The FIRST line on a page still has to land at its own y … measured, not guessed - dy was −46.2, −48.3, −45.0, −46.6") |

That number is written into `w:before` on the first paragraph of the page — the exact paragraph Google drops.

### 3.3 The exact line box on a flow line (the "hairline")

| symbol | file:line | value |
|:--|:--|:--|
| `HAIRLINE_EM` | `DocxWriter.java:113` | `0.069f` — the box is `0.069 em`, inside Google's floor |
| `hairlinePt(float size)` | `DocxWriter.java:4119-4131` | `min(0.069 * size, 0.6485)` pt → ~13 tw for 10.5 pt type |
| `LINE_BASE` | `DocxWriter.java:220` | `0.8f` — where the engine *believes* the baseline sits in that box |
| `LINE_FACTOR` | `DocxWriter.java:79` | `1.15f` (the older, non-hairline box) |

### 3.4 The empty spacer paragraph (construct B)

| class | method | file:line | what it emits |
|:--|:--|:--|:--|
| `DocxWriter` | `table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` (method at **`:6011`**) | **`:6186-6198`** | `<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing … w:before="<spendTw>" w:after="0" w:line="<spacerTw − spendTw>" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>` |

The `w:sz w:val="2"` is a **1 pt mark** — this is the "empty spacer" of `LESSONS.md:64-67`, which records the
measured failure directly: "`w:line="276"` — 13.8 pt asked — rendered as 3.16 pt and every table rose
10.6 pt. Charge a measured gap in `w:before` … Read the spacer's mark size before trusting any `w:line` in it."

The split fraction is `SPACER_SPEND_FRAC = 0.70f` at **`DocxWriter.java:58`**, with its measurement in the
comment at `:6163-6172` ("70 % of the gap is the point where both come out clean: mobile-bill 41/42 → 42/42
and electricity-bill 41/42 → 42/42 in Google"). The 21.6 % charge is documented at `:6172-6181`
("Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt - 21.6 % of what
is asked … It honours `w:before` 1:1").

A second, related spacer is the **post-table carrier** at **`:7193-7199`** (`w:line="<carrierTw>" exact`,
`<w:sz w:val="2"/>`), `carrierTw = POST_TABLE_TW` or `POST_TABLE_TW_STACKED` — a 4 pt line whose whole job is
to keep a paragraph after a table; at one twip LibreOffice absorbed it as an extra row (`:7182-7192`).

---

## 4. Existing patches that target this, and their measured status

There are two stores: `patches/` (repo root, with its own `README.md`) and `tools/p2w-bench/PATCHES/`.

### 4.1 The guarded row-pitch correction — **MEASURED, 2 CLEAN, not landed**

**`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`** (and the unguarded
`tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-30NOV.patch`).

What it changes (three hunks, all in `DocxWriter.java`):

1. **`Ctx.tableFollows`** — a new flag, set in the block loop (`:1451-1460` region) by scanning forward for
   any later `PdfToWord.Table` on the same page. This is the guard.
2. **`typeOnlyTw`** — the row loop keeps the type's own floor separately from the line the cell is given, so a
   shortened row still seats its text (`:6551-6571` region).
3. **The correction itself** — a ruled row's `w:trHeight` is declared **one rule-charge short of the page's
   pitch** (net of the row's own rule, on Google's 0.75 pt grid), with the cell filled back to the row bottom
   in `w:after`, and **only where `!ctx.tableFollows`**.

Measured 30 Nov in Google Docs, engine `072b500a4f61de28` (HEAD `f4ce54f257d15f1c` + the patch), each
document uploaded → converted → exported → scored by `verify_google.py`
(`FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:16-24`):

| document | HEAD | guarded build | note |
|:--|:--|:--|:--|
| `303_discharge_summary` | 46/47 — fails `18_displacement` | **47/47 CLEAN** | the class's proof document |
| `342_packing_list` | 46/47 — fails `18_displacement` | **47/47 CLEAN** | held-out document |
| `314_tender_rfp_boq` | 44/47 — `42`, `60`, `63` | **44/47, the same three** | unchanged, check for check |

The unguarded variant took 314 to **41/47** (gaining `18_displacement` and `25_invisible_text`); the guard is
the whole difference. The expectation was written down before the run and all three held (`:26-28`).

**Why it is not landed**: `corpus-changed.py --record` refuses with **129 documents changed and no verdict on
the new engine**; the restamp is one unbatchable platform `upload` call per document (`:36-42`). The guard
fires on **5 of the 78** documents the correction engages, 4 of which already fail `18_displacement`
(`:32-35`).

An **earlier, unguarded** form of the same idea is
**`FINDINGS/18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.patch`** (`ROW_RUNG_TW = 15`, cell filled back in
`w:after`): measured 29 Nov in Google, `303` 46/47→47/47 and `342` 46/47→47/47, "Both predictions confirmed
exactly … the patch's stated prize of 2 documents, now Google-proven"
(`FINDINGS/18-RULED-PERROW-MEASURED-GOOGLE-AND-60-RIGHTTAB-REFUTED-29NOV-relay.md:52-65`). Reverted to keep
the tree clean; not landed because `regress.py --check` needs a full LibreOffice re-measure that did not fit
the slot (`:67-85`).

### 4.2 The others, by recorded status

| patch | status recorded | evidence |
|:--|:--|:--|
| `patches/18-spacer-before-rowpitch-rowrule.patch` | **REFUTED** 22 Nov: full patch and spacer-only both 46/47 on `two-tables-stacked-with-no-gap`; spacer-only took `mobile-bill` 43/47 with page_count 1→2; the row/cell hunks are a LibreOffice regression (4 of 6 documents +29..+36 share@5) | `patches/README.md` (REFUTED block) |
| `tools/p2w-bench/PATCHES/18-displacement-SPACER-BEFORE-plus-ROW-PITCH-DITHER.patch` | **proved in Google, unshippable**: 46/47 → **47/47 CLEAN** on `two-tables-stacked-with-no-gap`, but LibreOffice proxy 0.77 → 29.51; 14 of the 16 solo-`18` documents regress in the proxy | `patches/README.md` (CORRECTION block) |
| `FINDINGS/18-displacement-BASELINE-EM-SWAP-REFUTED-27NOV.patch` (`BASELINE_EM = 0.312`, moves `d` twips from `w:before` into `w:line`) | **REFUTED**: 1 clean (`31_times_body_arial_headings` 41/42→42/42), 4 unchanged, **2 worse** — `303` 46/47→45/47 and `33_sans` 41/42→40/42, both gaining `59_shape_anchor` | `FINDINGS/18-displacement-BASELINE-IN-BOX-MEASURED-IN-GOOGLE-27NOV-fixer.md:80-96` |
| `patches/row-pitch-google-charge-and-pointkey-precision.patch` (`GOOGLE_RULE_CHARGE_TW = 22`, `POINT_KEY_SCALE = 1000f`) | **measured at the model, not at the corpus**; the milli-point keying is CONFIRMED (mobile-bill writes 368 tw on all 24 rows), but the `+0.75 pt` charge constant is **REFUTED** on a real row (implied charge +1.04 pt, and not slope 1) | `tools/p2w-bench/FINDINGS/18_displacement-ROW-PITCH-TWO-MEASUREMENTS-1230-f1x.md:9-55` |
| `tools/p2w-bench/PATCHES/pagetop-guarded-27NOV.patch` (a 1×1 `w:trHeight exact` row carrying the page-top gap) | **measured, 0 worse, 1 better** over 40 documents; the construct itself fixes the 55 pt lift (`bank-statement-5-pages` 42/47→45/47, pages 2-5 −59.5 → −4.0 pt) but **converts none** of the 16 | `tools/p2w-bench/FINDINGS/PAGETOP-GUARDED-40-DOCS-27NOV.md:1-40`; `tools/p2w-bench/FINDINGS/18_displacement-PAGETOP-ROW-BUILT-AND-MEASURED-0654-f1x.md:1-45` |
| `tools/p2w-bench/PATCHES/pagetop-topmost-block-26NOV.patch` | **refuted on five documents** | `tools/p2w-bench/FINDINGS/RATCHET-FLOOR-IS-A-GHOST-26NOV.md:64` |

---

## 5. The smallest change that would plausibly move the most documents

### 5.1 The rule

> **Every table row must be declared at the height Google will actually lay, not at the height the page drew:
> `w:trHeight = pitch − one rule-charge (15 tw = 0.75 pt)`, with the cell filled back to the row bottom in
> `w:after` — and applied only where no table follows on that page.**

That is one expression true of every document and every ruled table. It is not a per-document case: the guard
is a property of the page's own block list (`Ctx.tableFollows`), not a list of documents. In code it is three
hunks in `DocxWriter.java` — the flag, the `typeOnlyTw` separation, and the subtraction — i.e. the smallest
change in the repository that has ever produced a **CLEAN** document on this class.

### 5.2 Which documents become CLEAN if it works

**Measured, in Google, twice (29 Nov and 30 Nov), on two different patch files:**

* **`303_discharge_summary`** — 46/47 → **47/47**
* **`342_packing_list`** — 46/47 → **47/47**

Both are **solo-`18`** at HEAD (store rows `benchmarks/gverify/303_discharge_summary.json`,
`342_packing_list.json`: `"failed": ["18_displacement"]`), so both go from one check short to fully clean.

**Explicitly not gained, and measured so:** `314_tender_rfp_boq` is unchanged at 44/47 with the guard (and
41/47 without it). The correction engages on **78** documents and the guard blocks **5** of them.

### 5.3 Why it is not more, and what would be

The honest scope, from the repository's own arithmetic:

* The rule's reach on the *rigid-offset* solos is a **reduction, not a clearance**: it removes each off-ladder
  document's per-row rung (`table-inside-two-column-page` +1.00/row × 7 rows = the +7.0 of its measured +8.0;
  `320_balance_sheet_statutory` +0.25/row × 21 rows = +5.25 of its +7.2) and **changes nothing** on the six
  solos whose pitch is already a multiple of 0.75 pt (`FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md:382-390`).
* The two mechanisms that would reach the *rest* are measured but land nothing on their own: the page-top
  carrier fixes 55 pt on 16 documents and converts **none**; `w:pgMar w:top` measured 40 documents **0 worse,
  1 better** and clears **zero** of the solos, because every solo is single-page (`:176-177`); the
  `BASELINE_EM = 0.312` swap clears one document and regresses two; `-Dp2w.lineRule=auto` is *worse* in
  Google (+4.57 pt median, 8.8 pt spread).
* The largest single-direction group is the **over-delivery** block — 8 of the 18 solos in the 27 Nov census
  sit *lower* than the source — and the row ladder is the only construct that attacks it.

### 5.4 The falsifier already written down

"a document whose source pitch is a multiple of 0.75 pt … which nonetheless drifts one-signed down its own
table" — and six solos already satisfy that, which is why the ladder is the largest *claimable* block and not
a complete explanation (`FINDINGS/18prize-01-...-28NOV-agent.md:392-397`). The 28 Nov full-corpus run killed
`ROW_RUNG_UNDER_TW = 0` on exactly this test: 4 better, 63 worse.

---

## 6. Not established in the repository

* **A landed engine change.** No patch in either store is committed; `app/` at HEAD contains none of them.
* **The corpus-wide effect of the guarded row-pitch correction.** 129 documents changed and 126 staged, but no
  `regress.py --check` verdict exists on that engine (`FINDINGS/18_dExplore-02-ROW-PITCH-GUARD-MEASURED-IN-GOOGLE-30NOV-fixer.md:36-42`).
* **The per-run cause of `71_invoice_space_aligned_no_rules`** (26.3 pt tail against a 2.9 pt median) — "has no
  named construct in any committed file" (`FINDINGS/18prize-01-...-28NOV-agent.md:414`).
* **Which clause (budget / all-runs-out / tail) fails each solo document.** The store records only
  `bad_pages`, `med_dy`, `worst_dy`; the rigid-vs-tail split is *inferred* from those two summaries and is
  labelled as inferred in its own source.
* **A construct Google honours for a page-top gap.** Construct A is binary-dropped; the 1×1 `w:trHeight` row
  is honoured (55.83 of 55.15 pt) but its residual drift is unexplained and it converts no document.

---

## Appendix — the 26 solo-`18` documents at HEAD (from `benchmarks/gverify/`, engine `f4ce54f257d15f1c`)

`med_dy` / `worst_dy` / `bad_pages` as stored:

| document | med_dy | worst_dy | bad_pages |
|:--|--:|--:|:--|
| `16_right_aligned_amounts_txtpos` | −2.8 | 4.6 | [0] |
| `22_invoice_four_columns_txtpos` | −3.6 | 6.3 | [0] |
| `303_discharge_summary` | 0.9 | 3.1 | [0] |
| `306_clinical_protocol_synopsis` | −0.4 | 6.6 | [0] |
| `30_mixed_font_sizes_one_baseline_txtpos` | 2.3 | 4.2 | [0] |
| `320_balance_sheet_statutory` | 7.2 | 16.2 | [0] |
| `325_demat_holdings_statement` | 2.2 | 7.9 | [0] |
| `341_shipping_manifest` | 2.4 | 21.4 | [0] |
| `342_packing_list` | 0.4 | 3.0 | [0] |
| `351_omr_answer_sheet` | 1.2 | 3.8 | [0] |
| `362_price_list_dense` | −5.3 | 7.6 | [0] |
| `403_crossword_puzzle` | −10.4 | 12.6 | [0] |
| `70_magazine_drop_cap_photo_caption` | 2.9 | 3.1 | [0] |
| `71_invoice_space_aligned_no_rules` | 1.1 | 6.7 | [0] |
| `72_bank_statement_no_rules_right_amounts` | −3.0 | 5.2 | [0] |
| `73_marksheet_subject_marks_grade` | −4.1 | 5.4 | [0] |
| `79_inr_indian_digit_grouping_table` | −2.1 | 3.7 | [0] |
| `eway-bill` | −3.4 | 5.2 | [0] |
| `gst-invoice-3line-items` | −2.5 | 3.5 | [0] |
| `landscape-page-inside-portrait-document` | −1.6 | 3.1 | **[1]** |
| `marksheet-subject-left-marks-right` | −3.5 | 6.3 | [0] |
| `marksheet-university-consolidated` | −0.6 | 2.6 | [0] |
| `price-list-2col-dense-right-aligned` | 2.9 | 5.9 | [0] |
| `table-inside-two-column-page` | 8.0 | 69.2 | [0] |
| `table-with-no-header-row` | 0.7 | 4.0 | [0] |
| `two-tables-stacked-with-no-gap` | −1.2 | 2.9 | [0] |

A further 85 documents fail `18_displacement` plus at least one other check; the commonest partners are
`59_shape_anchor` (12), `60_text_column_right_edge` (8), `27_text_off_page` (3) and `53_embedded_faces` (3).
