# 02 Jan 2027 — what autoTw leaves out on 07 and 360, and what 341 actually does

**Answer in one line.** The term missing from `autoTw` is the **table-row growth** — the twips by
which a row comes out taller than its `w:trHeight` because Google lays a cell's paragraph at
`w:before + its own line box` (and wraps the cell's text) while `spacingTw()` charges a table by
`w:trHeight` alone. Measured live through Google: **716 tw on 07_stamp_over_table, 2116 tw on
360_restaurant_menu, 398 tw on 341_shipping_manifest** — and **333 tw on 320, −74 tw on 390**.
Slack against the budget is 655 / 1402 / 149 / 828 / 406 tw, so **07, 360 and 341 all spill to a
second sheet when the shave is taken off, and 320 and 390 do not.**

**The brief's premise about 341 is wrong, and this is the one correction.** 341 does *not* "stay at
1 page" without the shave. Its `autoTw` of 11755 is 149 tw under the 11904 budget, and Google lays
it **398 tw (19.9 pt) taller than that**, i.e. 12153 tw = 607.63 pt on a 595.28 pt sheet. Rendered:
**2 pages**, page 2 carrying "Total packages: …" and "This manifest is generated from …". The
brief's 594.33 pt is the position of the *foot band* line only (`421.83 + 172.5`); the page's last
line sits 10.55 pt below it, at 604.88 pt, and that is the line that breaks.

---

## 0. What was run, and on what

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/jdk-fetch.sh          # java 17 at /scratch/work/.p2w-jdk/jdk/bin/java
bash tools/p2w-bench/corpus-fetch.sh       # corpus: 244 PDFs, 244 scored, 0 missing
bash tools/p2w-bench/build-engine.sh       # engine built - ConvertAll ready (8s)
python3 tools/p2w-bench/corpus-convert.py --ensure   # 244 converted in 2.1 min - engine 8eaed717a7692fbb
```

Tree: `git rev-parse HEAD` = `be5a8e4` ("report: baseline stood down, phase is fix"). Read-only
respected: `git status --porcelain` shows only ` M tools/p2w-bench/TRACE.md`, the pipeline's own
append-only log. **No `.java` file was touched, nothing was committed or pushed.**

Debug, exactly as the brief gives it (both properties, `ConvertOne` per stem):

```
BUDGET written=16031 flow=16120 extra=3402 pinned=1399 cellGrow=1701 budget=16836   # 07
FOOTERGAP grow=1701 gave=1701 auto=14480 budget=16836
BUDGET written=15441 flow=15441 extra=1187 pinned=1960 cellGrow=2336 budget=16836   # 360
FOOTERGAP grow=2336 gave=2336 auto=13098 budget=16836
BUDGET written=15640 flow=15808 extra=1271 pinned=1814 cellGrow=3507 budget=16836   # 320
FOOTERGAP grow=3507 gave=3507 auto=12501 budget=16836
BUDGET written=11507 flow=11707 extra=750  pinned=1300 cellGrow=3450 budget=11904   # 341
FOOTERGAP grow=3450 gave=3450 auto=8305  budget=11904
BUDGET written=11227 flow=11227 extra=727  pinned=1311 cellGrow=2280 budget=11904   # 390
FOOTERGAP grow=2280 gave=2280 auto=9218  budget=11904
```

Every `AUTOSCOPE` line on all five reads `box=0 cellGrow=0 total=0`; `AUTOPAGE-FINAL spacing` reads
13565 (07), 12447 (360), 11951 (320), 8305 (341), 9218 (390) — i.e. the emitted bytes' own
`spacingTw()`, which is short of the engine's `autoTw` by exactly the page's `w:pgMar w:top`
(915 / 651 / 550 / 0 / 0 tw). Google honours `pgMar`, so that gap is **not** an under-count against
Google; it is only a disagreement between the engine's `writtenTw` and its own bytes.

## 1. The live render (five documents, both states, one afternoon)

The brief allows a Google render. Two temporary releases were published from the tree's own
`/scratch/work/p2w/out/*.docx`, measured with `gone.py --no-collect`, and **deleted afterwards**
(`gh release delete … --yes`; `gh release list` confirms neither tag remains):

* `02jan-dautotw` — the emitted bytes, shave in place → `/scratch/work/exp/<stem>__dt1.pdf`
* `02jan-dautotw-unshave` — the same bytes with `gaveTw` added back to the gap it was taken from
  (`w:before` +3450 on 341, +2336 on 360, +3507 on 320, +2280 on 390; on 07 `shaveFootRow` took it
  from the row, so `w:trHeight` 4617→6318 and the inner `w:before` 4377→6078) → `<stem>__us1.pdf`

The renders reproduce the brief's two measured points to the hundredth of a point: 341's last table
row lands at **394.2 pt** (brief: 394.22) and its shaved foot band at **421.83 pt** (brief: 421.83).

| document | pages shaved | pages **unshaved** | ink bottom shaved (pt) | Google height unshaved (tw) | `autoTw` pre-shave | **under-count** | slack | verdict |
|---|---|---|---|---|---|---|---|---|
| 07_stamp_over_table | 1 | **2** | 759.79 | 16897 | 16181 | **+716 tw = 35.8 pt** | 655 | spills |
| 360_restaurant_menu | 1 | **2** | 760.68 | 17550 | 15434 | **+2116 tw = 105.8 pt** | 1402 | spills |
| 341_shipping_manifest | 1 | **2** | 435.13 | 12153 | 11755 | **+398 tw = 19.9 pt** | 149 | spills |
| 320_balance_sheet_statutory | 1 | 1 | 641.68 | 16341 | 16008 | **+333 tw = 16.6 pt** | 828 | fits |
| 390_wide_data_appendix | 1 | 1 | 457.21 | 11424 | 11498 | **−74 tw = −3.7 pt** | 406 | fits |

"Google height unshaved" = (ink bottom of the shaved render) + `gaveTw`/20. The shave is a pure
translation of everything after the gap (it edits one `w:before`, or one row), and the two documents
that stayed at one page confirm the construction exactly: 320 predicted 641.68+175.35 = **817.03 pt**
and the unshaved render's ink bottom is **817.03 pt**; 390 predicted 571.21 and measured 571.21.
The arithmetic test is then `autoTw + under-count` against the budget:

```
07   16181 +  716 = 16897  > 16836   over by  61 tw =  3.0 pt   -> page 2  ("Page 1" + footer)
360  15434 + 2116 = 17550  > 16836   over by 714 tw = 35.7 pt   -> page 2  (the 3-line foot band)
341  11755 +  398 = 12153  > 11904   over by 249 tw = 12.4 pt   -> page 2  (foot band, 2 lines)
320  16008 +  333 = 16341  < 16836   room 495 tw = 24.8 pt      -> 1 page
390  11498 -   74 = 11424  < 11904   room 480 tw = 24.0 pt      -> 1 page
```

Page 2 of the unshaved renders, read off the exported PDF: 07 carries `Page 1` at 53.2 pt and
`Kaveri Textiles • Invoice KT/JW/…` at 357.1; 360 carries all three foot lines (39.6 / 54 / 74.6);
341 carries `Total packages: 4,412 …` at 7.0 and `This manifest is generated from …` at 17.6.

## 2. The term, located line by line

`spacingTw()` (`DocxWriter.java:1453`) charges a table by `w:trHeight` and **skips every `w:before`
and `w:line` inside a `w:tbl`** (`if (depth == 0) sum += digits(...)`). Google does not: it lays a
cell's paragraph at `w:before + max((w:line/240) · lineHeight(face, size), 0.069 · size)`
(`DocxWriter.java:250-258`), and wraps the cell's text when it does not fit. Where that exceeds
`w:trHeight` the row grows. `cellGrowTw` is the engine's charge for exactly this
(`DocxWriter.java:12273`, `googleLineExcessTw`), `cellGrowPinnedTw` the part a row's own height
cannot absorb (`:12288`) — **and it is the number the FOOTERGAP arm subtracts from the last gap,
not a number `autoTw` ever contains.**

Aligning every source line against the same line in the render (`drift.py`, source baseline vs
render baseline, matched by text) shows where each document's extra height appears:

| document | where the render gains the height | per-row growth | measured growth |
|---|---|---|---|
| 07 | table 2's two `hRule="exact"` rows (`w:trHeight` 899 and 4617, cell `w:before` 659 and 4377, 8 pt): **+32.52 pt**; table 1's 9 rows (`w:trHeight` 350 atLeast, before 144, 8.5 pt): **+7.12 pt** | +16.3 pt/row, +0.8 pt/row | **+39.6 pt = 793 tw** |
| 360 | three menu rows wrap to a second line in Google — `Chicken Malai`/`Kebab`, `Paneer Butter`/`Masala`, `Hyderabadi`/`Biryani`: **+10.40 pt each**; the header row `STARTERS`/`MAINS`: **+13.84 pt**; the second table's header + its empty spacer paragraph: **+47.63 pt** | +10.40 pt/row | **+72 pt = 1440 tw** + the spacer |
| 341 | every one of the 25 rows: render pitch **13.5 pt** against `w:trHeight` 260 tw = **13.0 pt** | +0.5 pt/row | **+12.5 pt = 250 tw** |
| 320 | 16 rows +1.00 pt, 5 rows +0.50 pt | +1.0 / +0.5 pt/row | +18.5 pt = 370 tw |
| 390 | 19 rows **−0.25 pt** — Google lays them *shorter* than `w:trHeight` | −0.25 pt/row | −4.75 pt = −95 tw |

That is the whole discriminator. On 07 and 360 the rows **really grow** — 16.3 pt and 10.4 pt a
row — and the engine's own pinned ratio says so before any render: **07 1399/1701 = 82 %,
360 1960/2336 = 84 %**, against **320 1814/3507 = 52 %, 390 1311/2280 = 57 %,
341 1300/3450 = 38 %** (the same four numbers the code quotes at `:3705-3710`). The quarter bound
`pinned·4 >= cellGrow` that scopes the shave passes on all five, which is why the shave runs
everywhere; it is the *magnitude* that separates them, and 341's 38 % is small only in ratio — its
25-row table still gains 250 tw on a page whose slack is 149 tw.

On 360 there is a second, smaller term worth naming: the empty table-spacer paragraph
(`w:before="2015" w:line="865" w:lineRule="exact"`, paragraph-mark `w:sz w:val="2"` = 1 pt). The
model charges 2880 tw = 144 pt; Google lays it at ~209 pt, so the block between `Mutton Seekh` and
`BREADS & RICE` comes out 59.8 pt taller than the model's 166 pt (render pitch 225.6 pt against the
model's 165.9 pt). It is not a row term and it is not on the other four documents.

## 3. What this does and does not say about the engine

* `autoTw` under-counts Google's real page height on **07 (716 tw), 360 (2116 tw) and 341 (398 tw)**
  and slightly over-counts on **390 (−74 tw)**; 320's 333 tw is real but 495 tw inside its slack.
* The missing term is **`cellGrowTw`'s pinned part — the row growth** — plus, on 360 only, the
  table-spacer paragraph. `autoTw` cannot see it by construction: `spacingTw()` charges a table by
  `w:trHeight` and skips everything inside the `w:tbl`.
* The FOOTERGAP shave is therefore doing two different jobs with one number. On 07 and 360 it pays
  a debt Google really has (and the page count needs it). On 341 it pays 3450 tw of a growth that
  is only 250 tw real, and it is *still* the only reason 341 is one page — which means **341 is a
  live refusal the shave is masking by 249 tw, not a page the shave "double-counts"**. Only 390
  (over-count 74 tw) and 320 (333 tw inside 828 tw of slack) are pages the shave is not holding up.
* Nothing here argues for removing or re-scoping the arm. The one actionable number is that a page
  whose `autoTw` fits by less than its pinned row growth will spill: 341 fits by 149 tw with 1300 tw
  pinned (250 tw of it measured), and it spills.

---

### Files this finding was computed from (all on the pod, nothing committed)

`/scratch/work/exp/{07_stamp_over_table,360_restaurant_menu,320_balance_sheet_statutory,341_shipping_manifest,390_wide_data_appendix}__{dt1,us1}.pdf`
— the ten Google exports (shaved / unshaved). `/scratch/work/unshave/*.docx` — the un-shave edits.
`/scratch/work/spacing.py` — a line-for-line port of `spacingTw()`, reproducing
`AUTOPAGE-FINAL spacing` to the twip on all five. `/scratch/work/drift.py` — the source/render line
alignment behind the per-row growth table. `benchmarks/gverify/*.json` was read only.
