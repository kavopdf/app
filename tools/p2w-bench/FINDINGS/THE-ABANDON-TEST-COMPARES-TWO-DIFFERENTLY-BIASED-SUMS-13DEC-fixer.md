# THE ABANDON TEST COMPARES TWO SUMS THAT UNDER-COUNT GOOGLE BY DIFFERENT AMOUNTS

**13 Dec 2026, fixer slot, engine `a8562a56bb5e7cb3`. One document (`eq-matrix-05`) diagnosed to
the twip and one scoped arm measured on all 244. The arm is NOT landed: it clears the condition it
was built for and makes the LibreOffice leg worse. The measurement and the mechanism are below so
the next run does not have to rediscover them.**

---

## 0. Where the class stands (read from the tools, not from memory)

```
gverify.py --report   : 244 verified | 13 pass every check offered | 215 fail | 16 refused (page count)
gverify.py --matrix   : LibreOffice 66 of 228 pass every check offered; Google 13 of 228
pending.py            : PENDING (239)
```

Google refused **16**, LibreOffice refused **7** (`benchmarks/gverify-lo/`, 7 records with
`status: page_count_refused`). Both above zero, so STAGE A is the only work and `[page-count]` is
the only row kind in scope.

The 16 split, by the mechanism each one carries, into **10 Google-expands / 2 tail-spill / 4 equal**.
`360_restaurant_menu` is not among them — the landed `cb833d054` ("shave the gap that PLACES the
foot band, scoped to real growth and additive") cleared it and took Google refusals 20 -> 16.

**The two unmerged band-gap branches are refuted and must not be re-opened.**
`fixer/page-count-band-gap-13dec` (`385942a7`) was measured 4 cleared / **2 worse** (25 and 301,
1 -> 2 pages) and is strictly worse than main. `fixer/bandgap-after-table-13dec` (`247609e1`) was
refuted on the LibreOffice ink leg (`regress.py --check` REFUSED on four `share@5` rises) and is
**less** than what `cb833d054` already put on main — it drops the `autoTw <= pageBudgetTw` and
`cellGrowPinnedTw * 4 >= cellGrowTw` guards. The band bucket is exhausted.

---

## 1. THE DEFECT, MEASURED ON ONE DOCUMENT, TO THE TWIP

`eq-matrix-05` is 1 page in the source and 2 in Google. Its page is **rewritten and then thrown
away**. `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on the tree engine:

```
BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
CELLGAP grow=3904 paid=0 written=8447 extra=4560 budget=16836
AUTOSCOPE box=316 cellGrow=3904 total=4220
AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
AUTOPAGE ABANDONED - the rewrite paid nothing
```

The rewrite **fires**: `8447 + 4560 + 3904 = 16911 > 16836`, 75 twips over a 16836-twip sheet. It
produces an auto page whose own sum is `8324`. It is then discarded by `DocxWriter.java:2416`:

```java
if (pinnedOnlyRewrite && autoTw <= writtenTw && gaveTw <= 0) {
```

because `8324 <= 8447`.

**Both numbers are sums that under-count Google, and they under-count it by different amounts.**

* the **auto** page's sum is short by `autoBoxDeficitTw` = **316 twips**, because `spacingTw` reads
  the auto construct's `w:line="240"` as a flat 12 pt whatever the run's size, while Google lays
  1.18 em (on a 26 pt run that is 30.7 pt);
* the **exact** page's sum is short by its whole Google flow excess, **4560 twips**, because the
  engine writes `w:line` as a hairline and relies on `lineRule="exact"`, which Google does not
  implement.

Judged honestly, with the term the engine already computes for each page:

| | raw sum | its own Google term | judged height | budget |
|---|---:|---:|---:|---:|
| exact page | 8447 | + 4560 extra + 3904 unpaid pinned | **16911** | 16836 |
| auto page | 8324 | + 4220 (`autoScopeTw`) | **12544** | 16836 |

The rewrite pays **4367 twips** and takes the page from **75 over** the paper to **4292 under** it.
The sign of the raw difference was the right discriminator while both pages were scored the same
way; it stopped being one when the auto page acquired a term the exact page does not carry.

---

## 2. THE ARM THAT WAS BUILT AND WHAT IT MEASURED

Behind `-Dp2w.abandonJudged`, default **off**. The rewrite is kept only when **all** of:

1. `autoScopeTw > 0` — the auto page carries a term the raw sum cannot see, so the raw comparison
   is invalid on it at all (this is the scope that keeps `76_devanagari_table`, whose
   `autoScopeTw` is 0, abandoning exactly as its own finding requires);
2. `autoTw + autoScopeTw <= pageBudgetTw` — the auto page is under the paper by the judged model;
3. `writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw` — the page it replaces was over
   it by the same model.

### Measured, full corpus, 244 documents, `word/document.xml` hashed

| comparison | same | changed |
|---|---:|---:|
| new build, flag **off**, vs a clean HEAD clone built in this run | **244** | **0** |
| new build, flag **on**, vs the same HEAD clone | 243 | **1** — `eq-matrix-05` |

A clean HEAD clone was built and the corpus converted with it (`/scratch/work/CSHEAD`) because
`/scratch/work/p2w/out` is **not** a HEAD baseline: it differs from a real HEAD build on 47 of 244
bodies. Any run that diffs against `out/` is measuring two engines.

### The LibreOffice leg — THIS IS WHY IT IS NOT LANDED

`p2w.measure_doc` on the source PDF, both arms:

| arm | share@5 | invent@5 | max_pt | text_recall | LO pages |
|---|---:|---:|---:|---:|---:|
| HEAD | **23.87** | 23.84 | 40.80 | 97.61 | 1 |
| arm | **30.52** | 32.07 | 75.84 | 97.61 | 1 |

`share@5` **23.87 -> 30.52**. The page count does not move, but the ink does: the rewrite re-lays
every line box on the page, and on a page carrying 19 equation-fragment paragraphs of mixed size
that moves ink up to 75.8 pt from where the source drew it.

`regress.py --check` would *pass this commit* — its own rule justifies a `share@5` raise on a
Google-refused document ("page-count class: Google renders N pages for M - judged there",
`regress.py:677`). **That justification expires the moment the arm succeeds**: if Google then
renders 1 page the document is no longer refused, the raise becomes unjustified, and the next
run's gate refuses the very commit that fixed it. A change whose debt justification is destroyed
by its own success is not a change that can be landed.

---

## 3. THE SECOND DEFECT FOUND ON THE WAY, NOT YET MEASURED

The body-gap arm at `DocxWriter.java:2471` computes the judged slack **without** the unpaid pinned
cell growth that the rewrite test above it was given:

```java
int judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen);
```

On `eq-matrix-05` that reads `16836 - 13007 = 3829` twips of **slack** on a page that is
`16911 - 16836 = 75` twips **over**. The arm therefore wants
`GOOGLE_UNDERCOUNT_TW (1531) - 3829 = -2298`, refuses to fire, and the page's last body gap is
never asked to pay the 75 twips of real overrun. The comment three arms above it
(`DocxWriter.java:2200`) argues at length that this term "belongs in the same test that decides the
rewrite" — it was added to the rewrite test and not to this one.

**This is the next attempt, and it is a smaller change than the one above:** include
`cellUnpaidTw` in `judgedSlackTw`, let the slack go negative, and let `shaveLastBodyGap` pay the
overrun out of one gap instead of re-laying every line box on the page. The mechanism is already
trusted (it is the arm that measured `76_devanagari_table`), the subject is one `w:before`, and
the blast radius is one gap rather than 172 paragraphs. It was **not measured this run** — the slot
ran out — and it must be measured on both legs before anything lands.

---

## 4. What the next run should NOT do

* Do not re-open the band-gap arm. `cb833d054` landed; both branches are refuted.
* Do not land the abandon-judged arm as built. It is measured and it makes the LO leg worse.
* Do not diff a candidate against `/scratch/work/p2w/out`. It is 47 of 244 away from a real HEAD
  build. Build HEAD in a clean clone and diff against that, or the measurement is between two
  engines.
* Do not use `refresh-google.py` to compare two builds in one day — the staging folder is never
  emptied and `fs[0]` returns the first upload. Use `gpage.py`.

---

## 5. The attempt, recorded

`attempt.py --class page-count:eq-matrix-05 --outcome reverted --moved 0 --completed 0 --total 244
--engine a8562a56bb5e7cb3`. This was the fifth of five attempts on that row, so the row is now
skipped by the skip rule and will not be listed again until `skip.py --reset`. That is the honest
consequence of spending the row on a real measurement rather than leaving it untouched.
