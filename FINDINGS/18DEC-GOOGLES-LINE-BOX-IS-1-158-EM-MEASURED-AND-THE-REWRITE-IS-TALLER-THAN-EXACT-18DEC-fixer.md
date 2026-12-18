# 18 Dec — what Google Docs actually charges for one paragraph, measured, and why every charge arm makes the refusal worse

**Fixer run, slot 07:54 IST (18 Dec).** Stage A: Google refused 4 of 244, LibreOffice refused 0 of 244
at claim (`gverify.py --report`). This run measured the one quantity the whole page-count class has been
reasoning about without measuring, and then used it in an arm. The arm was refuted on the Google leg. The
measurement stands on its own and is the part worth keeping.

---

## 1. The measurement: Google's line box is 1.158 em of the RUN SIZE, and there is no floor

Nothing in `FINDINGS/` measures this directly. The dose probes (80 tw / 100 tw, `17DEC-THE-75-TWIP-…`)
reproduce the page COUNT, which many charges can do, so they cannot identify the charge. This run built
three documents whose only content is N identical paragraphs, and read Google's own layout out of its own
PDF export.

Method: one paragraph per line, `w:before` and `w:line` set explicitly, `w:lineRule="exact"`, A4, zero
margins. Upload → `GOOGLEDRIVE_COPY_FILE_ADVANCED` as `google-apps.document` → export PDF → PyMuPDF reads
the y of the first and the last `X`. Advance per paragraph = (Δy + pages·841.89)/(N−1). Tool:
`tools/p2w-bench/pgfloor.py`.

| probe | N | run `w:sz` | declared before+line | advance Google lays | Google's box | engine's `googleLineExcessTw` |
|:--|--:|--:|--:|--:|--:|--:|
| `pgfloorA_sz2_n300` | 300 | 1 pt (`sz=2`) | 0.05 pt | **2.587 pt** | **2.537 pt** | 3.95 pt (79 tw) |
| `pgfloorB_sz21_n100` | 100 | 10.5 pt (`sz=21`) | 0.05 pt | **12.163 pt** | **12.113 pt** | 11.74 pt (235 tw) |
| `pgfloorC_sz2_b159_n300` | 300 | 1 pt, before=159 tw | 8.05 pt | **10.535 pt** | 2.535 pt | — |

Two laws, both exact on the numbers:

* **the box is `1.158 × size`, with no floor** — 2.587/1 = 2.587, 12.163/10.5 = 1.158, and the two agree to
  three decimals;
* **`w:before` adds to it and is not replaced by it** — 7.95 + 2.535 = 10.485 against 10.535 measured.

The engine's model (`googleLineExcessTw`, `DocxWriter.java:6486`) is `max(4, size·1.18) − hairline`. Against
the measurement it is wrong in both directions, and the errors are large in one of them:

* below 3.4 pt the hard **4 pt floor** binds: for a `sz=2` run the engine charges **79 tw** where Google
  charges **51 tw** — a **55 % over-charge**;
* for body text the hairline subtraction eats the difference: at 10.5 pt the engine charges **235 tw** where
  Google charges **242 tw** — a 3 % **under-charge**.

So "the model undercounts Google by 2.5×" is **not** a charge-model error. The charge model is close. The
2.5× is real, and section 2 is where it lives.

---

## 2. Where the 2.5× actually is: paragraphs the model charges nothing for

`eq-matrix-05`, built on the tree engine (`d68eac4fcd2fedff`), 57 top-level paragraphs. Its own ledger:

    BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836

Instrumenting the two charge sites (`-Dp2w.dbgCharge`) prints **20 charge events totalling 4 560 tw** —
exactly the ledger's `extra`. But the emitted document has **57 top-level paragraphs**, and their signature
count is decisive:

| signature of the top-level paragraph | count |
|:--|--:|
| `<w:ind w:firstLine="0"/>` **+ `<w:drawing>`** | **35** |
| `<w:ind w:firstLine="0"/>` + `w:jc` | 7 |
| `<w:ind w:firstLine="0"/>` | 6 |
| `<w:tabs>` + `<w:ind w:firstLine="0"/>` | 6 |
| `w:pStyle` + `<w:drawing>` | 1 |
| none of the above | 2 |

**35 of the 57 are the wrapper paragraph `anchorShape` emits for an anchored text box** — before=0,
`line="1" exact`, a `sz=2` paragraph mark, and **nothing added to `ctx.googleExtraTw`**. `flowFromBox` ran
only **30** times on this document, so the 35 wrappers are the bulk of what the model never sees.

Google lays them anyway, and at the **size of the text inside the frame**, not at the `sz=2` mark. Checked
against Google's own export of the same bytes: page 1's text runs from y = 83.37 to 841.2 pt and page 2's
from 89.41 to 394.67 pt — **1 063 pt of laid text** — where the model's `written + extra` is
`8447 + 4560 = 13 007 tw = 650 pt`. 35 wrappers × 1.158 × 10.5 pt = 426 pt is the missing quantity.

This is why arm A98 (18 Dec, `googleExtraTw += googleLineExcessTw(1f)` at the `anchorShape` emitter) moved
the ledger `79 → 4 977` — **63 × 79** — and still left the page 528 tw over: it charged the wrapper the
line box of the **paragraph mark** (1 pt) instead of the line box of the **text the box carries** (10.5 pt).
It under-dosed itself by 3×.

---

## 3. The arm this produced, and its refutation on the Google leg

**Attempt 147.** In `anchorShape`, charge `googleLineExcessTw(<the box's own text size>)` for the wrapper
it emits, the size read out of the frame's own runs (`anchorTextSizePt(inner)`), so no caller changes.

Ledger, measured after the build:

| document | `extra` before | `extra` after | written+extra+pinned vs budget |
|:--|--:|--:|:--|
| `eq-matrix-05` | 4 560 | **12 445** | 24 796 vs 16 836 |
| `041122` page 9 | 79 | **4 977** | 17 385 vs 16 841 |
| `Prakashan` page 1 | 0 | **1 860** | 20 058 vs 16 836 |

Google, four Drive round trips on the built `.docx` (upload → copy as a Google Doc → export PDF → delete):

| document | source | Google HEAD | Google arm 147 | |
|:--|--:|--:|--:|:--|
| `041122-Account_Opening_Form` | 9 | 12 | **14** | worse |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **14** | worse |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **19** | worse |
| `eq-matrix-05` | 1 | 2 | **2** | unchanged |

**No refusal cleared and three documents got worse.** Reverted; engine restored to HEAD.

---

## 4. Why, and it is the reason 146 arms have failed

The arm did what every charge arm does: it pushed the page over its budget, and a page over its budget is
rewritten in the **auto construct**. On these documents the auto construct is **taller than the exact one**.
The engine says so itself, on `041122` page 2 and page 4:

    AUTOPAGE exact=16778 google=20649 budget=16836 auto=26760
    AUTOPAGE exact=16807 google=21152 budget=16836 auto=27223

`auto` is 6 000–9 000 tw **above** `google`, not below it. So the rewrite does not compress the page — it
inflates it. A page that was one sheet over becomes three. That is measured above as `Prakashan` 12 → 19.

**The consequence for the whole class:** any arm whose only effect is to raise `googleExtraTw` cannot clear
a refusal while the rewrite it triggers lengthens the page. That is the mechanism behind the 182-document
cost of the `autoBox` arm (`18DEC-THE-AUTOBOX-ADVANCE-ARM-CLEARS-EQ-MATRIX-AND-COSTS-182-DOCUMENTS`), and it
is why `17DEC-THE-UNCHARGED-TAIL`'s three-change plan cannot work as written: change 1 raises the charge,
and changes 2 and 3 make more pages take the construct that raises them.

**What must be true for an arm to work on this class**, stated so the next run can test it instead of
guessing: the construct a refused page is rewritten into must be **shorter** than the exact construct for
that page. `auto=26760` against `exact=16778` says the current one is 60 % taller. Until a page-lengthening
construct is replaced by a page-shortening one, every charge arm is a net loss.

---

## 5. Two things measured this run that are not arms

* **The corpus is not short of table height.** 244 documents carry 311 tables and 2 444 rows, and **all
  2 444 rows carry a `w:trHeight`** — so `spacingTw`'s assumption ("the row already carries its height as
  its own `w:trHeight`", `DocxWriter.java:715-718`) is true for every row in the corpus, not false. Checked
  because the alternative was a large, general defect; it is not one.
* **The fit test is not a usable scope for a construct.** With `-Dp2w.debugBudget=1` over all 244 documents
  (606 pages), **227 pages in 187 documents** are over `written + extra + pinned`. Only 4 documents are
  refused. So "act on the pages the model says are over" is not a narrow scope — it is 77 % of the corpus,
  which is the same blast radius that made the `autoBox` arm cost 182 documents.

---

## 6. Reproduce

    bash tools/p2w-bench/build-engine.sh
    # the probes
    python3 tools/p2w-bench/pgfloor.py keys.json     # needs one `upload` call per file, s3keys in keys.json
    # the charge census on a document
    java -cp out:... -Dp2w.debugBudget=1 -Dp2w.dbgCharge=1 ConvertOne <doc>.pdf /tmp/out
    # the corpus-wide over-budget count
    java -cp out:... -Dp2w.debugBudget=1 ConvertAll /scratch/work/p2w/corpus /tmp/bud 2>&1 | grep BUDGET

---

## 7. Three arms, one table: the engine is already at the best of the four configurations measured

All four numbers below are the same four documents, the same route (upload → copy as a Google Doc →
export PDF → delete), the same day.

| build | what changed | `041122` | `Fillable` | `Prakashan` | `eq-matrix-05` |
|:--|:--|--:|--:|--:|--:|
| **HEAD** | — | **12** | **12** | **12** | **2** |
| 147 | charge the anchored-box wrapper at the size of its text (extra 4 560 → 12 445) | 14 | 14 | 19 | 2 |
| 148 | charge corrected to the measured box, 1.158 em, no 4 pt floor (extra 4 560 → 4 483) | 14 | 14 | 19 | 2 |
| 149 | the auto rewrite switched off entirely (`-Dp2w.noauto`) | 19 | 19 | 19 | 2 |

Source page counts are 9 / 9 / 10 / 1. **HEAD is the best of the four and both directions away from it are
worse.** Two facts follow, and both close a family of arms:

* **The charge is not the lever, in either direction.** Raising it and lowering it by the same measured
  amount give the identical 14/14/19/2, because what actually moves is *which* pages take the auto
  rewrite, and every set other than HEAD's is worse. `eq-matrix-05`'s `word/document.xml` is byte-identical
  between HEAD and 148 (`f8180b4ed88dd850`), so its 2 pages are untouched by the charge at all.
* **The rewrite is load-bearing.** Turning it off costs every multi-sheet form seven sheets: 12 → 19. This
  is `17DEC-THE-REWRITE-IS-LOAD-BEARING-ON-THE-FORM-DOCS` confirmed from the other side, and it means the
  construct may be improved but may not be removed.

**What is left, stated as a test rather than a hope:** the only quantity that can still move a Google page
count is the **number and height of the line boxes the page lays**. `eq-matrix-05` page 1 draws 40 line
bottoms at a 13.4 pt median gap and page 2 another 38, so the document carries 78 lines where an 841.89 pt
sheet holds 62 — the surplus sheet is 16 lines of matrix fragments, and the same-baseline fragment merge is
the only named arm that removes lines without moving a box.
