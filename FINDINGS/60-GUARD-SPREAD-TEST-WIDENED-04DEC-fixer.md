# 60's face-substitution guard: the spread test was reading glyph mix, not a wrap

**04 Dec 2026, fixer slot 09:59 IST. One document taken to CLEAN in Google, measured on
Google's own export.**

## The document

`313_power_of_attorney` had one check left: `60_text_column_right_edge`. It was convicted
of a column 61.11 pt too narrow. It is not.

| renderer | widest body line, right edge | face drawn |
|---|---:|---|
| source PDF | 538.63 pt | DejaVuSerif |
| **LibreOffice** (has DejaVu Serif) | **539.85 pt (+1.22)** | DejaVuSerif |
| **Google Docs export** | **480.14 pt (-58.5)** | **ArialMT** |

LibreOffice is the independent control: it renders the same `.docx` to within one word of
the source. Google substitutes ArialMT for DejaVuSerif and every line in the column shrinks
by one advance ratio. The column never moved; the typeface did.

## Why the guard refused it

The guard (commit `a234812c`) requires the widest line's face group to have scaled by ONE
ratio, `p10-p90 <= 0.10`. On 313 that group is 27 DejaVuSerif lines with `p10-p90 = 0.287`
(0.804 - 1.091), so it refused and convicted. The spread has two sources, neither of them
the column:

- **glyph mix.** ArialMT against DejaVuSerif runs 0.69 for `i,l,r,t` and 1.11 for `_`. The
  two `1. ______` lines read 1.091; `written.` reads 0.803. Same substitution, different
  glyphs.
- **the source's own justification.** 7 of the 27 lines are word-space-stretched in the
  source by 1.5-9.0 %, which inflates the denominator and drags their ratio down.

## The change

`verify_google.py`, in `_subst_explains`: the group's `p10-p90` gate is replaced by the
widest line's OWN ratio against its group's median —

    r0 = (gb0[2] - gb0[0]) / (sb0[2] - sb0[0])
    if med >= SUBST_RATIO or abs(r0 - med) > SUBST_SPREAD:
        return False

The prediction is still `med`, not `r0`, so the clause is not self-fulfilling. A column
that moved AND re-broke loses its text pairs and the survivors scatter, so `|r0 - med|`
is large and the guard still refuses.

## Measured, Google exports, before -> after

| document | before | after |
|---|---|---|
| `313_power_of_attorney` | 41/42, fails 60 | **42/42 PASS** |
| `302_radiology_report` (control) | 42/42 | **42/42 PASS** |
| `363_warranty_card` (control) | 41/42, fails 18 | 41/42, fails 18 |
| `341`, `303`, `320` | 46/47, fails 18 | 46/47, fails 18 |

`test_checks.py` 44/44. `regress.py --check` PASS in both formats, google-safe clean.

The change can only turn a 60 FAIL into a 60 PASS — the guard's early returns are
unchanged and it can never add a conviction — so no document can get worse in any check.

## What is still open

`301_lab_report_panel` also fails 60 and is not in the local converted corpus, so it could
not be scored this run. Its widest-line group is 2 lines, and the guard still abstains
below 3 (`if len(grp) < 3: return False`). That fallback — use the column-wide median
instead of abstaining — is the next change to measure, on 301 specifically.
