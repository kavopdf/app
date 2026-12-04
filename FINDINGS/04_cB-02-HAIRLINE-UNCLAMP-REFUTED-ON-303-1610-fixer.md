# The sub-floor hairline unclamp is refuted where it is live - 70_magazine goes 6 -> 17 runs out

**04 Dec 2026, fixer slot 16:05. Class: `18_displacement` (taken from `pending.py`'s 33 one-check
documents, where 24 fail this check alone). Engine control `ffc0602ac3221d26`; probe `6eab15c3ed6d4ea2`.
Google number from `probe-docx.sh`, i.e. a real Drive convert + PDF export scored by `verify_google.py`.**

## 1. The hypothesis, written before the build

`04_cB-01-BODY-PARAGRAPH-SUBFLOOR-CHARGE-04DEC.md` measured that Google charges a body paragraph's
sub-floor exact line box at `0.069 x run size`, while `DocxWriter.hairlinePt()` clamps the box at
`0.6485 pt` for every run above 9.4 pt. The price of the clamp is `0.069*size - 0.6485` per line, one
sign, accumulating down the page: **+0.0415 pt per line at 10 pt**. On a 45-run page that is
+1.87 pt — the same order as the residual `18_displacement` reports on the cheapest documents.

Prediction (`/tmp/prediction.md`, committed beside this file): removing the clamp
(`return HAIRLINE_EM * Math.max(1f, size);`) makes the declared box equal the charge, the drift goes
to zero, and `303_discharge_summary` — n_out 4 against a budget of 3, worst run 3.05 pt against a
1.81 pt tolerance, i.e. **one run over** — clears to 47/47.

## 2. The measurement, and the error in this run's own first reading

**Correction, same slot, 16:44.** The 303 probe below is *inert*: every run on that page is 7-9.5 pt,
and the clamp only binds above `0.6485 / 0.069 = 9.4 pt`, so both the clamped and the unclamped box
round to the same `w:line` (13 tw). The 0.01 pt move is the patch not being reachable on that
document, not the law being wrong. 303 was the wrong document to price this on. Two documents where
the patch is live were measured immediately afterwards, and they are the real result.

| `303_discharge_summary` | control (store, 05:58) | unclamped (17:06) |
|:--|--:|--:|
| checks | 46/47 | **46/47** |
| failing | `18_displacement` | `18_displacement` |
| med_dy | +0.9 | +0.8 |
| worst_dy | +3.05 | **+3.04** |
| n_out / budget | 4 / 3 | **4 / 3** |
| the four out-runs | `Resident Medical Officer`, `Dr. Meera Krishnan, Consultant`, `WARNING SIGNS…`, `FOLLOW UP`, all +2.73…+3.05 | **the same four, all +3.04** |

The engine emitted a different `document.xml` (content hash `ab2f638a` on the probe, versus the store's
build) and Google scored it: the change is real, it is not inert, and it moves the page by **0.01 pt**.

## 2b. The valid test — two documents where the box actually changes

| document | run sizes | store (control) | unclamped probe | verdict |
|:--|:--|:--|:--|:--|
| `57_centred_title_page_left_body_pages` | 10-18 pt, `w:line` 14/25 tw | 39/42, med_dy −34.0, worst 69.4, n_out 15 | 39/42, med_dy −34.3, worst 69.3, n_out 15 | unchanged |
| `70_magazine_drop_cap_photo_caption` | drop caps, `w:line` to 21 tw | 41/42, med_dy +2.9, worst 3.1, **n_out 6** | 41/42, med_dy **+7.7**, worst 7.9, **n_out 17** | **WORSE - 2.8x the runs out** |

`70` is the decisive one: the patch is live (its `w:line` rises to the charge), the page moves, and it
moves the wrong way — the runs out go 6 → 17 and the median displacement 2.9 → 7.7 pt. The clamp is
**load-bearing**, exactly as its own comment argues: above the floor Google charges the box
quadratically, so declaring the full charge makes large type run long.

## 3. What is now true

**The clamp stays.** `70_magazine_drop_cap_photo_caption` is 2.8x worse without it, so `hairlinePt()`
must not be unclamped to the 0.069 em charge, and the price the clamp pays (0.0415 pt/line at 10 pt)
is the cheaper error. **And the sub-floor charge is not `18_displacement`'s mechanism on these
documents**: on 303, whose runs are all ≤ 9.5 pt, the whole-page drift the law predicts is under
0.01 pt per line and the four out-runs sit in one block at +3.04 pt with `med_dy` +0.8 - the failure
is concentrated, not accumulated.

The 0.069 em law stands as measured in `04_cB-01` (7 documents, 100+ line pairs, 41 exact). What this
run adds is its **ceiling**: on a page whose runs are 7-10 pt, the whole-page drift it predicts is
under 2 pt, and the documents that fail `18_displacement` by 3 pt are failing by a block, not by a
drift. **Do not spend another run unclamping the hairline to fix `18_displacement`** - it is refuted on a
document where it is live, not merely on one where it is inert.

## 4. The lead this leaves, and it is the same one two other findings point at

Four runs on one line of the sheet, all at the same +3.04 pt: `303`'s signature block. The paragraph
carrying it (`w:before="6740" w:line="10" w:lineRule="exact"`, `w:ind left="1546"`, two fields joined
by a tab at `w:pos="7703"`) sits below a right-aligned short line (`WARNING SIGNS…`, `w:before="349"`).
That is a block placed by `w:before` after a right-aligned line, and it is **3 pt low as a block**,
which is the shape `18ra-01` also found ("the residual is above the table") and `18-CAUSE-A` found
("whole rows, one identical dy"). A rule that can only move rows or only change the page's drift
cannot reach a block like this. The next run on this class should read this block, not the row ladder.

## 5. Cost

Build + compile 3 min, one Google probe **21 s** end to end (`probe-docx.sh`, which publishes to the
`probe-docx` branch and converts on arrival). The probe cost is small enough that a run should price
every hypothesis this way before writing a rule.
