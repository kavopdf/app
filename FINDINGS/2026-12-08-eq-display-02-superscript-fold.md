# eq-display-02 — why share5 went 4.35 → 9.45

Read-only investigation. Nothing was committed, pushed or opened on origin. All work in a
sandbox clone at /scratch/work/CS; every number below is a measurement made in this run
unless it is explicitly attributed to a file in the repo.

---

## 1. Measured numbers

`python3 tools/p2w-bench/measure1.py <doc>` converts one document with the tree as it stands
and scores it against its source with `benchmarks/p2w.py` — the same `measure_doc` the ranking
uses. `share5`/`share1`/`median_pt` are the p2w fields.

### eq-display-02, current engine (HEAD of main)

| share1 | share2 | share3 | share5 | share10 | median_pt | p90_pt | max_pt | text_recall |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 45.77 | 24.42 | 16.12 | **9.45** | 7.71 | 1.44 | 11.04 | 18.24 | 99.84 |

Measured by me, and byte-identical to the `eq-display-02` row of `benchmarks/RANKING.csv`
(45.77 / 24.42 / 16.12 / 9.45 / 7.71 / 1.44 / 11.04 / 18.24 / 99.84), so RANKING.csv on main is
current for this document.

### The same document with the superscript fold removed (the mechanism test, §3)

| share1 | share5 | share10 | median_pt | max_pt |
|--:|--:|--:|--:|--:|
| 42.69 | **4.35** | 0.55 | 0.96 | 11.52 |

4.35 is the 15 Nov baseline, exactly. The whole regression is inside one call site.

### The family — current engine vs. the 15 Nov baseline vs. fold removed

`current` is measured (eq-display-02 by me; the other five from RANKING.csv on main).
`15 Nov` is the `baseline_share5` column of `tools/p2w-bench/STAGE0-SHARE5-DIFF-05DEC.csv`.
`fold off` is measured by me on the same engine with only `attachSuperscripts(split);` disabled.

| document | share1 (current) | share5 (current) | median_pt (current) | 15 Nov | fold off | fold costs |
|:--|--:|--:|--:|--:|--:|--:|
| eq-display-02 | 45.77 | **9.45** | 1.44 | 4.35 | **4.35** | **+5.10** |
| eq-inline-01 | 45.58 | **6.16** | 0.96 | 3.36 | **3.36** | **+2.80** |
| eq-fraction-03 | 60.56 | **31.75** | 3.36 | 31.73 | 31.65 | −0.10 |
| eq-integral-04 | 44.98 | **10.52** | 1.44 | 10.57 | 10.57 | −0.05 |
| eq-mixed-06 | 46.40 | **8.25** | 1.44 | 11.38 | 11.37 | **−3.12** (fold helps) |
| eq-matrix-05 | 59.87 | **25.94** | 1.92 | 33.92 | 34.71 | **−8.77** (fold helps) |

Two things follow, and they constrain the fix:

* The fold is what *moved* eq-display-02 and eq-inline-01 off their baseline (my fold-off build
  reproduces 4.35 and 3.36 to the hundredth).
* A blanket revert is not the fix: the same fold is worth −8.77 on eq-matrix-05 and −3.12 on
  eq-mixed-06. The commit helps four documents and hurts two, and the ratchet never saw the two.

---

## 2. The commit

**`5f025c389` — "PdfToWord: widget ka appearance text aur superscript marker ab .txt mein aate
hain", 4 Dec 2026 17:18 UTC.** One file, `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`,
+176/−5.

It adds `attachSuperscripts()` (PdfToWord.java:4320-4370) and calls it at PdfToWord.java:4220,
at the tail of `toLines()` — the line model both writers are built from:

```
4216        for (Line orphan : orphanMarks) attachMarks(orphan, kept);
4217        split = kept;
4218        // A superscript is raised off the baseline by design, and the clustering above is a
4219        // baseline test: it put every footnote marker on a line of its own.
4220        attachSuperscripts(split);
```

**How I bisected.** `git checkout 5f025c38^ -- .../PdfToWord.java` does not build: the parent's
`PdfToWord` lacks the report fields `TxtWriter.java:230-232` writes (`txtCellsPushed`,
`txtWorstPushCols`, `txtRowsPushed`) — 3 compile errors. So the bisect is a one-line ablation on
HEAD instead: every byte of the engine at HEAD except the `attachSuperscripts(split);` call.

| build | eq-display-02 share5 |
|:--|--:|
| HEAD | 9.45 |
| HEAD, only `attachSuperscripts(split);` commented out | **4.35** |

That is the whole delta, and it is 4.35, not 4.3-something: the call is the regression.

**Independent corroboration in the repo.** `tools/p2w-bench/STAGE0-SHARE5-DIFF-05DEC.csv` line 34:
`eq-display-02,4.35,9.54,5.19,worse` — the same document, the same direction, measured on 5 Dec.
(The other six engine commits between 4 Dec and HEAD that touch this file — `f4fc95550`,
`2f2def0ed` — are TxtWriter/tick-glyph work and do not touch `toLines()`.)

---

## 3. The mechanism, and by how much

### What the fold does

`attachSuperscripts()` folds a whole *line* into another line when the candidate is small and
raised. Its predicate (PdfToWord.java:4339-4344), with the values that matter:

```
if (kMax <= 0f || supMax > kMax * 0.9f) continue;     // the raised line is smaller
float gap = k.y - sup.y;                              // >0 means raised
if (gap <= 0.2f || gap > kMax * 0.55f) continue;      // raised by less than half the host
if (sup.left < k.left - kMax * 0.6f) continue;
if (sup.right > k.right + kMax * 1.5f) continue;
if (supW > Math.max(kMax * 4f, (k.right - k.left) * 0.5f)) continue;
```

A mathematical exponent satisfies every clause — a footnote marker and an exponent are the same
geometry. The commit message already knew this and accepted it:
*"eq-mixed-06 t02_position kho deta hai (91->88) kyunki exponent geometrically footnote marker
jaisa hai."*

Then it merges the glyphs into the host line and rebuilds the host:

```
4349  for (Glyph g : sup.glyphs) { ... k.glyphs.add(at, g); }
4356  k.text = textOf(k.glyphs);
4357  k.left = Math.min(k.left, sup.left);
4359  float total = 0f;
4360  for (Glyph g : k.glyphs) total += g.size;
4361  k.size = total / k.glyphs.size();
```

### Why that is lossy in this engine

* `Line` carries **one** baseline (`float x, right, y, size, left`, PdfToWord.java:3477). The
  folded glyph's own `y` is dropped at line 4354 — the only record of the raise is gone.
* `Run` carries text and style only — `text, bold, italic, sizePt, font, color`
  (PdfToWord.java:71-92). No raise, no x.
* `DocxWriter.runXml()` (DocxWriter.java:5216-5252) emits `w:rFonts`, colour, `w:spacing`, `w:sz`
  and the text. **There is no `w:position`, no `w:vertAlign`, no per-run x anywhere in
  DocxWriter** — verified by grep: 0 hits for `w:position`, `w:vertAlign`, `superscript`,
  `raisePt`. A run's position is entirely the paragraph's flow: `w:ind` for x, `w:before` +
  `w:line` for y.

So the fold discards the exponent's raise, and the writer has no construct to put it back.

### Measured on eq-display-02 (probe added to `attachSuperscripts`, run with `EQ_PROBE=1`)

17 folds on the one page. Every one is an exponent, not a marker:

```
FOLD sup='2'   host='E = mc'            gap=4.504  supSize=7.97   (host 8.9 pt)
FOLD sup='8'   host='where c = 2.998 × 10'   gap=3.959
FOLD sup='−1'  host='m s'               gap=3.959
FOLD sup='2'   host='r'                 gap=3.151
FOLD sup='−11' host='with G = 6.674 × 10'    gap=3.958
FOLD sup='e'   host='= −'               gap=5.744
... 17 in total
```

Raise lost: **3.15 – 5.74 pt, median 3.96 pt**, on a 7.97 pt glyph folded into an 8.9 pt line.

### Where the ink actually goes (clusters of unmatched source ink, 150 dpi, >5 px)

| build | unmatched source ink | clusters ≥15 px |
|:--|--:|--:|
| HEAD | 1132 px of 11976 = **9.45 %** | 11 |
| fold off | 521 px of 11976 = **4.35 %** | 1 |

The single cluster the two builds share is at x=247.2, y=76.8 (46 px, 11.5 pt) — a pre-existing
defect, not this one. **All ten extra clusters sit in the equation block, y ≈ 388–442, and each
is a 0.5–4.8 pt wide × 6.7 pt tall glyph, 6.2 to 18.2 pt from where the page drew it:**

```
 26 px  x=255.4 y=388.3  w=2.4 h=6.7  maxd=13.0pt
 24 px  x=292.8 y=397.0  w=3.8 h=4.3  maxd= 8.2pt
 20 px  x=516.5 y=388.3  w=1.0 h=6.7  maxd=13.0pt
 19 px  x= 97.9 y=418.6  w=1.4 h=6.7  maxd=16.8pt
 18 px  x=210.2 y=418.6  w=1.4 h=6.7  maxd=17.3pt
 18 px  x=302.4 y=441.6  w=1.4 h=6.7  maxd=16.3pt
 16 px  x=161.3 y=418.6  w=0.5 h=6.7  maxd=17.8pt
 15 px  x=192.0 y=418.6  w=0.5 h=6.2  maxd=18.2pt
 15 px  x=140.2 y=421.0  w=0.5 h=6.2  maxd=16.3pt
```

Five of them share y≈418.6 and run x=98→210 — one whole row of small glyphs, 16.3–17.8 pt out.

### The construct in the writer that moves it

Compare the same region of the two .docx files.

Fold off — the equation rows are anchored boxes, placed at the page's own x/y
(`<w:drawing>` 29, `<wp:anchor>` 29), and the flowed rows around them carry the writer's
hairline box:

```
F26 bef=67  line=13   | <w:tab w:pos="6631"/> ...
F27 bef=135 line=13   | E
F28 bef=21  line=11   | n
F29..F51            line=1  DRAW
```

Fold on — those rows are flowed paragraphs, and five of them are written with a line box of
**75 or 90 twips (3.75 / 4.5 pt) where the writer's hairline is 13 twips (0.65 pt)**
(`hairlinePt()`, DocxWriter.java:4250-4262) — i.e. the pitch/box for those rows is no longer the
line's own:

```
H22 bef=208 line=13  | m e4
H25 bef=198 line=75  | E = − n        <-- 3.75 pt exact line box for 8.9 pt text
H26 bef=198 line=75  | e
H27 bef=198 line=75  | ·
H28 bef=198 line=75  | (4)
H30 bef=208 line=13  | 8ε2h2
H20 bef=207 line=90  |                <-- 4.5 pt
```

The two anomalous box values are exactly two of the measured raise gaps, quantised: gap 3.758 pt
→ 75 tw, gap 4.504 pt → 90 tw. With `w:lineRule="exact"` the renderer places the baseline inside
that box, so a row of 8.9 pt text in a 3.75 pt box lands short — and the shortfall accumulates
down the block, which is why the worst clusters are 16–18 pt out rather than 4 pt.
*(That the box value is derived from the folded line's y-extent is inference; the values, the
13-twip contrast and the 16–18 pt displacements are measured.)*

**Mechanism, in one sentence:** `attachSuperscripts()` merges a raised line into its host line,
and because a `Line` holds one baseline and a `Run` holds no raise and no x, the folded row is
re-placed by the paragraph's flow instead of by the page — losing its raise (3.15–5.74 pt, median
3.96) and giving the rows that follow it a 3.75–4.5 pt exact line box, so the equation block
drifts 6.2–18.2 pt.

**Size of the effect on eq-display-02:** share5 +5.10 (4.35 → 9.45), share10 +7.16 (0.55 →
7.71), median_pt +0.48 (0.96 → 1.44), max_pt +6.72 (11.52 → 18.24).

### Two terms I tested and eliminated

Both were built and measured on the full engine, one document at a time:

| candidate term | change | share5 | verdict |
|:--|:--|--:|:--|
| the lost raise | `Run.raisePt` + `<w:position w:val="2×raisePt"/>` in `runXml()` | 9.36 | worth **0.09**. w:drawing stays 12, so it is Google-safe — but it is not the damage |
| the mean-size pitch | keep the host's own `k.size` instead of `total/n` (line 4361) | 12.27 | **worse**. The mean-size term is not the damage either |

The `w:position` result independently reproduces the repo's own attempt-2 number (9.36 in
`FINDINGS/08DEC-RELAY-EQ-FOLD-IS-THE-REGRESSION.md`), by a separate implementation.

---

## 4. The smallest structural fix

**Do not unfold.** The fold-off build measures 4.35 and is the wrong fix for three measured
reasons: it raises `<w:drawing>`/`<wp:anchor>` from 12 to 29 on this document (I counted both
files), Google drops a floating drawing, it costs eq-matrix-05 8.77 and eq-mixed-06 3.12, and
`google_safe.py` refuses it against a mark of 12. Keep the fold; keep the drawing count at 12.

**The fix: give the fold somewhere to put the two numbers it currently throws away — the raise
and the drawn x — and make the writer spend them.**

1. `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, `Run` (line 71-92): add
   `public float raisePt;` and `public float atX;` (both default 0 / NaN = "in the flow").
   `Glyph` already carries both numbers (`float x, y, width, size`, line 1912) — nothing new has
   to be measured at fold time.

2. `PdfToWord.java`, `attachSuperscripts()` (line 4320-4370): stop mutating the host line's text
   and size for a raised fragment. Record the folded glyph on the host line as a positioned
   fragment (its own `y` and `x`), leaving `k.size` as the host's own and `k.text` as the host's
   own — the merged line then still has one honest baseline, and the fragment knows where it was.

3. `PdfToWord.java`, `runsOf()` (line 5876-5925): break the run on that fragment so it becomes
   its own `Run` carrying `raisePt` and `atX`, instead of being concatenated into the host's text
   by the 0.18 em gap rule at line 5898.

4. `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, `runXml()` (line 5216-5252):
   emit `<w:position w:val="halfPoints(raisePt)"/>` before `w:sz` — measured, free, Google-safe
   (w:drawing unchanged at 12).

5. `DocxWriter.java`, `flowFromBox()` — the x half. A run with `atX` is a field boundary: emit a
   `w:tab` at `atX` rather than a flow position. The writer already has this construct and says
   so itself in `flowRow()` (DocxWriter.java:3723-3728): *"a `w:tab` at the x the PDF drew it
   at… the only construct in Word that puts two strings on one line at two known x positions
   without a text box or a table"*.

**Status, stated plainly.** Steps 1, 3 and 4 are measured: as a standalone patch they move
eq-display-02 9.45 → 9.36 and leave the drawing count at 12. Step 5 is the load-bearing half and
I did **not** land or measure it — the raise alone is 0.09, so the residual after the raise lives
in the folded line's placement, which is what a tab stop at the drawn x addresses. Anyone taking
this on should measure step 5 first, on eq-display-02 and eq-inline-01 (which must come back to
4.35 / 3.36) *and* on eq-matrix-05 and eq-mixed-06 (which must not give back their −8.77 / −3.12).

**The second, smaller change, independent of the fix:** the ratchet could not see this. +5.10
points on eq-display-02 and +2.80 on eq-inline-01 landed on 4 Dec because `gate.py`'s
`NOISE_FLOOR` is 6.80 tested in absolute points, so a doubling of a near-clean document's error
is invisible by construction. A relative test (share5 more than 1.5× its own last value) would
have caught both.

---

## Appendix — how to reproduce

```
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/measure1.py eq-display-02        # 9.45
# ablate: comment out `attachSuperscripts(split);` (PdfToWord.java:4220), rebuild, re-measure
python3 tools/p2w-bench/measure1.py eq-display-02        # 4.35
```

`measure1.py` is the single-document conversion command INSTRUMENT.md does not name but the repo
ships for exactly this bisect (its header says so). One document is ~60-90 s including the
render; six in one call exceeds the 290 s command budget, so measure them one or two at a time.
