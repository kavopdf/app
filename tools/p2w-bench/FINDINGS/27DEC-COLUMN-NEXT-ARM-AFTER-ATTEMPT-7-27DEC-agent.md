# 27 DEC — `defect-group-big:column` after attempt 7 (7/10 spent): the next untried arm

Read-only audit of kavopdf/app at HEAD, 27 Dec 2026. No corpus PDFs and no Google exports in this
sandbox and `gcheck` is forbidden, so **nothing here was measured end-to-end**: every number is read
off `ATTEMPTS.json`, the FINDINGS they name, `benchmarks/gverify{,-lo}/*.json`, or computed from
`tools/p2w-bench/txt-gate/baseline.json` and `tools/engine-verify/--help/*.txt`.

## State of the row (stored verdicts, post-attempt-7)

`60_text_column_right_edge` fails on **42 of 244** Google records; **14 of the 42 fail it in Google
only** (LibreOffice passes 60 — the control that the column did not move), 28 in both renderers.
All 42 also fail `18_displacement`.

## 1. THE ARM — normalise the line-text key against non-printing glyphs

`tools/p2w-bench/verify_google.py:2991-2994`, inside the check-60 block (this `_key` is used nowhere
else: 3044, 3051, 3124, 3135, 3156, 3208; `unicodedata` is already imported at line 44).

BEFORE
```python
    ZW = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad"), None)

    def _key(t):
        return " ".join(t.translate(ZW).split())
```
AFTER
```python
    ZW = dict.fromkeys(map(ord, "\u200b\u200c\u200d\u2060\ufeff\u00ad"), None)

    def _key(t):
        # A GLYPH THE SOURCE DRAWS AND THE RENDER CANNOT SHOW IS NOT A DIFFERENT LINE.
        # The PDF text layer carries U+0000 where the page draws a zero-width cell
        # separator (FINDINGS/t12-is-five-faults-and-three-are-the-instrument-1925.md:
        # 3 documents' t12 failures were that artifact; "zero documents are harmed by
        # treating NUL as whitespace"). The render (and the engine's .txt) drops it, so
        # the two sides' keys differ and a line that is the SAME line cannot pair.
        return " ".join("".join(" " if unicodedata.category(ch) in ("Cc", "Cf") else ch
                                for ch in t.translate(ZW)).split())
```
(Cc/Cf become a space, not nothing, so `Total\n5` cannot weld into `Total5`; verified on the
balance-sheet pair and on a control pair — `"Total 5" != "Total5"` stays true.)

### Why it is defensible

* **The false positive is proven, on a named line.** `balance-sheet-two-columns-of-figures` (40/42,
  fails 60 in **both** renderers) is charged on the `over` leg: col 3, the left figures column
  (left 257.28), rs 287.63, rg 345.96, threshold 317.48. The line that sets rg is the centred header
  `(  in crore unless otherwise stated)` at 249.32→345.96, which is **not a figure and belongs to no
  source column**: the source's twin is `(\u0000 in crore unless otherwise stated)` — the U+0000 is
  in the source text layer (`tools/p2w-bench/txt-gate/baseline.json`, row
  `"(\u0000 in crore unless otherwise stated)"`; the engine's own `.txt` line 4 reads `(  in crore…`)
  — so `all_text.get(_key(t))` misses and the line is filed by the nearest-left-edge fallback into
  the figures column. The check's own docstring (3025-3031) says "a line that is not in a source
  column cannot overrun one". The render centres the line on 297.64 and the source on 297.63 — the
  column did not move (FINDINGS/defe60 leg-01-… §4; 60_cB-01). After the change the line matches its
  own source line and stops evidencing the figures column.
* **The same normalisation is already the file's house rule**: `_key` strips six zero-width
  characters for exactly this reason. Only invisible characters are removed; two lines that differ
  in any visible character still never match.
* **What the guard still requires — everything else.** `len(gcol) >= 3` (3126), `sub >= 0.8*len(gcol)`
  (3130), `len(pairs) >= 3` (3164), the per-face median and the two-pair agreement test (3237-3242),
  `med < SUBST_RATIO` and `|r0 - med| <= SUBST_SPREAD` (3268), the predicted edge (3271),
  `RIGHT_OVERRUN 6.0` / `RIGHT_UNDERRUN 8.0` / `SLACK_CAP 40.0` and the `far` net are untouched. A
  genuinely narrowed column still convicts (`prove_checks.mut_column_narrow`, the falsification
  attempt 5 re-ran on 381).

### Why it was not tried before

Attempts 1-7 all sit elsewhere: 1-2 engine (`mergeRaisedFragments`), 3 engine (`TXT-P2-RAISED`),
4 `TxtWriter.hoistLastPara`, 5 the unique-key bypass for the widest line, 6 the same for every line,
7 the per-face pair floor 3→2. The measured no-op (±10 pt window drop) is also inside the guard's
pairing loop. **None changes the character set of `_key`.** Attempt 5's own finding names the
mechanism and explicitly leaves it out of scope: "a centred header whose source twin carries a NUL
glyph … which is the 18_displacement family".

### Expected yield, and the cost

Census (txt-gate baseline rows, non-printing glyphs in the source text): **12 of 244 documents**,
**6 of the 42**: `balance-sheet-two-columns-of-figures`, `406_passport_mrz_page`, `eq-display-02`,
`eq-inline-01`, `eq-matrix-05`, `eq-mixed-06`.

* `balance-sheet-two-columns-of-figures` — the `over` above; expect 40/42 → 41/42 (mechanism
  measured, effect not).
* `406_passport_mrz_page` (Google-only, 38/42) — one of the three documents the attempt-7 census
  left in its unanalysed "the rest" bucket; its source rows carry U+0000 (MRZ cell separators), so
  its widest source line cannot pair by text. Expect 38/42 → 39/42 if that is its refusal.
* the four `eq-*` documents carry C0 controls (0x12-0x15) from equation glyph names; the same path
  may or may not reach them.
* **Expected 1-3 gains. 0 lost is NOT assumed.**

**Blast radius — read this before spending the attempt.** Attempts 5-7 touched only `_subst_explains`,
so only documents failing 60 could move. `_key` is also `render_columns`' matching function, so **any
of the 244** can move (a render line that was filed by the nearest-left-edge fallback under its own
source column instead; a column that loses a wide line and then fires `under`). The measurement must
be the full 244 Google exports, **control first** (HEAD must reproduce the stored failed lists 244 of
244, 0 mismatches — the protocol attempts 5-7 used), plus the LO leg on the 12 documents above, plus
`regress.py --check` and the txt gate. This is the honest price of the arm; it is why it should be
the attempt that is spent, and if it is refused the row has nothing else.

## 2. The other buckets — each one closed

| bucket | verdict |
|---|---|
| **`far` net** (3317-3320) | **No.** No stored evidence that it fires on any of the 42: `defe60 leg-01` §2 measured that both `over` documents fire the per-column branch, not `far`. A change there has no target, and the net is the check's only guard for ink no column holds — which is exactly what a mis-filed line looks like. Census it (print `far` per document) before touching it; not an arm. |
| **`over` leg** (3306) | **No loosening.** `question-paper-marks-right-margin` is 114.33 pt over because a numbered question (`9. Explain …`, 446.58 pt wide) is filed into the 376.50 pt instruction column: Google turns the paragraph's tab into U+200B and no source line carries the merged text. Its only sufficient levers are engine-side and already refused. `balance-sheet`'s over is the arm above. |
| **`med >= SUBST_RATIO`** (3268) | **No.** 14_stamp (1.000) and script-gujarati-04 (1.001) say the matched lines are *not* narrower — both also fail `04_chars_missing`: the render lost characters, so the conviction is true. A face substituting at ratio ≥ 1 cannot make a line narrower. Note **383 reads med 0.976 < 0.995**, so it does not fail this test at all; its refusal is the companion `abs(r0 - med) > SUBST_SPREAD` ("the widest line is not where the ratio puts it") — also correct, also not a lever. |
| **`kg_n = 0`** (3155-3160, 3205-3217) | **No** — except the part the arm reaches. All seven (318, 322, magazine-2col, policy-2col, script-gujarati-04, 14_stamp, 311) also fail `04_chars_missing`: the widest source line's text is not in the render at all. Anchoring the prediction on the widest *render* line's own pair instead makes the guard predict the line it is judging — the degeneracy attempt 7 refuted at n = 1. |
| **`gcol < 3`** (3126) | **Inert.** `pairs` are drawn from `gcol` and `len(pairs) < 3` (3164) refuses, so lowering the column floor alone changes nothing; lowering both leaves the guard resting on 2 lines. One document (`04_stamp_180deg_upside_down`). |
| 350_question_paper, 405_sheet_music_lyrics | refused at the face-group floor with n = 1; the n = 1 variant was measured and **refuted** in attempt 7 (301→41/42, 318→34/42, 383→36/42, script-gujarati-04→32/42). |

## 3. Engine lever (PdfToWord.java / DocxWriter.java) — none

`defe60 leg-01` §6 is a measured "no untried engine lever" for the `under` leg: `w:w`/`w:spacing` are
ignored by Google (GOOGLE-IGNORES-CHARACTER-WIDTH-2424); declaring the face Google actually draws
switches the guard off (`sub >= 0.8*len(gcol)`, 3130); bumping `w:sz` to the next half-point moves
every non-half-point run corpus-wide and does nothing on those documents (their sizes are exact
half-points). For the two `over` documents the only sufficient lever is refused on the record:
widening `faceSubstituted` beyond DejaVu cost eq-matrix-05 and `regress.py` refused the commit, and
the `placeByIndent` variant lost `61_blank_not_filled` on 332_bom_on_drawing. Verified at HEAD:
`DocxWriter.java:7797` (`if (f.startsWith("dejavu")) return true;`), `:7135/:7160`
(`placeByIndent`), `:11313` (`halfPointsDown`).

## 4. What to do with the remaining 3 attempts

Spend attempt 8 on the `_key` normalisation above, measured the full-corpus way. If it is a no-op or
loses a check, the row then closes **by attempt limit with no lever left**, and the record should say
so in the `ATTEMPTS.json` reason — "attempt 8/10, the last untried lever (the non-printing-glyph key
normalisation) measured N gained / M lost; no untried check-side or engine lever remains on
`defect-group-big:column`; the row closes at 8 of 10 attempts with 42 (or 42−N) of 244 Google records
still failing `60_text_column_right_edge`, all also failing `18_displacement`" — and the row should be
marked closed-by-measurement rather than left open for a 9th and 10th attempt that would have nothing
to try.

**Not done here:** the arm was not measured (no corpus PDFs, no Google exports, `gcheck` forbidden);
the 1-3 gain and the blast-radius list are expectations from stored data and findings, not results.
