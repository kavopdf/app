# The glyph-claiming patch is verified on the .txt: t12 fixed on 3 of 3, and part (B) does not touch the row-pass population

**02 Dec 2026, fixer slot 12:16, measured by the fixer itself.** Engine at HEAD `e0388ef4306576d8` (patched
build differs). Patch `02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming.patch`, applied clean.

## Why this run did not just trust the 12:12 finding

The 12:12 run left the patch measured on three documents and explicitly unmeasured across the corpus, and
named one risk: change (B) hands `findTables` results to `rowTables`, which suppresses row-pass lines on any
page where the ruled grid overlaps them. An independent review (Agent A, `02DEC-t12A-GLYPH-CLAIM-INDEPENDENT-REVIEW-1257-agentA.md`)
read the code and named a watch list of ten currently-clean documents plus a control group. Both claims were
testable in minutes, so both were tested before any corpus pass.

## Method: two engines, two output directories, one instrument

The patch was stashed, the engine rebuilt (37 s), and 16 target documents converted; the patch was restored,
the engine rebuilt (39 s), and the same 16 converted again. Every `.txt` was then scored with the real
instrument (`verify_txt.compare`), old file against new file, same source PDF.

The 16 = the three `t12_word_invention` failures + Agent A's ten named watch-list documents + the three
`*-horizontal-rules-only` controls (which have no vertical rules, so `findTables` must return empty there).

## Result

| document | t12 before | t12 after | chars | rest of the checks |
|---|---|---|---|---|
| `041122-Account_Opening_Form` | FAIL | **PASS** | 270545 → 270019 (−526) | 7/10 → 8/10, t06 t09 remain |
| `Account_Opening_Form_Fillable_filled` | FAIL | **PASS** | 270633 → 270107 (−526) | 7/10 → 8/10, t06 t09 remain |
| `Prakashan_Print_Fidelity_Handbook` | FAIL | **PASS** | 67605 → 66974 (−631) | 7/11 → 8/11, t01 t03 t07 remain |

**Part (B) did not damage a single named document.** Nine of Agent A's ten watch-list documents are
byte-identical old-engine against new-engine; `323_credit_card_statement` gains one character and stays 8/8
CLEAN. All three `*-horizontal-rules-only` controls are byte-identical, which is what Agent A predicted from
the code (no verticals ⇒ `findTables` returns empty). Every one of the thirteen is still CLEAN with the same
applicable-check count.

That is the falsification test the 12:12 finding asked for on the population it was most afraid of, and it
came back negative: no content lost, no check flipped, on the documents chosen for being at risk.

## What this does NOT establish, and why the outcome is `lead`

- **The other 198 documents were not converted on the patched engine.** The `.docx` leg needs a full-corpus
  conversion (~20 min at the observed rate) and then `score-slice.py` (~28 min), and the slot ran out before
  the conversion was more than a third done. The `.txt` half is therefore 16 documents measured, not 214.
- **The `.docx` leg is unmeasured entirely.** (A) and (B) both edit body paragraphs, so the `.docx` moves.
- **No commit of the engine change was attempted**, because the commit gate refuses a change whose corpus
  table has not been re-scored, and re-scoring is the 48-minute pair above. The patch stays in `FINDINGS/`.

## What the next run does, unchanged from 12:12 but now with the txt risk closed

    git apply tools/p2w-bench/FINDINGS/02DEC-T12-WORD-INVENTION-PdfToWord-glyph-claiming.patch
    bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --force -j 8     # ~20 min, 214 docs, slices
    python3 tools/p2w-bench/restamp_txt.py --run --budget 180  # 46 s, all 214
    python3 tools/p2w-bench/restamp_txt.py --report            # expect 214 clean if the 3 were the whole gap
    python3 tools/p2w-bench/score-slice.py --budget 250        # x6-7, ~28 min
    python3 tools/p2w-bench/rank.py && python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check

The txt leg is now the cheap confirmation rather than the open risk: if `restamp_txt --report` shows 214
clean and 0 newly failing, the `.txt` half of the goal is met and the remaining work is the `.docx` scoring.

## One instrument note, unverified, for whoever picks this up

`restamp_txt.py --run` re-scores the `.txt` files that already exist in `/scratch/work/p2w/out`; it does not
re-convert the PDFs. On a pod whose corpus cache predates the engine change it will report
"0 documents newly clean, 0 newly failing" on a patch that demonstrably fixes three documents — which is
exactly what it reported at 13:04 today before the conversion. `corpus-convert.py` must run first.
