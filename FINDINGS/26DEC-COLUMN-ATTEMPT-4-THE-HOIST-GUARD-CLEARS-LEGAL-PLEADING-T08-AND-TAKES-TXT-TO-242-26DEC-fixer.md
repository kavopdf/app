# defect-group-big:column, attempt 4/10 — THE HOIST GUARD: a paragraph the model parked at the
# end of the page is hoisted only when its own top is strictly above its predecessor's

26 Dec 2026, 17:20 UTC fixer slot. Engine before: `658d89848a3cca19`. Engine after: txt
`c172fffea1d7accf` / tree `05cd904280b00261` (scope.py: **scope txt** — the change is confined to
`TxtWriter.java`, so no `.docx` byte can move).

## The change

`app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, `hoistLastPara()` (line ~738), three lines
added after the run of `Para`s that ends at the parked paragraph:

```java
float prevTop = ((PdfToWord.Para) blocks.get(last - 1)).top;
if (!Float.isNaN(prevTop) && prevTop > 0f && top >= prevTop) return blocks;
```

The hoist exists for a paragraph the model appended LAST because it could not place it — 305's
letter-spaced seal ring (top 270.9, appended after a footer at 781.9). A page can also simply END
with its last drawn paragraph, and legal-pleading-us-02's notary block is one: the rule at 412,
"Notary Public, State of Illinois" at 436. Hoisting that above every numbered line of the page
inverts the block. The guard fires the hoist only where the model's order and the drawn order
actually disagree.

## Why this was the lever (it is new for this row)

Attempts 1-3 on this row were all in `PdfToWord.mergeRaisedFragments` — the shared model, so every
one of them moved `.docx` bytes and lost Google checks (attempt 1: 22 moved, 7 lost, 2 clean
documents unclean; attempt 3: the predicate fired on 0 of 244). The .txt writer is a separate class
(`TxtWriter.write(result,out)` is called from `PdfToWord.writeTxt`), so a `.txt`-only lever cannot
regress the primary renderer at all. `FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md`
found no untried lever for this row because it looked only at engine levers recorded for the .docx
path; a subagent (`TxtWriter-only t08 lever`) re-read the t08 failure from the .txt itself and found
this one.

## Measured, before and after, whole corpus

    legal-pleading-us-02   t08_line_order  source=18 txt=17 FAIL  ->  8/12 applicable, 8 passed PASS

    restamp_txt.py --report    244 scored | 1 newly clean | 0 newly failing | 243 unchanged
    .txt clean                 241 of 244 (98.8%)  ->  242 of 244 (99.2%), 2 failing
    .txt files that changed    6 of 244  (14_stamp_chars_positioned_td, admit-card, delivery-challan,
                               legal-pleading-us-02, property-tax-receipt, table-with-rotated-header)
    .docx body hashes          unchanged on 242 of 244; the 2 that differ (041122-Account_Opening_Form,
                               Account_Opening_Form_Fillable_filled) are the known nondeterministic
                               pair and `scope.py` proves this change cannot touch them
    txt gate (regress-txt-gate.sh)  GATE PASS — IMPROVED 2: legal-pleading-us-02 t08 fail -> pass,
                               400_comic_page_speech_bubbles rows 14 -> 15; no document worse
    regress.py --check         PASS — "nothing got worse in the .txt only, and the table matches
                               this engine"
    google / libreoffice       untouched (scope txt): Google clean 28 of 244, LO clean 75 of 244,
                               refusals 0 of 244 both gates

Committed `45f4cc867`, pushed. ATTEMPTS.json: `defect-group-big:column` 3/10 -> 4/10, outcome
**kept**.

## What this does NOT do

The snapshot still owes `defect-group-big:column` — the row is a group row and its own Google checks
(`60_text_column_right_edge` 55 of 244, `62_table_columns` 5 of 244) still fail, so the row stays
open in `snapshot.py` (7 still open). This attempt closes nothing on the snapshot; it moves the
`.txt` product, which is the third line of the goal, from 241 to 242 of 244.

## Next

The two .txt documents still failing: `Prakashan_Print_Fidelity_Handbook` (t01_word_accuracy +
t12_word_invention, the encoding row — its attempt 3 dropRetellings cleared t12 but lost a Google
check on 13_text_colours) and `eq-inline-01` (t01_word_accuracy; a subagent read this run found the
fault is in `PdfToWord` (two dropped page-1 source lines, the claim loop at :5771-5782 / the skip at
:5867), owned by the chars-missing group which is at 10/10 — not a `.txt`-only lever).

The same guard shape is worth checking against `pageOrderByColumn`'s other reorder paths before any
further .txt arm is built.
