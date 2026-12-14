# THE FLOW-ONLY AUTO LINE BOX IS NOT FREE ON THE LIBREOFFICE LEG: 41 DOCUMENTS WORSE ON THE FULL CORPUS

**14 Dec 2026, fixer slot 13:52 IST. Stage A (Google refused 15, LibreOffice refused 6), so
`[page-count]` is the only row kind. Engine in the tree `ee5a5b45773ee07f`, arm built as
`0628dec3da072d6a`.**

This run took the arm the 12 Dec finding asked for - "single-sheet sources, flow lines only" - built
it, converted 244 of 244 and scored 243 of 243 against the committed clean-HEAD table. **It is
refuted on the LibreOffice leg, and the reason is a face property the construct cannot know.**

---

## 1. The arm, exactly

    private static boolean ONE_SHEET_AUTO = false;                              // set in documentXml()
    ONE_SHEET_AUTO = result != null && result.pages.size() == 1;
    private static boolean autoFlowLines() { return LINE_MODE != 0 || ONE_SHEET_AUTO; }
    private static boolean autoCellBoxes() { return LINE_MODE == 2; }           // UNCHANGED

That is `PATCHES/12DEC-ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-COSTS-300-IN-LO.patch` with the one
token the 12 Dec finding named (`|| ONE_SHEET_AUTO` dropped from `autoCellBoxes()`), applied on top
of HEAD. Verified emitted: `eq-matrix-05.docx` carries 20 `lineRule="auto"` paragraphs and 184
`lineRule="exact"` (HEAD: 0 and 204), so the construct reaches the flow and not the cells.

## 2. What it measured, full corpus

    corpus-slice.py           244 of 244 converted, stamp engine 0628dec3da072d6a
    score-slice.py --until-done 243 of 243 scored
    rank.py                   "the table got worse and the gate will refuse it"

Against `benchmarks/RANKING.csv` at HEAD - which the 14 Dec 08:18 run established is a clean-HEAD
control (a clean build of HEAD reproduces it byte-identically on all 243 rows):

```
compared 243   WORSE 41   better 56   unchanged 146
```

The worst, in share@5px:

| document | HEAD | arm | |
|---|---:|---:|---|
| `script-devanagari-heavy-08` | 1.69 | **93.31** | +91.62 |
| `script-bengali-02` | 2.84 | **88.91** | +86.07 |
| `newsletter-3col-header-footer` | 6.31 | **89.77** | +83.46 |
| `script-mixed-indian-07` | 6.39 | **79.31** | +72.92 |
| `script-kannada-05` | 8.47 | **75.49** | +67.02 |
| `script-telugu-03` | 3.67 | **65.27** | +61.60 |
| `script-malayalam-06` | 5.29 | **60.32** | +55.03 |
| `76_devanagari_table` | 12.47 | **63.28** | +50.81 |
| `46_chart_coloured_labels_body_text` | 7.30 | 44.19 | +36.89 |
| `66_two_col_footnotes_bottom` | 2.92 | 36.35 | +33.43 |
| `gst-invoice-horizontal-rules-only` | 0.38 | 30.84 | +30.46 |
| `eq-inline-01` | 6.16 | 36.62 | +30.46 |

The largest improvements were real and large (`newspaper-2col-fullwidth-headline` 89.20 -> 16.00,
`312_affidavit_stamp_paper` 64.13 -> 1.99, `boq-horizontal-rules-only` 49.69 -> 0.26), which is
what makes the trade look attractive until the 41 are read.

## 3. Why - and why no constant in this file can fix it

The construct writes `before' = before + line - AUTO_LINE_EM*size` and `w:line="240"
w:lineRule="auto"`, i.e. ONE line. LibreOffice then lays

    before' + r_LO*size   =   (before + line) + (r_LO - AUTO_LINE_EM)*size

so the page's drawn pitch is reproduced **only where `r_LO`, the substitute face's own line height,
equals `AUTO_LINE_EM` (1.15)**. `r_LO` is a property of the face LibreOffice picks, and it is large
for complex scripts - which is exactly the order of the table above: Devanagari, Bengali, Kannada,
Telugu, Malayalam at the top, plain Latin documents far down it, and a well-fitting Latin document
(`gst-invoice-horizontal-rules-only`, 0.38) wrecked by +30.46.

Three measurements confirm the attribution rather than the code reading:

1. **The construct, not the guard.** An isolated agent measured five variants on this same document
   set: HEAD 23.87, construct alone (via `-Dp2w.lineRule=autoflow` on unmodified HEAD) 30.52, the
   full arm 30.24, construct-only-with-HEAD's-floor 30.52, floor-only 30.24. The construct carries
   the whole effect; the floor change recovers 0.28.
2. **`-Dp2w.autoEm=1.18` changes nothing.** Measured on `eq-matrix-05`: 30.52 at 1.15, 30.33 at
   1.18. A constant cannot track a per-face ratio - moving it toward one family moves it away from
   the others, which is the same refutation the 12 Dec `1.18 vs 1.28` probe produced on Google.
3. **And the constant is not a fix for the Indic families either - measured 14 Dec on
   `script-devanagari-heavy-08`, five constants, same document, same pod:**

   ```
   HEAD (no construct)     1.69
   autoEm 1.15            93.31   median drift 38.40 pt, max 142.08
   autoEm 1.30            67.05   median  7.68
   autoEm 1.45            24.60   median  2.40   <- best of the five
   autoEm 1.60            63.88   median  4.32
   autoEm 1.75            95.27   median 55.20
   ```

   The curve is not monotone: it bottoms out near 1.45 and rises again as the box over-compensates
   and lines collide. The best constant any run can pick still leaves this document at **24.60
   against HEAD's 1.69** - fifteen times worse - so a per-face ratio table is not the fix either.
   The reason is that a Devanagari line box is not one number: the face's ascent/descent and the
   shaping of each line both move it, and `AUTO_LINE_EM` is a single scalar applied to every line of
   every document.
4. **The 12 Dec "flow-only costs LO nothing" was measured on 23 documents.** Every one of those 23
   is in this 244, and the claim holds on 22 of them. The corpus is where it fails: 41 documents,
   not 1.

## 4. What this closes, and what it leaves

* **The one-sheet flow-only arm is closed.** Do not rebuild it, and do not read the 12 Dec finding's
  "costs LibreOffice nothing" as a corpus-wide fact - it was a 23-document result.
* **The page-scoped route is not closed by this**, but it is not opened either: `ctx.autoPage`
  already rewrites the one page the engine's model says overflows, and the 13 Dec measurement of
  that route (`FINDINGS/THE-ABANDON-TEST-COMPARES-TWO-DIFFERENTLY-BIASED-SUMS-13DEC-fixer.md`) is
  that it clears the condition and costs the LibreOffice leg on the document it fires on. A
  page-scoped construct that is free on the LO leg needs the FACE's own line height per line, which
  the engine does not have and cannot approximate with one scalar: measured above, the best of five
  constants leaves the worst document fifteen times worse than HEAD. The construct itself is the
  thing that has to change, not its constant.
* **The 15 Google refusals stand.** Google was NOT measured on this arm - the LibreOffice leg
  refused it before the Drive round trips, and a Google number taken on a build that fails the
  first gate would be a number nobody can use.

## 5. A second defect found and fixed in the same run

`round.py --heartbeat` could not push its beacon, so this run beat every 25 minutes and none of the
beats reached origin. Measured on this slot, same ref, same minute:

```
git push -q origin HEAD:refs/heads/beacon-fixer                     -> ! [rejected] (fetch first)
git push -q --force-with-lease origin HEAD:refs/heads/beacon-fixer  -> ! [rejected] (stale info)
git fetch -q origin refs/heads/beacon-fixer:refs/remotes/origin/beacon-fixer
git push -q --force-with-lease origin HEAD:refs/heads/beacon-fixer  -> forced update, pushed
```

The two slots alternate, so the other slot's beacon commit is always on the remote branch and never
in this clone; `--force-with-lease` cannot lease against a ref that was never fetched. `_push_beacon`
now fetches the beacon ref before the forced push. Verified in this run: the next `--heartbeat`
printed `beacon pushed to refs/heads/beacon-fixer` where every earlier beat printed `push failed`.
This is the mechanism behind `FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md`:
a run that is working, cannot prove it, and gets reaped.
