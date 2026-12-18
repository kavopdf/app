# THE CARRIER AND THE PITCH ARE BOTH REFUTED AS THE LEVER ON THE FOUR REFUSALS — THREE ARMS, EACH MEASURED THROUGH DRIVE

18 Dec 2026, :50 relay. Stage A. Google refused **4 of 244**, LibreOffice refused **0 of 244**
(`gverify.py --report`). The only legal row is `[page-count]`, and this run took it three times.
Nothing landed. Everything below is a Drive page count, not an impression.

    gverify.py --report | head -4
      243 verified | 13 pass every check offered | 226 fail at least one | 4 refused (page count)
      refused (page count), both gates: google 4 of 243, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 11, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 11, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 11, source 10
        Google refused: eq-matrix-05                             renders 2, source 1

## The base this run measured first, because the store's number is not the same thing as this pod's

The four `.docx` the tree's own engine emitted were published as release assets and counted through
`gpage.py`, one Drive round trip each:

| document | source | this pod, HEAD `1961659919132442` |
|:--|--:|--:|
| 041122-Account_Opening_Form | 9 | **11** |
| Account_Opening_Form_Fillable_filled | 9 | **11** |
| Prakashan_Print_Fidelity_Handbook | 10 | **11** |
| eq-matrix-05 | 1 | **2** |

That is the store's number to the page. The measurement is reproducible, so every arm below is
comparable to it and to the store. Tags: `headbase-18dec-relay2` / suffix `headbase2`.

## Arm 1 — `sz=2` on the two other page-anchored drawing emitters. WORSE ON THREE. Reverted.

`shapeRun()` was given `sz=2` on its drawing run yesterday (7b38fcc0f, 12 -> 11 on the 041122 pair).
The same rule applied to the two remaining `<w:r><w:drawing>` emitters — `anchoredPicture()` at
`:4999` and the shape emitter at `:8501` — takes every anchored run in the corpus to a 1 pt line box:
2653/2656 runs on the 041122 pair, 502 on Prakashan, 36 on eq-matrix, 0 bare runs left anywhere.

| document | HEAD | arm 1 |
|:--|--:|--:|
| 041122-Account_Opening_Form | 11 | **12** |
| Account_Opening_Form_Fillable_filled | 11 | **12** |
| Prakashan_Print_Fidelity_Handbook | 11 | **13** |
| eq-matrix-05 | 2 | 2 |

Tag `sz2anchor-18dec-relay` / suffix `sz2anchor`. **The `sz=2` rule does not generalise.** It is
right on `shapeRun()` and wrong on these two, and the direction of the error is the opposite of the
one the carrier theory predicts: a smaller line box on a carrier paragraph makes Google lay MORE
sheets, not fewer. Two independent arms now show it (this one, and arm 3 below, which shrinks the
same paragraphs' `w:before`).

## Arm 2 — a commissioned agent's pitch fold, flow AND cells. Clears eq-matrix and wrecks the forms.

A sub-agent, in its own sandbox, folded up to 150 tw of each line's `w:before` gap into `w:line`
(invariant for any reader that honours `lineRule="exact"`, so LibreOffice cannot move) in two
variants. Its own numbers, its own tags (`p2w-eqfix-18dec-agent-1028d6` / `-122493`):

| document | HEAD | flow+cell | cells only |
|:--|--:|--:|--:|
| eq-matrix-05 | 2 | **1** | 2 |
| 041122-Account_Opening_Form | 11 | **15** | **15** |
| Account_Opening_Form_Fillable_filled | 11 | **15** | **15** |
| Prakashan_Print_Fidelity_Handbook | 11 | **12** | **12** |

The two halves have opposite jobs: **the cell fold is what clears `eq-matrix-05` and the cell fold
is what costs the three forms four sheets each.** It reported no LibreOffice measurement and did not
revert its tree, which is why its numbers are quoted here as a measurement and not as an attempt.

## Arm 3 — the flow-only fold, which was the arm arm 2 left untested. Clears nothing. Reverted.

`spacing()` gained an `inCell` flag; cells pass `true` and are never folded, flow lines fold up to
150 tw. LibreOffice cannot move (the advance `before + line` is written unchanged), so only Google
is quoted:

| document | HEAD | arm 3 |
|:--|--:|--:|
| 041122-Account_Opening_Form | 11 | **12** |
| Account_Opening_Form_Fillable_filled | 11 | **12** |
| Prakashan_Print_Fidelity_Handbook | 11 | 11 |
| eq-matrix-05 | 2 | 2 |

Tag `flowfold-18dec-relay` / suffix `flowfold150`. It clears nothing and costs two documents a
sheet. Combined with arm 2 it says the clearing half is the CELL, not the flow — and the cell half is
the half that breaks the forms.

## What the three arms together establish

1. **`eq-matrix-05` 2 -> 1 has been reached twice today and both times by touching table cells, not
   carriers and not flow lines.** A `[page-count]` arm that means to clear it must be scoped to
   cells.
2. **The same cell change costs the three multi-sheet forms four sheets each.** So no flat cell dose
   lands. What is left is a cell dose scoped to something the forms and eq-matrix differ in — the
   forms' rows are 17.3 pt pitch bands, eq-matrix's are matrices of tiny cells. A dose that is a
   *fraction of its own row pitch* rather than a flat 150 tw is the untested remainder, and arm 2's
   cell-only variant is the control it must be measured against.
3. **Shrinking a carrier paragraph's line box does not help, and hurts.** Two arms moved it in the
   same direction (run size down, `w:before` down) and both added sheets. Any further arm on the
   carrier theory must first explain that, because the theory predicts the opposite sign.
4. The `sz=2` rule is now **scoped**: it is measured good on `shapeRun()` and measured bad on
   `anchoredPicture()` and `anchorShape()`. Do not extend it again without a fresh Drive count.

## What this run did to the tree

Nothing. `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` is at HEAD, the corpus is
re-converted on `1961659919132442`, `regress.py --check` PASS, `regress-txt-gate.sh` PASS.
Attempts 167 and 168 are recorded in `ATTEMPTS.json` as `reverted` with these numbers.
