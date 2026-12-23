# 24 DEC — `script-telugu-03` `t12_word_invention` 1: THE .txt IS RIGHT AND THE SOURCE CENSUS IS ONE CHARACTER SHORT

Measured this run, on the engine in the tree (`f909929be1cbc03c`), not read from a note.
**Attempt 1 on `defect-group-big:encoding` was made, measured and REVERTED this run** (recorded in
`ATTEMPTS.json`): the change and its measurement are at the end of this file.

    python3 tools/p2w-bench/verify_txt.py /scratch/work/p2w/corpus/script-telugu-03.pdf \
        /scratch/work/p2w/out/script-telugu-03.txt

    script-telugu-03.txt                     9/12 applicable, 8 passed, 3 abstained  FAIL
        t12_word_invention         source=1028       txt=1

This is the ONLY `.txt` document failing on `t12_word_invention` alone: the live store
`tools/p2w-bench/txt/RANKING-TXT.csv` reads 244 scored, 240 clean, 4 failing —
`Prakashan_Print_Fidelity_Handbook` (t01/t03/t07/t12), `eq-inline-01` (t01),
`legal-pleading-us-02` (t08), `script-telugu-03` (t12). Measured with
`verify_txt.compare()` over all 244 `.txt` in `/scratch/work/p2w/out` this run: the same four.

## What the surplus is

    source census 1028 chars   .txt 1187 chars
    surplus  Counter({'ల': 1})      missing  Counter({'ా': 5, 'ూ': 5})   (the doubled vowel marks, already deduped)

The word is `పిల్లల` ("children"). The `.docx` carries `పిల్లల` too
(`word/document.xml`, one run: `… తల్లిదండ్రులు పిల్లల చదువుపై …`), so the engine and the writer agree.
The source census reads `పిల్ల` — five characters where the page says six.

## The page says `పిల్లల`: the /ActualText declaration

The content stream of page 1, at the glyph between `పిల` and `ల`:

    /Span<</ActualText<FEFF0C4D0C32>>> BDC
    1 0 0 1 266.8 520.689 Tm  /F1 11 Tf <51> Tj
    EMC
    1 0 0 1 267.5 520.689 Tm  /F1 11 Tf [<1B05>-7<63>…] TJ

* glyph `0x51` has **no /ToUnicode entry** in the font's CMap (the CMap maps `1B -> 0C32`, and
  `0C32` has exactly one code, `1B`), so its text is the `/ActualText` `U+0C4D U+0C32` = `్ల`;
* the next text object begins with `1B` = `ల`;
* so the drawn, declared text is `పిల` + `్ల` + `ల` = **`పిల్లల`** — the `.txt`'s word.

A crop of that line at 6× (`fitz` clip 195–400 × 308–328) renders `పిల్లల`, not `పిల్ల`.

## The census loses it: PyMuPDF's substitution, not verify_txt's dedupe

`page.get_text()` and `page.get_text("rawdict")` both drop one `ల` at that point. Measured on the
same page:

    get_texttrace()   span 89 '…పిల'  |  span 90 'Q' at x 266.8, bbox width 0  |  span 91 'ల చదువుపై…'
                      span 91's 'ల' is glyph id 40, bbox 267.5–275.3 (a REAL advance)

    rawdict           'ప' 259.7 · 'ి' 259.7 · 'ల' 259.7 · '్' 267.5 · 'ల' 267.5(bbox width 0) · ' ' 275.3
                      — one 'ల' where the trace has two glyphs

`get_text()` length 1028 and `glyph_truth()` length 1028 are the same string: the loss is upstream of
`verify_txt`'s dedupe rules (rules 1–3 in `glyph_truth` read `_recs` built from rawdict and could not
have removed a character that get_text already lacks). `dup_chars` for this page is
`{'ూ': 5, 'ా': 5, 'త': 1, 'క': 1, 'న': 1}` — no `ల`.

So `t12_word_invention` is charging the writer for a character the page's own `/ActualText` declares
and the renderer draws. The `.txt` is the more faithful side, exactly the shape the 23 Dec
control-code budget (comment at `verify_txt.py:2886`) was written for.

## Why no patch was landed this run

A correction in `glyph_truth` would have to restore the character from the declaration. Every
window rule tried on the page fails on one of the two shapes the same document carries:

| declaration | glyphs it covers | rawdict chars at those origins |
|---|---|---|
| `0C4D0C32` (`్ల`) at x 266.8 | `0x51` only | `్` and `ల` at 267.5 — the second `ల` is span 91's REAL glyph, not the declaration's |
| `0C320C4D0C320C3F` (`ల్లి`) at x 203.8 | `0x5C` and `0x51` | `ల` 203.8, `్` 211.9, `ల` 211.1, `ి` 211.1 — the full declaration |

A window wide enough to accept the second case accepts the first as already complete, and a window
narrow enough to see the first case missing a character breaks the second. The character and origin
are identical in both, and the rawdict cannot say which glyph a `ల` belongs to — only the trace can
(span 91's `ల` has gid 40 and a real advance; the substituted one has width 0). The honest fix is to
build the census from the trace with `/ActualText` applied to unmapped glyphs, not to patch a window
onto the declaration page. That is a rewrite of `glyph_truth`'s input, not a one-line rule, and it
moves the census of every document with a `/ActualText` span (988 declarations corpus-wide), so it
needs its own run and a full-corpus `txt_gate` measurement.

**What the next run should do**: build the census from `get_texttrace()` + the content stream's
`/ActualText` (a glyph with no /ToUnicode entry whose origin sits at a declaration's `Tm` x takes the
declared text), and diff the 244 `.txt` verdicts before/after. Target: 240 -> 241 clean, zero new
failures. Nothing was changed this run, so `regress.py --check` is unchanged (PASS).

## ATTEMPT 1 — the /ActualText substitution rule, measured and reverted

**The change** (`verify_txt.py`, reverted): a new `_actualtext_at(pg)` reads the page's
`/ActualText` declarations keyed by the `Tm` x, and `glyph_truth`'s span walk — when a span's text is
not in the declaration page (`idx < 0`) — takes that declaration's text instead of skipping the span,
advancing the cursor past whatever the declaration page already holds of it.

**Measured, all 244 `.txt`**, `verify_txt.compare()` on the same `.txt` files in
`/scratch/work/p2w/out`:

| | HEAD | with the change |
|---|---|---|
| `.txt` clean | **240** of 244 | 240 of 244 |
| failing | Prakashan, eq-inline-01, legal-pleading-us-02, script-telugu-03 | the same four |
| script-telugu-03 census | 1028 chars, `పిల్ల` | **1037 chars, `పిల్లూడా`** |
| t12 on script-telugu-03 | 1 invented | **1 invented** |

**Why it failed**: 51 of the page's 57 spans miss the declaration for reasons that have nothing to do
with `/ActualText` (out-of-order spans, a span split across two text objects), and the `Tm` x key maps
many of them to the wrong declaration — e.g. the span `'పుస్తకాలు మరియు స'` at x 229.2 picked up the
declaration `'\u200c'`. The census grew by 9 characters and mangled the word instead of restoring it.
The x key is not an identity: two different spans and one declaration share an x on this page.

**Reverted**: `git checkout -- tools/p2w-bench/verify_txt.py`, corpus re-measured at 240 clean / 4
failing, `regress.py --check` PASS. The row keeps 9 of its 10 attempts.

**What the next attempt must not do**: key the declaration by x. Build the census from
`get_texttrace()` (which holds the real glyph, gid 40, with its advance) plus the content stream's
`/ActualText` applied in *content order* to the glyphs inside each `BDC … EMC`, and diff the 244
verdicts before/after.
