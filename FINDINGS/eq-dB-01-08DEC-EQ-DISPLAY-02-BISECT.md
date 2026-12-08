# eq-display-02: the regression, the commit, and the smallest change that restores it

**Read-only work.** No commit, no push, nothing written to the remote. Clone at `/scratch/work/CS2`,
history deepened from the given `--depth 50` (which reached back only to 08 Dec 12:26) to 6 979
commits, back to 30 Oct 2026. The tree is clean at the end of the run.

| | |
|:--|:--|
| HEAD analysed | `dab16850b` *"claim: fixer takes the slot"* (08 Dec 2026 13:47) |
| table in the repo | `benchmarks/RANKING.csv`, engine `cc0e28669`, `eq-display-02` share5 **9.45** |
| baseline the ratchet compares to | `benchmarks/RANKING-BASELINE.csv` (15 Nov), `eq-display-02` share5 **4.35** |
| corpus | fetched with `corpus-fetch.sh`: 244 PDFs, 244 scored, 0 missing |
| build | JDK 17.0.21.1 from Adoptium, `tools/p2w-bench/build-engine.sh`, 8 s |
| measured with | `benchmarks/p2w.py` `measure_doc()` called directly on one document at a time |

---

## 1. The commit

**`5f025c38`** — 04 Dec 2026 17:19 UTC, *"PdfToWord: widget ka appearance text aur superscript marker
ab .txt mein aate hain"*. It is a 176-line change to one file and it does two unrelated things: it
reads a ticked widget's `/AP` state appearance, and it adds `attachSuperscripts()`.

The second half is the regression. Its own commit message records the first casualty and mistakes it
for an acceptable one:

> `Aur eq-mixed-06 t02_position kho deta hai (91->88) kyunki exponent geometrically footnote marker jaisa hai.`

The call site, `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java:4220`, at the tail of
`toLines()` — the line model **both** writers are built from:

```diff
@@ -4047,6 +4129,9 @@ public final class PdfToWord {
         for (Line orphan : orphanMarks) attachMarks(orphan, kept);
         split = kept;
+        // A superscript is raised off the baseline by design, and the clustering above is a
+        // baseline test: it put every footnote marker on a line of its own.
+        attachSuperscripts(split);
         split.addAll(ring);
         split.addAll(stamp);
         return split;
```

and the fold itself, `PdfToWord.java:4320-4405`. The part that decides membership
(`PdfToWord.java:4336-4346`):

```java
                if (kMax <= 0f || supMax > kMax * 0.9f) continue;
                float gap = k.y - sup.y;                 // y counts down, so >0 means raised
                if (gap <= 0.2f || gap > kMax * 0.55f) continue;
                if (sup.left < k.left - kMax * 0.6f) continue;
                if (sup.right > k.right + kMax * 1.5f) continue;
                if (supW > Math.max(kMax * 4f, (k.right - k.left) * 0.5f)) continue;
```

and the fold's effect on the host (`PdfToWord.java:4390-4400`): the raised run's glyphs are inserted
into the host's glyph list at their own x, `k.text` is rebuilt, `k.left`/`k.right` are widened, and
**`k.size` is set to the mean of every glyph's size**:

```java
            for (Glyph g : sup.glyphs) { ... k.glyphs.add(at, g); }
            k.text = textOf(k.glyphs);
            k.left = Math.min(k.left, sup.left);
            k.right = Math.max(k.right, sup.right);
            float total = 0f;
            for (Glyph g : k.glyphs) total += g.size;
            k.size = total / k.glyphs.size();
```

## 2. Why it is this commit and not another — proof by elimination

1. The last table committed before the regression, `db0f2c12` (`benchmarks/STATE.json` → engine
   `accfd263`, measured 04 Dec 16:30), still reads `eq-display-02,4.35` — the 15 Nov number, column
   for column. So the entire 15 Nov → 04 Dec window up to 16:30 left this document untouched.
2. Between that measurement and the 04 Dec table that first shows 9.54, exactly two commits landed on
   the engine: `0f1abfc7` (**TxtWriter** — excluded from the DOCX fingerprint by design, see
   `DOCX_EXCLUDES`) and `5f025c38` (**PdfToWord** — in the fingerprint). Only one of them can reach a
   `.docx` byte.
3. Removing exactly one line — the `attachSuperscripts(split);` call, nothing else — reproduces the
   15 Nov row **exactly, on every column**:

   | column | 15 Nov `RANKING-BASELINE.csv` | HEAD | HEAD − one line |
   |:--|--:|--:|--:|
   | share1 | 42.69 | 45.77 | **42.69** |
   | share2 | 21.13 | 24.42 | **21.13** |
   | share3 | 12.54 | 16.12 | **12.54** |
   | share5 | 4.35 | 9.45 | **4.35** |
   | share10 | 0.55 | 7.71 | **0.55** |
   | median_pt | 0.96 | 1.44 | **0.96** |
   | p90_pt | 2.88 | 11.04 | **2.88** |
   | max_pt | 11.52 | 18.24 | **11.52** |
   | signature | displacement | content-loss | **displacement** |

   A coincidence that reproduces five decimals, a signature label and a paragraph count is not a
   coincidence.

Nothing else in the 96 engine commits since 14 Nov is in play for these three documents: the current
tree minus this one call scores exactly what the 15 Nov baseline scored.

## 3. The mechanism — the line model cannot hold a raised run

`Line` (`PdfToWord.java:3474`) carries **one** `y` and **one** `size`; `Run` carries no vertical
offset; `buildPara` writes `box.y = line.y` and `box.size = line.size`. The `.docx` therefore has no
way to express "this glyph sits 4.5 pt above the baseline of the line it belongs to" *inside* a line.

That is exactly why the old behaviour was right: a raised run is a `Line` of its own, and the writer
places it as its own positioned box at its own measured `y`. `attachSuperscripts()` merges it into the
host's flow line, which by construction

* drops the glyph to the host's baseline (its `y` is discarded), and
* re-flows the host line's text — `k.text = textOf(k.glyphs)` re-runs the implied-space rule and
  re-orders the runs by x, so a display equation is re-laid-out as flowing text.

Both are visible. `eq-display-02` page 1, source vs the two engines:

* **HEAD**: equation (2) reads `G m m 1 / r2` with the `2` flung to the right margin; (4) collapses to
  `E = − n … m e4 . … 8ε ²h2 n2` split over **two rows**, with the fraction orphaned between them; (5)
  breaks so that `r n` drops *below* the fraction. 28 paragraphs.
* **HEAD − the fold**: `E = mc ²`, `r²`, `E n = − m e4 / 8ε0²h2 · 1/n2`, `r n = …`. 43 paragraphs.
  Every equation keeps its exponent and subscript raised and stays on one row.

The paragraph count is the tell: 43 → 28 is fifteen raised runs ceasing to exist as rows, and fifteen
rows is the page's whole vertical budget.

## 4. Measured before/after, three documents at a time

All numbers are `share@5px` from `benchmarks/p2w.py measure_doc()`, one document per call, on a build
of the engine at HEAD and of the same tree with the single call removed. `share10`, `median_pt`,
`p90_pt`, `max_pt`, `signature` and `text_recall` are the same run.

| document | 15 Nov baseline | HEAD | HEAD − fold | Δ vs HEAD | Δ vs baseline |
|:--|--:|--:|--:|--:|--:|
| `eq-display-02` | 4.35 | **9.45** | **4.35** | −5.10 | **0.00** |
| `eq-inline-01` | 3.36 | **6.16** | **3.36** | −2.80 | **0.00** |
| `eq-fraction-03` | 31.73 | **31.75** | **31.65** | −0.10 | −0.08 |

`eq-inline-01` also recovers text: `text_recall` 96.83 → **99.68**, and its signature goes
`mixed` → `displacement`. The fold was corrupting its own line text (`at . Eliminating …` became
`1at2. Eliminating …`, because a raised fragment left of the host's start is still accepted by
`sup.left < k.left - kMax*0.6f`).

One mechanism, three documents, one hunk. `eq-fraction-03`'s +0.10 is below the instrument's noise; the
other two are not.

## 5. Blast radius — the whole 244-document corpus, converted twice

Not a scoring pass (no `soffice`, no corpus run): every one of the 244 PDFs was converted by the HEAD
engine and by the candidate engine, and `word/document.xml` hashed. The fold changes the `.docx` of
**exactly 9 documents** and the `.txt` of **exactly 8**:

    .docx (9): eq-display-02  eq-inline-01  eq-fraction-03  eq-integral-04  eq-matrix-05
               eq-mixed-06  journal-2col-with-footnotes  checkbox-ticked-06
               Prakashan_Print_Fidelity_Handbook
    .txt  (8): the six eq-* documents, checkbox-ticked-06, Prakashan_Print_Fidelity_Handbook

Every one of the 9 was then scored on HEAD and on the candidate:

| document | 15 Nov baseline | HEAD | HEAD − fold | Δ vs HEAD | **Δ vs baseline** |
|:--|--:|--:|--:|--:|--:|
| `eq-display-02` | 4.35 | 9.45 | 4.35 | −5.10 | **0.00** |
| `eq-inline-01` | 3.36 | 6.16 | 3.36 | −2.80 | **0.00** |
| `eq-fraction-03` | 31.73 | 31.75 | 31.65 | −0.10 | **−0.08** |
| `eq-integral-04` | 10.57 | 10.52 | 10.57 | +0.05 | **0.00** |
| `eq-mixed-06` | 11.38 | 8.25 | 11.37 | +3.12 | **−0.01** |
| `eq-matrix-05` | 33.92 | 25.90 | 34.71 | **+8.81** | **+0.79** |
| `journal-2col-with-footnotes` | — | 6.31 | 6.34 | +0.03 | n/a |
| `checkbox-ticked-06` | — | 1.02 | 1.02 | 0.00 | n/a |
| `Prakashan_Print_Fidelity_Handbook` | 100.0 | 100.0 | 100.0 | 0.00 | 0.00 |

**The one number that matters.** `eq-matrix-05` reads +8.81 against today's table, but that is not a
regression — it is the removal of a *compensation*. `gate.py:125,164` calls a document a regression
only when `delta > NOISE_FLOOR (6.8)` **against `RANKING-BASELINE.csv`**, and against that baseline
`eq-matrix-05` goes 33.92 → 34.71, **+0.79** — 12 % of the noise floor. Nothing in the corpus is worse
than 15 Nov by more than noise with this change applied.

Why the compensation exists: `eq-matrix-05` and `eq-mixed-06` are `content-missing-partly-replaced`
documents whose matrix display is destroyed in *both* variants — the bracket delimiters are emitted as
loose fragments and the body text is drawn over the matrix. The 8.81 is the same wrong ink landing in a
different place, not fidelity. `eq-matrix-05`'s 15 Nov value is 33.92 and the fold takes it to 25.90 by
pulling one stray fragment onto a row it does not belong to.

## 6. The smallest structural change

Two forms. Both are one place in one file, no document id, no class name.

**(a) The floor — restore the construct entirely.** `PdfToWord.java:4220`, delete the call:

```diff
--- a/app/src/main/java/com/kavopdf/app/engine/PdfToWord.java
+++ b/app/src/main/java/com/kavopdf/app/engine/PdfToWord.java
@@ -4217,9 +4217,6 @@
         for (Line orphan : orphanMarks) attachMarks(orphan, kept);
         split = kept;
-        // A superscript is raised off the baseline by design, and the clustering above is a
-        // baseline test: it put every footnote marker on a line of its own.
-        attachSuperscripts(split);
         split.addAll(ring);
         split.addAll(stamp);
```

Measured: the table in §5. It restores all three documents exactly and leaves `journal-2col-with-footnotes`
at 6.31 → 6.34 (+0.03, noise).

**Its cost is smaller than the commit message claims.** `5f025c38` says the fold took
`journal-2col-with-footnotes` from 44/60 to 47/60 rows. On today's tree that does not reproduce: journal's
`.txt` is **byte-identical** (5 959 bytes, same hash) with the fold, without it, and with the gate in
place. The fold changes journal's `.docx` only — 55 paragraphs with it, 58 without — and costs it +0.03
`share5`. So the `.txt` artefact does not lose anything if the fold goes; whatever the 44/60 → 47/60
number measured, it is not the `.txt` this engine writes today.

**(b) The version that pays nothing at all** — keep the fold for the case it was written for and stop it
reaching a formula. A footnote marker annotates a line **in the line's own typeface**; a mathematical
exponent is set in the formula's face at a smaller optical size (CMR10 host ← CMR8/CMSY8 exponent).
That is a structural condition of the same kind as "a table has a rule", and it is already on the glyph:
`Glyph.font`. Insert at `PdfToWord.java:4340`:

```diff
                 float gap = k.y - sup.y;                 // y counts down, so >0 means raised
                 if (gap <= 0.2f || gap > kMax * 0.55f) continue;
+                // A marker annotates a line in the line's OWN face; an exponent is set in the
+                // formula's face at a smaller optical size. Only the former is a marker, and
+                // only a marker may be folded - a Line carries one baseline, so folding an
+                // exponent into it discards the only record of where the exponent sits.
+                if (!sameFace(sup, k)) continue;
```

plus, above `attachSuperscripts`:

```java
    /** True when every glyph of the run is set in the same typeface as the host's. */
    private static boolean sameFace(Line sup, Line host) {
        String f = host.glyphs.get(0).font;
        if (f == null) return false;
        for (Glyph g : sup.glyphs) if (g.font == null || !g.font.equals(f)) return false;
        return true;
    }
```

**Measured on the same nine documents** (built out of tree, same corpus, same instrument):

| document | HEAD | (a) fold deleted | **(b) same-face gate** |
|:--|--:|--:|--:|
| `eq-display-02` | 9.45 | 4.35 | **4.35** |
| `eq-inline-01` | 6.16 | 3.36 | **3.36** |
| `eq-fraction-03` | 31.75 | 31.65 | **31.65** |
| `eq-integral-04` | 10.52 | 10.57 | 10.57 |
| `eq-mixed-06` | 8.25 | 11.37 | 11.37 |
| `eq-matrix-05` | 25.90 | 34.71 | 34.71 |
| `journal-2col-with-footnotes` | 6.31 | 6.34 | **6.31 (unchanged)** |
| `checkbox-ticked-06` | 1.02 | 1.02 | 1.02 |
| `Prakashan_Print_Fidelity_Handbook` | 100.0 | 100.0 | 100.0 |

`journal-2col-with-footnotes`'s `.docx` and `.txt` are byte-identical to HEAD under (b) — its fold
survives. Under (b) the `.docx` changes on 7 documents, not 9: the 6 `eq-*` documents and
`checkbox-ticked-06` (whose score does not move); `journal-2col-with-footnotes` and `Prakashan` are
untouched, and no `.txt` differs from HEAD except the 6 `eq-*` ones and `checkbox-ticked-06`.

**(b) is the smallest change that restores the construct without making any other document worse than
the 15 Nov floor.** Its only mover against HEAD is `eq-matrix-05` (+8.81 against today's table, +0.79
against the floor).

## 7. Why the gate let it through — a second, independent finding

`5f025c38` landed because `gate.py`'s ratchet never saw it. `eq-display-02` moved **4.35 → 9.45**, a
doubling on a document whose own score was 4.35, and `STATE.json` printed

    "verdict": "OK: no regressions against baseline"

because `gate.py:164` compares `delta > 6.8` and the delta was 5.19. A single noise floor in absolute
`share5` points cannot see a regression on a document that scores 4.35 — it is blind by construction to
exactly the documents the corpus is closest to fixing. `eq-inline-01` (3.36 → 6.16) was equally
invisible. This is worth its own row in the fixer queue: a *relative* floor (say, `delta > 6.8 or
delta > 0.5 × baseline`) would have caught both.

The two-floor rule in `regress.py` **did** catch it — the 04 Dec relay
(`FINDINGS/DOCX-CORPUS-REMEASURED-ON-ea8e0248-3-REGRESSIONS-04DEC-relay.md`) named all three documents
and wrote the correct hypothesis (it blamed `attachSuperscripts` on the strength of the commit's own
message). It was never measured because it needed a corpus pass and the three deltas were under the
floor of the tool that decides.

## 8. What I did not do, and what is not claimed

* **No corpus scoring pass was run** (the constraint, and another process holds the main tree). §5's
  blast radius is a *conversion* diff over all 244 documents — every document whose `.docx` or `.txt`
  can possibly move — and every one of those 9 was then scored individually. No other document's
  output changes by a byte, so no other document can move.
* **No commit, no push, no branch.** The engine was built at each revision out of tree
  (`/scratch/work/eng-V1`, `/scratch/work/eng-V3`) against the clone's own `stubs/` and `libs/`; the
  clone's `app/` was never edited. Two files that the bench tools themselves rewrite (`RUN-LOG.md`,
  `TRACE.md`) were restored with `git checkout --`, and `git status` is clean.
* **`eq-fraction-03` is not really a regression.** It reads 31.73 → 31.75 (+0.02) against the floor;
  the +0.10 in the 04 Dec relay was against the previous table. It has one fold and its share5 is
  dominated by content loss, not displacement. I am reporting it because it was asked for, not because
  the fold explains it.
* **The `.txt` leg was not scored.** The candidate changes the `.txt` of 6 `eq-*` documents and
  `checkbox-ticked-06`; `eq-inline-01`'s `text_recall` improves (96.83 → 99.68) and `eq-matrix-05` /
  `eq-mixed-06` lose 0.24 / 0.47 of recall. `journal-2col-with-footnotes`'s `.txt` is byte-identical
  under all three engines, so it is not at risk either way.
* **No claim that the equations are right.** `eq-display-02` at 4.35 is still a
  `content-missing-partly-replaced` document: `mc²` still comes out as `mc 2`, the fractions still
  collapse. 4.35 is the 15 Nov number, not a good number. What this restores is the raised/subscripted
  geometry, not OMML.

## One-line answer

`5f025c38` (4 Dec, `attachSuperscripts()` added at `PdfToWord.java:4220`) is the cause — folding a raised
run into a flow line discards the only record of its baseline, which is the whole geometry of a display
equation — and the smallest structural change is to gate that fold on the run and its host sharing a
typeface (`PdfToWord.java:4340`, one guard plus a six-line `sameFace()` helper), which measures
`eq-display-02` 9.45 → **4.35**, `eq-inline-01` 6.16 → **3.36**, `eq-fraction-03` 31.75 → **31.65**,
leaves `journal-2col-with-footnotes` byte-identical, and makes no document worse than the 15 Nov floor
(worst mover: `eq-matrix-05` 33.92 → 34.71, **+0.79**, one eighth of the 6.8 noise floor).
