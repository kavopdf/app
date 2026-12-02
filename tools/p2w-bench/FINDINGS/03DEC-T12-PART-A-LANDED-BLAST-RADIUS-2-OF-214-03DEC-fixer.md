# t12 part (A) landed: the blast radius is 2 of 214, proven on this pod, and neither document becomes clean

**03 Dec 2026, fixer slot 03:17.** Base engine at HEAD `295973af` (.docx `e2e92d44fae74de4`,
.txt `6c932780c45671c4`). Claimed at 03:17, released at the end of the slot.

## What landed

`03DEC-T12-PART-A-ONLY-PdfToWord-glyph-claiming.patch`, applied clean to HEAD (8 hunks, one file),
committed as `4c3b3795`. The attempt is recorded as **kept, 2 of 214 moved** (attempt 26).

## 1. The gate, measured on this pod

    build-engine.sh                       36 s
    corpus-convert.py --force -j 6        1.3 min, 214/214 on e2e92d44fae74de4
    restamp_txt.py --run                  214 scored in 46 s
    score-slice.py  x5 + p2w.py           213/213 scored
    rank.py                               213 rows, published
    regress.py --check                    PASS - both formats, google-safe clean

`regress.py --check` refuses until BOTH legs are stamped: `--stamp --only docx` and
`--stamp --only txt` are two separate calls. The txt stamp in the tree was still on `e0388ef4`,
and the gate named it — an unmeasured engine, not a regression.

## 2. The .txt result, and the claim it corrects

`restamp_txt.py --run --report`:

    214 scored | 2 documents newly clean, 0 newly failing, 212 unchanged
      041122-Account_Opening_Form              no longer fails t12_word_invention
      Account_Opening_Form_Fillable_filled     no longer fails t12_word_invention

That report's phrase "newly clean" means **newly clean of that check**. The 01:11 finding read it as
"`.txt` would be 214 of 214 clean" and that is wrong. After `restamp_txt.py --apply` the published
table reads:

    211 of 214 clean (98.6%) | 3 failing
      041122-Account_Opening_Form            2 failing  t06_encoding, t09_page_furniture
      Account_Opening_Form_Fillable_filled   2 failing  t06_encoding, t09_page_furniture
      Prakashan_Print_Fidelity_Handbook      4 failing  t01, t03, t07, t12

So part (A) buys **one check on each of two documents**, not two clean documents. The `.txt` half of
the goal is still 211 of 214 and the three open documents are the same three.

**The instrument gap this exposed:** `restamp_txt.py --run` scores, `--apply` publishes. Running only
`--run` leaves `txt/RANKING-TXT.csv` and `STATE-TXT.json` stale, and `regress.py --stamp --only txt`
will happily stamp the new engine fingerprint onto the stale table. The 01:11 finding's recipe omits
`--apply`. Anyone following it earns a txt stamp from a table that does not describe the engine.

## 3. The blast radius, measured independently here

The 01:11 finding claimed 2 of 214 for A-only. Re-derived on this pod, from scratch:

    patched engine  e2e92d44fae74de4  -> sha256 of word/document.xml for all 214
    control engine  2d7332b40254490c  (git checkout HEAD~2 -- PdfToWord.java, rebuilt, reconverted)

    differ: 2 of 214
      041122-Account_Opening_Form
      Account_Opening_Form_Fillable_filled

And the patched engine reproduces itself: reconverting all 214 a second time matched **214 of 214**
byte-for-byte on `word/document.xml`. The engine is deterministic and the change touches two documents.

## 4. The Google leg: measured, and it cannot have moved

Both changed documents were put through Google (upload -> copy as a Google Doc -> export PDF ->
`gverify.py --collect`). Both are **page-count refused**, and that is not new:

| document | this run, e2e92d44 | 29 Nov, f4ce54f2 | 26 Nov, a4d8fca4 |
|:--|:--|:--|:--|
| 041122-Account_Opening_Form | 11 pages, want 9 | 11, want 9 | — |
| Account_Opening_Form_Fillable_filled | 11 pages, want 9 | — | 11, want 9 |

The extra pages carry the same counts every time (p10 579 words / 45 drawings / 9 images,
p11 125 / ~142 / ~680). The page-count refusal is a pre-existing `00_page_count` defect, identical
before and after this change.

Combine that with §3: the only two documents whose `.docx` moved are exactly the two Google refuses to
score, and the refusal is unchanged. **No Google document can have moved by this commit.** The gate's
`google-leg : BLIND` line is still true as a statement about the store — there is no Google result newer
than the `.java` — but for this change the blind spot is empty.

## 5. What is next, and it is not another t12 patch

Part (B) (`ruledFound`/`ruledEarly` hand-off) is the half that buys `Prakashan` and it costs
`323_credit_card_statement` 0.09 -> 1.05 share@5. Do not land it. The question worth one document
first: can the hand-off skip a page whose only rule is horizontal? `323`'s promoted table has
`w:top single` and every other border `nil`, which is the shape of the three
`*-horizontal-rules-only` controls that stayed byte-identical.

`18_displacement` is PARKED (189 attempts without converging) and the class file still lists it first.
The next run should not take it on the strength of the 48.3 leverage figure alone: that figure was
computed before the park, and 200 attempts have since refuted every construct tried.

## Evidence kept

`/scratch/work/xml-patched.json`, `xml-head.json` (214 rows each) — pod-local, not committed.
`benchmarks/gverify/{041122-Account_Opening_Form,Account_Opening_Form_Fillable_filled}.json` — the two
Google results, committed.
