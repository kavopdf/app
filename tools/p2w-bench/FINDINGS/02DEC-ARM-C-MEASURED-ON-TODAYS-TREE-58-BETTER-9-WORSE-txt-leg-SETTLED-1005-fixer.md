# Arm C on today's tree: 58 better, 9 WORSE against today's published table; the txt leg is settled and stamped

**02 Dec 2026, fixer slot 08:50.** Fresh full-corpus score of arm C on engine `d4b5adcfa329eeff`.

## 1. The previous run's stamp does not describe this tree

Arm C was measured on 02 Dec 07:20 at engine `0b930c84d8717c6f`. HEAD's docx fingerprint is
`2d7332b40254490c`; HEAD + the arm C patch is `d4b5adcfa329eeff`. The patch in
`FINDINGS/02DEC-ARM-C-CELLFILL-DISABLED.patch` therefore does **not** reproduce the engine the
07:20 table was taken on (the fingerprint hashes source bytes, so the comment text alone is enough
to move it). The arm C table could not be reused, so the corpus was converted and scored again.

    build          bash tools/p2w-bench/build-engine.sh              40 s
    convert        corpus-convert.py --ensure -j 4                  51 s (214/214, cached for d4b5adcf)
    score          score-slice.py x7, ~250 s each                    ~28 min for 202 documents
    txt re-measure restamp_txt.py --run --budget 150                147 s (214/214)

## 2. What arm C does on this tree — measured against the table in the repo today

`benchmarks/RANKING.csv` (engine `2d7332b40254490c` = HEAD) compared with
`RANKING.partial.csv` (202 documents on `d4b5adcfa329eeff`), same documents, share5:

| | value |
|:--|--:|
| documents compared | 202 |
| mean share5 | **6.0561 -> 5.0730** |
| better | **58** |
| worse | **9** |
| same | 135 |
| at share5 0.00 | **46 -> 69** |

The nine that get worse, in share5 points:

| document | before | after |
|:--|--:|--:|
| 600_reviewed_invoice_with_annotations | 51.25 | 52.77 |
| itr-computation-with-slab-table | 38.49 | 40.71 |
| purchase-order | 14.34 | 16.63 |
| 68_journal_wide_table_spanning | 5.29 | 12.09 |
| marksheet-subject-left-marks-right | 2.15 | 8.69 |
| 370_offer_letter | 7.63 | 8.58 |
| 76_devanagari_table | 6.25 | 8.04 |
| salary-slip-corporate | 2.45 | 4.04 |
| gst-invoice-3line-items | 1.12 | 1.42 |

**This is the correction the 07:20 run could not make.** Its `rank.py` verdict was `OK: no
regressions against baseline` because the ratchet's floor is the **15 Nov baseline**, which every
one of these nine is still above. Against the tree as it stands today, nine documents get worse.
That is not the same statement, and the difference is exactly what "no document gets worse" means
when the reference is today rather than six weeks ago.

**What this does not settle.** Whether the nine are a real visual loss or a scorer artefact: share5
is a LibreOffice-proxy SSIM-share, and this project's rule is that Google is the truth. The nine
have not been measured in Google. A Google render of those nine, arm C against HEAD, is the
measurement that decides whether arm C lands as-is, lands with the nine excepted, or is refuted.
`68_journal_wide_table_spanning`, `76_devanagari_table` and `600_reviewed_invoice_with_annotations`
already have HEAD-side Google rows in `benchmarks/gverify/`, so three of the nine have a before
number to compare against.

## 3. The txt leg is settled, and the premise the 07:20 run recorded is WRONG

The 07:20 run wrote: "no `.txt` byte can come from that file" (`DocxWriter.java`), and proposed
teaching `scope.py` that a `DocxWriter`-only edit cannot move the txt table. **That premise is
false, and it was disproved by measurement, not argument.**

- `DocxWriter.orderStamps` mutates `page.blocks`; `TxtWriter` walks `page.blocks`;
  `ReadingOrder.java:61` calls `DocxWriter.orderStamps` *before either writer runs*
  (`ConvertAll.java:70`). So a method that lives in `DocxWriter.java` shapes the `.txt`.
- Measured: neutering `orderStamps` (`if (true) return;` at `DocxWriter.java:5104`) changed
  **11 of 214** `.txt` files — the `01_`..`13_` stamp documents and `43_red_stamp_over_black_text`.
- `regress.py`'s own comment already says this, and `scope.py` already keys
  `"DocxWriter.orderStamps": "both"`. The gate refused because the hunk sits in `cellParasTw`,
  a method `scope.py` has no entry for, so it falls back to scope `both` — the instrument
  behaving correctly on an input it cannot attribute.

**So the correct unblock is a measurement, not a scope rule.** Done this run:

    restamp_txt.py --run --budget 150   214 scored in 147 s
    restamp_txt.py --report             214 scored | 0 newly clean, 0 newly failing, 214 unchanged
    restamp_txt.py --apply              RANKING-TXT.csv 214 rows, 211 of 214 clean (98.6%)
    regress.py --stamp --only txt       stamped txt to engine 78186dcd39d9be72

`RANKING-TXT.csv` and `RANKING-TXT-BASELINE.csv` came back **byte-identical** (`git diff --stat`
shows only `STATE-TXT.json` and the new `RESTAMP-TXT.jsonl`), so the ratchet's floor is untouched
and the "arm C is txt-inert" claim is now a measurement rather than a hope. **A `scope.py` entry for
`cellParasTw` was considered and rejected**: it keys on the method name, so it would assert that no
future edit to that method can move the `.txt`, and it would leave the txt leg passing on
`scope.py`'s word instead of on a measurement. The re-measure costs 2.5 minutes.

## 4. Where the landing stands

| leg | state |
|:--|:--|
| txt | **unblocked and stamped** — 214/214 re-scored, 0 changed, 211 clean |
| docx | **incomplete** — 202 of the 212 `rank.py` expects, on `d4b5adcfa329eeff` |
| Google | **blind** — no arm C document has been measured in Google |

The 10 missing docx documents are not a scoring bug: `324_loan_amortisation_schedule` gives no
LibreOffice render at all (`prerender: gave no render in 41 s - SKIPPED on this and every later
call (2/2 failures recorded in PRE/.soffice-fail)`), and the remainder are the large multi-page
documents that need more than one 250 s slice each. `rank.py --dry-run` refuses the partial table
with `REFUSED: measured 202 document(s), the corpus expects 212`.

## 5. What the next run does, in order

    python3 tools/p2w-bench/score-slice.py --budget 250        # x2 until "remaining 0"
    python3 tools/p2w-bench/rank.py                            # compare to the 15 Nov floor AND to today
    # decide the nine: gverify them arm C vs HEAD, or except them, or refute arm C
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

## What would prove this finding wrong

- A rerun of the 202-document comparison that does not reproduce 58/9/135, or a `share5` for one of
  the nine that matches today's table (then the drift is the scorer, not the engine).
- A Google render in which the nine are unchanged or better — that would make the nine a LibreOffice
  artefact and arm C landable as-is.
- A `DocxWriter`-only edit that leaves all 214 `.txt` files identical — that would restore the 07:20
  premise and make a `scope.py` rule defensible.
