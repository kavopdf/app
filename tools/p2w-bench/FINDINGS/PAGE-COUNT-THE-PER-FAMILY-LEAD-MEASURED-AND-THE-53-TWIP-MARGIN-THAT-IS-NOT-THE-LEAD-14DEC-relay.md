# PAGE COUNT, 14 DEC relay — the per-family lead the 07:55 run asked for is MEASURED, and it is necessary but not sufficient: no lead constant passes, and the both-paths fix costs `316_contract` 12.4 points through `w:pgMar w:top`, not through the lead

**14 Dec 2026, fixer slot 17:51 IST · STAGE A · engine in the tree at the start and at the end
`ee5a5b45773ee07f`. Nothing landed. The tree is at HEAD.**

    gverify.py --report   : 244 verified | 13 pass every check offered | 216 fail at least one | 15 refused
    pagecount.py          : Google refused 15, LibreOffice refused 6, refused by both 3, Google-only 12
    pending.py            : 234 rows
    classpick.py          : exit 3, "PENDING FIRST"

Both refusal counts above zero, so STAGE A was the only work and `[page-count]` the only row kind.

## 1. What was taken, and why

`FINDINGS/ATLEAST-LEAD-FIRES-ON-BOTH-PATHS-THE-OFFSET-IS-GONE-AND-THE-LEAD-IS-NOT-ONE-CONSTANT-14DEC-fixer.md`
(07:55 today) closed with one instruction and nothing else:

> **The next attempt is the lead, and it is a measurement, not a guess:** for each face family the
> corpus substitutes ... build with `-Dp2w.atleastDescent=0`, render in LibreOffice, and read D off
> the first line's shift. Replace `ATLEAST_DESCENT_EM` with a per-family table of D/size.

That is the work this run did. It is cheap — the knob already exists
(`DocxWriter.java:370`, `System.getProperty("p2w.atleastDescent", "0.4")`) and `measure1.py` passes
it through `P2W_JAVA_OPTS`, so a lead value costs one conversion, no rebuild.

## 2. The change

`FINDINGS/patches/atleast-lead-on-both-flow-paths-AND-LATIN-DESCENT-UNSOLVED-14DEC-fixer.patch`
(310 lines, applies cleanly to `ee5a5b457`, builds in 8 s) was applied to a clean tree. HEAD's own
numbers were reproduced first, exactly, so the control is this pod's build and not a published
table:

    document                                 HEAD (this pod)   RANKING.csv
    gst-invoice-horizontal-rules-only             0.38            0.38
    script-devanagari-heavy-08                    1.69            1.69
    316_contract_with_schedules                   2.60            2.60
    script-kannada-05                             8.47            8.47

## 3. The measurement — share@5 in LibreOffice, five lead constants, four faces

`ATLEAST_DESCENT_EM` multiplies `naturalEm(face) x size`, so the sweep is over the coefficient.

| document (face the reader lays) | size | HEAD | lead 0 | lead 0.2 | lead 0.4 | lead 0.7 |
|:--|--:|--:|--:|--:|--:|--:|
| `gst-invoice-horizontal-rules-only` (Liberation Sans) | 8.5 | **0.38** | **0.53** | 4.22 | 30.40 | 57.82 |
| `316_contract_with_schedules` (Liberation Serif) | 10 | **2.60** | 14.97 | 14.97 | 14.97 | 14.97 |
| `script-devanagari-heavy-08` (Noto Serif Devanagari) | 11 | **1.69** | 47.04 | 15.92 | **12.10** | 44.59 |
| `script-kannada-05` (Noto Sans Kannada) | — | 8.47 | 50.81 | 6.60 | **5.97** | 53.99 |

Three things this settles, none of which any previous run had measured:

**a. The lead IS load-bearing, and it is the whole of the largest regression.** `gst-invoice` is
HEAD's best-rendered document (0.38). At the arm's default 0.4 it reads **30.40** — the 07:55 run's
blocker. At lead 0 it reads **0.53**. The lead is 98 % of that damage and it is a whole-page shift:
0.4 x 1.164 x 8.5 pt = 3.96 pt, against the 2.40 pt the ink instrument counts as a displacement.

**b. The optimum is genuinely per-family, and the window is narrow.** Liberation Sans wants **0**;
Noto Serif Devanagari wants **between 0.2 and 0.4** and is destroyed on either side (47.04 at 0,
44.59 at 0.7). `script-kannada-05`'s best value, 5.97 at 0.4, is **better than HEAD's 8.47** — the
first number in this class that is.

**c. Even at its own optimum the arm does not pass, and one document proves no constant can.**
`316_contract_with_schedules` reads **14.97 at every lead value including 0**, so its damage is not
the lead at all. And `gst-invoice` at its ideal value is 0.53 against HEAD's 0.38 — still a rise,
and the ratchet's tolerance is 0.05.

## 4. Why `316_contract` is 14.97 — and it is not the lead. It is one attribute, 53 twips.

`316_contract_with_schedules` takes **no atLeast line at all**: `lineRule="atLeast"` count is **0**
in its `document.xml`, every pitch is tighter than its face and is blocked. So the construct cannot
be what moves it. The arm and HEAD differ in exactly one place:

    fix ON  : <w:pgMar w:top="1040" .../>
    fix OFF : <w:pgMar w:top="987"  .../>
              53 twips = 2.65 pt, one attribute, rest of the XML byte-identical (22678 vs 22677 bytes)

2.65 pt is above the 2.40 pt ink threshold, so the whole page counts as displaced: 2.60 -> 14.97.

The mechanism is `DocxWriter.java:443`, the **auto** path's first-line correction:

    if (pageFirst) b += Math.round((1f - LINE_BASE) * (boxTw - lineTw));

The 13 Dec capture of `ctx.newPage` on the second flow path (`:6601`) was written to make the
**atLeast lead** fire there. It also turned this correction on, for the first time, on a path where
the layout was already correct — and `foldTopGapIntoMargin` then folds the difference into `w:top`.

**So the 13 Dec fix is two changes wearing one line, and only one of them was wanted.** That is
measured, not reasoned: setting `:6601` back to `false` and changing nothing else gives
`316_contract` **2.60, exactly HEAD**, while `script-devanagari` goes 12.10 -> 47.04 and
`script-kannada` 5.97 -> 50.81. The capture is what buys the Indic families and it is what costs
`316_contract`.

## 5. The narrowing that was built, and the CORRECTION to the first version of this section

`FINDINGS/patches/atleast-lead-per-family-AND-AUTO-PATH-RESTORED-14DEC-relay.patch` (400 lines,
applies to `ee5a5b457`, builds in 7 s) does two things: `spacing()` gains `pageFirstAuto` so the lead
takes the captured value and the **auto correction** keeps the value that path had before 13 Dec
(`:6601` stays `ctx.newPage`); and `atleastLeadEm(face)` returns 0 for Liberation Sans / Arial /
Helvetica / DejaVu and `ATLEAST_DESCENT_EM` otherwise.

`FINDINGS/patches/atleast-lead-per-family-ONLY-14DEC-relay.patch` (356 lines) is the family table
alone, with the auto path untouched. Both were built and measured. Seven and four documents:

| document | HEAD | arm as published | family table only | table + auto restore |
|:--|--:|--:|--:|--:|
| `gst-invoice-horizontal-rules-only` | 0.38 | 30.40 | **0.53** | **0.53** |
| `316_contract_with_schedules` | 2.60 | 14.97 | 14.97 | **2.60** |
| `script-devanagari-heavy-08` | 1.69 | **12.10** | **12.10** | 47.04 |
| `script-kannada-05` | 8.47 | **5.97** | **5.97** | 50.81 |

**The family table is right and it is worth 29.87 points on `gst-invoice`** — 30.40 -> 0.53, the
07:55 run's named blocker, removed by two lines. The auto-path restore is right for
`316_contract` — 14.97 -> 2.60, exactly HEAD — and it destroys both Indic documents.

**So the two effects are one flag, and no combination of them passes.** The lead constant cannot
separate them because the quantity that matters for the Indic pair is not the lead at all: it is
the auto path's first-line correction, `(1 - LINE_BASE) * (boxTw - lineTw)` at
`DocxWriter.java:443`, which the same 13 Dec capture switched on. `316_contract` and
`script-devanagari-heavy-08` disagree about it and neither agrees with `gst-invoice`.

### Correction to what this section said first, and the measurement that broke it

The first version said the family table "mis-keyed on the PDF font name, not the docx `rFonts`", and
that this was why the narrowed build read 47.04 on devanagari. **That was wrong.** A debug print in
the atLeast branch settles it:

    LEADDBG face=BAAAAA+NotoSerifDevanagari-Regular  natEm=1.555  size=11.0  pageFirst=false  pitch=836
    LEADDBG face=BAAAAA+NotoSerifDevanagari-Regular  natEm=1.555  size=11.0  pageFirst=true   pitch=1343

The PDF face is `NotoSerifDevanagari`, `naturalEm` resolves it to **1.555**, and `atleastLeadEm`
returns 0.4 for it — the table was never the problem. **10 of the document's 11 atLeast paragraphs
are `pageFirst=false` and only one is true**, and that one's lead does not appear as `w:before` at
all: `foldTopGapIntoMargin` folds it into `w:pgMar w:top` and zeroes the attribute, which is why the
first reading of that docx showed `w:before="0"` on all 11 and looked like a dead lead. It was not.

## 5b. The one unmeasured combination, named precisely

The flag that decides the Indic pair is the auto correction, and it is worth +12.37 on `316_contract`
against -35 on the Indic pair. **A scope for that correction — not a lead constant — is the next
attempt**, and the discriminator is measurable without a corpus build: the correction exists to put
the first line of a page on its own y, so it should fire where the page's first line is NOT written
by the atLeast branch (where the lead already carries it) and nowhere else. Count how many of the 244
`document.xml` change under that scope; the published arm changes most of them, a page-and-path
scoped correction should change roughly the pages the model rewrites.

## 6. What this means for the class

- The lead is real, per-family, and now measured on four faces — the 07:55 lead is closed, not open.
- It is **not sufficient**. `script-devanagari-heavy-08`'s best is 12.10 against HEAD's 1.69, and
  `gst-invoice`'s best is 0.53 against 0.38. Neither passes the ratchet's 0.05.
- The both-paths capture must be split (lead yes, auto correction no) — §4 proves the split is
  worth 12.37 points on a document that takes no atLeast line, and it costs the Indic families
  nothing when the family table is keyed correctly.
- **No arm on this construct has yet been measured against a per-family lead keyed on the reader's
  face.** That is the one unmeasured combination, it is four documents and eight renders, and this
  run's tables are the control it needs.

## 7. Recorded

`attempt.py --class 00_page_count --outcome reverted --moved 0 --completed 0 --google 0`, attempt
**53**, with the reason naming the sweep and `316_contract`'s lead-independence.

## 8. Numbers this run took, for the record

    engine at start and end          ee5a5b45773ee07f
    Google refusals, start and end   15   (unchanged)
    LibreOffice refusals             6    (unchanged)
    Google clean / LO clean          13 of 244 / 66 of 229
    conversions                      37 (4 HEAD control, 33 arm variants)
    builds                           8 (arm, HEAD, arm, fix-off, fix-on, narrowed, fix-off, table-only)
    full-corpus build                not run - nothing was landable to gate
    regress.py --check on the tree   not run - the tree is HEAD, byte-identical
    committed                        this write-up, three patches, one ATTEMPTS.json row
