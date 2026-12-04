# INDIC-TXT-01 — the seven documents, the three mechanisms, and what each one really is

Measured 04 DEC 2026 against `7e12bc4`. Engine built on a plain JVM (`tools/verify-engine.sh`'s
recipe: JDK 17, `pdfbox-android-2.0.27.0`, the `stubs/` tree) and run over the real PDFs, which
**are** in the repo at `benchmarks/corpus-extra/`. Nothing here is inferred from names.

## 0. The headline

**The premise is wrong, and it is wrong in a way that matters.** Indic-script text is not absent
from the `.txt` in these documents. Judged against a reference that reads `/ActualText` the way
PDF 32000-1 §14.9.4 says to read it, **every character of all six `script-*` documents is present
in the `.txt` — before the patch and after it**:

| document | chars the page DECLARES | non-space chars absent from the `.txt`, baseline | after patch |
|---|---:|---:|---:|
| script-devanagari-heavy-08 | 1011 | **0** | **0** |
| script-gujarati-04 | 617 | **0** | **0** |
| script-kannada-05 | 1119 | **0** | **0** |
| script-malayalam-06 | 901 | **0** | **0** |
| script-tamil-01 | 862 | **0** | **0** |
| script-telugu-03 | 1001 | **0** | **0** |

(Counts are `INDIC-TXT-02-REFERENCE.py`'s output length, `/ActualText` applied; the deficit is the
multiset difference against the `.txt` excluding space, newline and form feed.)

Word level, same reference: 0 of 145 non-ASCII words absent on devanagari, 0 of 107 on kannada,
0 of 77 on malayalam, 0 of 75 on tamil, 0 of 106 on telugu. (Gujarati's 10 apparent misses are the
reference welding two columns together — `ટ્રેડર્સજૂની`; both words are in the `.txt`, on their own
lines.)

So there is **no drop to explain on five of the seven**. There are two real engine faults, and they
are both *positional* faults that mangle a word or split a row — not losses. Separating them from
the phantom is the whole job.

## 1. What each missing row looks like in the PDF

All seven documents are subsets of embedded TrueType faces with a partial `/ToUnicode` CMap and
**per-cluster `/ActualText`**:

| document | fonts | subset | `/ToUnicode` | text drawn as |
|---|---|---|---|---|
| devanagari-heavy-08 | `BAAAAA+NotoSerifDevanagari-Regular`, `DAAAAA+…-Bold`, `CAAAAA+NotoSans-Regular` | yes | present, 90 bfchar over 90 codes | glyph codes + `/ActualText` on 108 `/Span`s |
| gujarati-04 | `NotoSansGujarati-Regular/-Bold`, `NotoSans-Regular` | yes | present, partial | codes + 40 `/ActualText` |
| kannada-05 | `NotoSansKannada-Regular/-Bold` | yes | present, partial | codes + 136 `/ActualText` |
| malayalam-06 | `NotoSerifMalayalam-Regular` | yes | present, partial | codes + 45 `/ActualText` |
| tamil-01 | `NotoSerifTamil-Regular` | yes | 54 bfchar over 56 codes (**2 gaps**) | codes + 46 `/ActualText` |
| telugu-03 | `NotoSansTelugu-Regular` | yes | present, partial | codes + 57 `/ActualText` |
| Prakashan p7 | 30 faces, incl. 9 Lohit + 8 Noto script faces | yes | **43 CIDs with an EMPTY destination** | codes, no ActualText on the broken spans |

The decisive fact for the five doubled-mark scripts: **the `/ToUnicode` entry and the `/ActualText`
disagree on most clusters.**

    script-devanagari-heavy-08   108 ActualText blocks, 99 disagree with their own ToUnicode
    script-gujarati-04            40 blocks, 33 disagree
    script-kannada-05            136 blocks, 116 disagree
    script-malayalam-06           45 blocks, 44 disagree
    script-tamil-01               46 blocks, 43 disagree
    script-telugu-03              57 blocks, 39 disagree

Examples, verbatim from the CMaps:

    <2D> -> ToUnicode 'र्य'   ActualText 'य'      -> the word is संयुक्त, not संर्युक्त
    <32> -> ToUnicode 'ക്ക'   ActualText —        (malayalam, one glyph per conjunct)
    <19> -> ToUnicode 'சை'    ActualText 'னை'     (tamil)

`font.toUnicode(code)` returns **null** for the gap codes (tamil code 20, gujarati codes 6 and 13,
kannada codes 2/8/16, devanagari code 2 — 12/19/16/11 glyphs respectively). The embedded font
cannot answer instead: `NotoSerifTamil-Regular`'s only cmap subtable is `(1,0)` format 0 with
identity code→GID and glyph names `glyph000NN`, `post` format 3.0 — **there is no Unicode
information in the font at all**. Only `/ActualText` names those glyphs.

## 2. The three mechanisms — two engine faults and one reference fault

### Cause A — REFERENCE fault, not an engine fault. `/ActualText` residue.

PyMuPDF emits the `/ActualText` string **and** a residue of the `/ToUnicode` entry for the same
glyph, so the reference gains a character the page never declares. Proven two ways:

* Strip every `/ActualText` from the content stream and re-read: devanagari becomes
  `संर्युक्ताक्षर` (the raw ToUnicode). With `/ActualText` present PyMuPDF gives `संययुक्ताक्षर`
  — neither the ToUnicode nor the ActualText, but ActualText plus one extra `य`. The `.txt` gives
  `संयुक्ताक्षर`, which is the ActualText and correct Hindi.
* Character-multiset against the ActualText-correct reference: **deficit 0** on all six documents
  (§0). Against PyMuPDF the same `.txt` shows a deficit of `य`×26 `ं`×12 on devanagari,
  `સ`×9 on gujarati, `ಾ`×37 `ೀ`×1 `ಿ`×1 on kannada, `ത`×2 `പ`×1 on malayalam, `ా`×5 `ూ`×5 on
  telugu — and the "in the .txt but not in the source" side is **only spaces and newlines**. That
  asymmetry is the signature: nothing readable is missing, the reference has extra.

**This is the entire `missing` verdict on devanagari-heavy-08, gujarati-04, kannada-05,
malayalam-06 and telugu-03.** It is not a `.txt` fault and there is no `.txt` patch for it.

**Patch:** `INDIC-TXT-02-REFERENCE.py` — a reference reader that applies §14.9.4 literally: a
sequence that names its text contributes that text and nothing else. With it the `.txt` is clean.
The repo's `t14_row_integrity.py`, `verify_txt.glyph_truth` and the caller's census all take the
reference from PyMuPDF and inherit the residue; they need this rule. **I did not rewire them** —
see §6.

### Cause B — ENGINE fault. A glyph that decodes to nothing readable becomes a space.

Two shapes, one damage:

* **Unmapped code.** A partial `/ToUnicode` leaves codes unnamed; PDFBox answers with the raw code
  number as a character — code 20 → `U+0014`, code 2 → `U+0002`. `isJunk` correctly recognises it,
  `decodeThroughFont` cannot improve on it (returns null), the glyph is kept with a C0 control
  character, and **`TxtWriter.java:119` maps `[\u0000-\u0008\u000B\u000E-\u001F]` to a space**.
* **Empty destination.** A CID font whose `bfchar` destination is empty answers `""`, and
  `if (u == null || u.isEmpty()) return;` **dropped the glyph** — which leaves a hole that
  `textOf` measures as a word gap, because the next glyph now sits one advance further right than
  the last one kept.

Either way a letter becomes a word break. Measured glyph counts: tamil 12, kannada 16,
gujarati 19, devanagari 11.

    declared text          baseline .txt            patched .txt
    சென்னை                 செ ்ன னை                சென்னை
    ನಮಸ್ಕಾರ                ನಮಸ ್ಕಾರ                ನಮಸ್ಕಾರ
    अनेक लिपियां            अनेक लि पियां            अनेक लिपियां
    এই নথিটি ...            এই ন থিটি ...            এই নথিটি ...

**Patch:** the glyph is kept, with no text and **with its own advance**. `carriesNoText()` asks
"would a reader see anything", which a C0 control is not; the glyph then contributes no character
but keeps the geometry, so the gaps either side of it are the gaps the page drew. Nothing readable
is lost — these characters have no meaning to lose — and no space is invented.

### Cause C — ENGINE fault. A combining mark treated as a word boundary.

`toLines` cuts a baseline into segments where `gapPts > outlier` (`max(6, median*0.85)`) or where a
negative gap reads as an overlap; `textOf` writes a space on the same test. `textOf` has had a
half-guard since file 40 (`prevAdvances` — the *previous* glyph must advance); **`toLines` had
neither half**, and neither function guarded the other direction — a mark placed one word-space
*forward* of its base.

Measured, from the pages' own content streams:

* **Tamil**, `சென்னை`: `'ன' w=14.71 @68.80`, then `'்' w=0 @76.40` — a **−7.11 pt** gap. The
  overlap test (`gapPts < -max(2, 6.6)`) fired and cut the word into `சென` + `்னை`.
* **Tamil**, `பள்ளி`: `'்' w=0 @68.59`, then `'ள' @74.78` — **+6.19 pt**, over the 6.0 outlier
  floor. The line was cut into `பள்` + `ளி`, which is why `பள்ளி விழா அறிக்கை` — the caller's own
  example — is "absent": the `.txt` holds it as two lines.
* **Malayalam**, `സംഘടനകൾക്ക്`: the content stream carries `[<32> -568 <0607>]TJ` — a **6.25 pt
  kern, a whole word space, before the chandrakkala** — so `സംഘടനകൾ ് ക്ക`.

**Patch:** a mark is not a word boundary, in either direction, **bounded to 1.5 em**. The bound is
load-bearing and was measured: script-gujarati-04 draws the two `ૂ` of its address line **486 pt**
from the glyph before them in reading order, and an unbounded guard glued them to the bill-number
line (`બિલ નંબર: 2451ૂૂ`). The signed test asks the *current* glyph only; adding the previous
glyph's advance to it turned `અધિકૃત` into `અધિકત` + `ૃ` on the same document, and that is why
the previous-glyph guard is applied to the positive test and not to the overlap test.

### Cause D — Prakashan, ALREADY KNOWN, and the repo record is wrong about it

This is P8 in `FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md` §4b: 43 CIDs whose `/ToUnicode`
destination is empty (`<03cc> <>`), for which PyMuPDF substitutes `chr(CID)` and the reference
becomes `ɛ ə ɝ Ű ¬ < 7 = Ǭ`. **Known, not new.**

What is new is a correction. `FINDINGS/TXT-DINGBAT-APPEARANCE-AND-EMPTY-DESTINATION-01DEC-relay.md`
§2 refutes P8 as an instrument-only change on the grounds that *"the `.txt` does not carry the
Malayalam or Urdu letter the glyph really is — it carries the same `chr(code)` fallback the
reference carries, because PDFBox has no better answer either."* **That is false at `7e12bc4`.**
Measured: `PrakProbe` over the whole handbook reports **0 glyphs decoding to `U+FFFD` and 0 to a
C0 control**, and the `.txt` carries the correct letters where the reference has junk —

    reference   अनेक ɛलिəपियां            .txt   अनेक लिपियां
    reference   నమ¬స్కారం                 .txt   నమస్కారం
    reference   ನಮಸ<್ಕಾರ                  .txt   ನಮಸ್ಕಾರ
    reference   Өʘόدض…                   .txt   the Malayalam/Urdu letters

So P8 as an **instrument-only** change is sound: deleting the fallback characters from the
reference side alone does not create 360 invented characters, because the `.txt` never had them.
The relay's own measurement (`t01` 98.5 → 93.0, `t12` 88 → 448) was taken under the pair-the-both-
sides assumption, and that assumption is what the measurement above refutes. Prakashan's 13 bad
rows in the caller's census are this class: the reference invents a character, the `.txt` correctly
does not.

Cause B's patch also removes the phantom space Prakashan carried around each of those glyphs
(`अनेक लि पियां` → `अनेक लिपियां`), which is a separate 227-character reduction.

## 3. Prior work — new, or already known?

| claim | status | file |
|---|---|---|
| `/ActualText` is not read by PDFBox 2.0.27 and the engine must read it | **already known** — `GlyphCollector`'s `Marked`/`emitActual`, which is why the `.txt` is right | `PdfToWord.java:1965-2100` |
| a zero-advance mark after a base is not a word boundary | **already known** — `textOf`'s `prevAdvances`, file 40 / 76 / 78 | `PdfToWord.java:4415` |
| an empty `/ToUnicode` destination invents a character | **already known** — P8 | `FINDINGS/29NOV-TXT-FIVE-FAILURES-ROOT-CAUSE.md` §4b |
| the 7 `script-*` documents are the `t01`/`t07` "A1a Indic" family and the writer is exonerated | **already known** | `FINDINGS/txt_B-01-INSTRUMENT-ASYMMETRY-AND-THE-CENSUS-04DEC-agent.md` §2-3 |
| **the reference duplicates a character that `/ActualText` replaces** | **NEW** | this file §2A |
| **`toLines` has neither mark guard, so it *cuts* where `textOf` would *space*** | **NEW** | this file §2C |
| **a mark placed one word-space *forward* of its base is a boundary in both functions** | **NEW** | this file §2C |
| **the `.txt` carries the correct letters where the reference has `chr(CID)` junk — the 01DEC refutation of P8 rests on a false premise** | **NEW, corrects the record** | this file §2D |
| **against a spec-correct reference the six script documents have zero character deficit** | **NEW** | this file §0 |

`txt_B-01` §5 said the query that would settle the family was *"print `Counter(src) - Counter(txt)`
as `[(hex, c, n)]`"* and that it had never been run. It is run here, in §0 and §2A, and its answer
is that the deficit is on the **reference** side.

## 4. The patches

`INDIC-TXT-01-ENGINE.patch` — one file, `PdfToWord.java`, +121/−3, `git apply --check` clean:

1. `carriesNoText()` + `processTextPosition`: a glyph that decodes to nothing readable keeps its
   advance and contributes no character (was: a control character that `TxtWriter` turned into a
   space, or a dropped glyph that left a hole).
2. `isCombiningMark()` + `textOf` + `toLines`: a combining mark never begins a word, bounded to
   1.5 em, on both the positive and the signed segment tests.
3. Two measurement switches, in the style the file already uses for `p2w.osplit`/`p2w.ovf`:
   `-Dp2w.mark=false` and `-Dp2w.markcut=false` revert each guard; `-Dp2w.notext=false` reverts (1).

`INDIC-TXT-02-REFERENCE.py` — the `/ActualText`-correct reference (§2A). With it the six script
documents have zero deficit; without it they do not.

## 5. What the patch does to the corpus

All 155 PDFs committed in the repo, converted twice — once by the engine at `7e12bc4`, once by the
patched engine. 131 produced a `.txt` in both passes (24 fail to convert: encrypted or deliberately
corrupt fixtures), 122 of those are non-empty in both and comparable.

| | |
|---|---:|
| documents compared | **122** |
| `.txt` byte-identical | 111 |
| changed | **11** |
| **improved** (character deficit and/or surplus spaces down) | **9** |
| worse | **2**, both cosmetic — see below |

    Prakashan_Print_Fidelity_Handbook   67605 -> 67378   deficit 64 -> 64
    script-tamil-01                      3414 ->  2439   deficit 2 -> 2 (+1 newline), surplus spaces 2452 -> 1498
    script-malayalam-06                  1383 ->  1376   deficit 3 -> 3
    script-telugu-03                     1230 ->  1218   deficit 10 -> 10
    script-gujarati-04                   2555 ->  2559   deficit 9 -> 9, +4 BLANK LINES
    script-bengali-02                    1036 ->  1031
    eq-display-02 / -fraction-03 / -inline-01 / -integral-04 / -matrix-05   1-7 bytes each

The two "worse" are not text:

* **script-gujarati-04, +4 bytes.** Diff is blank-line placement inside the totals block
  (`કુલ રકમ / ₹ 2,670.00 / જીએસટી 5% …`). Every character is identical; the row spacing moved.
* **script-tamil-01, deficit 2 → 2 + one `\n`.** The one extra deficit character is a newline —
  two fragments that were two lines are now one line, so the reference's line break has no
  counterpart. Its surplus spaces fell by 954.

No document loses a readable character, and no document loses a word.

## 6. What I could not test, and what is not done

* **The 236-document scored corpus is not in the repo.** The repo commits 155 PDFs. The numbers
  above are 122 comparable documents out of 155, not 236. I have not seen `RANKING-TXT.csv`,
  `STATE-TXT.json` or the caller's row-integrity harness, so I cannot say how many of *their* 236
  share a cause — only that of the 7 they named, 5 are cause A (reference), 4 carry cause B,
  2 carry cause C, and 1 carries cause D.
* **`INDIC-TXT-02-REFERENCE.py` is not wired into `verify_txt.py` or `t14_row_integrity.py`.**
  It proves the cause and gives the rule; rewiring `glyph_truth`'s span rebuild to prefer the
  enclosing `/ActualText` is a larger change I did not make and could not verify end-to-end. The
  reference reader itself does not follow Form XObjects or annotations, and it is too slow on
  Prakashan's 10 pages / 30 faces (it timed out at 250 s), so Prakashan is measured against
  PyMuPDF only.
* **`tools/verify-engine.sh` was not run.** I built with its recipe and ran `ConvertOne` over the
  corpus, but I did not run its 39 behavioural suites, so I have no verdict from the repo's own
  gate. The `.docx` side was not examined at all: both patches touch `textOf`/`toLines`/
  `processTextPosition`, which `DocxWriter` reads, so the `.docx` for these documents may move and
  I did not measure it.
* **Cause A's exact PyMuPDF rule is not characterised.** I measured the effect (ActualText + one
  residue character, 99/108 blocks on devanagari) and I can reproduce the reference correctly by
  applying §14.9.4, but I did not read MuPDF's source to say what it does internally.
* **Gujarati's 10 "absent words" in §0 are my instrument's fault**, not the document's — the
  reference reader welds the two columns of the header. I did not build a spacing-aware reference.
