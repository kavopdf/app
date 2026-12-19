# ROW 1 `regression:mutual-fund-statement`: THE FOOTER PAYS 161 PT OF GROWTH GOOGLE DOES NOT CHARGE, AND IT LANDS 133 PT HIGH

**20 Dec 2026, relay fixer slot (02:19 IST). Stage B, pending 191. Row 1 taken, five arms measured on
both renderers, nothing landed. Every number below was produced by a tool this run, not remembered.**

---

## 1. What the row is

    pending.py row 1        regression:mutual-fund-statement   attempts 1 of 5
    share5 12.05 -> 19.50   (RANKING-BASELINE.csv -> RANKING.csv)
    Google on this engine   42/47, failing 18_displacement, 25_invisible_text, 44_header_footer,
                            59_shape_anchor, 66_table_cell_width
    Google displacement     med_dy 16.0, worst_dy 212.1, n_out 248 of 256 runs, 2 pages of a 2-page source

`measure1.py mutual-fund-statement` on the tree reproduces **share5 19.50, median 1.92, max 5.76**,
so `RANKING.csv` is current for this document and the row is real.

## 2. The mechanism, measured on the emitted bytes

The footer paragraph (`Page 1 of 2`) is the last flow paragraph on page 1. Its gap to the page's own
ink is written as `w:before`:

    engine at e46dc8b21^   w:before="5677" w:line="9"   w:lineRule="exact"    -> footer at 817.8 pt (source 811.4)
    engine in the tree     w:before="2452" w:line="240" w:lineRule="auto"     -> footer at 678.3 pt in Google

5677 - 2452 = **3225 twips = 161.25 pt** is the `cellGrowTw` the page is charged for the growth
Google adds inside table cells, and the footer's gap pays all of it. Google's own render of this
page shows the body only ~26 pt lower than the source (492.4 -> 518.6 at the first table line), so
the charge is about **6x the growth the renderer actually applies**. The footer therefore lands
**133 pt above** where the page drew it, in Google and in LibreOffice, and that is the whole of
`18_displacement` on this document.

## 3. Five arms, both legs

| arm | LibreOffice share5 | Google pages (source 2) | verdict |
|---|---:|---:|---|
| HEAD (tree) | **19.50** | **2** | the state being fixed |
| `-Dp2w.keepauto=0` | 19.50 | — (`.docx` byte-identical to HEAD, every zip entry) | no effect on this document |
| `-Dp2w.autoEm=1.10` | **0.31** (signature `clean/none`, median 1.44) | **2** | LO leg large win, Google page count held, Google footer still 682.6 |
| `-Dp2w.autoEm=1.05` | 1.26 | not rendered | worse than 1.10 on LO |
| byte arm: footer gap restored to 5677 | — | **3** | refuted: Google needs a shave, just not 161 pt |
| tree change: shave `min(cellGrowTw, cellGrowPinnedTw)` | 24.23 | not rendered | refuted on LO, worse than HEAD |

The engine at `e46dc8b21^` (before the page-count lever landed) reads **4.90** on this document, so
the 12.05 -> 19.50 rise is that landing's price and nothing else.

## 4. What is refuted, and what is left

* **Not a keepAuto problem.** `-Dp2w.keepauto=0` produces a `.docx` that is byte-identical to HEAD's
  on this document (every zip entry, by content), so it cannot be the lever here.
* **Not a gap that should be restored.** The byte arm that puts the gap back at 5677 tw renders
  **3 pages** in Google: the page genuinely needs a shave, because Google's body is ~26 pt taller and
  the footer's own two lines then cross the sheet.
* **Not the pinned-growth shave.** Narrowing the shave to `cellGrowPinnedTw` makes the LO leg worse
  (19.50 -> 24.23), so `cellGrowPinnedTw` is not smaller than `cellGrowTw` on this page.

What is left is the size of the charge, and it is the same question
`FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md` ends on: fit the charge
to `benchmarks/gverify/*.json` `displacement.med_dy` instead of asserting one line box per cell row.
On this document the charge is 161 pt against a measured 26 pt.

**`-Dp2w.autoEm=1.10` is the candidate this run measured and did not land.** It takes the row's LO
share5 19.50 -> 0.31 with the signature `clean/none` and holds Google at 2 pages, but it changes the
emitted box on every rewritten page, and this run could not re-measure Google's page count across the
corpus to prove no document becomes refused. Landing it without that is the trade Stage A exists to
forbid. **Next run: run `-Dp2w.autoEm=1.10` through the full corpus and a Google page-count pass
(`gpage.py`), then decide on the gate.**

## 5. A correction this run had to make to itself

The first three Google arms of this run (`keepauto=0`, `autoEm=1.10`, `autoEm=1.05`) all read **4
pages**, and the reason was not the arms: the engine binary was still the `e46dc8b21^` build from the
bisect, because `git checkout HEAD -- DocxWriter.java` restores the source and does **not** rebuild.
Every arm was re-measured after `build-engine.sh` and only the numbers in section 3 are quoted. A
measurement is only true for the binary it ran on - the same rule as §4b of OWNERSHIP, one step down.

## 6. The corpus-wide fit this run's second agent produced

The same question asked of all 244 records (`benchmarks/gverify/*.json`, `displacement.med_dy`),
one-parameter model `med_dy = k * lines * size`, least absolute deviation:

    fitted k             0.0180 em/line   (bootstrap 95% CI 0.0100 - 0.0220)
    median of per-document ratio 0.0244 em/line
    MAE of the fit      28.63 pt
    MAE at 1.18 em     578.60 pt   (20.2x the fit)
    MAE at 1.15 em     563.37 pt   (19.7x the fit)
    MAE at 0.03 em      29.94 pt   (1.05x the fit)

At 1.18 em the model over-predicts on 220 of 221 estimable documents, median overshoot 34.6x.
`mutual-fund-statement` measures **0.0189 em/line** on its own out-runs; the charge this run found
in its emitted bytes (161 pt over the page) is **0.1906 em/line - 10.1x** what the document shows.

Two findings from that fit that bound what may be built next:

* **`med_dy` does not grow with page depth.** Pearson r(med_dy, lines*size) = **-0.123**, which is the
  opposite sign to the defining prediction of any per-line charge. So a per-line constant is a SCALE
  estimate, not a validated predictor, and a run that lands one has not explained the drift.
* **Two splits are real but small.** `23_line_pitch` failures carry 0.0858 em/line against 0.0199 for
  the rest (MWU p = 0.0002) and multi-page documents invert the sign (p = 2.1e-07); fitting k
  separately in each group improves MAE by at most 2.1%.

Full tables and the script's own output: `/scratch/input/CHARGE-FIT-20DEC.md` from this run's agent
(returned as `CHARGE-FIT-20DEC.md`; a later run should commit it into FINDINGS/).

## 7. The blast radius of the candidate, measured

`-Dp2w.autoEm=1.10` is not a narrow arm. Counted on the converted corpus in `/scratch/work/p2w/out`:

    documents converted          244
    using lineRule="auto"        185

so the arm changes the emitted box on up to **185 of 244 documents**, not on the 40 the page-count
lever touched. That is why it is not landable inside a slot that cannot also re-measure Google page
counts: the proof it needs is a `gpage.py` page-count pass over ~185 documents (about 740 Drive
calls), and without it a page count could move on any of them and re-open Stage A.

It moves the top three pending rows on the LibreOffice leg, measured this run:

    mutual-fund-statement                 19.50 -> 0.31   (baseline 12.05)  Google 2 of 2 pages, rendered
    payslip-label-left-amount-right        9.27 -> 5.52   (baseline  5.59)  not rendered
    06_rect_paid_stamp_red_transparent     3.66 -> 1.90   (baseline  0.00)  not rendered

That is a real signal on the queue's head, and the next run's first job is the page-count pass that
turns it into a decision.
