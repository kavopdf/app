# The charge cap is a trade, and the published table does not reproduce on a fresh pod

**19 Dec 2026, relay slot. Stage B, pending row 1 (`regression:eq-fraction-03`), attempt 4 of 5.**

Two things were measured in this run and both are recorded here because both change what the next
run may believe:

1. **The cap on the Google line-box charge is a trade and it is refused.** It gives
   `product-catalogue-code-left-price-right` 70 points and takes 83 from
   `newsletter-3col-header-footer`. Under `OWNERSHIP.md` §4d (no regression of any type) that is not
   a fix, it is a revert. Attempt 4 recorded, engine reverted, `regress.py --check` PASS.
2. **`benchmarks/RANKING.csv` does not reproduce on a fresh pod.** Three documents whose `.docx` is
   byte-identical to the bytes the store's verdicts were measured on read **24 to 39 points worse**
   here than the table says. That is not an engine effect and it is not a font effect
   (`fonts-fetch.sh` was run and changed none of it). Until it is explained, every "before" number
   taken from the table on a new pod is suspect - including the 89 `[regression]` rows that are
   Stage B's own list.

---

## 1. Attempt 4 - `p2w.gxcap`, the charge may not exceed the page it is charged on

### What the code does

`DocxWriter.googleLineExcessTw(size)` charges, per **mixed-size `lineRule="auto"` line**, the box
Google lays minus the `w:line` the writer declared (`GOOGLE_LINE_EM * maxSize - line`). The page's
total charge is `ctx.googleExtraTw`. `pageBody` reads it as `googleExtraTwSeen` and, when
`writtenTw + googleExtraTwSeen > pageBudgetTw`, rewrites the page into the auto construct.

On a display-equation sheet a fraction is a numerator and a denominator at two sizes, so **every
line is a mixed-size auto line** and the charge is a full line box per line. Measured 19 Dec by the
earlier run's probe (`-Dp2w.debugBudget=1`, 606 pages over 244 documents): exactly **four pages**
carry a charge larger than their own written content. `eq-fraction-03` is the worst:
`extra=13277` against `written=12551` on a `budget=16836` page.

A charge larger than the page it is charged on cannot be an overrun - the excess Google lays is a
difference between two heights of the same page - so the arm clamps it. Two modes, both behind
`-Dp2w.gxcap`, default `0` (off, byte-identical tree):

* `=1` **clamp**: `googleExtraTwSeen = min(charge, writtenTw)`.
* `=2` **drop**: `googleExtraTwSeen = 0` when `charge > writtenTw`, so the page is not rewritten on
  a number the model cannot support and every arm below reads 0.

### Mode 1 is a no-op, measured

Converted `eq-fraction-03` with `-Dp2w.gxcap=1 -Dp2w.debugBudget=1`:

```
GXCAP page charge 13277 -> 12551 (written)
BUDGET written=12551 flow=12551 extra=12551 pinned=732 cellGrow=732 budget=16836
```

`written + extra = 25102` still crosses the 16836 budget, so the same rewrite fires and the document
is **byte-identical** (`word/document.xml` and every other zip entry compared by content: zero
entries differ). `share5 57.10` before, `57.10` after. **The page-end arms read the charge as a
threshold, not as a dose** - the size of a charge that already crosses the budget changes nothing.
That closes the "tune the dose" direction for good, and it is the mechanical reason the 13-19 Dec
dose arms (A1, A3, `gxfloor`, floored-exact, floored line box) all returned the same trade.

### Mode 2 moves the document, and four documents move

Whole corpus converted with `P2W_PROPS="-Dp2w.gxcap=2"` (244 of 244, stamp written). Compared by
`word/document.xml` content hash against the same tree converted with the property unset - the only
difference between the two builds is the property:

**exactly 4 of 244 documents change**: `eq-mixed-06`, `newsletter-3col-header-footer`,
`eq-fraction-03`, `product-catalogue-code-left-price-right`.

Scored both ways, same pod, same fonts, same engine source (property on/off only):

| document | HEAD | `gxcap=2` | delta |
|:--|--:|--:|--:|
| `newsletter-3col-header-footer` | 6.31 | **89.67** | **+83.36** |
| `one-page-rotated-180-degrees` | 43.32 (table) | 67.85 | *not a body change - see §2* |
| `eq-fraction-03` | 57.10 | 49.42 | -7.68 |
| `eq-mixed-06` | 70.67 | 66.01 | -4.66 |
| `product-catalogue-code-left-price-right` | 70.44 | **0.47** | **-69.97** |

**Three better, one destroyed by 83 points. Refused.** The page whose charge exceeds its own written
height is not a page the model has got wrong - on `newsletter-3col-header-footer` the rewrite it
triggers is doing the work that keeps the page in one piece, and the 1.18 em box the page is charged
is real there even though it is larger than the page's declared content.

Engine reverted (`git checkout -- DocxWriter.java`), corpus reconverted on the tree's engine
(`76ea28c21e01ef34`, 244 of 244, stamp written), `regress.py --check` **PASS**.

### And `measure1.py` disagrees with the corpus path by 46 points on the same arm

`measure1.py` converts one PDF with `ConvertAll` and scores it. The corpus path applies a **merge**
step after `ConvertAll` (corpus-convert.py, "THE MERGE RUNS HERE ... BEFORE THE KEY IS WRITTEN").
On this arm the two disagree completely:

```
measure1.py  (raw ConvertAll)      eq-fraction-03  share5  2.75   median  0.96  max 17.76
corpus path  (with the merge)      eq-fraction-03  share5 49.42   median 15.84  max 87.84
```

2.75 is the number attempt 4 of 9 Dec produced and the best this document has ever scored. A run
that measures an arm with `measure1.py` and reports 2.75 has measured **a document the pipeline does
not ship**. For this document `measure1.py` is not an instrument; it is a preview.

---

## 2. `RANKING.csv` does not reproduce on a fresh pod, and it is not the fonts

Three documents, **no engine change in the tree**, `.docx` byte-identical to the bytes the Google
store's verdicts were measured on (all 244 checked: `same 244, different 0, missing 0` against
`benchmarks/gverify/*.json`'s `docxml` hashes):

| document | `RANKING.csv` share5 | measured here | delta | median_pt here |
|:--|--:|--:|--:|--:|
| `very-long-single-column-table` | 2.36 | **41.32** | +38.96 | 3.36 |
| `table-across-page-break-repeated-header` | 2.01 | **32.40** | +30.39 | 3.36 |
| `one-page-rotated-180-degrees` | 43.32 | **67.85** | +24.53 | 5.76 |

Reproducible on this pod (each measured twice, same answer to the digit). Not the fonts:
`tools/p2w-bench/fonts-fetch.sh` was run (10 Libre Baskerville faces installed) and **not one of
these numbers moved**; the four arm documents' numbers did not move either.

The signature is a **uniform sub-line displacement** - `median_pt` 3.36 and 3.36, `max_pt` 15.84 and
10.08, `signature: content-present-wholly-displaced` - i.e. the whole page sits a few points from
where the source drew it, not a reflow. That is the shape of a **renderer-side** difference
(soffice version, page origin, or the rasteriser's scale), not of a writer-side one.

**Why this matters more than it looks.** Stage B is 89 `[regression]` rows, every one of them a
comparison of a pod's score against `RANKING.csv`. If the table does not reproduce on a pod whose
bytes match, then part of those 89 may be the instrument and not the engine. This run does **not**
claim that: three documents are not a census. It claims that the census has to be run before the
next 89 attempts are spent, and it hands over the exact method:

```
# on a fresh pod, with the tree at HEAD and the corpus built on it
python3 - <<'PY'
import json,glob,zipfile,hashlib,os
same=diff=0; bad=[]
for p in glob.glob('benchmarks/gverify/*.json'):
    d=json.load(open(p)); stem=d.get('name')
    dx='/scratch/work/p2w/out/%s.docx'%stem
    b=hashlib.sha256(zipfile.ZipFile(dx).read('word/document.xml')).hexdigest()
    if b==d.get('docxml'): same+=1
    else: diff+=1; bad.append(stem)
print(same,diff,bad)
PY
# then re-measure 20 documents whose body DID NOT change and diff against RANKING.csv
```

A `soffice --version` and a `fc-list` fingerprint stored beside every score would settle it in one
run; nothing in the pipeline records either, which is the same defect `fonts-fetch.sh` was written
for, one field over.

---

## What the next run should do on row 1

Attempt 4 of 5 is spent, reverted, and recorded. **The remaining attempt must not be another dose of
the charge, another scope on it, or another clamp**: mode 1 above proves the page-end arms cannot see
a charge's size once it crosses the budget, and mode 2 proves the four pages that carry a
super-content charge are not one population - one of them needs the charge to stay alive.

The one direction left is the one the 17 Dec finding named and nobody has built: **count lines, not
boxes**. The charge sums one box per paragraph; Google's excess on a display-equation page is a
difference in the NUMBER of lines it lays, not in the height of each. `-Dp2w.debugFlow` already
prints the fitted line count per page; the Google render's line count is readable from the exported
PDF the store already keeps. That comparison is the measurement, and it is the only one that has not
been tried.

---

## 3. Mode 3 - the first arm on this class with no regression - and the gate refused it for a different reason

After mode 2 was refused, one more arm was built in this run, because mode 2 had shown the four
pages are not one population: **drop the charge when it exceeds the page's written height AND the
page carries no table rows** (`ctx.pageRowCount == 0`). The guess was that a table page's growth is
real and a display-equation page's is not.

Whole corpus converted with the arm, bodies diffed against the same tree with it off:
**exactly 2 of 244 change** - `eq-mixed-06` and `product-catalogue-code-left-price-right`. Scored on
one pod, one engine:

| document | HEAD | mode 3 | delta |
|:--|--:|--:|--:|
| `eq-mixed-06` | 70.67 | **66.01** | **-4.66** |
| `product-catalogue-code-left-price-right` | 70.44 | 70.44 | 0.00 (bytes moved, score identical) |
| `newsletter-3col-header-footer` | 6.31 | 6.31 | 0.00 |
| `eq-fraction-03` | 57.10 | 57.10 | 0.00 |

**No document worse, one document better.** The guess was also refuted in the useful direction:
`eq-fraction-03` and `product-catalogue` did not move, so **the display-equation pages ARE table
pages** - a sheet of equations is a table of equation rows, and `pageRowCount == 0` excludes exactly
the pages the arm was written for. There is no "not a table" scope on this class either.

### And then the commit could not be made, for a reason that has nothing to do with the arm

The arm was made the default, the corpus rebuilt on it and scored **243 of 243**, and `rank.py` run
to publish. It refused:

```
rank.py: STATE.json engine f8e22bf28+cc81539f65, verdict 'REGRESSION: 3 document(s) worse than baseline'
         very-long-single-column-table 2.36 -> 41.32
         table-across-page-break-repeated-header 2.01 -> 32.40
         one-page-rotated-180-degrees 43.32 -> 67.85
rank.py: do not commit - the table got worse and the gate will refuse it.
```

Those are **the three documents of §2**, whose `word/document.xml` is byte-identical to the bytes the
store's verdicts were measured on, and which were not touched by this arm or any other. The gate then
refuses **every** commit from this pod - including the reverted tree, which is the state this run
left it in - until `benchmarks/` is restored to the committed tables.

**This is the most consequential number in this report.** A run on a fresh pod cannot land an engine
change at all while three untouched documents read 24 to 39 points worse here than the table says.
Every "nothing landed this run" in the recent history has a candidate explanation that is not the
engine. The next run's first job is not a document and not a class: it is to explain this - start
with `soffice --version` and a per-document page-geometry diff between the source PDF and this pod's
render of the same `.docx`, because a uniform `median_pt` of 3.36 on both documents is a page origin,
not a reflow.
