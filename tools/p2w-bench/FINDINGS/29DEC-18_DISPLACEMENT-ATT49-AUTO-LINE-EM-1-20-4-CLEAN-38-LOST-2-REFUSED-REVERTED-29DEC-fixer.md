# 18_displacement attempt 49 — AUTO_LINE_EM 1.15 -> 1.20: 4 documents CLEAN, 38 documents lost a check, 2 page-count REFUSED. REVERTED.

**29 Dec 2026 · fixer slot `:50` · Stage C** (snapshot CLEAR, Google refused 0 of 244, LibreOffice
refused 0 of 244; Google clean 30 of 244, LibreOffice clean 77 of 244 at the start of the run) ·
engine in the tree `d18f7d0f42813e8d`, the arm built `a70af7e44c6b5af1` · **REVERTED**

## The change

`DocxWriter.java:322-323`: the default of `p2w.autoEm` (`AUTO_LINE_EM`, the reader's single line box
the auto construct subtracts from `w:before`) **1.15 -> 1.20**. One number, nothing else.

Why: `313_power_of_attorney` (one page, no tables, 30 paragraphs, 10 pt DejaVuSerif) is written
`<w:spacing w:before="70" w:line="240" w:lineRule="auto"/>`; the source's consecutive baselines are
15.00 pt apart; the engine's model is 3.50 + 1.15 x 10 = 15.00 pt; Google's `out_runs` dy read
3.82 ... 12.82 = **+0.50 pt a line**, so Google's own box is 12.00 pt = **1.20 em**.
(`FINDINGS/29DEC-THE-AUTO-LINE-BOX-IS-1-20-EM-AND-THE-0-5-PT-PER-LINE-RAMP-IS-MEASURED-29DEC-fixer.md`.)

## Built and measured

* engine `a70af7e44c6b5af1`, corpus 244/244 reconverted (4.3 min), `docx-moved.py`: **193 of 244**
  `word/document.xml` moved (the auto construct is not scoped to the 3 one-sheet forms).
* release `p2w-autoem-29dec`, `gcheck.py --tag p2w-autoem-29dec --suffix autoem29 --jobs 5`, all
  **193** moved documents scored in Google (5 chunks; 2 documents not scored = the 2 refusals below).
* LO leg written by the same `gcheck` run into `benchmarks/gverify-lo/`.

| | HEAD `d18f7d0f42813e8d` | arm `a70af7e44c6b5af1` |
|---|---:|---:|
| Google clean, the 193 moved documents | **20** | **4** |
| Google clean, whole corpus | 30 of 244 | **14 of 244** |
| documents gaining a check | - | 15 |
| documents losing a check | - | **38** |
| page-count refused | 0 | **2** (`370_offer_letter`, `Prakashan_Print_Fidelity_Handbook`) |
| LO check-instances lost | - | **60** |

**The four that became CLEAN** — the mechanism is real:
`310_court_judgment`, `313_power_of_attorney`, `321_auditors_report`, `334_patent_document`
(all 42/42, `n_out` 0, `med_dy` -0.2 to -2.4 pt). `Prakashan_Print_Fidelity_Handbook` gained 17
checks and then went **refused** (page count changed).

**Why it cannot land:** 38 documents lost a check, 2 became page-count refusals, LO lost 60
check-instances. `regress.py --check` would refuse it on the five-document rule alone; hard rule 4d
(no document gets worse, ever) refuses it first. **One constant cannot be the per-face box**: Arial
measures 1.15 em and the Indic faces 1.24-1.55 (17 Dec table), so raising the constant to the
DejaVuSerif value over-corrects every Arial paragraph and every face below 1.20.

## What the attempt proved

1. The auto line box is a real, arithmetic lever on `18_displacement`: 4 solo-18 documents that no
   construct sweep had moved became clean on one number.
2. It is a **per-face** quantity and a corpus-wide constant is the wrong form. The next attempt is a
   face-keyed ratio (DejaVuSerif 1.20 at 10 pt; the 17 Dec measured table for the Noto faces) read
   off the run's own `rFonts`, not a global default.
3. The blast radius of `AUTO_LINE_EM` is 193 of 244 documents, not the 3 the `widgetAuto()` comment
   names - any change to it is a whole-corpus measurement, not a scoped one.

## Restored

`DocxWriter.java` at HEAD, engine rebuilt to `d18f7d0f42813e8d`, corpus reconverted 244/244 (1.8 min),
`benchmarks/gverify/` and `benchmarks/gverify-lo/` restored to HEAD. `gverify.py --report`:
**Google clean 30 of 244, LibreOffice clean 77 of 244, refused 0 of 244 both**. Attempt **49**
recorded `reverted` (15 of 193 moved); the class is skipped again at 49 of 10.
