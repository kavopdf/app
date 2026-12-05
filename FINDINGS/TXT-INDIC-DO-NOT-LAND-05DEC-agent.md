# INDIC-TXT-01 — does the engine patch improve or regress the .docx?

**Verdict: do not land.** On the three measures the brief names (characters present,
characters missing, characters invented) the patch improves **0** documents, regresses
**1**, and leaves **17** character-identical. On the supplementary word-level and .txt
evidence it wins 2 documents and loses 9, and it breaks 2 previously-perfect `.txt`
documents while fixing none.

Measured on `kavopdf/app` at `c34d5c8`, corpus fetched by `tools/p2w-bench/corpus-fetch.sh`
(244 PDFs, 0 missing against `benchmarks/RANKING.csv`), engine built by
`build-engine.sh` (JDK 17), converted by `corpus-convert.py --ensure -j 6`.

---

## 1. The change set is 18 documents, not 136

| measure | documents changed (of 244) |
|---|---:|
| `word/document.xml` bytes | **18** |
| `word/document.xml` extracted text | 17 (bengali-02 changed structurally, same text) |
| all zip entries, mtime excluded | **18** |
| whole `.docx` file hash | 244 — and **244 of 244** also differ between two *identical-engine* runs |

The last row is why a file-hash count cannot be trusted here: the writer stamps zip
entry times, so two conversions by the same binary produce 244 different files. Any
"N of 244 .docx changed" figure taken from a file hash is measuring the wall clock.

**Determinism was verified before either number was believed.** Two independent baseline
conversions (separate JVMs, 6 workers, engine `80af8cbfd6c3df35`) produced identical
`document.xml` on **244 of 244** documents, and an identical mtime-free content hash on
**244 of 244**. The engine is deterministic, so 18 is the patch's real reach.

The 136 figure was **not reproduced**. Against the committed `benchmarks/DOCX-HASHES.json`
the patched tree differs on 113 of 214 — a stored hash set from an older engine, which is
a plausible way to arrive at a large number that is not the patch's doing, but it is not
136 either.

## 2. The three measures, per changed document

Source side: `verify_txt.py`'s `glyph_truth()`, the same rebuilt source the `.txt` leg is
judged against. `P/M/I` = characters present / missing / invented, spaces excluded.

| document | src chars | baseline P/M/I | patched P/M/I | verdict |
|---|---:|---|---|---|
| 391_survey_questionnaire_grid | 476 | 474/2/0 | 474/2/0 | character-identical |
| 392_statistical_console_output | 753 | 752/1/0 | 752/1/0 | character-identical |
| 406_passport_mrz_page | 448 | 440/8/0 | 440/8/0 | character-identical |
| 601_fillable_admission_form | 471 | 471/0/2 | 471/0/2 | character-identical |
| Account_Opening_Form_Fillable_filled | 39919 | 39919/0/7963 | 39919/0/7963 | character-identical |
| Prakashan_Print_Fidelity_Handbook | 19187 | 19129/58/10265 | 19129/58/10265 | character-identical |
| balance-sheet-and-profit-loss | 2215 | 2213/2/0 | 2213/2/0 | character-identical |
| balance-sheet-two-columns-of-figures | 1260 | 1259/1/0 | 1259/1/0 | character-identical |
| eq-display-02 | 645 | 644/1/98 | 644/1/98 | character-identical |
| eq-fraction-03 | 646 | 646/0/0 | 646/0/0 | character-identical |
| eq-inline-01 | 945 | 940/5/250 | 940/5/250 | character-identical |
| eq-integral-04 | 526 | 516/10/10 | 516/10/10 | character-identical |
| eq-matrix-05 | 419 | 409/10/258 | 409/10/258 | character-identical |
| **script-gujarati-04** | 546 | 537/9/0 | **540/6/123** | **REGRESSED** |
| script-malayalam-06 | 826 | 823/3/0 | 823/3/0 | character-identical |
| script-tamil-01 | 789 | 787/2/0 | 787/2/0 | character-identical |
| script-telugu-03 | 902 | 892/10/1 | 892/10/1 | character-identical |
| script-bengali-02 | — | — | — | xml only, text byte-identical |

**Improved 0 · Regressed 1 · Cosmetic (identical character content) 17.**

Two documents the patch cites as its own evidence, `script-kannada-05` and
`script-devanagari-heavy-08`, **did not change at all** — neither `.docx` nor `.txt`.

## 3. The regressed document

`script-gujarati-04`, baseline vs patched (`document.xml` text, paragraph per line):

```
 36                                                              (blank)
 37  શબ્દોમાં: બે હજાર આઠસો ત્રણ રૂપિયા પચાસ પૈસા        ← moved up from line 44
-38  કુલ રકમ
-39  ₹ 2,670.00
-40  જીએસટી 5%
-41  ₹ 133.50
-42  ચૂકવવાની રકમ
-43  ₹ 2,803.50
+38  કુલ રકમ₹ 2,670.00જીએસટી 5%₹ 133.50ચૂકવવાની રકમ₹ 2,803.50માલ મળ્યાની ખાતરી થઈ છે. બિલની નકલ ગ્રાહકને આપવામાં આવી છે.અધિકૃત સહી — શ્રી ઉમિયા ટ્રેડર્સ
 39  કુલ રકમ
 40  ₹ 2,670.00
 ...
```

A whole footer block is **duplicated**: the five lines of the invoice footer are emitted a
second time, glued into one run-together line with no separators, and the original lines
are still present. That is +123 invented characters (each character of the footer repeated
once more) — the fault the patch's own comment says the 1.5 em bound was added to prevent,
happening anyway.

## 4. What the character measures cannot see (supplementary, same corpus)

Character counts are blind to a word boundary. At word level (`t01`/`t12` units):

| document | words missing / invented, base → patch |
|---|---|
| script-tamil-01 | 51/68 → **34/15** (lines 62 → 37) |
| script-malayalam-06 | 38/29 → **32/16** |
| 391_survey_questionnaire_grid | 0/0 → **4/2** ("Strongly agree" → "Stronglyagree") |
| 392_statistical_console_output | 0/0 → **2/1** |
| 601_fillable_admission_form | 0/2 → **2/2** |
| eq-display-02 / eq-inline-01 / eq-integral-04 | 12/49→14/55, 16/66→20/77, 13/18→15/19 |
| eq-matrix-05 | 16/129 → 16/**161** |
| Prakashan_Print_Fidelity_Handbook | 61/1932 → 63/**2239** |
| Account_Opening_Form_Fillable_filled | 7/1265 → 7/**1431** |
| script-gujarati-04 | 10/9 → 10/**38** |

`.txt` leg, `verify_txt.py`'s own `compare()` on the 17 changed documents:

| document | t01 base → patch | failing checks |
|---|---|---|
| script-tamil-01 | 60.5 → **73.6** | 2 → 2 |
| script-malayalam-06 | 65.5 → **70.9** | 2 → 2 |
| 391_survey_questionnaire_grid | 100.0 → **95.1** | 0 → **1** |
| 392_statistical_console_output | 100.0 → **98.5** | 0 → **1** |
| all others | unchanged | unchanged |

So on the gate's own `.txt` checks the patch fixes **no** failing document and breaks
**two** that were clean.

## 5. Which half of the patch does what

Isolated by re-running the engine with each guard disabled (`p2w.mark`, `p2w.markcut`,
`p2w.notext`) over the 17 changed documents:

* **`MARKCUT` (the `toLines` cut)** owns the tamil and malayalam word-boundary wins, and
  owns the gujarati duplication (`-Dp2w.markcut=false` restores baseline exactly: 9/0
  chars, 10/9 words).
* **`MARK` (the `textOf` space)** owns the 391 and 392 word joins
  (`-Dp2w.mark=false` restores both to 0/0).
* **`NOTEXT` / `carriesNoText()`** produced **no measurable change on any of the 17**,
  and the two documents it was written for did not move at all.

**The bound is not the lever.** Sweeping it (1.5 / 1.0 / 0.5 / 0.25 em):

| bound | script-gujarati-04 (chars M/I) | tamil words missing | malayalam words missing |
|---|---:|---:|---:|
| 1.5 em | 6/**123** | 34 | 32 |
| 1.0 em | 6/**123** | 34 | 32 |
| 0.5 em | 6/**123** | 36 | 34 |
| 0.25 em | 6/**123** | 37 | 35 |

Tightening the bound does not remove the regression at any value tested, and does cost
part of the tamil and malayalam gain. "Land it with a narrower bound" is therefore not
supported by measurement: the merge that corrupts gujarati happens at a gap below
0.25 em, inside what the guard was written to protect.

## 6. What was not completed

* The corpus-wide run at an **unbounded** `MARKCUT` — started to test whether the 136
  figure came from a pre-bound revision of this patch — was killed before it finished.
  The question is therefore **open**: I can state that the shipped (bounded) patch changes
  18, and that the bound makes no difference to the gujarati regression anywhere from
  0.25 to 1.5 em, but I did not measure the change-set size of an unbounded revision.
* Only the 18 changed documents were scored against the PDF. The other 226 are unchanged
  at the `document.xml` level and their `.txt` files are unchanged too, so no score was
  computed for them.
* No LibreOffice/Google round-trip was run, so page count and layout effects of the 18
  changed files are unmeasured.

## 7. Verdict

**Do not land.** Rests on: 18 documents change, 0 improve and 1 regresses on the three
named measures; the one regression duplicates a footer block (+123 invented characters);
2 previously-clean `.txt` documents newly fail; the guard that causes the wins also causes
the corruption and no bound between 0.25 and 1.5 em separates them; and the half of the
patch written for the no-text glyphs changes nothing measurable at all.

If the tamil/malayalam word-boundary win is wanted, it needs a different discriminator
than distance — the patch deliberately does not ask whether the *previous* glyph advances,
and that is exactly where the "Strongly agree" → "Stronglyagree" joins come from.
