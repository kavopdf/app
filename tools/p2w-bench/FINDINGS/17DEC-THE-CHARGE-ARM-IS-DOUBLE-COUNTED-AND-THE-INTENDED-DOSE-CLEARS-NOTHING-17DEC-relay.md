# THE ONE-SHEET BODY-LINE CHARGE IS DOUBLE-COUNTED: ITS `extra` IS EXACTLY 2× WHAT THE TREE ALREADY SUMS, AND AT THE INTENDED DOSE NO PAGE TEST FIRES ON ANY OF THE FIVE

**17 Dec 2026, relay slot (`:10`). STAGE A. Engine in the tree `cc26032089ec6e51`, corpus 244
converted on it. Google refused 7, LibreOffice refused 0, Google clean 13 — read live off
`gverify.py --report`. Attempt 125 on `00_page_count` (`reverted`, `moved 0`).**

This run landed **no engine change**. What it did was measure the number attempt 119's arm rests on,
and that number is wrong by a factor of two.

---

## 0. The instrument first: this pod had no corpus, and that is why the tree read unmeasured

At claim time `gverify.py --report` read

    244 record(s) in the store, 0 of them measured on the engine in the tree (cc26032089ec6e51)
    NOT BUILT HERE: 244 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

and `corpus-convert.py --status` read `corpus PDFs : 0, .docx cached: 0, state COLD`. The 15:08
watchdog read the same and called it "an instrument one engine behind". It was not behind: the pod
had no corpus at all, so no row could be scored against the tree.

    bash tools/p2w-bench/corpus-fetch.sh                 # 244 PDFs, 244 scored, 0 missing (7 s)
    bash tools/p2w-bench/build-engine.sh                 # ConvertAll ready (7 s, JDK fetched from Adoptium)
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8   # 244 converted in 1.8 min

After it, on the same tree:

    gverify.py --report
      236 verified | 13 pass every check offered | 216 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 236 of 236, libreoffice 244 of 244
      refused (page count), both gates: google 7 of 236, libreoffice 0 of 244
    regress.py --check
      PASS - nothing got worse in both formats, and the table matches this engine.

The 8 rows the store still calls older-engine are the 8 documents with no `.docx` in the build; the
236 that are left are current **on the tree's own bytes**, which is the condition OWNERSHIP §4b
asks for before any engine change. That condition was not met by the previous four runs, and every
one of their attempts was measured against a corpus that was not on the pod.

---

## 1. Measured: Google's line box is per face, and two of the corpus's faces are SUBSTITUTED

One `.docx`, one Drive round trip, eight faces, each as two adjacent paragraphs at `w:sz=40`,
`w:before=0`, `w:line=240 w:lineRule=auto`; the pitch between the two baselines is the box Google
lays. Export read with PyMuPDF; baselines 90.60 → 647.85 pt.

| written as | Google laid it as | pitch at 20 pt | em |
|:--|:--|--:|--:|
| `NotoSerifDevanagari` | NotoSerifDevanagari-Regular | 31.10 | **1.5550** |
| `NotoSansDevanagari` | NotoSansDevanagari-Regular | 26.08 | **1.3040** |
| `NotoSansTelugu` | NotoSansTelugu-Regular | 27.04 | **1.3520** |
| `NotoSansTamil` | NotoSansTamil-Regular | 24.80 | **1.2400** |
| `NotoSans` | NotoSans-Regular | 27.24 | 1.3620 |
| `NotoSerif` | **ArialMT** | 24.00 | 1.2000 |
| `CMR10` | **OldStandardTT-Regular** | 24.72 | 1.2360 |
| `Arial` | ArialMT | 23.00 | 1.1500 |

`GOOGLE_LINE_EM = 1.18` (`DocxWriter.java:192`) is one constant for values spanning 1.150–1.555,
and it is **too small on every Indic face in the corpus** — by 0.375 em on the face that carries
`script-devanagari-heavy-08`.

The second half of the table is the part that matters more: `NotoSerif` and `CMR10` are not faces
Google has, so it substitutes, and the box it lays is the *substitute's*. A per-face table keyed on
the name the writer emits is therefore wrong for exactly the two faces it is easiest to forget, and
`eq-matrix-05` (whose 220 runs are CM faces) is one of the seven refusals.

---

## 2. Measured: the two charge sites fire once per paragraph, and here is what they sum

`ctx.googleExtraTw` is incremented at exactly two places in the tree — the tabbed-field paragraph
(`:6010`) and the ticked-checkbox paragraph (`:6975`). Both were instrumented and the full corpus
converted with `-Dp2w.chargeDebug=1`. Charges and totals for all seven refusals:

| document | charges | sum, tw | tw per charge |
|:--|--:|--:|--:|
| `script-devanagari-heavy-08` | 11 | **2717** | 247 |
| `eq-matrix-05` | 20 | **4560** | 228 |
| `330_cad_drawing_sheet` | 5 | 766 | 153 |
| `itr-computation-with-slab-table` | 5 | 866 | 173 |
| `041122-Account_Opening_Form` | 358 | 28282 | 79 |
| `Account_Opening_Form_Fillable_filled` | 349 | 28333 | 81 |
| `Prakashan_Print_Fidelity_Handbook` | 129 | 26477 | 205 |

The charge is real and it is already in the tree. It is **not** missing, which is what attempt 119
concluded from reading two call sites and not measuring them.

---

## 3. The refutation: attempt 119's `extra` column is exactly 2× these numbers

`FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`
§6 gives the arm's `extra` beside `written` and `budget` for the five documents it turned on. Those
numbers, against the measured charge at HEAD:

| document | attempt 119 `extra` | HEAD charge | ratio |
|:--|--:|--:|--:|
| `script-devanagari-heavy-08` | 5434 | 2717 | **2.00** |
| `76_devanagari_table` | 6916 | 3458 | **2.00** |
| `script-mixed-indian-07` | 11220 | 5610 | **2.00** |
| `script-telugu-03` | 7372 | 3686 | **2.00** |
| `eq-matrix-05` | 9364 | 4560 | 2.05 |

Four of five are exactly double. The arm charged one line box per body line in `fitPage` **without
removing the two sites that already charge one per paragraph**, so every paragraph was charged
twice. The `7 → 5` refusals and the `3 documents one check each` are both results of 2× the dose.

At the dose the code documents ("the sum of `googleLineExcessTw` over the page's flow lines"), read
off the engine's own `-Dp2w.debugFlow=1` lines for those pages:

| document | page 1 `writtenTw` | budget | +1× charge | fires? | +2× charge | fires? |
|:--|--:|--:|--:|:--|--:|:--|
| `script-devanagari-heavy-08` | 12791 | 16836 | 15508 | **no** | 18225 | yes → cleared |
| `script-telugu-03` | 9793 | 16836 | 13479 | **no** | 17165 | yes → costs a check |

So **the intended dose fires on neither**: it clears nothing and costs nothing. The whole of attempt
119's result sits in the factor of two, and a run that "narrows" or "scopes" that arm is tuning an
overdose, not a charge.

---

## 4. Why no dose of the charge can clear these pages: the model's `written` is the defect

The charge is the difference between a hairline and a `1.18 em` box, and on these five documents the
declared pitch is *already* larger than the box Google lays. Computed from the converted `.docx`
with the §1 per-face table (pitch = `(w:before + w:line)/20`):

| document | paragraphs | pitch-relative excess (Σ max(0, em·size − pitch)) |
|:--|--:|--:|
| `script-devanagari-heavy-08` | 12 | **16.5 pt** |
| `76_devanagari_table` | 15 | 13.7 pt |
| `script-telugu-03` | 15 | 28.6 pt |
| `script-mixed-indian-07` | 21 | 105.4 pt |
| `eq-matrix-05` | 25 | 183.0 pt |

`script-devanagari-heavy-08` declares pitches of 31–51 pt against a Google box of 17.1 pt on 11 of
its 12 paragraphs, so its true line-box excess is **16.5 pt** — and Google still spills it, because
the model's page is short by far more than that:

    FLOW page=1 flowTw=12896 writtenTw=12791 budgetTw=16836     # the model: 639.6 pt of a 841.9 pt sheet
    the 14:24 finding's own render: last body line at 812.8 pt, 896 pt of content on page 1

**257 pt of content is missing from the model**, and 16.5 pt of line box cannot account for it. The
missing quantity is LINES, not boxes: the model fitted 11 body paragraphs onto that sheet, Google
carried the same text in more lines, and no charge added on top of `written` can find a deficit that
`written` itself does not contain.

The same arithmetic on `script-telugu-03` shows the opposite error in the same model — it declares
9793 tw (490 pt) where Google's render carries 640 pt (last ink 712.5 pt on the sheet, measured this
run) — so the model is short by ~150 pt there too, in a document it *already* fits on one page.

---

## 5. What the next attempt must be, and what would overturn this

Not a dose, not a scope, not a face table. **Count the lines.**

1. Take `script-devanagari-heavy-08` and `script-telugu-03`, and for each body paragraph compare the
   line count the model fitted (`fitted=` on the `FLOWDOC` line, per paragraph with
   `-Dp2w.debugFlow=1`) against the line count in a Google render of the same bytes. The difference
   is the whole defect: 257 pt on deva, ~150 pt on telugu.
2. The wrap predictor is the site: `cellWrapLines`/`flowFromBox`'s line count, with the substitute
   face's advance. §1 says the substitute advance is what Google lays, so the predictor's face
   metrics are measurable the same way this run measured the boxes.

**What would overturn §3:** a render of the 1× dose showing any of the five at a different Google
page count than HEAD. The arithmetic above says none of the five crosses its budget at 1×, so the
cheapest test is a conversion of the five, not a render — but a render is what would settle it, and
this run did not spend one on it.

**What would overturn §1:** a Google render in which `NotoSerif` is laid by Noto Serif. The export
names the embedded face on every span, and it read `ArialMT`.

---

## Reproduce

    bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/build-engine.sh
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8
    python3 tools/p2w-bench/gverify.py --report | head -4
    # the charge totals (needs the two -Dp2w.chargeDebug prints this run added and then reverted)
    # the per-page arithmetic:
    cd tools/engine-verify && java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        -Dp2w.debugFlow=1 ConvertAll <dir-with-one-pdf> /tmp/out
