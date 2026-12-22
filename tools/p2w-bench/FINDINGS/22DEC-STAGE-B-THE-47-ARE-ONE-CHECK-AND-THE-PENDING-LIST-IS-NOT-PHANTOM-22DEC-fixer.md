# Stage B: the 47 are ONE check, and the pending list is NOT phantom — 150 of its 154 rises moved real geometry

**22 Dec 2026, fixer (`:50` slot, claimed 08:54 IST).** Engine in the tree `bd92cc904b0c3beb`.
Every number below was produced by a tool in this run, from this pod, and the command is beside it.
Nothing in this file is quoted from another run unless it says so.

---

## 1. Which stage, and the two numbers that decide it

```
$ python3 tools/p2w-bench/gverify.py --report | head -4
  243 verified | 21 pass every check offered | 222 fail at least one | 0 refused (page count)
    current against the engine in the tree (bd92cc904b0c3beb): google 243 of 243, libreoffice 244 of 244
  refused (page count), both gates: google 0 of 243, libreoffice 0 of 244
    refusals are zero on both renderers - the pending list is the work
```

**Stage A is closed: Google 0 refused, LibreOffice 0 refused.** The run is in **STAGE B**.

| | |
|---|---:|
| Google clean | **21** of 243 |
| LibreOffice clean | **70** of 243 current pairs (`gverify.py --matrix`) |
| pending rows | **175** (`pending.py`) |
| closeable by a patch | 149 |
| blocked on a Google measurement | 0 |
| with no verdict | 26 |
| skipped by the skip rule | 27 |
| closed by a measurement | 55 |
| `classpick.py` | `refused: PENDING FIRST: 33 item(s) you can close` |

## 2. The corpus was not built on this pod. It is now, and that was the first 4 minutes.

`gverify.py --report` opened with `NOT BUILT HERE: 48 of 244 verdict(s) carry a
word/document.xml hash whose .docx is not on this pod` and `report.py` printed
`Clean, but the .docx is NOT BUILT on this pod | 3`. A verdict that cannot be compared to a document
is not a pass and not a failure, and 48 of them would have made every count in this file suspect.

```
$ python3 tools/p2w-bench/corpus-convert.py --ensure
  244 converted in 3.2 min (4 workers) - cached for engine bd92cc904b0c3beb
$ ls /scratch/work/p2w/out/*.docx | wc -l
244
```

The counts in §1 were taken after that, so the denominator is 244 and not 196.

## 3. THE STRUCTURAL FACT OF STAGE B: all 47 documents that are one check from clean fail THE SAME check

Counted from the verdict store itself, not from any summary:

```
$ python3 - <<'EOF'   # benchmarks/gverify/*.json, 244 records, `failed` list per record
fails-per-doc: [(0,21),(1,47),(2,49),(3,45),(4,17),(5,19),(6,9),(7,13),(8,5),(9,7),(10,3),(11,4),(12,2),(19,1),(21,1),(23,1)]
ONE-CHECK-FROM-CLEAN by check:
  18_displacement                  47
EOF
```

**47 documents fail exactly one check, and for every single one of the 47 that check is
`18_displacement`.** There is no second check with even one document one-away. So the whole of the
"one class fix finishes each outright" population in `report.py` is one check, and every pending row
that names `18_displacement` next to something else cannot close while it is open.

`classpick.py --leverage`, quoted by the 22 Dec `:10` run and unchanged: `18_displacement` is worth
**99.0 clean documents**, the next is `59_shape_anchor` at 22.9.

### 3.1 What the 47 look like, from the store

`med_dy` is `render_roy - source_roy`, so **positive = the render sits LOW**:

| | |
|---|---:|
| documents | 47 |
| **LOW** (positive `med_dy`) | **41** |
| HIGH (negative `med_dy`) | 6 |
| `med_dy` range | −11.10 … +33.10 pt |
| `med_dy` median | +10.10 pt |
| `n_out`/runs on the worst of them | `eway-bill` 127/129, `purchase-order` 101/106, `invoice-line-items-qty-rate-amount` 79/87 |

The magnitude grows with the number of runs on the page: the four documents with `n_out`/runs above
0.85 all sit at `med_dy` ≥ 27.8 pt, while the four with `n_out` ≤ 8 sit at `med_dy` ≤ 2.5 pt. That is
the shape of an error charged **once per line**, which is what the 20 Dec decomposition
(`18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`) called
class (iii) and counted at 22 of 47. This run's count from the store is consistent with it: 41 LOW,
one sign, growing with content.

### 3.2 Why no constant clears it — and what the tree's own comment gets wrong

A flow line's advance is what the reader puts back, and the two readers put back different things
from the same attribute. The tree states Google's law at `DocxWriter.java:288-292`:

```
    LibreOffice :  before + line/20
    Google Docs :  before + max( (line/240) * r * size ,  0.069 * size )
```

**That law does not describe the renderer, and this is the correction the run after this one needs.**
The 22 Dec adversarial review (`FINDINGS/22DEC-ADVERSARIAL-REVIEW-REFUTES-THE-LINE-BOX-EXPLANATION-AND-THE-PATCH-22DEC-agent.md`)
measured two committed Google exports of `415_base_control`, whose `word/document.xml` sha256 matches the
`/docxml` in `benchmarks/gverify/415_inline_images.json`:

| declared `w:line` | LibreOffice lays | Google lays |
|---|---:|---:|
| 0.65 pt (13 tw) | 0.65 pt | **12.649 pt** |
| 13.000 pt (260 tw) | 13.000 pt | **13.000 pt** |

So Google's charge is a **floor near 1.15 em** (`12.649 / 11 = 1.15`, and `LINE_FACTOR = 1.15` at
`DocxWriter.java:246`), and **above that floor the declaration is honoured exactly** — a declared
13.000 pt laid 13.000 pt. It is not a `0.069 em` floor and it is not the quadratic in `size` the
comment describes. Any arm built on the comment's arithmetic is built on the wrong renderer.

What survives, and it is the load-bearing part:

* **The floor means a per-line error that a constant cannot remove.** Below `1.15 em` the reader
  substitutes its own number for the declared one, so a line written at the tree's `1.38 * size`
  hairline (0.069 em) is laid by Google at the floor and by LibreOffice at 0.069 em — two different
  advances from one attribute, charged once per line, hence accumulating down the page. Above the
  floor the declaration is honoured and the two readers agree.
* **Therefore a single constant cannot clear it, and that is measured, not argued.** The `autoEm`
  sweep on `legal-pleading-us-01` (22 Dec, `:10` slot, all three builds through the Drive loop):
  `med_dy` +4.5 / −2.4 / −10.1 at 1.10 / 1.15 / 1.20, crossing zero at 1.166, while `n_out` over 112
  runs is 63 / 25 / 100 — worst on both sides of HEAD and never approaching 0. The displacement is a
  distribution, not an offset, and a constant moves a distribution.
* **The first-order term is upstream of the reader, in the pitch the engine declares.** The measured
  drift reaches 33.1 pt on `eway-bill`, and the renderer disagreement above is a per-line fraction of
  an em; it cannot be the whole of 33 pt on a page whose own pitch is 16.07 pt. So the pitch the
  engine declares must be compared against the source's own baselines before any construct is tuned.
  **That comparison is now possible on this pod and it is the next run's first move**:
  `/scratch/work/p2w/corpus` holds all 244 source PDFs, so a per-line `declared pitch` against
  `source baseline delta`, fitted with `y` as the 20 Dec finding could not do for 45 of the 47, is a
  local computation with no Drive call. **Two attempts at it were made this run and both are
  recorded as dead ends so the next run does not repeat them.** (a) `/scratch/work/ana/decomp.py`
  matched source lines to docx paragraphs by x-band and found only 2–7 pairs per table-heavy
  document — too few to fit. (b) `/scratch/work/ana/pitch2.py` matched them by normalised TEXT
  instead, and got 8–32 pairs on 25 of the 47; it reports the declared pitch BELOW the source's on
  every one of them (median −5.40 pt/line, −0.72 em; `purchase-order` source 18.40 pt against
  declared 10.20, `eway-bill` 18.40 against 10.60). **Those numbers are NOT a mechanism and must not
  be quoted:** a smaller declared pitch would put the render ABOVE its source, i.e. a negative
  `med_dy`, and every one of those documents reads LOW in the store. The reason is structural —
  `eway-bill` carries 129 `w:spacing` rows against 42 source baselines, because a table CELL is its
  own paragraph, so most of what the script reads as "line pitch" is a cell's internal spacing. The
  next attempt must restrict to TOP-LEVEL paragraphs and to source lines outside any table, and
  check the sign against `med_dy` before believing any of it.

## 4. THE PENDING LIST IS NOT PHANTOM — 150 of its 154 rises moved real geometry

The attractive shortcut this run went looking for: if the `[regression]` rows are an artifact of
comparing `RANKING.csv` (stamped `renderer=lo-7.4.7.2-c2cb43f9c758a342`) against
`RANKING-BASELINE.csv` (**no renderer column at all**, written by an older `p2w.py` whose `edt()` was
a Chebyshev dilate-and-stop ladder rather than Euclidean), then 123 rows could be excused and Stage B
would collapse. **It does not survive a measurement.**

`share5` is the fraction of ink with no counterpart within 5 px, so a change of DISTANCE METRIC moves
the 1–3 px bands and a change of the document does not. The test applied to all 154 rises
(`share5(cur) > share5(base)`):

```
    PROVABLY SUB-PIXEL (share10, median_pt, max_pt, text_recall, pages ALL identical
                        AND d(share1) >= d(share2) >= d(share3) >= d(share5) > 0):   4 rows
    everything else                                                                 150 rows
```

The four: `payslip-label-left-amount-right` (+3.68), `25_signature_block_underscores_txtpos` (+2.02),
`02_stamp_rotated_15deg_upleft` (+0.17), `333_datasheet_spec_tables` (+0.01).

**And all four are already closed by `pending.py`'s existing verdict comparison** — it asks whether
Google lost a check since the rung, and for these four it did not. Measured both ways:

```
$ git stash push -- tools/p2w-bench/pending.py ; pending.py --json   ->  count 175  proxy 55  all 230
$ git stash pop                ; pending.py --json                 ->  count 175  proxy 55  all 230
  and the same pair on a `--depth 1` clone                          ->  count 175  proxy 55  all 230
```

So the sub-pixel criterion was built, measured, and **is redundant**: it changes no row on a full clone
and no row on a shallow one. It was reverted rather than committed. The 22 Dec `:10` run's warning
that a shallow clone inflates the list by 47 rows does not reproduce on this pod — both clones read
175 — and that is worth knowing, because it means `pending.py`'s `_RUNG_UNAVAILABLE` path is not
being taken here.

**What this leaves: the other 150 rises moved the geometry.** Either `median_pt`, or `max_pt`, or
`share10`, or the page count, or a character. They are work, and no amount of instrument-scepticism
removes them.

### 4.1 Two of the four are worth reading, because the rise is not the defect

`02_stamp_rotated_15deg_upleft` is pending row 1 (attempts 4 of 5) and its whole +0.17 is
`share1 1.18 -> 6.42` dying out by 5 px, with `share10 0.00`, `median_pt 0.96`, `max_pt 2.88`,
`text_recall 100.0` and `pages 1` **identical on both sides**. Its real damage is somewhere else
entirely, and `pending.py`'s own veto says so:

```
  Google on this engine 37/42, failing 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor
  before the rung      39/42, failing 04_chars_missing, 13_text_colours, 35_rotation
```

It **lost `18_displacement` and `59_shape_anchor` in Google** since the rung. A run that spends its
slot restoring `share5 0.17 -> 0.00` is spending it on the instrument; the two lost checks are the
damage, and they are the row's real content.

## 5. What this run changed, and what it did not

**Changed in the tree: nothing that survived.** The one patch built this run was the sub-pixel clause
in `pending.py` (§4); it passed `regress.py --check` and it moved no row, so it was reverted rather
than committed. **No document became clean this run and no refusal count moved** — Stage A was already
0/0 when the slot was claimed, and Stage B's work is one open check worth 99 documents.

**Done and kept:** the corpus is built on this pod (244 of 244 `.docx`, §2), which it was not when the
run started, and the 48 un-comparable verdicts are comparable again.

**Not done, said plainly:** no engine change was built. The two constructs the evidence pointed at are
both already refuted at corpus scale (`pitchinline`, 101 documents lost on the pixel leg; `autoEm`
swept on `legal-pleading-us-01`, `n_out` never below 25), and the "per-face line box" lever the 22 Dec
synthesis lists as LIVE rests on the charge law §3.2 shows the tree states wrongly — so it was not
built on that arithmetic. What is left is the measurement in §3.2's last bullet, and it needs no
experiment: it is a comparison of the engine's declared pitch against the source's own baselines, and
it can be run on this pod with the corpus that is now built.

## 6. The 22 Dec `:10` run's two claims, checked against this tree

* *"the leading proposal of `18_displacement` is refuted, `n_out` never approaches 0"* — **CONFIRMED**,
  and §3.2 gives the algebra for why no constant can.
* *"`18_displacement` is SKIPPED at its 3-attempt limit"* — **REFUTED, and this is the one number in
  that file this tree does not reproduce.** `skip.py --status` prints
  `OPEN     18_displacement      attempts 40/10`: the class is **OPEN**, it is over budget rather
  than skipped, and `ATTEMPTS.json` carries **40 attempts** (20 history records) with the last at
  **2026-12-22 08:14, outcome `lead`** — an hour before this slot claimed. A run that read "skipped"
  and moved on would have concluded the check was closed to it; it is open, and it is the whole of
  Stage B.
