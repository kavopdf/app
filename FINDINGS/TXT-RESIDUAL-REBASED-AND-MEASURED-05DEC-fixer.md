# D2 residual: the patch rebases in ONE file and measures +137 rows, 0 rows lost — and the GATE, not the patch, is what stops it

**05 Dec, fixer run.** Attempt 1 on D2 (`residual ~1,210 split rows`).
Engine before: `ebbffd9f8191d9ca` (HEAD) · after: `8a4821be4bbb253d` (patched).

## What the conflict actually was

`FINDINGS/TXT-RESIDUAL-FIX.patch` touches two files.

| file | applies to HEAD? | carries behaviour? |
|:--|:--|:--|
| `app/src/main/java/com/kavopdf/app/engine/PdfToWord.java` | **YES** — both hunks, offset +18, no fuzz | **yes** — the whole fix |
| `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` | no — hunk at old line 104 conflicts | **no** — `-Dp2w.txttrace` tracing, default off |

So the "conflicts" note in the brief was half true: the behaviour half lands untouched, the
conflicting half is instrumentation that HEAD's new page loop (`Floats`, `held`, `flushHeld`,
`appendTable(..., pushed)`) made stale. Dropping it changes no output.

Landable form, verified on HEAD `9e5ed0c5`:

    git apply --include='*PdfToWord.java' FINDINGS/TXT-RESIDUAL-FIX.patch

Rebased and re-emitted as `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch` (99 lines, applies and
reverse-applies cleanly).

## Measurement — full corpus, both trees converted by pod-prep.sh, same ruler

Ruler: `tools/p2w-bench/txt-rows.py` for rows, `txt-gate/gate_metrics.py` (which imports
`verify_txt.compare()` itself) for t02/t13/t08/pushed. 243 documents comparable, 0 errors.

| quantity | HEAD | patched | delta |
|:--|--:|--:|--:|
| rows intact | 7,565 / 8,672 (87.2%) | **7,702 / 8,672 (88.8%)** | **+137 (+1.6 pts)** |
| documents with EVERY row intact | 131 | **139** | **+8** |
| t02_position | 218 pass / 25 abstain | 218 pass / 25 abstain | 0 |
| t13_amount_columns | 69 / 173 / **1 fail** | 69 / 173 / **1 fail** | 0 (same document) |
| t08_line_order | 222 / 20 / **1 fail** | 220 / 23 / **0 fail** | **−1 fail** |
| cells pushed right | 1,367 | 1,387 | **+20** |
| pushed beyond t02 tolerance | 127 | 127 | 0 |

Documents whose rows changed — **11, all positive, none negative**:

    legal-pleading-us-01                     9 -> 56  (+47)
    legal-indian-court-03                   48 -> 72  (+24)
    legal-pleading-us-02                    28 -> 50  (+22)
    bank-statement-horizontal-rules-only    19 -> 38  (+19)
    041122-Account_Opening_Form            433 -> 440  (+7)
    Account_Opening_Form_Fillable_filled   439 -> 446  (+7)
    legal-lineno-table-04                   26 -> 32   (+6)
    eq-mixed-06                             17 -> 19   (+2)
    04_stamp_180deg_upside_down             23 -> 24   (+1)
    343_air_waybill                         14 -> 15   (+1)
    bus-timetable-station-left-times-right  38 -> 39   (+1)

This confirms the finding's own attribution: the defect is the COLUMN RULER, not the assembler's
scope. A pleading line number is now on the same line as its text
(`        1   SUPERIOR COURT OF THE STATE OF CALIFORNIA`, was two lines), which is the row-per-line
spec, not a cosmetic shift. `legal-pleading-us-01` goes 104 -> 57 lines for 56 rows.

## Why it did not land: the txt gate charges the fix as a regression

`txt-gate/gate_compare.py` against the same tree at HEAD: **GATE: FAIL, 7 documents "regressed"**.
Every one of the seven is the same single shape:

    [t08] population 44 -> 0 (fewer partners can be judged); verdict pass -> abstain

t08 counts *adjacent source lines that both arrived*. When a row joins, the source's two lines
become one .txt line and the pair no longer exists to be judged. So **the population shrink is the
fix's own signature**, and the gate reads a smaller measured surface as damage. Net on t08 across
the corpus the change removes a FAIL and adds three abstains: 222/20/1 -> 220/23/0.

That is a gate-specification question, not a writer defect: a row-joining change can never pass a
leg whose denominator is the number of separate lines. It is written up here rather than worked
around, because shrinking a denominator is exactly what the gate exists to catch and it must not be
silenced by the change it is judging.

Cost that IS real and should be named: **+20 pushed cells** (1,367 -> 1,387), none of them beyond
t02's own tolerance (127 either way). The four pleadings pay it because a line number now shares a
line with a long right-aligned text cell.

## The gate that actually blocks the repo — and it is not this patch

`python3 tools/p2w-bench/regress.py --check` on HEAD **without** this patch:

    ENGINE CHANGED (docx): table measured on 80af8cbfd6c3df35, the tree is 8a4821be4bbb253d
    ENGINE CHANGED (txt):  table measured on 6d0837dafa7d83c0, the tree is 0039fdc7cde0c56d
    txt : 1 REGRESSION(S)  price-list-2col-dense-right-aligned  new failing: t13_amount_columns
    REFUSED.

Both lines are true at HEAD, before any fixer change: the last landed commit moved the engine and
the ranking tables were never restamped for it. `price-list` t13 fails on HEAD too — measured
directly, `gate_metrics` on HEAD's own .txt: `t13 {source 4, txt 1, verdict fail}` — so it is the
known Stage 3 `[regression-txt]` row, not a new fault.

Consequence, and it is the reason four `[unlanded-finding]` rows have stayed unlanded: **no commit
of any kind can pass the hook until `score-slice.py` finishes (0 of 243 scored on this engine,
~43 min), `rank.py` runs and `regress.py --stamp --only docx` is re-taken.** That is the first
thing the next run should do, ahead of any attempt.

## What attempt 2 must not repeat

Do not re-derive the patch — it is rebased and byte-verified. Do not re-run the before/after — the
numbers above are on the full corpus with both trees converted. Attempt 2 attacks the **gate's t08
denominator**: either give the gate a population floor that a row-joining change is allowed to move
(`t08` already has the abstain state and uses it), or measure the same t08 partners on the row
level rather than the line level. Then land.
