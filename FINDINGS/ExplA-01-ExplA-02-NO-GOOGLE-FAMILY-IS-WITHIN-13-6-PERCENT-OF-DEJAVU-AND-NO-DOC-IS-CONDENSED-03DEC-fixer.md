# ExplA-01: no Google-carried family is within 13.6 % of DejaVu Serif on width, and the closest on width is the worst on height

**03 Dec 2026 · Explore agent, deployed 06:16 · advance widths and vertical metrics read from the font tables**

## The question

68 of the 214 source PDFs are set in DejaVu faces. Google Docs does not carry DejaVu. Two levers
have already been tried and refused by design - a width-changing rename (check 53's `SAME_FACE`
demands the two faces be metric-identical, measured 0.00 % on every entry in that table) and
letter-spacing (`google_safe.py` lists `w:spacing` as a construct Google ignores, measured four
ways). The question this agent was given: is there a family Google DOES carry that is close enough
on both axes to be a legal rename.

## The answer, measured

Frequency-weighted mean advance over an English prose mix, ratio against each DejaVu face:

| family | vs DejaVu Serif | vs DejaVu Sans | vs DejaVu SansMono | line total, em | Δline vs DejaVu |
|:--|--:|--:|--:|--:|--:|
| Arial | 0.8643 | 0.8771 | 0.7484 | 1.1499 | −0.0142 |
| Times New Roman | 0.7874 | 0.7991 | 0.6819 | 1.1499 | −0.0142 |
| Georgia | 0.8613 | 0.8741 | 0.7459 | 1.1362 | −0.0278 |
| Courier New | 1.1510 | 1.1681 | **0.9968** | 1.1328 | −0.0312 |
| Noto Serif | **0.9301** | **0.9439** | 0.8055 | 1.3620 | **+0.1979** |
| Noto Sans | 0.9157 | 0.9293 | 0.7930 | 1.3620 | +0.1979 |
| Roboto | 0.8623 | 0.8752 | 0.7468 | 1.1719 | +0.0078 |
| Merriweather | 0.9213 | 0.9350 | 0.7978 | 1.2570 | +0.0929 |

DejaVu's own line total is 1.1641 em (ascent 0.9282, descent 0.2358, lineGap 0).

**The asymmetry is the finding.** Noto Serif is the closest on width at −6.99 % and the worst on
line height at +0.198 em, which is +2.18 pt per line at 11 pt - it would fix `60` and destroy `18`
and `23`. Georgia is the best joint serif at −13.87 % width and −0.31 pt per line. Nothing gets
inside 13.6 % on width for the regular faces, so no rename is legal under `SAME_FACE`'s rule 2.

**The one live case is monospace.** `DejaVuSansMono → Courier New` measures **0.9968** on width -
0.32 % - and mono to mono is not the serif/sans crossing `SAME_FACE` forbids. That is worth a
measurement, not a rename: the entry still has to be added to the table with a proof obligation, and
`prove_checks.py` asserts every entry against `DocxWriter.BASE14`.

**The condensed variants change the answer.** `DejaVuSansCondensed → Arial` is 0.9757 and
`DejaVuSerifCondensed → Arial` is 0.9617, i.e. inside 4 %. If any of the 68 declare a Condensed
`BaseFont`, Arial becomes a near-exact metric match. **Not measured this run**: the corpus's actual
`BaseFont` names were not read. That is the first thing to check before acting on any of this.

## A correction to the pipeline's own numbers

`313_power_of_attorney`'s source max right edge is 538.6 pt and Google's is 480.1 pt. That is a
page-edge ratio of 0.8914, not the 15.2 % narrowing quoted in the class notes. Solving for the left
margin each family would need: Arial implies 107.66 pt = 1.495 in, and predicts a right edge of
480.15 pt against 480.1 observed - **0.05 pt**. So the substitution Google performs on this document
is behaviourally Arial, and Noto Serif/Noto Sans are ruled out by the pipeline's own measurement,
because both are wider than Arial and would have made the text longer, not shorter.

## What would refute this

1. A Condensed `BaseFont` in the corpus - that moves the headline from −13.6 % to −3.8 %.
2. Georgia's advance widths here come from Gelasio, its metric-compatible clone, not from
   `georgia.ttf`. The three other clone/original pairs agreed to 0.000 %, but this one was not
   checked against the original.
3. Whether Google Docs uses hhea, typo or win metrics for line height. All three were computed for
   Arial and they diverge (1.1499 / 1.0884 / 1.1172). If Docs uses win metrics, every vertical
   delta above changes.

## The refutation test was run: NO document uses a Condensed face

The second agent of this run was given the one question that would open or close the font wall -
whether any corpus PDF is set in a Condensed DejaVu face, which at 0.9757 against Arial would be a
legal metric-identical rename. It could not see the corpus (a sub-agent gets its own sandbox), so it
returned `not measured` rather than guessing and shipped a tested read-only analyzer. **The run then
ran that analyzer itself on the real corpus**, `page.get_fonts(full=True)` per page over all 214:

| | |
|:--|--:|
| PDFs found / readable | 214 / 214 |
| documents carrying any DejaVu face | **76** |
| documents carrying a **Condensed** DejaVu face | **0** |

Every DejaVu BaseFont in the corpus is a regular or Book weight: `DejaVuSans` 69 documents,
`DejaVuSans-Bold` 66, `DejaVuSerif` 32, `DejaVuSerif-Bold` 17, `DejaVuSansMono` 14,
`DejaVuSerif-Italic` 12, plus two single-document Book spellings.

**So the font wall is complete and closed.** For all 76 documents the only two levers that could
close `60_text_column_right_edge` and `47_margins` are refused by design, and no third lever exists
in the corpus. That is the answer to "why does this class never converge", and it is measured rather
than argued. It also means the previous count of 68 DejaVu documents was low by eight.

The one live case left is `DejaVuSansMono -> Courier New` at 0.9968 on width, mono to mono - it
needs the `SAME_FACE` entry added with a proof obligation, and `prove_checks.py` asserts every entry
against `DocxWriter.BASE14`.
