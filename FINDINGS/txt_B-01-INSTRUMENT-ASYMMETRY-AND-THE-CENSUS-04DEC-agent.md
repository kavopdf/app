# t01_word_accuracy — root cause from the stored evidence

**LOUD: the patch is against `verify_txt.py`, NOT `TxtWriter.java`.** It fixes a *proven* normalisation asymmetry in the check's deficit guard, and it is **not** the fix for the dominant group — the store lacks the one number that would name that group's mechanism (§5). I found no path in `TxtWriter.java` that can delete a non-ASCII character, and I will not ship a writer diff I cannot evidence.

## 1. The check's exact semantics

- Tokens: `_words(s) = re.findall(r"\S+", _CTL.sub(" ", s))` (verify_txt.py:282) — **one function on both sides**, so tokenisation is *not* asymmetric. No case folding, no punctuation stripping (that is `_strip_punct`, t12 only), and **no `unicodedata` normalisation anywhere** (no NFC/NFD/NFKC call exists in the file).
- Reference side is the PDF: `src_text = glyph_truth(src_pdf)` (613), rebuilt from the page's **drawn glyphs** via `/ToUnicode`+Annex D with the declaration's layout kept; the other side is `_txt_lines()` (1127), read with `errors="replace"`. Score `100*(len(sw)-lost)/len(sw) >= 99.0` (177).
- **The hatch (1271-74):** if `Counter(src_text non-space) - Counter(txt_text non-space)` is empty, `lost = 0`. So t01 fails **only** when a non-space character is genuinely absent from the .txt — or when the source declares a control character (the asymmetry patched below).
- Coupling: a t07 count-short is a non-ASCII deficit, which kills the hatch, so every t07 failure is a t01 failure. The store shows exactly that: 12/12 t07 failures are also t01; none fails t07 alone.

## 2. Census — the 13 (all from `RANKING-TXT.csv:failed_ids`; no numeric t01 value exists in any file)

| signature | docs | example | co-failing checks |
|---|---:|---|---|
| **A1** t01+t07, no t03 — every non-ASCII char present at least once, **counts short** | **11** | `script-tamil-01` | `t07`; +`t04` malayalam-06; +`t02`,`t12` telugu-03; +`t02`,`t04`,`t12` eq-inline-01, eq-mixed-06; +`t02`,`t08`,`t12` eq-integral-04 |
|  A1a Indic | 7 | bengali-02, devanagari-heavy-08, gujarati-04, kannada-05, tamil-01, malayalam-06, telugu-03 | `t07` |
|  A1b equation | 4 | eq-matrix-05, -mixed-06, -inline-01, -integral-04 | `t07` (+`t12`) |
| **A2** t01+t03+t07+t12 — a non-ASCII symbol **wholly absent** | **1** | `Prakashan_Print_Fidelity_Handbook` | `t03`,`t07`,`t12` |
| **B** t01+t02+t04, **no t07** — deficit ASCII-only + line drift | **1** | `eq-display-02` | `t02`,`t04` |

All 13 are **at baseline** (`now == base`): none is a regression, none ever passed. All 13 are stable across 4 restamps with **unchanged `txt_size`** under verifier `6217ebb3a77a03d5` = `sha256(verify_txt.py)[:16]` — the current instrument, deterministically. 13 of 236 scored; 220 clean.

**The derived store cannot supply causes:** `CENSUS-TXT.csv`/`CAUSES-TXT.json` cover 214 docs and **12 of these 13 are absent**; `DEFECT-CLASSES-TXT.md` says "214 measured, 4 failing, t01 = 2" against `STATE-TXT.json`'s 236/16 and RANKING's 13. Only `Prakashan` has a cause row — the string "4 checks".

## 3. Code site

- **Writer — exonerated for A1/A2.** The only character-level transform in the emit path is `TxtWriter.java:118-120`, `replaceAll("[\\u0000-\\u0008\\u000B\\u000E-\\u001F]"," ")` + tab→spaces. Enumerated that class: **28 codepoints, max U+001F, none above U+007F** — it cannot touch an Indic mark or a math symbol. `rtrim` (813) strips only space/tab; `appendPara` (542) and `appendTable` (608) only *prepend* padding. The loss is upstream of TxtWriter: the model (`PdfToWord.convert`, not in this bundle) or `glyph_truth`'s source side.
- **Instrument — one proven asymmetry.** `verify_txt.py:1271-72` counts the deficit on **raw** strings while `_words` (1246) normalises both through `_CTL` first. A declared control character sits in `src_c` with no counterpart in `txt_c` (no .txt can carry U+0000-001F; TxtWriter:119 maps them to spaces), so the deficit is non-empty *by construction* and the hatch is dead for exactly the documents whose welded tokens the `_CTL` split repaired. The repo's own note (255-272) says 6 documents do this.

## 4. Change and the group it recovers

`txt-t01.patch` — 2 lines, one hunk, `git apply --check` verified — runs `_CTL` on both sides of the guard. Proven in isolation against the patched module: `src="M Y S U R U 57\x000 0 05"` vs `txt="M Y S U R U 570 005"` goes **charged 4 → charged 0**, while a genuinely dropped word still has a non-empty deficit and is still charged 2. It can only lower `lost` ⇒ **no document can regress**.

**Group recovered: unmeasured.** Ceiling = docs whose source declares a control character (6 on the old 213-doc corpus); whether any of the 13 is in that set is **not recorded in the store**. Not A1.

## 5. What I could not verify

1. **No t01 number exists in the store** — t01 is only a boolean in `failed_ids`: no accuracy %, no lost count, no missing-word list, no deficit. So I cannot say *which* characters are missing on any of the 13 — the only fact separating A1's three candidate mechanisms.
2. **Nothing was executed:** no .txt outputs, no PDFs, no `PdfToWord.java`, no Java build — I did not run `compare()`, did not regenerate a .txt, did not measure the patch on the corpus.
3. Whether any of the 13 declares a control character, or what the patch recovers — unmeasured. Which side is right in A1 (glyph truth counting 3 glyphs for one conjunct vs the model emitting one) — unmeasured, and it decides engine-vs-instrument ownership.
4. Provenance of older verifier `3b519a476caa741e` — **not stated**. Why `eq-fraction-03` and `script-mixed-indian-07` pass while 12 siblings fail — the in-store discriminator is name-level only.

**The one query that settles it** (per doc): call `compare(pdf, txt)` and print `Counter(src_text non-space) - Counter(txt_text non-space)` as `[(hex(ord(c)), c, n)]`, plus the reverse. Control chars on top ⇒ this patch is the whole fix. Indic matras/conjunct components with the page confirming the ink exists ⇒ model defect in `PdfToWord`, TxtWriter untouched. Characters drawn only in widget appearances or off the media box ⇒ source-side inflation in `glyph_truth`.

## 6. What would falsify this diagnosis

If that diff comes back **empty** for any of the 13, the hatch should already have zeroed `lost` and the failure comes from somewhere else — my reading of the guard is wrong and the patch is irrelevant. If it comes back non-empty on **ASCII control characters only**, the patch is sufficient and A1's "non-ASCII count deficit" label is wrong. If the missing characters are Indic marks the page demonstrably draws and the .txt demonstrably lacks, my exoneration of `TxtWriter.java` still stands but the fix belongs in `PdfToWord`'s glyph decode — an engine defect, not an instrument one. And if a corpus run under the patch recovers **zero** documents while the per-document diff is non-empty only in control characters, then the deficit is not what is charging them and the guard is not the operative mechanism.
