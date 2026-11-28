# 18_displacement: the rank-1 fallback branch is INERT on the 19 solo documents; the live lever is the deficit rule

**29 Nov 2026 · relay fixer slot 00:18 · repo `kavopdf/app` @ main, engine compiled on this pod.
No commit of the engine change, nothing deleted, `/scratch/input` untouched. The engine patch was applied,
compiled, measured against and then reverted; it stays in `PATCHES/18-small-dy-cellbefore.patch`.**

---

## 0. The answer in one paragraph

**The carry-over instruction — "TAKE 18_displacement RANK 1: the cell's `w:before` level, the accepted
placement at `:6911-6921` and the fallback at `:6923-6933`" — cannot pay on the population it names. On the
19 documents that fail `18_displacement` alone, **zero cells take the fallback branch**: 1,642 of 1,711
table cells take the accepted branch, 69 take neither (no measured baseline), 0 take the foot-of-row
fallback. The knob that *is* live on those same 19 documents is the branch immediately below it, the
**deficit rule at `:7010-7013`**: it overwrites `cellBeforeTw` on **758 of the 1,642** accepted cells, by a
median **+3.15 pt** (range +0.9 … +3.7). That is the branch `PATCHES/18-small-dy-cellbefore.patch` rescales,
and applying that patch to today's HEAD reproduces engine fingerprint **`f4ce54f257d15f1c`** — the exact
engine Google measured on 27 Nov (`74` CLEAN, `72` not worse, `71`/`22`/`price-list` unmoved). The patch is
therefore worth **+1 clean document, measured in Google**; what is still missing is the corpus-wide
regression pass, and this run got 30 of 213 documents through it before the slot ended.

## 1. The census, and how the list was derived

Derived, not assumed: for every `benchmarks/gverify/*.json`, keep the documents whose `failed` array is
exactly `["18_displacement"]`. 214 JSONs scanned, **19** documents. (`374_org_chart` is *not* a member —
its stored row fails `18` + `26` + `59`.)

Engine instrumented at `HEAD` behind `-Dp2w.cellcensus=<csv> -Dp2w.cellcensus.doc=<name>`, logging per
emitted table cell: branch taken, `boxTw`, `rowLineTw`, `wantPt`, `roomPt`, what the accepted formula would
have produced (clamped as at `:6915-6919`), the fallback's value, and the value finally emitted.

| branch | cells | share |
|---|---:|---:|
| accepted (`:6911-6921`) | 1,642 | 96.0 % |
| **fallback (foot of row, `:6923-6933`)** | **0** | **0 %** |
| neither (`cellSz == 0` / no measured baseline) | 69 | 4.0 % |

`70_magazine_drop_cap_photo_caption` emits no table at all (0 `<w:tc>`), so it has 0 cells of either kind.

**Consequence: forcing the accepted branch changes nothing on the 19. Predicted documents cleared: 0.**
Any future brief that ranks `:6923-6933` first on the strength of `403_crossword_puzzle`'s −7.7 pt is
ranking a branch that never runs on that document.

## 2. Where the fallback does fire — the whole corpus

129 of 214 documents emit table cells (13,484 cells). **102 cells take the fallback, in 7 documents:**

| document | cells | fallback | with a measured `wantPt` | Δ = accepted − fallback (pt) | gverify |
|---|---:|---:|---:|---|---|
| `600_reviewed_invoice_with_annotations` | 50 | 24 | 24 | −7.5 / −7.35 / −7.5 | fails 7 checks |
| `041122-Account_Opening_Form` | 632 | 22 | 0 | undefined | page_count_refused |
| `Account_Opening_Form_Fillable_filled` | 632 | 22 | 0 | undefined | page_count_refused |
| `newsletter-3col-header-footer` | 48 | 16 | 16 | −5.0 | fails 18+26+59 |
| `payslip-label-left-amount-right` | 84 | 8 | 8 | +2.2 | fails 17+18+46+53 |
| `374_org_chart` | 10 | 6 | 6 | −2.0 | fails 18+26+59 |
| `itr-computation-with-slab-table` | 130 | 4 | 4 | −2.92 | page_count_refused |

Reason the fallback fired: `want<base` 48, `no-baseline` 30, `no-baseline|multipara` 14, `want>room` 8,
`want<base|multipara` 2. **On 44 of the 102 there is no measured baseline at all**, so the accepted branch's
guard cannot pass there either — forcing it is arithmetically unavailable, not merely a no-op. Where it is
computable (58 cells) the fallback is worth **median −5.0 pt** against the accepted form.

## 3. The live lever: the deficit rule, and what the patch does to the 19

Per-document, on the 19 (`over` = accepted cells whose `w:before` the deficit rule overwrites):

| document | cells | over | over median (pt) | med_dy now | predicted | worst_dy | verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| `74_balance_sheet_indented_subitems` | 30 | 30 | 2.5 | +1.5 | **−0.2** | 4.6 | **CLEAN (measured 27 Nov)** |
| `table-with-no-header-row` | 208 | 0 | – | +0.7 | +0.7 | 4.0 | unmoved |
| `303_discharge_summary` | 20 | 0 | – | +0.9 | +0.9 | 3.1 | unmoved |
| `72_bank_statement_no_rules_right_amounts` | 90 | 71 | 1.7 | −1.0 | −2.7 | 3.5 | still fails (measured 27 Nov) |
| `balance-sheet-two-columns-of-figures` | 96 | 83 | 2.2 | −0.5 | −2.7 | 4.0 | still fails |
| `eway-bill` | 119 | 12 | 1.75 | −2.7 | −4.5 | 4.7 | still fails |
| `10_stamp_as_image` | 35 | 35 | 3.5 | −1.8 | −5.3 | 3.1 | still fails, **tail at risk** |
| `320_balance_sheet_statutory` | 79 | 0 | – | +7.2 | +7.2 | 16.2 | unmoved |
| `bus-timetable-station-left-times-right` | 165 | 165 | 3.15 | +4.2 | +0.9 | 5.9 | moved toward 0; **created 46 on 27 Nov** |
| `price-list-2col-dense-right-aligned` | 245 | 245 | 3.15 | +5.8 | +2.7 | 8.8 | moved toward 0, still fails |
| `71_invoice_space_aligned_no_rules` | 56 | 56 | 1.8 | +2.9 | +1.8 | 26.3 | unmoved at the check (27 Nov) |
| `35_four_typefaces_one_page` | 35 | 35 | 3.7 | −2.8 | −5.6 | 3.3 | still fails |
| `403_crossword_puzzle` | 14 | 14 | 2.1 | −7.7 | −9.0 | 10.6 | still fails |
| `341_shipping_manifest` | 300 | 0 | – | +2.4 | +2.4 | 21.4 | unmoved |
| `table-inside-two-column-page` | 48 | 0 | – | +8.0 | +8.0 | 69.2 | unmoved |
| `two-tables-stacked-with-no-gap` | 65 | 0 | – | −1.2 | −1.2 | 2.9 | unmoved |
| `306_clinical_protocol_synopsis` | 94 | 0 | – | −0.4 | −0.4 | 6.6 | unmoved |
| `30_mixed_font_sizes_one_baseline_txtpos` | 12 | 12 | 3.5 | +2.3 | +0.5 | 4.2 | still fails |
| `70_magazine_drop_cap_photo_caption` | 0 | 0 | – | +2.9 | +2.9 | 3.1 | unmoved |

The rescale multiplies by `LINE_BASE` (0.8), i.e. it lifts the cell by `0.2 × (rowHeightTw − cellBoxTw)`.
Predicted dy = measured dy − 0.2 × median shortfall, and it is a **prediction, not a Google measurement**,
for every row except `74`, `72`, `71` and `price-list`, which the 27 Nov run did render in Google.

**`74` is the one document this construct clears** — 30 of 30 cells overridden, median 2.5 pt, residual
inside `18`'s `clamp(0.35 × size, 1.5, 4.5)` tolerance. That matches `18-cellbefore-GOOGLE-BEFORE-AFTER-74-
CLEAN-72-NOT-WORSE-27NOV-fixer.md` exactly, and the engine fingerprint below confirms it is the same engine.

## 4. The patch reproduces the 27 Nov engine byte-for-byte

    $ git apply tools/p2w-bench/PATCHES/18-small-dy-cellbefore.patch      # applies clean at HEAD
    $ javac ... (engine + ConvertAll + ConvertOne)                        # builds
    $ python3 tools/p2w-bench/measure_gate.py
    engine docx a05b20eb05fe0fc8, tree f4ce54f257d15f1c

`f4ce54f257d15f1c` is the engine the 27 Nov run measured in Google. The content fingerprint, computed
independently by `regress.py`, is the proof that today's HEAD + this patch is the same code that produced
`74` 42/42.

## 5. Why it did not land — the corpus pass, measured, and the exact point it failed

    $ P2W_ENGINE_SRC=/scratch/work/CS python3 benchmarks/p2w.py --budget 240
    [19:28:13] soffice gave no render in 2s for: 322_mutual_fund_factsheet.docx, ... (12 of 12)
    [19:28:14] chunk 4: measured 30 of 231
    [19:28:14]   PARTIAL: 30 of 213 measured - writing RANKING.partial.csv, the published RANKING.csv is untouched

30 of 213 documents in 4 minutes; the soffice prerender returned nothing for a whole batch of 12 and had to
retry one at a time. At that rate the pass needs ~28 minutes, which does not fit the remainder of the slot.
**The published `RANKING.csv` was not touched** (the tool writes `RANKING.partial.csv` instead), and the
engine was reverted with `git checkout`, so the tree is clean for the next run. The cost of the attempt is
real and is stated: `p2w` invalidated and rebuilt its own `.docx` cache, which stood at 36/214 and now
stands at 94/214 — the next run pays the rest, and that cache is in `/scratch/work/p2w`, not in the repo.

## 6. What the next run should do, in order

1. **Do not re-derive rank 1.** `:6923-6933` has 0 cells on the 19; the census above is the evidence.
2. Re-apply `PATCHES/18-small-dy-cellbefore.patch`, rebuild, and run the corpus pass with
   `P2W_ENGINE_SRC=/scratch/work/CS` — **without that variable `p2w.py` builds `/scratch/work/p2w/repo`,
   which is a separate clone at `78fe0481` and does not carry the patch.** Measured this run: the first
   attempt measured the unpatched engine and reported nothing wrong.
3. Before committing, check the four documents the patch pushes *further* from zero (`10_stamp_as_image`
   −1.8 → −5.3, `eway-bill` −2.7 → −4.5, `72` −1.0 → −2.7, `balance-sheet-two-columns` −0.5 → −2.7) and
   `bus-timetable` (created `46_text_crossing_rule` on 27 Nov at 3.1 pt). A dy that moves inside an
   already-failing check is not a regression at the check level; a **new check** is, and `46` is the one
   this construct has already produced once.
4. The ungated patch is worth **+1 clean document, measured in Google**, not 7 and not 53.9.

## 7. Reproduce

    git apply tools/p2w-bench/PATCHES/18-small-dy-cellbefore.patch
    cd tools/engine-verify && /scratch/work/.p2w-jdk/jdk/bin/javac -nowarn -cp \
      "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
      -d out $(find ../../app/src/main/java -name '*.java') ConvertAll.java ConvertOne.java
    python3 tools/p2w-bench/measure_gate.py     # engine docx a05b20eb..., tree f4ce54f2...
