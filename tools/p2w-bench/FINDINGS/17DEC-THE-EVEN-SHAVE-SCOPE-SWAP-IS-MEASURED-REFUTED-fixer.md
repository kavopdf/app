# U1 (the even-shave scope swap) is measured REFUTED - and the instrument that refutes it is now in the tree

17 Dec 2026, fixer run, slot claimed 01:59. Engine `b7c0aa5cdc44e916`, HEAD `2d4fd6d04`.

The arm: `FINDINGS/PAGECOUNT-UNTRIED-ARMS-17DEC-agent.md` rank 1 - replace
`carriesRtlText(pg)` in the even-shave guard (`DocxWriter.java:2874`) with `!ctx.autoPage`, so
`shaveEvenly` also fires on Latin pages. It was ranked first on the claim that on
`itr-computation-with-slab-table` the arm "names `wantTw` ~744 tw and takes <=128 tw from each of
10 top-level gaps (stock 1 115 tw, cap 799 tw)", i.e. that the page's gaps can pay its Google
excess in full.

## What was done

1. An instrument, `evenShaveCensus(CharSequence)`, added beside `shaveEvenly` and printed under
   `-Dp2w.debugGaps`. It walks the same positions `shaveEvenly` moves and reports
   `gaps / total / cap` per page plus `written / budget / extra / over / rtl / auto`. It writes
   nothing. Without it, every arm in this family is scoped by two numbers that no tool printed, so
   each run re-derived them by reading the code - which is not a measurement.
2. The engine built (7 s), the seven refused documents converted with `-Dp2w.debugGaps=1`, and the
   census read off stderr.
3. The arm itself applied (`!ctx.autoPage`), engine rebuilt, the same eight documents converted,
   `word/document.xml` hashed and the LibreOffice page count measured.
4. The arm reverted, engine rebuilt, `310_court_judgment` re-converted: its `document.xml` hash is
   back to `810dd79176d10499`, which is HEAD's. **The instrument is byte-neutral** - it changes no
   document, only what a run can see.

## The census - the numbers the arm was ranked on

`cap` is the most the page's top-level gaps can give under `EVEN_SHAVE_STEP_TW` (128 tw/gap).
`shaveEvenly` returns 0 and writes nothing when `cap < over` (`DocxWriter.java:1092`). So
**`cap < over` means no dose of this arm can touch that page at all.**

| document | Google | pages | `over` per page (tw) | `cap` on those pages | can the arm fire? |
|:--|--:|--:|:--|:--|:--|
| `itr-computation-with-slab-table` | 1 -> **2** | 1 | 1111 | 920 | **NO** - cap < over |
| `script-devanagari-heavy-08` | 1 -> **2** | 1 | -1328 (slack) | 1536 | **NO** - not over |
| `eq-matrix-05` | 1 -> **2** | 1 | -3829 (slack) | 1600 | **NO** - not over |
| `330_cad_drawing_sheet` | 1 -> **2** | 1 | -765 (slack) | 730 | **NO** - not over |
| `041122-Account_Opening_Form` | 9 -> **12** | 9 | 17983, 13795, -9841, 14732, 23790, 22371, 81, 40, -4370 | 6395, 6184, 1147, 6325, 9856, 9728, 0, 348, 768 | only the 40-tw page (348 cap) - 0.03% of the 3 sheets owed |
| `Account_Opening_Form_Fillable_filled` | 9 -> **12** | 9 | 16276, 13795, -9841, 14732, 23790, 22371, 81, 40, -4370 | 5896, 6184, 1147, 6325, 9856, 9728, 0, 348, 768 | same - 40 tw against 3 sheets |
| `Prakashan_Print_Fidelity_Handbook` | 10 -> **12** | 10 | -5557, -11521, -10320, -8007, 86, -12953, 7292, 1000, 10704, -177 | 1024, 630, 1152, 768, 1132, 640, 3211, 1070, 909, 968 | only the 86-tw and 1000-tw pages - 1 086 tw against 2 sheets |
| `310_court_judgment` (**not refused**, clean) | 1 | 1 | **1193** | **2939** | **YES** - and this is the document the arm is already measured to destroy |

The ranking's `wantTw 744 / cap 799` for `itr` does not exist on this engine: `over` is 1111 and
`cap` is 920, so the gap is 191 tw the wrong way and the arm returns 0. **The document the arm was
ranked first on cannot fire.**

## What the arm actually does, measured

Applied (`!ctx.autoPage`), engine rebuilt, eight documents converted, `word/document.xml` compared
against HEAD's bytes, LibreOffice page count measured:

| document | `document.xml` HEAD -> arm | LO pages HEAD -> arm | source pages |
|:--|:--|:--|--:|
| `itr-computation-with-slab-table` | `6f9988f6e860a3f4` -> unchanged | 1 -> 1 | 1 |
| `330_cad_drawing_sheet` | `b16da2fd4d5478be` -> unchanged | 1 -> 1 | 1 |
| `script-devanagari-heavy-08` | `9534e27718de2e9a` -> unchanged | 1 -> 1 | 1 |
| `eq-matrix-05` | `f8180b4ed88dd850` -> unchanged | 1 -> 1 | 1 |
| `310_court_judgment` (clean) | `810dd79176d10499` -> **`a63dcb30f99345e7`** | 1 -> 1 | 1 |
| `041122-Account_Opening_Form` | `eb49bacc387c0f0b` -> **`226588aa1ca6865f`** | 9 -> 9 | 9 |
| `Account_Opening_Form_Fillable_filled` | `69cbd546c14aa094` -> **`25b2486a009b162a`** | 9 -> 9 | 9 |
| `Prakashan_Print_Fidelity_Handbook` | `7518003d94cb3b4d` -> **`51c5c5041da05072`** | 10 -> 10 | 10 |

`eq-matrix-05`'s HEAD bytes read `f8180b4e` in this table and `a8490b6b` in the store, and that is
**not** the arm: a fresh conversion of the unmodified engine gives `f8180b4e` too. The stored
`a8490b6b` came from the corpus build at 02:04 on the same engine, so that one document is not
reproducible across two conversions of one build - see "not established" below.

**Result: four documents changed bytes, zero page counts moved on either leg, and zero of the seven
refusals cleared.** The one document whose whole page the arm shaves evenly is
`310_court_judgment`, which is not refused and which this same mechanism is already measured to
cost `share@5px` 1.01 -> 58.69 (`DocxWriter.java:1119-1120`, measured 12 Dec).

The arm is exactly backwards: it cannot reach the pages that are over by more than their gaps can
pay - which is every refused page - and the only page it can reach in full is a page Google already
renders correctly.

## Verdict

REFUTED, reverted, not committed. The one-line change is not in the tree; the instrument is.

Do not re-propose the even-shave scope swap unchanged. A future arm on this mechanism needs a
*scope that names a refused page*, and the census above says the pages that need it have
`cap < over` by 191 tw to 9 000 tw - so the mechanism itself, not its scope, is what is wrong:
the page's top-level `w:before` stock is not where the surplus sheet comes from.

## Not established, stated rather than guessed

* **Why `eq-matrix-05` is not reproducible.** Two conversions of one build on one engine give the
  same `document.xml` (`f8180b4e` twice, measured), but the corpus build's copy is `a8490b6b`. The
  likely cause is the OCR sidecar (`<name>.pdf.ocr.json`) being regenerated between builds, since
  the four documents that differ are the image-heavy ones. Not measured this run; the store's
  `docxml` key is what decides whether a verdict is "current", so this deserves its own run.
* **Google's page count under the arm** - not measured. A Drive round trip per document was not
  spent on an arm whose pages LibreOffice does not move and whose every refused page fails its own
  `cap < over` precondition. The refusal is a page-count overflow; a mechanism that cannot touch the
  page cannot clear it.
