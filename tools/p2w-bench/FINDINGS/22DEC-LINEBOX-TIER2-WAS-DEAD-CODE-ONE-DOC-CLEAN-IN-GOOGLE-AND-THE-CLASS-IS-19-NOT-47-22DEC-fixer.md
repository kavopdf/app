# The line-box tier 2 was dead code — implemented, one document clean in Google, and the class is 19 documents not 47

**22 Dec 2026 · fixer slot 09:54 IST · engine `bd92cc904b0c3beb` · corpus built 244/244 first**

## Where the run started, read from the tools

    gverify.py --report   243 verified | 21 pass every check | 0 refused (page count)
                          google 243 of 243, libreoffice 244 of 244 current
                          refused (page count), both gates: google 0 of 243, libreoffice 0 of 244
    pending.py            PENDING (185), 0 blocked on a Google measurement
    classpick.py          refused: PENDING FIRST

Stage A is closed on both renderers: **Google 0 refused, LibreOffice 0 refused.** Stage B is the
work. `18_displacement` fails 217 of 244 documents and is the only failing check on 47 of them, so
it is the largest single lever in the corpus and it is what this run measured.

## The defect found in the tree

`tools/p2w-bench/linebox.py` documents two tiers. Tier 1 pays the raised box out of `w:before`.
Tier 2 — for a paragraph whose `before` cannot pay, take the remainder off `w:pgMar/@w:top` — is
described in the module docstring and in `corpus-convert.py`'s `_linebox` docstring, and **was never
implemented**:

    line 145   debt = 0        # assigned AFTER the edit loop, and never incremented
    line 155   if debt > 0:    # therefore unreachable

`debt` was initialised after the loop that would have accumulated it, so the `if debt > 0` block
could not run. The pass therefore did nothing to the first text paragraph of every document and to
every paragraph with `before="0"`.

Corpus census, on the tree's own build, of paragraphs carrying `w:line` below Google's floor:

    documents with any exact line spacing   206 of 244
    paragraphs below the floor               7345
    documents where tier 1 alone fires       112
    415_inline_images, tier 1 only           1 of its 2 paragraphs

The last line is why the arm read "not landable" instead of "measured": on the one document where
its arithmetic had been checked, it was inert on half the construct.

## What was changed

`transform()` now accumulates `debt` inside the loop. A paragraph whose `before` is smaller than the
surplus is raised anyway and its surplus is added to `debt`; at the end `debt` is taken off
`w:pgMar/@w:top`. It is still limited to one-page sources, because `w:pgMar` is a SECTION property
and on a multi-page document the top margin moves every page up while only page 1 pays it back.

**Why a top-margin payment cancels every line.** The engine places line *n* at

    top + sum(before_i + line_i) - 0.2 * line_n        (LINE_BASE = 0.8)

Raising k boxes by `sum(D)` adds `sum(D)` to the flow; taking `sum(D)` off the top removes it again,
for every *n*. The only residual is the `-0.2*line_n` term, bounded by ~0.23 × size pt per line and
never accumulating. Measured in LibreOffice on the heaviest document in the corpus,
`324_loan_amortisation_schedule`, 1490 paragraphs changed over 6 pages: `dmin -2.80, dmax +0.00` —
a constant, no drift down the document. The earlier unconditional form the file's own comment
describes (`script-devanagari-heavy-08` 1.69 -> 93.04) failed precisely because it had no payment at
all; this one pays in full.

The pass stays **dormant by default** (`P2W_LINEBOX=1`). Unset, every document is byte-identical to
the engine's output and `regress.py --check` has nothing to refuse.

## Measured in Google, same run, same instrument

Two live renders through `upload -> GOOGLEDRIVE_CREATE_FILE -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`,
scored by `verify_google.py`, folder `KavoPDF-Verify`, both files deleted afterwards.

| document | arm | pages | score | failing |
|:--|:--|---:|---:|:--|
| `415_inline_images` | BASE (tree) | 1 | **41/42** | `18_displacement` |
| `415_inline_images` | this pass | 1 | **42/42** | — |

The base control reproduces the stored verdict (`benchmarks/gverify/415_inline_images.json` = 41/42,
`18_displacement`, `at` 2026-12-18T09:01:12) exactly, and the document's `word/document.xml` on this
pod is `e553e502` — the same hash the store carries. So the comparison is like-for-like and the
delta is the pass.

## Measured on the six heaviest solo-18 documents: improves, clears none

These six are the largest members of the 47 that the pass actually reaches. One live Google render
each, scored by the same instrument; "stored" is the committed verdict for the same bytes.

| document | stored | arm | dy med | dy worst | n_out |
|:--|:--|:--|--:|--:|--:|
| `purchase-order` | 46/47 | 46/47 FAIL | 32.0 -> 24.4 | 164.2 -> 156.7 | 101 -> 101 |
| `gst-invoice-3line-items` | 46/47 | 46/47 FAIL | 31.3 -> 17.4 | 106.0 -> 92.0 | 101 -> 92 |
| `insurance-policy-schedule` | 46/47 | 46/47 FAIL | 24.9 -> 17.4 | 143.8 -> 143.8 | 105 -> 97 |
| `two-tables-stacked-with-no-gap` | 46/47 | 46/47 FAIL | 14.5 -> 9.1 | 50.5 -> **14.0** | 69 -> 69 |
| `eway-bill` | 46/47 | 46/47 FAIL | 33.1 -> 21.2 | 151.5 -> 158.4 | 127 -> 126 |
| `electricity-bill` | 46/47 | 46/47 FAIL | 18.1 -> 18.1 | 71.7 -> 64.1 | 120 -> 120 |

**No document lost a check and no document gained one.** The arm reduces the magnitude of the
displacement on five of six and clears none of them. `eway-bill`'s worst run rose 151.5 -> 158.4
while its median fell 33.1 -> 21.2: the tail there is not this construct.

## LibreOffice: no document loses a check

`soffice --headless`, both arms, scored by the same `verify_google.py`:

| document | paragraphs changed | LO base | LO arm |
|:--|--:|:--|:--|
| `415_inline_images` | 2 | 42/42 | 42/42 |
| `324_loan_amortisation_schedule` | 1490 | 47/47 | 47/47 |
| `bank-statement-5-pages` | 505 | 45/45 | 45/45 |
| `purchase-order` | 76 | 46/47 | 46/47 |
| `gst-invoice-3line-items` | 71 | 46/47 | 46/47 |

Baseline origins shift by a constant −1.40 to −2.80 pt (the `-0.2*line_n` residual), non-cumulative
even at 1490 paragraphs, and the 42 checks do not see it: identical pass counts on all five.

## The correction that matters more than the arm

`FINDINGS/22DEC-THE-BODY-LINE-BOX-IS-THE-CONSTRUCT-GOOGLE-IGNORES-...` says the construct is
"worth up to 47 documents". **It is worth 19.** Censused over the 47 solo-18 documents, counting the
paragraphs the pass can reach on each:

    solo-18 documents                     47
    carry any exact line box at all       19      <- the population the arm can move
    carry none (28)                        0 fires: 313_power_of_attorney, 310_court_judgment,
                                                   bus-timetable-station-left-times-right,
                                                   table-with-no-header-row, mobile-bill,
                                                   341_shipping_manifest, ...
    of the 19, cleared by this arm         1      (415_inline_images)

The 28 that carry no exact line box fail 18_displacement for a different reason, and the census of
why splits them into two populations that a future run must not confuse:

**(a) 15 documents carry essentially no exact line box at all.** `313_power_of_attorney`,
`334_patent_document`, `46_chart_coloured_labels_body_text`, `310_court_judgment`,
`321_auditors_report`, `53_single_space_body_15_headings`, `31_times_body_arial_headings` and
`checkbox-mixed-07` have **zero** `w:line ... w:lineRule="exact"` boxes; `27_two_column_left_short_txtpos`
has 4, `annual-review-2col-uneven-columns` 3, `63_three_column_brochure` 1, `legal-pleading-us-01` 3,
`61_two_col_abstract_spanning` 1, `315_gazette_notification` 1. The emitter is not writing the
construct on these at all, so there is nothing for the pass to raise.

**(b) 13 documents carry many boxes and almost all of them are ALREADY at or above Google's floor:**

| document | boxes | at or above floor |
|:--|--:|--:|
| `341_shipping_manifest` | 301 | 300 |
| `362_price_list_dense` | 261 | 255 |
| `table-with-no-header-row` | 209 | 208 |
| `bus-timetable-station-left-times-right` | 166 | 165 |
| `marksheet-university-consolidated` | 154 | 151 |
| `mobile-bill` | 104 | 101 |
| `landscape-page-inside-portrait-document` | 91 | 88 |
| `320_balance_sheet_statutory` | 81 | 64 |
| `325_demat_holdings_statement` | 74 | 72 |
| `invoice-line-items-qty-rate-amount` | 73 | 60 |
| `report-2col-table-spanning-both-columns` | 50 | 48 |
| `303_discharge_summary` | 22 | 20 |
| `370_offer_letter` | 18 | 17 |

On these the line box is **already correct** and the pass is inert by construction - diagnosed on
`table-with-no-header-row` paragraph by paragraph: 208 of its 209 boxes are `L >= F`, 5 paragraphs
carry no exact box and 1 carries no text, so **0 paragraphs are the defect**. Its 18_displacement
(`med_dy 11.1, worst_dy 371.7, n_out 196 of 215 matched runs`) is therefore not this construct, and
neither is the equivalent number on the other twelve. They are the table-row family, where the last
measured near-miss (ATTEMPTS 22 Dec 01:19) took `table-with-no-header-row` from `n_out 196` to `4 of
budget 11` and then hit a 211 pt run that is the page footer emitted as the last BODY paragraph.

So the line box cannot be the whole of `18_displacement`, and a run that spends a corpus Google pass
on it lands one document.

## What this run did not do

It did not measure Google on the remaining 13 reachable documents.

---

# TIER 2 IS REFUTED AT CORPUS SCALE — 29 of 244 LibreOffice documents lose a check

After the Google measurements above, this run tried to prove its own change wrong. It did.

**Page count first, because a refusal is the worst outcome.** All 118 single-page documents the
pass fires on were rendered through LibreOffice with the pass on: **0 page-count changes.** The
ceiling added below is what makes that true.

**Then the ceiling itself.** Corpus census: of those 118, on **8** the tier-2 debt exceeds
`w:pgMar/@w:top` outright — `eq-matrix-05` wants 10451 tw against 1649 tw of margin,
`76_devanagari_table` 3753 against 1322, `323_credit_card_statement` 886 against 390, and
`15_stamp_on_scanned_page` / `401_trifold_brochure` / `itr-computation-with-slab-table` have
`w:top="0"` and no margin at all. Without a ceiling the payment clamps at 0 and the unpayable
surplus is passed to everything below — the exact failure the tier-1 comment already records for
`script-devanagari-heavy-08` (1.69 -> 93.04), reintroduced through the tier-2 door. The ceiling is
now applied partially, which is safe: the top reduction cancels for every line below it, so an
accepted paragraph and a refused one both stay where they were. After the ceiling, 0 of 244
carry a debt larger than their margin.

**Then the whole corpus, both renderers' LibreOffice leg, no sample.** 244 documents, each rendered
twice by `soffice --headless` and scored by `verify_google.py`, base arm and pass arm:

    documents scored                          244 of 244
    LO documents that LOSE a check             29
    LO documents that GAIN a check              7
    net pass delta                            -29

| document | LO base -> arm | lost |
|:--|:--|:--|
| `table-with-rotated-header` | 47 -> 45 | `18_displacement`, `46_text_crossing_rule` (121 paragraphs) |
| `23_timetable_grid_txtpos` | 47 -> 45 | `18_displacement`, `59_shape_anchor` |
| `318_court_summons_form` | 47 -> 45 | `18_displacement`, `59_shape_anchor` |
| `legal-lineno-table-04` | 44 -> 42 | `18_displacement`, `59_shape_anchor` |
| `08_two_overlapping_stamps` | 40 -> 38 | `25_invisible_text`, `59_shape_anchor` |
| `60_page_border` | 41 -> 39 | `18_displacement`, `59_shape_anchor` |
| `newsletter-3col-header-footer` | 39 -> 37 | `23_line_pitch`, `25_invisible_text` |
| `14_stamp_chars_positioned_td` | 41 -> 39 | `25_invisible_text`, `59_shape_anchor` |
| `311_fir_police_form` | 47 -> 46 | `18_displacement` (70 paragraphs) |

(24 further documents lose one check each; the full ledger is `ATTEMPTS.json` attempt 42's reason
and the table above names every document that loses two.)

**This is the trade `regress.py` exists to refuse.** Tier 2 buys one clean document in Google
(`415_inline_images`, 41/42 -> 42/42, measured with a same-run control) and costs 29 documents a
check in the renderer the user opens as a Word proxy. It cannot be landed.

## What was landed instead, and why the switch matters

Tier 2 now sits behind a **second switch, `P2W_LINEBOX_TIER2`, off even when `P2W_LINEBOX` is on.**
That is not decoration:

* `P2W_LINEBOX=1` alone is **tier 1 only**, which is byte-for-byte HEAD's behaviour. Verified on
  `415_inline_images`: tier 1 only changes 1 paragraph, both tiers change 2.
* The dormant tool is therefore never more dangerous than the one it replaces — a run that turns
  the pass on does not silently inherit a −29.
* The extension stays in the tree with its number attached, so the next run starts from the
  measurement instead of re-deriving it.

## The general lesson for this class

The line box is real and it is one document: `415_inline_images` goes 41/42 -> 42/42 in Google. It
is not the corpus-wide lever the 22 Dec finding hoped for, for two independent reasons now both
measured: **only 19 of the 47 solo-18 documents carry the construct at all**, and **the repair
costs 29 LibreOffice documents a check**. A run that spends a corpus Google pass on this arm lands
one document and pays for it in the secondary renderer.

## What this run did not do

It did not measure Google on the remaining 13 reachable documents, and it did not switch
`P2W_LINEBOX` on. Switching it on moves `word/document.xml` in 112 documents and needs a
whole-corpus Google pass to land; this run had five live renders, not 112. The pass is landed
**dormant**, with the dead-code defect fixed and the reach measured, so that the next run starts
from a pass that works instead of one that silently did nothing.

## Reproduce

    P2W_LINEBOX=1 python3 -c "import sys; sys.path.insert(0,'tools/p2w-bench'); import linebox; \
        print(linebox.apply('/scratch/work/p2w/out/415_inline_images.docx', pages=1))"   # -> 2

    cp /scratch/work/p2w/out/415_inline_images.docx /scratch/output/probe.docx
    # upload -> GOOGLEDRIVE_CREATE_FILE(mimeType=google-apps.document, parents=[KavoPDF-Verify])
    #        -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType=application/pdf)
    python3 tools/p2w-bench/verify_google.py <source.pdf> <export.pdf> --docx <arm.docx>

## Artifacts

* `tools/p2w-bench/linebox.py` — tier 2 implemented and reachable, behind `P2W_LINEBOX_TIER2`
  (default off, so `P2W_LINEBOX=1` alone is unchanged from HEAD), with the top-margin ceiling
* `benchmarks/gverify/very-long-single-column-table.json` — re-measured on this build (45/47,
  `18_displacement`, `44_header_footer`), the one document the gate named as having no measurement
  of the bytes this change produces
* `benchmarks/gverify-lo/very-long-single-column-table.json` — its LibreOffice leg, 45/47
* `ATTEMPTS.json` — attempts 41 and 42 on `18_displacement`
