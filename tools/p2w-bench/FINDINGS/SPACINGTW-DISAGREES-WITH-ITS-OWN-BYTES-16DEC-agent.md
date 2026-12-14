# `spacingTw()` disagrees with its own bytes — the four documents, measured

**16 Dec 2026 · agent run · repo `CS` (kavopdf/app @ `65e0cd94f`).**
Every number below was produced in this run from the engine's own printed lines and from the
bytes it wrote. Nothing is carried over from an earlier finding.

**Headline.** `spacingTw()` does not skip or double-count anything that creates these four gaps.
The gaps are created *after* the number is measured: the height printed on the `AUTOPAGE`/`FLOW`
line is taken from a page (or a document) that the writer then **mutates** — the auto rewrite,
the `FOOTERGAP` shave, `foldTopGapIntoMargin()` and `footPart()` — and nothing re-measures the
string that is actually written. On the four documents the whole gap is attributed, element by
element, with **0 twips unaccounted for**. On the fifth (`401_trifold_brochure`) the printed
number and the file agree to the twip *because neither mutation reached it* — and that document
is the control that refutes the skip hypothesis: it carries 10 008 tw in constructs `spacingTw()`
skips and still measures equal.

---

## 0. What was run, and on what

The pod this run started on was empty: no repo, no JDK, no corpus, no `out/`. Everything was
rebuilt here, and nothing under `/scratch/work/CS` was edited, committed or pushed (no `git`
write command was issued).

```
git clone https://github.com/kavopdf/app.git CS                  # 65e0cd94f
gh release download --repo adoptium/temurin21-binaries ...       # Temurin JDK 21.0.13.1
curl repo1.maven.org ... pdfbox-android-2.0.27.0.aar + BC 1.72   # tools/verify-engine.sh's own four URLs
javac -d out $(find stubs -name '*.java')                        # Android stubs
javac -d out -cp out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar \
      $(find app/src/main/java -name '*.java') ConvertOne.java
bash tools/p2w-bench/corpus-fetch.sh                             # corpus: 244 PDFs, 244 scored, 0 missing
```

Conversion, exactly as specified:

```
cd /scratch/work/CS/tools/engine-verify
java -Dp2w.debugFlow=1 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertOne /scratch/work/p2w/corpus/<name>.pdf /tmp/probe-<name>
```

Two instruments were added, both outside the repo:

* **`/scratch/work/charge_sum.py`** — two independent sums of the charges in
  `word/document.xml`: (A) a character scan that keeps byte offsets and the `w:tbl` /
  `w:txbxContent` depth of every charge, (B) an ElementTree walk over the real nesting. They
  agree to the twip on all five documents (below). It reports both the **raw** sum (every
  charge, wherever it sits) and the **like-for-like** sum (the same depth rule `spacingTw()`
  applies), so the comparison against the printed value is apples to apples.
* **`/scratch/work/eng-src`** — a *copy* of `app/src/main/java` with a `dumpStage()` call added
  at seven points in `DocxWriter.documentXml()` (guarded by `-Dp2w.dumpStages=<dir>`), so each
  stage's XML can be charged separately. **The harness does not change the output:**
  `word/document.xml` written by the patched build is byte-identical to the unpatched build on
  all five documents (compared in Python on the extracted part, `True` on all five).

---

## 1. `spacingTw()` — what it adds and what it skips

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, lines **633-668**, verbatim:

```
633:     private static int spacingTw(CharSequence xml) {
634:         int sum = 0;
635:         int depth = 0;              // inside a w:tbl
...
639:             if (startsWith(xml, "<w:tbl>", i)) {
640:                 depth++;
641:                 i += 7;
642:             } else if (startsWith(xml, "</w:tbl>", i)) {
643:                 if (depth > 0) depth--;
644:                 i += 8;
645:             } else if (startsWith(xml, "<w:txbxContent>", i)) {
...
649:                 depth++;
650:                 i += 15;
651:             } else if (startsWith(xml, "</w:txbxContent>", i)) {
652:                 if (depth > 0) depth--;
653:                 i += 16;
654:             } else if (startsWith(xml, BEFORE, i) || startsWith(xml, LINE, i)) {
655:                 // A cell's line is not the page's height: the row it sits in already carries
656:                 // that height as its own w:trHeight, and counting both charges a table twice.
657:                 int j = i + (startsWith(xml, BEFORE, i) ? BEFORE.length() : LINE.length());
658:                 if (depth == 0) sum += digits(xml, j);
659:                 i = j;
660:             } else if (startsWith(xml, TRHEIGHT, i)) {
661:                 sum += digits(xml, i + TRHEIGHT.length());
662:                 i += TRHEIGHT.length();
663:             } else {
664:                 i++;
665:             }
666:         }
667:         return sum;
668:     }
```

with the three token constants it matches on (lines 626-630):

```
626:     private static final String BEFORE = "w:before=\"";
627:     private static final String LINE = "w:line=\"";
630:     private static final String TRHEIGHT = "w:trHeight w:val=\"";
```

**It adds**, for every occurrence it meets:

| element | condition | line |
|---|---|---|
| `w:before="N"` (any `w:spacing`) | only when `depth == 0` | 654-659 |
| `w:line="N"` (any `w:spacing`, **any** `lineRule`) | only when `depth == 0` | 654-659 |
| `w:trHeight w:val="N"` (any `w:trPr`) | **at any depth, unconditionally** | 660-662 |

**It skips**, deliberately and by design:

1. **Every `w:before` and every `w:line` inside `<w:tbl>`** — i.e. every cell paragraph's gap
   and line box. The comment at 655-656 gives the reason: the row's own `w:trHeight` already
   carries that height, and charging both "charges a table twice". Note this is a *depth*
   counter, not a table-cell walk: a paragraph in a cell of a table inside a text box is
   skipped twice over.
2. **Everything inside `<w:txbxContent>`** — text boxes are placed at a y, not flowed
   (646-648: "A text box is placed at a y, not flowed, so its paragraphs are not the page's
   height").

**It reads `w:line` as twips whatever `lineRule` says** — line 658 adds the digits raw. On a
`w:line="240" w:lineRule="auto"` paragraph that is 240 *twelfths-of-a-line* charged as 240
twips. This is documented in the writer's own comment at 2367-2372 ("`spacingTw` reads
`w:line` as twips … charged 240 tw where Google lays `GOOGLE_LINE_EM * 26`") and it is a real
model error, but it is a *symmetric* one: the same 240 is read the same way on both sides of
every comparison below, so it creates none of the four gaps.

**It can double-count `w:trHeight`** in a nested table: an inner row's `w:trHeight` is added at
`depth == 1` *and* the outer row's `w:trHeight` that contains it is added too. Measured here:
maximum table nesting is **1** on all five documents, so this double count is **0 twips** on
this set.

---

## 2. The four documents: printed value, my sum, difference

`w:before + w:line + w:trHeight` summed out of the `word/document.xml` the engine itself wrote.
All five documents are **single-page** (`ConvertOne` reports `pages=1`), so a page-level printed
number and a document-level sum are comparable directly.

| # | document | engine's printed value (and where it is printed) | my sum, `spacingTw()`'s depth rule (A / B) | **difference** | my sum, every charge (**raw**) | twips in constructs `spacingTw()` skips |
|---|---|---|---|---|---|---|
| 1 | `bus-timetable-station-left-times-right` | **16 159** `AUTOPAGE exact=` | **13 175** (A 13 175 / B 13 175) | **+2 984** | 56 867 | 43 692 |
| 2 | `eq-matrix-05` | **8 447** `AUTOPAGE exact=` | **6 798** (A 6 798 / B 6 798) | **+1 649** | 27 575 | 20 777 |
| 3 | `newspaper-2col-fullwidth-headline` | **16 389** `AUTOPAGE exact=` | **14 549** (A 14 549 / B 14 549) | **+1 840** | 37 210 | 22 661 |
| 4 | `script-devanagari-heavy-08` | **12 791** `FLOW writtenTw=` (no `AUTOPAGE` line: the rewrite arm never fired) | **11 461** (A 11 461 / B 11 461) | **+1 330** | 17 320 | 5 859 |
| 5 | `401_trifold_brochure` (control) | **6 233** `FLOW writtenTw=` (no `AUTOPAGE` line) | **6 233** (A 6 233 / B 6 233) | **0** | 16 241 | 10 008 |

The printed lines, verbatim:

```
bus-timetable   FOOTERGAP grow=6303 gave=2482 auto=13935 budget=16836
                AUTOSCOPE box=20 cellGrow=3821 total=3841
                AUTOPAGE exact=16159 google=17458 extra=1299 budget=16836 auto=13935
                FLOW page=1 flowTw=16159 budgetTw=16836 overTw=-677 needTw=16159 writtenTw=13935 overheadTw=0 f=1.0
eq-matrix-05    CELLGAP grow=3904 paid=0 written=8447 extra=4560 budget=16836
                AUTOSCOPE box=316 cellGrow=3904 total=4220
                AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324
                AUTOPAGE ABANDONED - the rewrite paid nothing
                FLOW page=1 flowTw=8425 budgetTw=16836 overTw=-8411 needTw=8425 writtenTw=8447 overheadTw=22 f=1.0
newspaper       AUTOSCOPE box=0 cellGrow=0 total=0
                AUTOPAGE exact=16389 google=29252 extra=12863 budget=16836 auto=16674
                FLOW page=1 flowTw=16386 budgetTw=16836 overTw=-450 needTw=16386 writtenTw=16674 overheadTw=3 f=1.0
devanagari      FLOW page=1 flowTw=12896 budgetTw=16836 overTw=-3940 needTw=12896 writtenTw=12791 overheadTw=0 f=1.0
401_trifold     FLOW page=1 flowTw=4932 budgetTw=11904 overTw=-6972 needTw=4932 writtenTw=6233 overheadTw=1301 f=1.0
```

The like-for-like column reproduces the four numbers in the context exactly (2 984 / 1 649 /
1 840 / 1 330, and 0 on `401`), so the audit's measurement is sound; what follows is what the
audit did not have — the mechanism.

**The raw column is not the gap.** Raw − like-for-like is precisely the twips `spacingTw()`
skips: 56 867 − 13 175 = 43 692 on bus-timetable, 27 575 − 6 798 = 20 777 on eq-matrix,
37 210 − 14 549 = 22 661 on newspaper, 17 320 − 11 461 = 5 859 on devanagari, 16 241 − 6 233 =
10 008 on 401. Those skips are **not** the cause of the four gaps, for two measured reasons:

* **Direction.** A skip makes the measured number *lower* than the bytes. The printed number is
  *higher* than the like-for-like sum of the bytes on all four.
* **The control.** `401_trifold_brochure` carries 10 008 tw in skipped constructs — 8 679 in
  cell `w:before`, 340 in cell `w:line`, 989 in text-box `w:line` — and its printed value equals
  the file's sum to the twip (6 233 = 6 233), because no post-measurement mutation reached it.

---

## 3. Where the gap actually comes from, element by element

Instrumented stage dump, charged with `spacingTw()`'s own rule at each stage (the numbers are
the harness's `DUMPSTAGE … spacing=N`, which I cross-checked against `charge_sum.py` on the
emitted files — identical on all five):

| document | measure-exact (= printed) | measure-auto | page emitted | after `foldTopGapIntoMargin` | after `footPart` = **the file** |
|---|---|---|---|---|---|
| bus-timetable | 16 159 | 16 417 (+258) | 13 935 (−2 482) | 13 175 (−760) | 13 175 |
| eq-matrix-05 | 8 447 | 8 324 *(abandoned)* | 8 447 | 6 798 (−1 649) | 6 798 |
| newspaper | 16 389 | 16 674 (+285) | 16 674 | 15 928 (−746) | 14 549 (−1 379) |
| devanagari | 12 791 | — (no rewrite) | 12 791 | 11 461 (−1 330) | 11 461 |
| 401_trifold | 6 233 | — (no rewrite) | 6 233 | 6 233 (0) | 6 233 |

### 3.1 `bus-timetable-station-left-times-right` — 2 984 = 2 224 + 760

| step | code | twips | element |
|---|---|---|---|
| printed `exact` → auto rewrite | `pageBody` re-run with `ctx.autoPage=true` (line 2252), sum at 2255 | **+258** | the auto line-box construct, net: flow `w:before` **−1 117**, flow `w:line` **+1 375** (six `w:line="240" w:lineRule="auto"` paragraphs appear, e.g. on `MAHARASHTRA STATE ROAD TRANSPORT CORPORATION TIMETABLE · W…`) |
| → emitted page | `gaveTw = shaveLastGap(pg, cellGrowTw)` at 2308, printed as `FOOTERGAP grow=6303 gave=2482` | **−2 482** | one `w:before="2482"` removed from the last flow paragraph, `Times are indicative. Services are subject to change without…` |
| → the file | `xml = foldTopGapIntoMargin(xml)` at 2726 | **−760** | the first paragraph's `w:before="760"` set to `w:before="0"` (para `MAHARASHTRA STATE ROAD TRANSPORT CORPORATION TIMETABLE · W…`); `w:pgMar w:top` goes `0 → 760` |

2 224 + 760 = **2 984**, residual **0**.

### 3.2 `eq-matrix-05` — 1 649 = 1 649 (fold only)

The rewrite was **abandoned** (line 2416: `pg.append(exactXmlBefore)`), so the emitted page is
the exact page and the printed 8 447 is honest about it: step 1 is **0 twips**.

| step | code | twips | element |
|---|---|---|---|
| printed → emitted page | `AUTOPAGE ABANDONED - the rewrite paid nothing` | **0** | same page string |
| → the file | `foldTopGapIntoMargin` at 2726 | **−1 649** | first paragraph `Matrices and Determinants`: `w:before="1649"` → `0`; `w:pgMar w:top` `0 → 1649` |

Residual **0**. This is the cleanest case: one element, one function, the whole gap.

### 3.3 `newspaper-2col-fullwidth-headline` — 1 840 = −285 + 746 + 1 379

| step | code | twips | element |
|---|---|---|---|
| printed `exact` → auto rewrite | 2252-2255 | **−285** (the rewrite came out *taller*, so the file starts 285 above the printed number) | the auto construct: flow `w:before` 25 713 → 12 653, flow `w:line` 878 → 15 015, and the single row's `w:trHeight` 10 776 → 11 667 |
| → the file, part 1 | `foldTopGapIntoMargin` at 2726 | **+746** | `VOL. CXII · No. 47 MUMBAI · TUESDAY, 3 NOVEMBER 2026`: `w:before="746"` → `0`; `w:pgMar w:top` `0 → 746` |
| → the file, part 2 | `footPart(...)` at 2728 | **+1 379** | the foot paragraph `The Morning Ledger · Mumbai 1` leaves the body: its `w:before="1139"` and its `w:line="240"` go with it. `word/footer1.xml` carries the same paragraph with `w:before="0" w:line="240"`, and `w:pgMar w:footer` goes `0 → 452` |

−285 + 746 + 1 379 = **1 840**, residual **0**. (This is a *move*, not a loss, for the line box;
the 1 139 gap is dropped outright and replaced by the section's foot distance.)

### 3.4 `script-devanagari-heavy-08` — 1 330 = 1 330 (fold only)

No `AUTOPAGE` line at all: the rewrite arm never fired, so the emitted page is the exact page
(12 791 = 12 791). The whole gap is the fold:

| step | code | twips | element |
|---|---|---|---|
| → the file | `foldTopGapIntoMargin` at 2726 | **−1 330** | first paragraph `हिंदी पाठ्यपुस्तक · कक्षा 9 · पाठ 8`: `w:before="1330"` → `0`; `w:pgMar w:top` `0 → 1330` |

Residual **0**.

### 3.5 `401_trifold_brochure` — 0, and why

No rewrite, and `foldTopGapIntoMargin` returns the XML untouched: its guard at line 2982
(`if (p < 0 || xml.substring(at, p).indexOf("<w:tbl") >= 0) return xml;`) sees a body that
starts with `<w:tbl>` — the document opens with a table, not a paragraph, so there is no first
paragraph gap to fold. `w:pgMar w:top` stays `0`, and the file's sum equals the printed 6 233.

**This document is the proof that the skips are not the cause:** 10 008 tw of cell and text-box
charges are skipped by `spacingTw()` and the printed number still matches the bytes exactly.

---

## 4. The one code change, and the measurement that proves it

`spacingTw()` itself needs no change: it is a pure function of a string and it agrees with both
independent implementations on every document. What is wrong is **what string it is handed and
when**. The last call that feeds the printed number is at line 2690; the document string is then
mutated twice more —

```
2726:        xml = foldTopGapIntoMargin(xml);
2728:        return footPart(xml, (int) Math.round((secH <= 0 ? 842f : secH) * TWIPS_PER_PT), ctx);
```

— and no `spacingTw()` call follows either of them. The `AUTOPAGE` line (2395) is worse still:
it prints the *exact-pass* value and then, seven lines later, `writtenTw = autoTw;` (2425)
replaces it with a page that is 258 twips different on bus-timetable and −285 on newspaper.

**The single change: measure the string that is written.** After line 2728, set
`writtenTw = spacingTw(xml)` on the final document XML and print *that* as the page's height
(i.e. move the height report to the end of `documentXml()`, after the fold and the foot part,
instead of leaving it at 2395 / 2713 where it describes a page the writer has since replaced).

**The measurement that proves it** — already taken, in this run. The harness charged the final
string of each document, and those sums equal my independent sums of the actual
`word/document.xml` byte-for-byte on all five:

| document | `spacingTw(final xml)` | my sum of `word/document.xml` | agreement |
|---|---|---|---|
| bus-timetable | 13 175 | 13 175 | 0 |
| eq-matrix-05 | 6 798 | 6 798 | 0 |
| newspaper | 14 549 | 14 549 | 0 |
| devanagari | 11 461 | 11 461 | 0 |
| 401_trifold | 6 233 | 6 233 | 0 |

So the same function, pointed at the emitted bytes, closes all four gaps to **0 twips** without
touching its logic. The acceptance test is the one this run already used: rerun these five with
`-Dp2w.debugFlow=1` and require `printed − charge_sum.py(word/document.xml) == 0` on all five
(today: 2 984 / 1 649 / 1 840 / 1 330 / 0).

Two things this change would **not** be: adding the skipped constructs to the sum would move the
printed number *away* from the file (by 43 692 tw on bus-timetable), and re-measuring the
auto-rewrite page alone would leave the 760 / 1 649 / 746 / 1 330 tw fold unmeasured.

**Caveat, stated so it is not mistaken for completeness.** The fold is applied only when
`result.pages.size() == 1` (line 2725), so a multi-page document is spared the fold but is still
exposed to the exact-vs-auto step (bus-timetable's +258, newspaper's −285) and to `footPart()`.
Whether those multi-page gaps are the same size is not measured here: this run measured the four
documents named in the task plus the control.

---

## 5. What this means for the page-fit judgement

The guard's budget test is `writtenTw + googleExtra … <= pageBudgetTw`, and `writtenTw` is the
number that can be 2 984 twips (149 pt) above the page the writer emits. On bus-timetable the
engine believed the page occupied 16 159 of 16 836 tw and emitted 13 175 — 3 661 tw of headroom
it did not know it had. A height model that over-states the page by 149 pt will refuse pages that
fit and, at the fold, will not know that the 760 tw it moved into `w:pgMar` still occupies the
sheet (it does — the fold does not shorten the page, it relocates the same gap to a property
`spacingTw()` does not read). The direction of that error is the dangerous one for a budget that
is supposed to catch overruns.

---

## Appendix — files and commands

* Engine build: `tools/verify-engine.sh`'s recipe, `out/` under `tools/engine-verify`.
* Instrumented copy: `/scratch/work/eng-src` (`dumpStage` at 7 points; output proven identical).
* Stage dumps: `/tmp/dump-<doc>/0N-<stage>.xml` (`-Dp2w.dumpStages=/tmp/dump-<doc>`).
* Charge sums: `/scratch/work/charge_sum.py` (two implementations, byte offsets kept).
* Stage diffs: `/scratch/work/stage_diff.py` (charge-level multiset diff with the paragraph text
  each charge sits in).
* Emitted documents: `/tmp/probe-<doc>/<doc>.docx`.
