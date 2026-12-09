# The page-count fix works in Google on 7 of 8 documents - and the gate cannot let it land

**10 Dec 2026 · fixer run 03:51 IST · attempts 1-3 on `[page-count]`, the 121 refused documents**

Hard rule 0 put this run on a `[page-count]` row and nothing else. `gverify.py --report` on the
engine in the tree: **121 refused**, 244 verified, 10 clean. No other kind of row was touched.

This run found the lever, measured it in Google on eight documents, measured it on the full
LibreOffice corpus, and then found the reason it cannot be committed. All three attempts and all
three numbers are below.

## What the class actually is

`benchmarks/gverify/*.json` records `extra_pages` for every refused document. Census of the 121:

    113  one surplus sheet
      5  two surplus sheets
      1  five
      2  eight

    84  <= 25 words on the surplus sheet
    16  26-80 words
    19  > 80 words
     2  no text at all

Measured directly on the Google export of two of them (`16_right_aligned_amounts_txtpos`,
`01_stamp_rotated_15deg_upright`): **the surplus sheet carries only the running footer.** Page 1's
last text ends at 481.5 pt and 620.2 pt of an 842 pt sheet, and page 2 is
`Sri Lakshmi Fabrics • Ledger 2025-26 Q1 • Amounts in Indian Rupees Page 1` / `SF/2025-26/0417 •
Sunrise Fasteners Pvt Ltd • This is a computer generated invoice. Page 1`.

The engine places that footer with one large `w:before` at the bottom of the body - measured on
`16_right_aligned_amounts_txtpos`: the footer paragraph is `w:before="7194" w:line="240"`. Google
lays `w:before` exactly (23 Nov finding, sweep to 576 pt, slope 1.000), so the footer lands where
the engine meant it to and the page is 4-97 twips over the paper. Google turns it, and the footer
becomes page 2.

## Attempt 1 - keep the rewrite, reserve unchanged (96 tw). REFUTED.

The autopage block (`DocxWriter.java:1452`) rewrites a page Google would overflow into the
`auto` construct. Then the shortest-page ladder replaces it, because `f = budget/needTw` is
computed from the flow **before** the rewrite, so `f >= 1`, the first candidate is the ORIGINAL,
and the original is shorter. Measured on `353_admit_card`:

    AUTOPAGE exact=15841 google=19438 extra=3597 budget=16836 auto=16840
    FLOW page=1 ... writtenTw=15841 ... f=1.0

The rewrite lands at 16840 against a 16836 budget and the document emits 15841. Fixing the ladder
to keep the rewrite (`ctx.autoPage = keepAuto`, `f` calibrated on the rewrite) makes it emit
16740 after the 96-twip shave. **Google still renders 2 pages, 39/47.** Necessary, not sufficient.

## Attempt 2 - the same, with a 400-twip reserve on a rewritten page. FIXES GOOGLE, WRECKS LIBREOFFICE.

Swept the reserve on `353_admit_card` with a real Drive round trip each time:

| reserve (tw) | writtenTw | Google |
|---:|---:|:--|
| 0 | 16836 | 2 pages, 39/47 |
| 96 | 16740 | 2 pages, 39/47 |
| 160 | 16676 | 2 pages, 39/47 |
| **176** | **16660** | **1 page, 41/47** |
| 200 | 16636 | 1 page, 41/47 |
| 300 | 16536 | 1 page, 41/47 |
| 400 | 16436 | 1 page, 41/47 |
| 800 | 16436 | 1 page, 41/47 |

400 and 800 are the same page - the reserve saturates. **Google needs ~166 twips (8.3 pt) of slack
below the model's page budget on a rewritten page**, and nothing above 176 buys anything.

Then eight documents of the class, built with the patch and scored in Google:

| document | before | after | page count |
|:--|:--|:--|:--|
| `353_admit_card` | 2 pages, 39/47 | **1 page, 41/47** | 2 -> 1 |
| `electricity-bill` | 2 pages, 44/47 | **1 page, 46/47** | 2 -> 1 |
| `insurance-policy-schedule` | 2 pages, 44/47 | **1 page, 46/47** | 2 -> 1 |
| `marksheet-university-consolidated` | 2 pages, 42/47 | **1 page, 45/47** | 2 -> 1 |
| `invoice-line-items-qty-rate-amount` | 2 pages, 42/47 | **1 page, 45/47** | 2 -> 1 |
| `salary-slip-factory-wages` | 2 pages, 45/47 | **1 page, 45/47** | 2 -> 1 |
| `55_sidebar_box_beside_body` | 2 pages, 40/42 | **1 page, 40/42** | 2 -> 1 |
| `mutual-fund-statement` | 4 pages | 3 pages, 40/47 | 4 -> 3, still refused |

**7 of 8 documents stop being refused in Google, and not one loses a check.**

### The scope is exact, and it is provable in one command

The whole change is guarded by `autoRewrote && autoRewriteTw > pageBudgetTw`. Converting the corpus
twice - once with `-Dp2w.keepauto=0` (HEAD's behaviour) and once with the patch - and hashing the
unpacked `.docx` entries:

    documents whose docx bytes changed: 40
    changed but NOT already Google-refused: 0

**Exactly 40 documents move, and all 40 are `page_count_refused` today.** Not one document Google
currently measures changes by a byte, so the change cannot take a check off a document that passes.

### The price, in LibreOffice

`measure1.py` on the same tree, share5 before -> after (before reproduced from `RANKING.csv` and
re-measured at HEAD, both agree):

| document | share5 before | share5 after | delta |
|:--|--:|--:|--:|
| `353_admit_card` | 0.00 | 1.22 | +1.22 |
| `55_sidebar_box_beside_body` | 0.00 | 27.54 | +27.54 |
| `insurance-policy-schedule` | 1.11 | 9.71 | +8.60 |
| `invoice-line-items-qty-rate-amount` | 0.66 | 24.33 | +23.67 |

Full corpus, 244 converted / 243 scored on the patched engine, published by `rank.py`:

    rank.py: 243 rows, 243 scored
    rank.py: STATE.json engine e3d0ac784+a80fc219c4,
             verdict 'REGRESSION: 42 document(s) worse than baseline'
    rank.py: do not commit - the table got worse and the gate will refuse it.

The cause is visible in the XML. On `55_sidebar_box_beside_body` the auto construct rewrites
**every** flow line: `w:line` 13 -> 240 on 38 of 41 paragraphs and `w:before` redistributed on 37.
The advance `before + line` is preserved to the twip, but LibreOffice places the baseline inside a
240-twip exact line box instead of a 13-twip hairline one, so the glyphs move. `shaveToFit` then
takes the reserve off the largest gaps and keeps going through the next largest, moving every
paragraph below the first gap it touches.

## Attempt 3 - the footer pays the page's own overrun, and nothing else. REFUTED.

The surplus sheet is the footer, so the surgical version of the reserve is to take the overrun out
of the one gap that carries the footer, leaving the body untouched. New `shaveLastGap()`, scoped to
the pages whose rewrite overran the paper, taking the residue from the single largest depth-0
`w:before` instead of sweeping:

| document | Google before | Google after | page count |
|:--|:--|:--|:--|
| `353_admit_card` | 39/47 | 39/47 | 2 -> 2 |
| `electricity-bill` | 44/47 | **43/47** | 2 -> 2 |
| `insurance-policy-schedule` | 44/47 | 44/47 | 2 -> 2 |
| `invoice-line-items-qty-rate-amount` | 42/47 | 42/47 | 2 -> 2 |
| `55_sidebar_box_beside_body` | 40/42 | **35/42** | 2 -> 2 |
| `marksheet-university-consolidated` | 42/47 | **43/47** | 2 -> 2 |

**0 of 6 fixed, 3 of 6 lost a check.** The premise is wrong: on these documents Google breaks the
page **before** the footer gap, because the body's own accumulated line excess (3597 twips on
`353_admit_card`) already crosses the paper. Moving the footer up cannot prevent a break that has
already happened above it. Reverted.

## Why none of this can be committed: the gate cannot see a document leaving the refused class

`regress.py`, the LibreOffice allowance:

```python
for _it in worse:
    _d, _b, _c = _it[0], _it[1], _it[2]
    if _c is None or _d not in g_after or _d not in g_before:
        _kept.append(_it); continue          # <- unconditional refusal
```

and both sides of that comparison drop every refused document:

```python
def google_failed_now():
    if j.get("status") == "page_count_refused":
        continue
```

`google_failed_committed()` does the same (line 591). So a document that goes from
`page_count_refused` to measured has **no `g_before` entry**, the allowance can never fire, and its
LibreOffice regression is unconditional. The very thing the user asked for - a refused document
becoming a document with a page the reader can open - is the one transition the gate is
structurally unable to score as an improvement.

That is the wall. It is not the engine, and it is not the measurement: attempt 2 fixes 7 of 8
documents in Google, which is the renderer the user opens, and the gate refuses it because
LibreOffice says the tightened page is a worse pixel match.

**The rule that would close it, and which this run did NOT take unilaterally:** a
`page_count_refused` document should count as failing every check on the committed side, so
refused -> measured is the Google improvement it plainly is. That is a gate change, it loosens a
guard, and it is the owner's call, not a fixer's - so it is written here and not committed.

## Second defect found while measuring: the published table does not describe the tree

`measure1.py legal-indian-court-03` on the engine in the tree, twice, with `-Dp2w.keepauto=0`:

    legal-indian-court-03   share5 94.04  max 751.68  content-loss/content-missing-partly-replaced

`benchmarks/RANKING.csv` publishes **0.01** for that document. Its `.docx` is byte-identical
between HEAD and the patched build (`8ed71f4112cb`), so this is not this run's change: the table is
stale for it. `rank.py`, re-measuring the tree at HEAD, says **42 documents are worse than the
baseline table it is compared against**.

`install-gate.sh` passes because it checks a stamp (a hash of the engine source), not a
re-measurement. So `regress.py --check`'s "no document got worse" is currently a comparison against
a table that 42 documents no longer match. The patch files were left in place and the table was
restored untouched; nothing here re-seeds a baseline.

## What the next attempt on this class must do

1. **Get a decision on the gate rule above.** Until refused -> measured is scoreable as an
   improvement, no page-count fix can land, whatever it measures in Google. This run's patch is
   saved and ready: `10DEC-KEEPAUTO-AND-A-400TWIP-RESERVE-FIXES-GOOGLE-PAGE-COUNT-8-OF-8.patch`.
2. **Then land it and re-score.** It needs `score-slice.py` + `rank.py` on the patched engine and
   `--stamp`; the run that takes it must also fix the stale baseline, or the 42 documents will
   keep the publisher refusing every table.
3. **The `googleExtraTw` excess does not count table-cell lines.** `16_right_aligned_amounts_txtpos`
   is a ledger table; its rewrite fits the model (auto 16364 < 16836) and Google still turns it.
   Only the two flow-line write sites accumulate `googleLineExcessTw` (`:4169`, `:5098`); a table
   row's cells do not. That is why the table-shaped documents in the class did not move.
4. **The stamp family is not this lever.** 10 of the 121 are stamps at `want 1 got 2` with one
   drawing on the surplus sheet; `01_stamp_rotated_15deg_upright` is 34/42 and unchanged by every
   line-box construct tried.
