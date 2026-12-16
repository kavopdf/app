# 16 DEC (fixer) — THE ADVANCE-BOX ARM IS A TRADE, NOT A FIX: MEASURED ON ALL 244 IN GOOGLE IT CLEARS 4 AND BREAKS 4

**Stage:** A (Google refused 9, LibreOffice refused 0 at the start of this run).
**Engine in the tree:** `19282927258e6ed6`. **Nothing below is an estimate** — every page count was
printed by the tool named beside it.

---

## 0. The question this answers

`FINDINGS/THE-AUTO-CONSTRUCT-WITH-THE-READERS-OWN-ADVANCE-CLEARS-SIX-GOOGLE-REFUSALS-15DEC-fixer.md`
committed the scoped auto construct **gated and OFF**, and left this as the next run's job:

> "Re-measure Google on every one-sheet document that is currently NOT refused (the ~170 this run
> did not render) — that is the only remaining evidence gap, and the direction of the construct
> (a shorter laid line) makes a new refusal unlikely but does not prove it absent."
> "**What would overturn this:** a one-sheet document that gains a Google page under the construct."

That measurement is now taken, on all 244, and it overturns the arm. **The direction is not one
way.** Four one-sheet documents that are page-count-clean at HEAD gain a page under the construct.

## 1. What was built

    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single"

`corpus-slice.py`, whole corpus, engine fingerprint `a450ed76b59ad22a` (the flags are part of the
engine hash — `corpus-convert.py:engine_sources()`). **210 of 244** `word/document.xml` changed;
**34 identical**, and the three multi-sheet form documents (`041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`) are among the
identical ones — the scope rule works exactly as the 15 Dec run designed it.

## 2. How Google was measured on all 244, and why the number is attributable

`gpage-local.py` needs one platform `upload` call per file, which is 244 round trips. The scalable
path is the one `gpage.py` was written for: publish the arm as a release, and let the tool upload
each document to Drive **from the release URL** under a name nobody else is using.

    gh release create p2w-adv16dec-fixer ...
    gh release upload p2w-adv16dec-fixer /scratch/work/p2w/out/*.docx     # 244 assets
    gpage.py --tag p2w-adv16dec-fixer --suffix a1 --stems-from <chunk> --json <out>

Cross-checked: the release path and the `gpage-local.py` path return the **same** page counts on
`300_prescription_rx` (1), `eq-matrix-05` (1), `330_cad_drawing_sheet` (2). The arm bytes are
proved to be the measured bytes: the release asset's `word/document.xml` sha256 differs from the
HEAD build on every document cited below.

## 3. The result — all 244, source pages vs arm Google pages

| document | src | HEAD Google | arm Google | verdict |
|---|---:|---:|---:|---|
| 300_prescription_rx | 1 | 2 | **1** | CLEARED |
| eq-matrix-05 | 1 | 2 | **1** | CLEARED |
| price-list-right-aligned-amounts | 1 | 2 | **1** | CLEARED |
| script-devanagari-heavy-08 | 1 | 2 | **1** | CLEARED |
| 330_cad_drawing_sheet | 1 | 2 | 2 | unchanged |
| itr-computation-with-slab-table | 1 | 2 | 2 | unchanged |
| 041122-Account_Opening_Form | 9 | 12 | 12 | unchanged (byte-identical, out of scope) |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 12 | unchanged (byte-identical, out of scope) |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | 12 | unchanged (byte-identical, out of scope) |
| **07_stamp_over_table** | 1 | 1 | **2** | **NEW REFUSAL** |
| **360_restaurant_menu** | 1 | 1 | **2** | **NEW REFUSAL** |
| **40_devanagari_shaping_font** | 1 | 1 | **2** | **NEW REFUSAL** |
| **newsletter-3col-header-footer** | 1 | 1 | **2** | **NEW REFUSAL** |

**Google refused 9 → 9.** Four cleared, four broken. No document is better off net, and four
documents that a user could open today would open at the wrong page count.

The four new refusals were re-measured on a **second, independent Drive name** (`--suffix b2`) to
rule out a stale-name artifact: `07_stamp_over_table` 2, `newsletter-3col-header-footer` 2,
`300_prescription_rx` 1 — the same answers.

## 4. Why — the mechanism, and it is structural

The 15 Dec finding's claim was "before + w:line/20 is the pitch the page drew, for every font size".
That is true of a reader that implements `lineRule`, and it is **not** what Google does. Google
ignores `w:line` under `auto` and advances by its own line box, `r * size`. The construct cancels
only when `r * size == 240 twips` — about **10.4 pt** text. At every other size the paragraph moves,
and it can move **looser**, because the arm subtracts a fixed 240 twips from `w:before` whatever the
face actually advances.

That is why the arm is not one-directional, and why scoping it to one-sheet sources cannot rescue
it: the scope removes the multi-page amplification, not the per-line error.

## 5. What it costs to be wrong about this, and what was done about it

The engine was **not** changed: the arm was built by property, the tree still writes HEAD bytes, and
after the measurement the corpus was rebuilt at HEAD and verified — **0 of 244** `.docx` differ from
the pre-arm snapshot, `regress.py --check` **PASS** on the full corpus, `google-safe` PASS.
Attempt recorded as **#86** on `00_page_count`, outcome `reverted`, `moved 4`, `google 0`.

**Do not rebuild this arm.** The next arm for the six one-sheet refusals must change what Google
lays, not what the reader is asked to lay: either a per-paragraph size guard that fires only where
Google's advance is measurably equal to the declared box, or the reader-side merge named in
`16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md`.

## 6. The instrument this run added, which outlives the arm

A full-corpus Google page-count measurement of any build is now **one release plus a resumable
driver**: publish the build's 244 `.docx` as release assets, then run `gpage.py --stems-from` in
chunks (about 50 documents per 250 s call at `--jobs 5`). The evidence gap that killed this arm
existed for a day only because nobody had a way to render 244 documents without 244 `upload` calls.
There is one now.

## 7. The other two one-sheet refusals, with their measured ink

`330_cad_drawing_sheet` and `itr-computation-with-slab-table` stay at 2 under the arm, and
`gpage-local.py` printed their last-page ink bottom: **75.1 pt** and **74.1 pt**. A second sheet
whose last ink is 75 pt from the top is a sheet holding roughly one line. That is the shape the
"empty surplus sheet" arm was described as, and these two are its measured candidates.
