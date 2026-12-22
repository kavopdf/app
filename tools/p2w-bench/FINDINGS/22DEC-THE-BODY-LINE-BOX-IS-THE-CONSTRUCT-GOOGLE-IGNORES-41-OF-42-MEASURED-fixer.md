# The body line box is the construct Google ignores — 40/42 → 41/42 on one document, measured in Google, LO unchanged

**22 Dec 2026 · fixer slot · engine `bd92cc904b0c3beb` (HEAD, unmodified) · whole corpus built 244/244 first**

## Why this run measured this

`pending.py` prints 177 rows and `gverify.py --report` prints **0 refused on both renderers, Google 21 of
243 clean, LibreOffice 70 of 244 clean**. Stage A is closed; the pending list is the work.

Decomposing the 244 stored Google results by their failing-check SET gives one group far larger than any
other:

| docs | failing set | example |
|---:|---|---|
| 47 | `18_displacement` alone | `313_power_of_attorney`, `415_inline_images` |
| 24 | `18_displacement`, `59_shape_anchor` | `374_org_chart` |
| 21 | *(none — clean)* | `hand-note-mixed-03` |
| 10 | `18_displacement`, `23_line_pitch` | `382_architecture_diagram` |

`18_displacement` fails on **217 of 244**. Nothing else is close (`59_shape_anchor` 77, `04_chars_missing`
61). So the largest single lever in the corpus is one construct, and this run went after it on the smallest
member of the 47: `415_inline_images` — one page, two text runs, 41/42 in the stored table.

## What the writer emits, quoted from the built .docx

`word/document.xml` of `/scratch/work/p2w/out/415_inline_images.docx`, paragraph 0:

```xml
<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
           w:line="13" w:lineRule="exact"/>
```

and the section:

```xml
<w:pgMar w:top="5230" .../>
```

`w:line="13"` with `lineRule="exact"` is a **13-twip (0.65 pt) line box**. The writer positions every body
line by its own absolute `w:before`, so it wants the line box to contribute nothing. LibreOffice honours
`exact` and contributes nothing. **Google does not honour it** — the engine already says so for table cells
(`GOOGLE_LINE_EM = 1.18`, and the "A ROW GOOGLE WOULD GROW GETS THE BOX GOOGLE ITSELF LAYS" block at
`DocxWriter.java:10380`) — and lays its own **1.18 em** box instead: 1.18 × 11 pt = **12.98 pt = 260 tw**.

With the baseline at the bottom of the box minus the descent, a box that grows by D moves the baseline down
by exactly D. So the defect is arithmetic and it is per paragraph:

    source baseline 1   262.0 pt   (pgMar top 261.5 pt + 0.5 pt of a 13-tw box)
    Google baseline 1   261.5 + 13.0 = 274.5 pt   -> dy +9.82 pt   (stored out_run: +9.82)
    source pitch        20.0 pt
    Google pitch        19.35 (before=387 tw) + 13.0 (its own box) = 32.35 pt -> dy +21.82 (stored: +21.82)

Both stored `out_runs` are reproduced to the hundredth by that model. The document fails 18 because
`n_out == len(ds)` (2 of 2 runs out) — the "every run out" clause, which no budget can forgive.

## The probe, and it is a pure translation

Three edits to the built `.docx`, no engine rebuild:

1. `w:pgMar w:top` 5230 → **5032** tw (−198 tw = −9.9 pt, the ascent the bigger box adds)
2. every `w:line="13" w:lineRule="exact"` → `w:line="260"` (Google's own 1.18 em for 11 pt)
3. the second line's `w:before` 387 → **140** tw (387 − (260 − 13))

**The transform is a no-op on any renderer that honours `exact`**: the box grows by D and the gap shrinks by
D, so the baseline does not move. That is the whole point of it — it changes only the renderer that was
ignoring the declaration.

## Measured, both renderers, same instrument, before and after

`verify_google.py <source.pdf> <render.pdf>`, Google renders made in this run through
`upload → GOOGLEDRIVE_CREATE_FILE → GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` (folder `KavoPDF-Verify`):

| render | pages | score | failing |
|:--|---:|---:|:--|
| BASE — engine output, HEAD `bd92cc9` | 1 | **40/42** | `18_displacement`, `54_image_dpi` |
| PROBE — the three edits above | 1 | **41/42** | `54_image_dpi` |

**`18_displacement` is cleared and nothing new fails.** Page count unchanged at 1.

Direct confirmation from the exported PDFs' own text origins:

    source 415_inline_images.pdf     y = 262.0 , 282.0
    probe  415_probe_linebox.pdf     y = 261.9 , 281.9      dy = -0.1 pt

LibreOffice, `soffice --headless` on both .docx, scored by the same file:

| render | score | failing |
|:--|---:|:--|
| BASE | 41/42 | `54_image_dpi` |
| PROBE | 41/42 | `54_image_dpi` |

**LibreOffice is unchanged, as designed.** So the construct cannot cost an LO document anything.

## What this is and what it is not

* It is **one document, measured in Google, before and after, on the same instrument, with the arithmetic
  reproduced to the hundredth.** It is not a corpus-wide result and must not be quoted as one.
* It is **not landed.** The transform touches 8 002 paragraphs in 164 of the 244 documents (counted:
  `w:line` ≤ 20 tw with `lineRule="exact"`). A change of that width needs a whole-corpus Google pass to
  land, and this run did not have one. Landing it on one document's evidence would be exactly the
  "improves 20 and damages 1" trade `regress.py` exists to refuse.
* The next run should: implement it as an XML post-pass beside `foldTopGapIntoMargin`
  (`DocxWriter.java:3499`), **gated on `-Dp2w.googlelinebox=1` and default OFF** so the default build is
  byte-identical; then convert the corpus and measure Google on all 164 documents that carry the construct,
  not a sample. `18_displacement` alone is worth up to 47 documents if the construct is the whole of it —
  and this probe says it is the whole of it on the one document where the arithmetic could be checked.

## Artifacts committed with this finding

* `probes/22DEC-linebox/415_probe_linebox.docx` — the probe
* `probes/22DEC-linebox/415_base_control.docx` — the base control, same engine, same round
* `probes/22DEC-linebox/415_base_control.pdf` — Google's export of the base (40/42)
* `probes/22DEC-linebox/415_probe_linebox.pdf` — Google's export of the probe (41/42)
* `probes/22DEC-linebox/make_probe.py` — the three edits, as code, so the next run re-derives them

`54_image_dpi` fails on **both** arms (`source=5 render=-1`) and is therefore not this probe's doing — it is
the base's own defect on this engine, and it is a separate row.

## The implementation, built and proven content-identical, then reverted

`PATCHES/22DEC-body-line-box-gated.patch` is the writer-side version: `googleLineBox(String xml)` as an
XML post-pass beside `foldTopGapIntoMargin`, called at `DocxWriter.java:3498` **only** when
`-Dp2w.googlelinebox` is set, so the default build is untouched. It carries the guard the probe did not
need and the corpus does: **a paragraph is translated only when the `w:before` that places it is at least
D twips**, because a gap smaller than D cannot absorb the box's growth and the line would be pushed DOWN.
Those paragraphs are left exactly as they are, so the switch cannot make a document worse by construction.

Built clean (7 s). Converted the whole corpus on the default build and compared `word/document.xml`
against the stored verdicts:

    document.xml identical to the stored verdict : 243 of 244
    different                                    : 1  (table-across-page-break-repeated-header -
                                                      already different before this change; the commit
                                                      gate reports it as "the first true number, not a
                                                      regression")

So the gated pass changes nothing when off, exactly as designed. **It is not landed.** `regress.py
--check` refuses it: *"ENGINE CHANGED (docx): table measured on bd92cc904b0c3beb, the tree is
5a7c33458ccbce2b. An unmeasured change is not a pass. Re-measure, then --stamp."* The gate is right —
an engine change is unmeasured until the corpus is re-measured, and this run had no full pass left. The
tree is reverted, the engine rebuilt and the corpus reconverted on `bd92cc9`, and `regress.py --check`
reads **PASS**.

**The next run's job, in order:** apply the patch, convert, then measure Google on the 164 documents that
carry the construct — whole corpus, not a sample — and land it only if the clean count rises with no
document refused and none worse.

---

# CORRECTION, 22 Dec, after the falsification pass: the MEASUREMENT stands, the EXPLANATION and the PATCH do not

A second agent was deployed against this finding with one instruction — prove it wrong. It did, on five
points, and every one of them checks out against the tree. The corrections are recorded here because a
finding whose arithmetic is wrong is worse than no finding: the next run would have spent a corpus pass
on it.

**What survives.** The two Google exports are committed and re-readable: base `271.818 / 303.817`,
probe `261.918 / 281.918`, and LibreOffice `262.001 / 282.001` on both arms. The document moved onto
the page's baselines in Google and did not move in LibreOffice. That is a fact about two PDFs.

**What does not survive.**

1. **"The baseline sits at the box foot" is REFUTED.** `DocxWriter.java:463` is `LINE_BASE = 0.8f`: the
   baseline sits at **0.8 × box**, which is why LibreOffice reads `262.001 = 261.5 + 0.8 × 0.65`. My
   `261.5 + 13.0 = 274.5` model is wrong; the PDF reads 271.818. The two deltas reproduce because two
   errors cancel — the probe pays **0.8Δ at the page top** (through `w:pgMar`) and **1.0Δ at the
   paragraph**. One payment of one Δ, as the finding claimed, it is not.
2. **"Google ignores `exact` and lays 1.18 em" is REFUTED as stated.** `LINE_FACTOR = 1.15f`
   (`DocxWriter.java:243`) and the probe's own export shows Google laying **13.000 pt for a declared
   13.000 pt**, i.e. `max(declared, floor)`, not a fixed 1.18 em. `GOOGLE_LINE_EM`'s own comment says it
   "is never written into the XML" — the patch writes it.
3. **The patch does not reproduce its own evidence.** `googleLineBox` never mentions `w:pgMar`, so on
   `415_inline_images` it translates the second paragraph and leaves the first where it was: predicted
   **40/42, unchanged**, and a **2.40 pt LibreOffice lift** per translated line. `make_probe.py` is also
   wrong — it emits `w:top="4983"`, not the probe's 5032, and moves LO 2.40 pt. **`PATCHES/22DEC-body-line-box-gated.patch`
   is REFUTED. Do not apply it.** The probe artifacts are still true; the code that was supposed to
   reproduce them is not.
4. **There is already a better implementation of this arm, dormant, at HEAD:** `tools/p2w-bench/linebox.py`
   (8 660 bytes), with guards this patch does not have — `max(sz)` not first `sz`, a text guard, and the
   `LINE_BASE`-aware payment. Landing a weaker Java duplicate would split one arm into two.
5. **A same-day finding measures a competing law**: `FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-22DEC-fixer.md`
   — Google delivers `w:line="L" exact` at **2.288 × L/20 pt** on the no-text carrier population. On that
   population raising 13 → 260 tw adds ≈ 29.7 pt of advance against a 12.35 pt payment and pushes the line
   **down ~15.9 pt**, past the 7.7 pt tail cap. The two laws are not reconciled, and the population that
   separates them is exactly what a guard has to name.

**So the honest state of this lever:** `18_displacement` is still the biggest thing in the corpus (217 of
244, 47 alone), the construct is real and the repair direction is right, and **the arithmetic that pays for
it is not yet right**. The next run should start from `linebox.py` — not from the patch committed here —
reconcile the `max(declared, floor)` law against the 2.288× law by naming the population, and measure on
the whole corpus.
