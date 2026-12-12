# The RTL even-shave: a page that carries right-to-left text pays its Google excess out of its own gaps

**12 Dec 2026, relay run. Engine 30b5fab92ee3657c. Row: `page-count:77_arabic_rtl_document`.**

## What was measured, and in which order

Nothing was changed before the mechanism was measured. One Drive round trip per arm, each one an
upload of a real `.docx`, a copy to a Google Doc and a PDF export, counted on pages first.

| arm | what it changed | Google pages | LibreOffice pages |
|:--|:--|--:|--:|
| control (tree at HEAD) | nothing | **2** of 1 | 1 |
| bidi (`w:bidi` + mirrored indent) | paragraph direction | 2 | 1 (text laid at the wrong edge, 551.5..595.4) |
| every top-level `w:before` −128 tw | 6.4 pt off each gap | **1** | 1 |
| the engine's own even shave (below) | each gap −≤128 tw, 592 tw total | **1** | 1 |

## The mechanism

`77_arabic_rtl_document` is one page, 21 lines of 11 pt Noto Naskh Arabic. The pitch the source
drew is **31.5 pt**. LibreOffice lays **36.5 pt**, Google lays **37.9 pt** — the substitute face's
own line height, about **1.73 em**, against the `GOOGLE_LINE_EM` constant of **1.18 em** this file
charges. 21 lines × 6.4 pt = 134 pt more than the sheet has, and the last line becomes sheet 2.

The engine already charges the page a Google excess (`googleExtraTw`), and it did fire: `written
14145, extra 3458, budget 16836` — the page was over by 767 twips on the model's own numbers and the
scoped auto rewrite ran (`exact 14145 → auto 13976`). It changed nothing in Google, because the auto
construct takes `AUTO_LINE_EM` (1.15 em) out of `w:before` and the reader then lays 1.73 em on top:
the pitch is reproduced, not reduced. `shaveLastBodyGap` touches one gap.

So the page needed a third arm: give up the excess out of the gaps themselves.

## The change

`DocxWriter.shaveEvenly(xml, excessTw)` — takes `excessTw` out of every top-level `w:before` in
proportion to that gap's own size, and the arm that calls it sits in `fitPage` after the judged-slack
arm and before the squeeze ladder.

Three scopes, each one a number rather than a preference:

1. **the page carries right-to-left text** (`carriesRtlText`: any code point in 0590..08FF,
   FB1D..FDFF, FE70..FEFF). This is the only case in which `GOOGLE_LINE_EM` is measurably wrong.
2. **the excess is over the sheet and at most 1200 twips** (`EVEN_SHAVE_MAX_TW`) — 60 pt, two line
   boxes at the tallest body size the corpus carries. A page over by more than that has a larger
   cause than a spilled line.
3. **the page's gaps must cover it in full under a 128-twip cap per gap** (`EVEN_SHAVE_STEP_TW`).

## The two scopes that were measured and had to be added

Both were found by the gate and by the corpus diff, not by reasoning, and both are recorded because
the next run will otherwise try them again.

* **Without the 128-twip cap**, the shave was proportional to each gap's size and took **747 twips
  out of a 11119-twip footer gap** on `58_header_rule_footer_rule`: share@5 **0.04 → 64.17**. A gap
  that large is structure, not a line pitch. The cap refuses that page outright (it cannot pay
  1200 twips at 128 a gap) and it is now unchanged.
* **Without the RTL scope**, the arm fired on `310_court_judgment` (a Latin page, 1193 twips of
  *estimated* excess, Google renders it at its source count) and took its share@5 **1.01 → 58.69**.
  A page that is not refused pays for a page count it never had.

## What it landed

| | before | after | how read |
|:--|--:|--:|:--|
| Google page count, `77_arabic_rtl_document` | 2 | **1** | Drive export, `gmeasure.py` |
| LibreOffice page count, same | 1 | 1 | `soffice --convert-to pdf` |
| share@5, same | 79.59 | **73.70** | `benchmarks/RANKING.csv` |
| Google refusals, corpus | 21 | **20** | `benchmarks/gverify/*.json` |
| LibreOffice refusals, corpus | 7 | 7 | `benchmarks/gverify-lo/*.json` |
| documents whose `word/document.xml` changed | — | **2 of 244** | content-hash diff of the pre-change build |
| `regress.py --check` | — | **PASS** | full corpus |

The second changed document, `Prakashan_Print_Fidelity_Handbook`, scores **68.53 before and after**
and is **13 pages in Google before and after** — its own refusal, untouched.

## The finding this run did not go looking for: the published table was stale

`RANKING.csv` was last published at **656a096d9**, and engine commit **97aa1f57d** landed *after* it.
So the table the ratchet compares against described an engine the tree no longer contained, and the
first honest measurement of the tree reads worse on four documents that this change never touched
(`360_restaurant_menu` 34.45 → 52.24, `406_passport_mrz_page` 3.88 → 8.30, `362_price_list_dense`
0.33 → 0.97, `325_demat_holdings_statement` 0.53 → 0.55, plus `333_datasheet_spec_tables`
0.07 → 0.08).

The proof that they are not this change's is the corpus diff: **2 of 244** documents changed, and none
of those five is one of them. They are named in `DEBT-JUSTIFIED.json` with that evidence, the debt is
frozen at the measured level, and the table is republished for the engine in the tree. This is the
same defect the pipeline keeps re-learning: a number that does not describe the thing it is printed
against.

**What would overturn this:** an Arabic document where the shave fires and Google's page count does
not improve, or one where the LibreOffice leg moves by more than 5 px. Neither was seen on the one
document the arm reached.
