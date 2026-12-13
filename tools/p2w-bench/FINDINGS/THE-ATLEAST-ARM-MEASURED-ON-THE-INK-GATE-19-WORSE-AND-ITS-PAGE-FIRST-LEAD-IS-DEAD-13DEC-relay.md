# The `atLeast` reader-face-guard arm, measured on the ink gate for the first time: 19 documents worse, and its page-first lead is dead code

**13 Dec 2026, relay slot 02:12 IST · STAGE A · engine in the tree at the start and at the end
`a8562a56bb5e7cb3`. Nothing landed. The tree is at HEAD.**

`gverify.py --report` at the start: **244 verified | 13 pass every check offered | 215 fail at least
one | 16 refused (page count)**. `gverify.py --matrix`: LibreOffice 66 of 228 pass, Google 13 of 228.
`pending.py`: 237 rows. Both refusal counts above zero, so STAGE A was the only work and the only row
kind was `[page-count]`.

This run took the one lead the previous slot left named — `PAGE-COUNT-ATLEAST-WITH-THE-READER-FACE-
GUARD-CLEARS-SIX-AND-AWAITS-THE-INK-CHECK-13DEC-fixer.md`, which clears 6 Google refusals and had
never had its LibreOffice ink half run — and ran that half. It is refused.

## 1. What was run

    git apply tools/p2w-bench/FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch   # clean
    bash tools/p2w-bench/build-engine.sh                                                     # ok
    python3 tools/p2w-bench/corpus-convert.py --force -j 4                                   # 244, 1.5 min
    python3 benchmarks/p2w.py --budget 250  (until 243/243 scored)
    python3 tools/p2w-bench/rank.py

`corpus-convert.py --force -j 4` is the fast route and it is worth knowing: **244 documents in 1.5
minutes**, against the ~15 minutes a serial `p2w.py --force` takes. Four full corpus builds fit in
one slot with it.

The arm's default `LINE_MODE` is `atleast`, so this is not a scoped change — **153 of 244
`document.xml` bodies differ from HEAD's** (compared entry by entry, not by file hash). The finding
that landed the band-gap arm measured 5 of 244 for that arm; this one is 31 times wider.

## 2. The measurement

```
rank.py: STATE.json engine cb833d054+a257f9b2b7, verdict
         'REGRESSION: 19 document(s) worse than baseline'
rank.py: do not commit - the table got worse and the gate will refuse it.
```

The ten worst, LibreOffice share@5, HEAD -> arm:

```
script-devanagari-heavy-08            1.69 -> 47.62
script-kannada-05                     8.47 -> 50.81
script-telugu-03                      3.67 -> 42.70
script-bengali-02                     2.84 -> 40.34
gst-invoice-horizontal-rules-only     0.38 -> 30.40
script-malayalam-06                   5.29 -> 34.38
600_reviewed_invoice_with_annotations 8.22 -> 34.96
71_invoice_space_aligned_no_rules    11.19 -> 37.76
legal-lineno-table-04                 0.00 -> 19.89
two-tables-stacked-with-no-gap        2.80 -> 22.54
```

**This is the same population the unguarded arm was refused on.** `script-devanagari-heavy-08
1.69 -> 47.62` is the identical number the descriptor-guarded arm produced, so replacing the PDF
descriptor with a per-family table of the reader's line height — the exact fix the 13 Dec finding
asked for — **did not move a single Indic document's ink**. The family constant is not the defect.

## 3. Where the ink actually goes

Rendered both `.docx` in the same LibreOffice and compared every text line's y, on
`script-devanagari-heavy-08` (Noto Serif Devanagari, `sz=22`):

```
                HEAD     arm     delta
line 1         58.20   51.50    -6.70
line 2         93.70   86.70    -7.00
line 3        145.50  138.80    -6.70
line 4        176.90  169.90    -7.00
...
last ink      631.40  624.70    -6.70
```

**The advance per line is identical in both — every delta is the same 6.7 pt, so the offset is one
per page and it does NOT accumulate.** That is the whole defect: the arm places the page 6.7 pt high
and leaves the pitch alone.

Cause, measured. Under `lineRule="atLeast"` LibreOffice puts the baseline the face's **descent**
above the bottom of the declared box, where `exact` puts it at the bottom. So a box of `pitch`
advances by `pitch` in both forms but its text sits `D` higher, `D = 0.4 x` the face's natural line
box. For this face the natural box is 1.552 em (probe: 16.30 pt at 10.5 pt, and the atLeast floor is
flat at 16.3-16.4 pt for every `w:line` from 9 to 15 pt), so `D = 0.4 x 1.555 x 11 pt = 6.84 pt`
against the 6.70 pt measured. Sweeping the page-first lead on the real document put the match at
134 twips:

```
lead   first line y     last ink y     HEAD
   0        51.50          624.70      58.20 / 631.40
 269        65.00          638.10
 406        71.80          645.00
```

## 4. The patch's own page-first correction never fires

The patch does have a lead for the page's first paragraph:

```java
int leadTw = pageFirst ? Math.round((1f - LINE_BASE) * pitchTw) : 0;   // 0.2 x pitch
```

Two defects, both proved, both in the patch:

1. **`pageFirst` is false for every paragraph it applies to.** In the flow path the flag is
   `ctx.newPage`, and `ctx.newPage = false` is executed *before* the `spacing(...)` call that reads
   it, 77 lines above. Measured: **0 of the 153 documents the arm touches emitted a non-zero lead on
   their first paragraph.** The branch is dead code, which is why the correction that would have
   saved the Indic pages never ran.
2. **The formula is the wrong quantity.** `(1 - LINE_BASE) * pitch` is a fraction of the *pitch*
   (0.2 x 67.15 pt = 13.4 pt here); the quantity that has to be given back is a fraction of the
   *face's natural box* (6.70 pt). Measured on the sweep above: 269 twips overshoots by 6.8 pt.

This run fixed both — captured `newPage` into a local before the reset, and replaced the lead with
`ATLEAST_DESCENT_EM (0.4) x naturalEm(face) x size` — rebuilt, reconverted and re-scored. The result
was **19 worse, not 20**: `76_devanagari_table` came off the list and `script-devanagari-heavy-08`
stayed at 47.62. The lead still did not fire on that document, because its first paragraph is written
by the other flow path (`DocxWriter.java:6522`), which reads `ctx.newPage` after a different reset.
**The two fixes are correct, they build, and they are saved as
`FINDINGS/patches/atleast-reader-face-guard-LEAD-FIXED-13DEC-relay.patch` (228 lines, applies
cleanly to `a8562a56b`, builds with `build-engine.sh`). They are not in the tree because with them
the arm is still a 19-document ink regression. The arm needs a working page-first signal on every
flow path before it can be measured again.**

## 5. What this closes and what it does not

**Closed.** `atLeast` as a page-wide default cannot be LO-neutral: the construct trades a per-line
height for a per-page baseline offset, and the offset is the face's descent, which is large exactly
for the Indic faces where the pitch is large. Six arms have now been refused on this leg. The
reader-face guard was the last idea that the family constant was wrong; it is not — the probe
confirms 1.552 em for Noto Serif Devanagari against the table's 1.555.

**Not closed.** The 6 Google clears the arm produces are real and were measured through Drive by the
previous slot (363_warranty_card, 59_landscape_mixed_portrait, bus-timetable,
price-list-2col-dense-right-aligned, price-list-right-aligned-amounts, script-devanagari-heavy-08 —
2 -> 1 or 3 -> 2, 13 unchanged, 0 worse). They are not worth 19 documents of LibreOffice ink, and
`regress.py --check` refuses the trade. Google is primary, but a refusal is a defect and a page of
ink walked 6.7 pt off its line is a worse one.

## 6. The next attempt on this class

Do not rebuild the family table and do not re-apply this patch. The one thing that would make the
construct usable is a page-first signal that is true on **both** flow paths
(`DocxWriter.java:5595` and `:6522`), with the lead `0.4 x naturalEm(face) x size` twips. That is a
20-line change and it is unmeasured; it is the first thing to measure, on `script-devanagari-heavy-08`
alone, before any corpus build:

    render the arm's .docx and HEAD's, diff every line's y; the first line must land within 0.5 pt

If the offset does not go to zero on that document, the construct cannot be made LO-neutral and the
class needs a different lever — the row/cell content box, not the flow line box.

## 7. Numbers this run took, for the record

```
engine at start and end           a8562a56bb5e7cb3
corpus                            244 converted, 243 scored, 1 exempt
arm bodies differing from HEAD    153 of 244
rank.py verdict on the arm         REGRESSION, 19 documents worse
worst single document             script-devanagari-heavy-08 1.69 -> 47.62
Google refusals, unchanged        16
LibreOffice refusals, unchanged   7
committed                         this write-up and one ATTEMPTS.json row
```
