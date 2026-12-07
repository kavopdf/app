# Three patches measured and refused, and what the patch inventory actually contains

07 Dec 2026 · fixer · engine `fcd536d1c5423b13` (HEAD, unchanged) · **nothing landed**

This run was told to work the patch inventory first. It measured three of the six patches in the tree
that still carry a live claim. All three were built and scored against HEAD; all three were reverted.
The numbers are here so the next run does not pay for them again.

## What the inventory is

210 `*.patch` files outside `.git`. 56 still apply to HEAD. A hunk-by-hunk audit against the live
source classified them: **6 with a live claim, 55 already refuted in writing, 130 stale (pre-image no
longer matches), 19 that apply but carry no measurement at all.** The inventory is not a queue.

The audit's first pick, `patches/whole-row-charge-paid-below-baseline-05dec.patch`, was rejected
without a build: its own sibling finding
`FINDINGS/18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md` records both arms built and measured in
Google - one document fixed, one broken. **A patch file's own header is not its verdict; read the
finding beside it.**

## 1. `TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2` - the .txt gate passes, the .docx leg refuses

`FINDINGS/TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch` had already passed the
`.txt` gate on 244 documents (1 improved, 0 worse). The missing half was the `.docx`.

Built, converted 244, content-hashed (zip entries, not bytes - the zip clock makes raw bytes useless):
**3 of 244 moved** - `script-malayalam-06`, `script-tamil-01`, `script-telugu-03`.

| document | before | after | |
|:--|--:|--:|:--|
| `script-malayalam-06` | 6.54 | 5.34 | better |
| `script-telugu-03` | - | - | unchanged |
| `script-tamil-01` | 4.04 | **5.24** | **worse +1.20** |

`script-tamil-01` is the document the patch was aimed at. A `.txt` gate PASS does not license a
`.docx` change; the two legs are independent and only one of them was measured.

## 2. `29NOV-PA-FIT-RESERVE` - fixes a Google page count, destroys the same page in LibreOffice

The best-evidenced patch in the tree: measured through Drive on 29 Nov, two `00_page_count` refusals
become verdicts, both confirmed in Google and both invisible in LibreOffice.

Built. Content hash: **7 of 244 moved** - `041122-Account_Opening_Form`, `350_question_paper`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
`itr-computation-with-slab-table`, `newsletter-3col-header-footer`, `table-inside-two-column-page`.
Screened all seven:

| document | before | after | |
|:--|--:|--:|:--|
| `350_question_paper` | 0.11 | **83.51** | **worse +83.40** |
| `itr-computation-with-slab-table` | 38.48 | **46.64** | **worse +8.16** |
| the other five | - | - | unchanged |

`350_question_paper` is one of the two documents the patch exists to fix. The reserve now reaches the
squeeze, and squeezing a page LibreOffice was laying correctly costs 83 points. The patch is not
wrong about the page; it is unguarded about the cost. A version that pays the reserve only where the
flow model overran AND the squeeze does not move the laid baseline is a new piece of work, not this
patch.

## 3. `47-margins-cell-border-inset` - correct, and unmeasurable here

The only patch in the tree whose defect is a real page-space number: every digit on `404_sudoku_grid`
sits 2.1 pt right of where the page drew it, because the writer adds its own border rule on top of
the cell's own inset and a renderer charges both.

Built. The patch **fires**: emitted `w:ind w:left` goes 318 -> 278 twips on all 30 digits, exactly the
2 pt border. The LibreOffice share5 for that document does not move by a single point.

That is the finding, and it is not about this patch. **LibreOffice does not double-charge the border
inset, so the proxy is blind to the construct.** The change is unverifiable with the instrument this
slot has; it needs a Drive measurement (`gverify.py` + the p2w verify folder) before it can be judged,
not another LibreOffice pass.

## The shape all three share

Two of the three help the document they were designed for and hurt the same document through a
different check. That is not three pieces of bad luck; it is what a per-document calibration applied
corpus-wide looks like, and it is the conclusion the previous run reached independently from
`0001-rung-only-when-it-moves`. The next patch in this family should be judged by whether it can be
made conditional on the document it is right for, not by whether it is right.

The third says the opposite thing about the instrument: a whole family of surviving patches targets
constructs LibreOffice cannot see. Until a Google measurement is cheap enough to run inside a slot,
that family cannot be closed by any amount of patch-writing.
